#!/usr/bin/env python3
"""Offline, owner-authorized decision journal. No network, credentials or owner authentication."""
import argparse
from contextlib import contextmanager
from datetime import date, datetime, timezone
import json
import os
from pathlib import Path
import re
import stat
import sys
import time
from urllib.parse import urlsplit

SCHEMA = Path(__file__).with_name("decision-event.schema.json")
SUPPORTED = {"owner-stated", "source-supported"}
SOURCE_REVIEW = {"explicit-source-located", "owner-confirmed"}
VISIBILITY = ("private", "authorized-agents-only", "cleared-public-summary")
MAX_RECORD_BYTES = 1_000_000

class Invalid(ValueError):
    pass

def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)

def byte_len(value):
    return len(compact(value).encode("utf-8"))

def json_load(text):
    def pairs(items):
        out = {}
        for key, value in items:
            if key in out:
                raise Invalid("duplicate JSON object key")
            out[key] = value
        return out
    def invalid_constant(_):
        raise Invalid("nonfinite JSON constant")
    return json.loads(text, object_pairs_hook=pairs, parse_constant=invalid_constant)

def timestamp(value):
    if not isinstance(value, str) or not re.fullmatch(
            r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})", value):
        raise Invalid("expected RFC3339 timestamp with timezone")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError as exc:
        raise Invalid("invalid timestamp") from exc

def check(value, spec, at="event"):
    """Validate the concrete schema vocabulary used by decision-event.schema.json."""
    types = {"object": dict, "array": list, "string": str, "null": type(None)}
    allowed = spec.get("type")
    if allowed:
        if isinstance(allowed, str):
            allowed = [allowed]
        if not any(isinstance(value, types[t]) for t in allowed):
            raise Invalid(at + ": wrong type")
    if "enum" in spec and value not in spec["enum"]:
        raise Invalid(at + ": invalid enum value")
    if value is None:
        return
    if isinstance(value, str):
        if len(value) < spec.get("minLength", 0) or len(value) > spec.get("maxLength", sys.maxsize):
            raise Invalid(at + ": invalid length")
        if spec.get("minLength", 0) and not value.strip():
            raise Invalid(at + ": blank required value")
        if spec.get("format") == "date-time":
            timestamp(value)
        if spec.get("format") == "date":
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                    raise ValueError()
                date.fromisoformat(value)
            except ValueError as exc:
                raise Invalid(at + ": invalid date") from exc
        if spec.get("format") == "uri":
            try:
                if not urlsplit(value).scheme or any(c.isspace() for c in value):
                    raise ValueError()
            except ValueError as exc:
                raise Invalid(at + ": invalid URI") from exc
    if isinstance(value, list):
        if len(value) < spec.get("minItems", 0):
            raise Invalid(at + ": too few items")
        if spec.get("uniqueItems") and len({compact(v) for v in value}) != len(value):
            raise Invalid(at + ": duplicate items")
        if "items" in spec:
            for v in value:
                check(v, spec["items"], at + "[]")
    if isinstance(value, dict):
        if any(k not in value for k in spec.get("required", [])):
            raise Invalid(at + ": missing required field")
        props = spec.get("properties", {})
        if spec.get("additionalProperties") is False and set(value) - set(props):
            raise Invalid(at + ": unexpected field")
        for k, s in props.items():
            if k in value:
                check(value[k], s, at + "." + k)

def validate_event(event, schema):
    if byte_len(event) > MAX_RECORD_BYTES:
        raise Invalid("event exceeds size limit")
    check(event, schema)
    basis = event["basis"]
    pointers = event["source_pointers"]
    if basis in SUPPORTED and not pointers:
        raise Invalid("source-supported or owner-stated event requires provenance")
    if event["owner_reason"] is not None:
        if basis != "owner-stated" or not event["owner_reason"].strip():
            raise Invalid("owner_reason requires nonblank, explicitly owner-stated basis")
        if not any(s["kind"] in ("authorized-message", "other-authorized-source", "public-decision-record") for s in pointers):
            raise Invalid("owner_reason must point to source of stated rationale")
    review = event["review_state"]
    if review in SOURCE_REVIEW and (basis not in SUPPORTED or not pointers):
        raise Invalid("source/owner review label requires supported provenance")
    if review == "owner-confirmed" and basis != "owner-stated":
        raise Invalid("owner-confirmed label requires stated basis; independent authentication still required")
    if basis not in SUPPORTED and event["event_type"] in ("owner-steering", "owner-correction"):
        raise Invalid("unverified interpretation must use proposal or policy-candidate")
    if basis == "agent-inferred" and not event["agent_interpretation"]:
        raise Invalid("explain inference separately")
    if event["event_type"] == "owner-correction" and not event.get("supersedes_event_id"):
        raise Invalid("correction must link superseded event")
    alternatives = event["alternatives"]
    ids = [b["branch_id"] for b in alternatives]
    if len(ids) != len(set(ids)) or any(not b.strip() for b in ids):
        raise Invalid("branch IDs must be nonempty and unique")
    for b in alternatives:
        if not b["description"].strip():
            raise Invalid("alternative description must be nonempty")
        if b.get("basis") in SUPPORTED and not pointers:
            raise Invalid("supported branch disposition needs provenance")
        if event["event_type"] in ("owner-steering", "owner-correction") and b["disposition"] in ("chosen", "rejected", "parked"):
            if b.get("basis") not in SUPPORTED:
                raise Invalid("owner branch disposition must have explicit source-supported basis")
    selected = event.get("selected_branch_id")
    chosen = [b["branch_id"] for b in alternatives if b["disposition"] == "chosen"]
    if len(chosen) > 1 or (chosen and selected != chosen[0]):
        raise Invalid("choose at most one branch and identify it consistently")
    if selected is not None and selected not in chosen:
        raise Invalid("selected_branch_id must correspond to a chosen alternative")
    if event["branch_state"] == "chosen" and not chosen:
        raise Invalid("chosen fork must record its selected alternative")
    if chosen and event["branch_state"] not in ("chosen", "superseded"):
        raise Invalid("chosen alternative conflicts with overall branch_state")
    if not event["scope"].strip() or not event["context"]["stage"].strip():
        raise Invalid("scope and stage must be nonempty")
    return event

def fingerprint(event):
    return compact({k: v for k, v in event.items() if k not in ("event_id", "recorded_at")})

def validate_history(events, schema):
    seen = {}
    superseded = set()
    duplicates = set()
    for index, e in enumerate(events, 1):
        try:
            validate_event(e, schema)
            eid = e["event_id"]
            if eid in seen:
                raise Invalid("duplicate event ID")
            fp = fingerprint(e)
            if fp in duplicates:
                raise Invalid("duplicate event payload")
            parent = e.get("supersedes_event_id")
            if parent:
                if parent not in seen:
                    raise Invalid("supersedes must reference an earlier event")
                if seen[parent]["fork_key"] != e["fork_key"]:
                    raise Invalid("supersedes cannot cross forks")
                if seen[parent]["basis"] in SUPPORTED and e["basis"] not in SUPPORTED:
                    raise Invalid("unsupported inference cannot supersede a sourced event")
                if seen[parent]["scope"] != e["scope"]:
                    raise Invalid("supersedes cannot cross scopes; preserve separate event")
                if timestamp(e["recorded_at"]) <= timestamp(seen[parent]["recorded_at"]):
                    raise Invalid("correction must be newer than predecessor")
                if parent in superseded:
                    raise Invalid("predecessor already superseded; correct current event instead")
                superseded.add(parent)
            seen[eid] = e
            duplicates.add(fp)
        except Invalid as exc:
            raise Invalid(f"journal record {index}: {exc}") from exc
    return seen, superseded, duplicates

def local_path(raw):
    path = Path(raw).expanduser().absolute()
    if path.is_symlink():
        raise Invalid("symlink files are not permitted")
    path = path.resolve()
    for directory in [path.parent, *path.parent.parents]:
        if (directory / ".git").exists() or directory.name == ".git":
            raise Invalid("private files must be outside Git worktrees")
    if path.exists():
        mode = path.stat()
        if not stat.S_ISREG(mode.st_mode) or mode.st_nlink != 1:
            raise Invalid("expected a regular single-link file")
        if os.name == "posix" and stat.S_IMODE(mode.st_mode) & 0o077:
            raise Invalid("private input must restrict permissions (chmod 600)")
    return path

@contextmanager
def lock_journal(path, wait=5):
    """A portable cooperative lock. No automatic stale-lock deletion."""
    lock = path.with_name(path.name + ".lock")
    end = time.monotonic() + wait
    while True:
        try:
            lock.mkdir(mode=0o700)
            break
        except FileExistsError as exc:
            if time.monotonic() >= end:
                raise Invalid("journal lock busy; if stale, verify no writer before manual cleanup") from exc
            time.sleep(0.05)
    try:
        yield
    finally:
        lock.rmdir()

def read_history(path, *, missing_ok=False):
    if not path.exists():
        if missing_ok:
            return []
        raise Invalid("journal not found")
    local_path(path)
    events = []
    with path.open("rb") as f:
        for n, line in enumerate(f, 1):
            if not line.endswith(b"\n") or len(line) > MAX_RECORD_BYTES + 2:
                raise Invalid(f"journal record {n}: incomplete or oversized line")
            try:
                events.append(json_load(line.decode("utf-8")))
            except (ValueError, UnicodeError) as exc:
                raise Invalid(f"journal record {n}: invalid JSON") from exc
    return events

def append_event(path, event, schema):
    validate_event(event, schema)
    with lock_journal(path):
        events = read_history(path, missing_ok=True)
        seen, _, hashes = validate_history(events, schema)
        if event["event_id"] in seen:
            if compact(seen[event["event_id"]]) == compact(event):
                return {"status": "idempotent-duplicate", "count": len(events)}
            raise Invalid("event ID collision; prior history untouched")
        if fingerprint(event) in hashes:
            raise Invalid("duplicate event payload; reuse original ID")
        validate_history(events + [event], schema)
        # Recheck immediately before opening. Cooperative lock protects all CLI writers.
        local_path(path)
        fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0), 0o600)
        try:
            st = os.fstat(fd)
            if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
                raise Invalid("unsafe destination")
            if os.name == "posix" and stat.S_IMODE(st.st_mode) & 0o077:
                raise Invalid("unsafe permissions")
            old_size = st.st_size
            data = (compact(event) + "\n").encode("utf-8")
            try:
                view = memoryview(data)
                while view:
                    n = os.write(fd, view)
                    if n <= 0:
                        raise OSError("write did not progress")
                    view = view[n:]
                os.fsync(fd)
            except OSError:
                os.ftruncate(fd, old_size)
                os.fsync(fd)
                raise
        finally:
            os.close(fd)
    return {"status": "appended", "count": len(events) + 1}

def normalized(strings):
    return {s.strip().casefold() for s in strings if s.strip()}

def words(value):
    return set(re.findall(r"\w+", value.casefold()))

def retrieval(events, query, *, budget=7000, limit=4, allowed=("authorized-agents-only",),
              exclude_forks=(), as_of=None, cross_scope=False):
    """Return historical cases, not instructions or a forecast of owner intent."""
    if not 512 <= budget <= 100000 or not 1 <= limit <= 20:
        raise Invalid("budget must be 512..100000 UTF-8 bytes; limit 1..20")
    scope = query.get("scope")
    stage = query.get("stage")
    tags = query.get("pattern_tags")
    constraints = query.get("constraints", [])
    if not isinstance(scope, str) or not scope.strip() or not isinstance(stage, str) or not stage.strip():
        raise Invalid("query needs nonempty scope and stage")
    for value in (tags, constraints):
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            raise Invalid("query tags and constraints must be arrays of strings")
    qtags = normalized(tags)
    if not qtags:
        raise Invalid("query requires structural pattern tags")
    if query.get("risk", "unknown") not in ("low", "material", "high", "unknown"):
        raise Invalid("invalid query risk")
    qconstraints = normalized(constraints)
    qwords = words(" ".join(constraints))
    cutoff = timestamp(as_of) if as_of else datetime.max.replace(tzinfo=timezone.utc)
    eligible = [e for e in events if timestamp(e["recorded_at"]) <= cutoff and e["fork_key"] not in exclude_forks]
    # Supersession applies even when correcting event is outside output audience.
    superseded = {e["supersedes_event_id"] for e in eligible if e.get("supersedes_event_id")}
    candidates = []
    latest = {}
    for e in eligible:
        if (e["event_id"] not in superseded and e["basis"] in SUPPORTED
            and e["review_state"] in SOURCE_REVIEW
            and e["event_type"] in ("owner-steering", "owner-correction")):
            key = (e["fork_key"], e["scope"].casefold())
            previous = latest.get(key)
            if previous is None or (timestamp(e["recorded_at"]), e["event_id"]) > (timestamp(previous["recorded_at"]), previous["event_id"]):
                latest[key] = e
    comparison_date = cutoff.date() if as_of else datetime.now(timezone.utc).date()
    for e in latest.values():
        if e["event_id"] in superseded or e["visibility"] not in allowed:
            continue
        same_scope = e["scope"].casefold() == scope.casefold()
        if not same_scope and not cross_scope:
            continue
        if e["review_state"] in ("disputed", "not-confirmed", "needs-review"):
            continue
        if e["basis"] not in SUPPORTED or e["review_state"] not in SOURCE_REVIEW:
            continue
        if e["event_type"] not in ("owner-steering", "owner-correction"):
            continue
        if e["branch_state"] not in ("chosen", "rejected", "parked"):
            continue
        overlap = qtags & normalized(e["pattern_tags"])
        if not overlap:
            continue
        current = e["context"]
        same_stage = current["stage"].casefold() == stage.casefold()
        risk_match = query.get("risk", "unknown") != "unknown" and current.get("risk") == query.get("risk")
        project_match = bool(query.get("project_url") and query.get("project_url") == e.get("project_url"))
        c = normalized(current["constraints"])
        lexical = words(" ".join(current["constraints"]))
        same_constraints = bool(qconstraints) and qconstraints == c
        overlap_constraints = len(qwords & lexical) / max(1, len(qwords | lexical))
        score = 6*same_scope + 4*project_match + 3*same_stage + 2*risk_match + 6*len(overlap)/len(qtags) + 2*overlap_constraints
        differences = []
        if not same_scope: differences.append("scope")
        if not same_stage: differences.append("stage")
        if qconstraints != c: differences.append("constraints")
        if query.get("risk", "unknown") != current.get("risk", "unknown"): differences.append("risk")
        if query.get("project_url") and not project_match: differences.append("project")
        case = {
            "event_id": e["event_id"], "fork_key": e["fork_key"], "recorded_at": e["recorded_at"],
            "scope": e["scope"], "project_url": e.get("project_url"), "question": e["question"],
            "context": current, "alternatives": e["alternatives"], "branch_state": e["branch_state"],
            "selected_branch_id": e.get("selected_branch_id"), "basis": e["basis"],
            "owner_reason_as_recorded": e["owner_reason"],
            "agent_interpretation_separate": e["agent_interpretation"],
            "source_pointers": e["source_pointers"], "review_state_as_recorded": e["review_state"],
            "outcome_or_falsifier": e.get("outcome_or_falsifier"),
            "matching_structural_tags": sorted(overlap), "context_differences": differences,
            "review_after_passed": bool(e.get("review_after") and date.fromisoformat(e["review_after"]) <= comparison_date),
        }
        candidates.append((score, same_scope, project_match, same_stage, same_constraints, e, case))
    candidates.sort(key=lambda a: (a[0], timestamp(a[5]["recorded_at"]), a[5]["event_id"]), reverse=True)
    result = {
        "mode": "historical-cases-only", "authorization": "none; verify actual owner source and current scope",
        "decision": "abstain-from-inferring-owner-choice",
        "cases": [], "omitted_for_budget": 0, "contrast_status": "unavailable",
    }
    if not candidates:
        return result
    best = candidates[0]
    contrasting = next((a for a in candidates[1:] if a[5]["fork_key"] != best[5]["fork_key"]
                        and (a[5]["branch_state"] != best[5]["branch_state"] or
                             a[5]["scope"] != best[5]["scope"] or
                             a[5]["context"] != best[5]["context"])), None)
    order = [(best, "closest")]
    if contrasting and limit >= 2:
        order.append((contrasting, "contrast"))
    elif contrasting:
        result["contrast_status"] = "omitted-for-limit"
    order.extend((a, "analogue") for a in candidates if a is not best and a is not contrasting)
    for a, role in order:
        if len(result["cases"]) >= limit:
            break
        case = dict(a[6], role=role)
        result["cases"].append(case)
        if role == "contrast":
            result["contrast_status"] = "included"
        if byte_len(result) + 1 > budget - 16:
            result["cases"].pop()
            result["omitted_for_budget"] += 1
            if role == "contrast":
                result["contrast_status"] = "omitted-for-budget"
    return result

def read_private_json(raw):
    path = local_path(raw)
    if not path.exists() or path.stat().st_size > MAX_RECORD_BYTES:
        raise Invalid("missing or oversized local JSON input")
    return json_load(path.read_text(encoding="utf-8"))

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--authorized-local", action="store_true", help="confirm authorization to access these local files; output stays local")
    parser.add_argument("--journal", required=True, help="local JSONL outside Git; POSIX permissions 0600")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    add = sub.add_parser("append")
    add.add_argument("--event", required=True, help="explicit local JSON event")
    r = sub.add_parser("retrieve")
    r.add_argument("--query", required=True, help="local JSON scope, stage, pattern_tags, optional constraints, risk, project_url")
    r.add_argument("--budget-bytes", type=int, default=7000)
    r.add_argument("--limit", type=int, default=4)
    r.add_argument("--visibility", action="append", choices=VISIBILITY,
                   help="allowed visibility labels; default authorized-agents-only; not an ACL")
    r.add_argument("--cross-scope", action="store_true", help="allow differently scoped examples; differences explicitly marked")
    r.add_argument("--exclude-fork", action="append", default=[])
    r.add_argument("--as-of", help="RFC3339 cutoff")
    a = parser.parse_args(argv)
    try:
        if not a.authorized_local:
            raise Invalid("explicit --authorized-local required")
        path = local_path(a.journal)
        schema = json_load(SCHEMA.read_text(encoding="utf-8"))
        if a.command == "append":
            result = append_event(path, read_private_json(a.event), schema)
        else:
            with lock_journal(path):
                events = read_history(path)
                _, superseded, _ = validate_history(events, schema)
            if a.command == "validate":
                result = {"status": "valid", "events": len(events), "superseded": len(superseded)}
            else:
                result = retrieval(events, read_private_json(a.query), budget=a.budget_bytes,
                                   limit=a.limit, allowed=a.visibility or ["authorized-agents-only"],
                                   exclude_forks=a.exclude_fork, as_of=a.as_of, cross_scope=a.cross_scope)
        print(compact(result))
        return 0
    except Invalid as exc:
        print("error: " + str(exc), file=sys.stderr)
        return 2
    except (OSError, ValueError, UnicodeError, TypeError, KeyError):
        # Never echo raw source payload, paths or unvalidated user text in diagnostic logs.
        print("error: invalid or inaccessible local input", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
