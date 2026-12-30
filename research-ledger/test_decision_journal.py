#!/usr/bin/env python3
"""Synthetic fixtures only. No owner/private data; test the actual local CLI."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).with_name("decision_journal.py")

def sample(eid="e1", fork="f1", *, stamp="2025-01-01T00:00:00Z", scope="documentation",
           visibility="authorized-agents-only", state="chosen", tags=None):
    return {
        "event_id": eid, "fork_key": fork, "recorded_at": stamp, "observer": "fixture",
        "event_type": "owner-steering", "project_url": "https://example.invalid/project",
        "question": "Synthetic example; should the reference panel be expanded?",
        "context": {"stage": "review", "constraints": ["primary-source-only"], "risk": "material"},
        "alternatives": [
            {"branch_id": "a", "description": "expand panel", "disposition": state, "basis": "owner-stated"},
            {"branch_id": "b", "description": "retain panel", "disposition": "considered"},
        ],
        "selected_branch_id": "a" if state == "chosen" else None,
        "branch_state": state, "basis": "owner-stated", "owner_reason": None,
        "agent_interpretation": None, "scope": scope,
        "source_pointers": [{"kind": "authorized-message", "locator": "fixture-" + eid, "version": "v1"}],
        "review_state": "explicit-source-located", "visibility": visibility,
        "pattern_tags": tags or ["evidence-fit", "publication-threshold"],
    }

class JournalTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.journal = self.root / "journal.jsonl"
        self.eventfile = self.root / "event.json"
        self.queryfile = self.root / "query.json"

    def tearDown(self):
        self.temp.cleanup()

    def write(self, path, val):
        path.write_text(json.dumps(val), encoding="utf-8")
        if os.name == "posix":
            path.chmod(0o600)

    def runcli(self, *args, expect=0, authorized=True):
        flags = ["--authorized-local"] if authorized else []
        p = subprocess.run([sys.executable, str(CLI), *flags, "--journal", str(self.journal), *args],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, expect, p.stdout + p.stderr)
        return json.loads(p.stdout) if not expect else p.stderr

    def append(self, e, expect=0):
        self.write(self.eventfile, e)
        return self.runcli("append", "--event", str(self.eventfile), expect=expect)

    def retrieve(self, *flags, scope="documentation", tags=None):
        self.write(self.queryfile, {"scope": scope, "stage": "review",
                                   "pattern_tags": tags or ["publication-threshold"],
                                   "constraints": ["primary-source-only"],
                                   "risk": "material", "project_url": "https://example.invalid/project"})
        return self.runcli("retrieve", "--query", str(self.queryfile), *flags)

    def test_authorization_and_permissions(self):
        self.write(self.eventfile, sample())
        self.runcli("append", "--event", str(self.eventfile), expect=2, authorized=False)
        self.assertFalse(self.journal.exists())
        if os.name == "posix":
            self.eventfile.chmod(0o644)
            self.runcli("append", "--event", str(self.eventfile), expect=2)
            self.assertFalse(self.journal.exists())
        self.append(sample())
        if os.name == "posix":
            self.assertEqual(self.journal.stat().st_mode & 0o777, 0o600)

    def test_idempotency_and_collision(self):
        e = sample()
        self.assertEqual(self.append(e)["status"], "appended")
        initial = self.journal.read_bytes()
        self.assertEqual(self.append(e)["status"], "idempotent-duplicate")
        self.assertEqual(self.journal.read_bytes(), initial)
        collision = copy.deepcopy(e)
        collision["question"] = "different"
        self.append(collision, expect=2)
        self.assertEqual(self.journal.read_bytes(), initial)
        duplicate = copy.deepcopy(e)
        duplicate["event_id"] = "new-id"
        duplicate["recorded_at"] = "2025-01-02T00:00:00Z"
        self.append(duplicate, expect=2)
        self.assertEqual(self.journal.read_bytes(), initial)

    def test_semantics(self):
        for mutation in (
            {"source_pointers": []},
            {"owner_reason": "Made-up reason", "basis": "source-supported"},
            {"basis": "agent-inferred", "owner_reason": "Inference"},
            {"recorded_at": "2025-01-01"},
            {"selected_branch_id": "bad-branch"},
            {"event_type": "owner-correction"},
            {"scope": " "},
            {"unexpected_field": "x"},
        ):
            bad = sample()
            bad.update(mutation)
            self.append(bad, expect=2)
        self.assertFalse(self.journal.exists())

    def test_append_only_correction_and_cutoff(self):
        e = sample()
        self.append(e)
        initial = self.journal.read_bytes()
        c = sample("e2", "f1", stamp="2025-01-02T00:00:00Z", state="parked")
        c.update(event_type="owner-correction", supersedes_event_id="e1")
        self.append(c)
        self.assertTrue(self.journal.read_bytes().startswith(initial))
        self.assertEqual(self.runcli("validate")["superseded"], 1)
        self.assertEqual([e["event_id"] for e in self.retrieve()["cases"]], ["e2"])
        self.assertEqual([e["event_id"] for e in self.retrieve("--as-of", "2025-01-01T12:00:00Z")["cases"]], ["e1"])
        conflict = sample("e3", "f1", stamp="2025-01-03T00:00:00Z")
        conflict.update(event_type="owner-correction", supersedes_event_id="e1")
        self.append(conflict, expect=2)
        other = sample("e4", "f2", stamp="2025-01-03T00:00:00Z")
        other.update(event_type="owner-correction", supersedes_event_id="e2")
        self.append(other, expect=2)
        unsupported = sample("e5", "f1", stamp="2025-01-03T00:00:00Z")
        unsupported.update(event_type="proposal", supersedes_event_id="e2", basis="agent-inferred",
                           agent_interpretation="uncertain", review_state="needs-review")
        self.append(unsupported, expect=2)

    def test_scope_contrast_privacy_and_budget(self):
        self.append(sample())
        contrast = sample("e2", "f2", state="parked")
        contrast["context"]["stage"] = "drafting"
        self.append(contrast)
        self.append(sample("e3", "f3", scope="different"))
        secret = sample("e4", "f4", visibility="private")
        self.append(secret)
        unrelated = sample("e5", "f5", tags=["irrelevant"])
        self.append(unrelated)
        r = self.retrieve()
        self.assertEqual([e["event_id"] for e in r["cases"]], ["e1", "e2"])
        self.assertEqual(r["contrast_status"], "included")
        self.assertEqual(r["decision"], "abstain-from-inferring-owner-choice")
        self.assertIn("stage", r["cases"][1]["context_differences"])
        self.assertIn("e3", [e["event_id"] for e in self.retrieve("--cross-scope")["cases"]])
        self.assertEqual([e["event_id"] for e in self.retrieve("--visibility", "private")["cases"]], ["e4"])
        self.assertNotIn("e1", [e["event_id"] for e in self.retrieve("--exclude-fork", "f1")["cases"]])
        small = self.retrieve("--budget-bytes", "512")
        self.assertLessEqual(len(json.dumps(small, separators=(",", ":"), sort_keys=True).encode()) + 1, 512)
        self.assertGreater(small["omitted_for_budget"], 0)
        self.assertEqual(self.retrieve(tags=["nonexistent"])["cases"], [])

    def test_private_correction_hides_obsolete_case(self):
        self.append(sample())
        c = sample("e2", "f1", stamp="2025-01-02T00:00:00Z", visibility="private", state="parked")
        c.update(event_type="owner-correction", supersedes_event_id="e1")
        self.append(c)
        self.assertEqual(self.retrieve()["cases"], [])

    def test_unreviewed_never_an_owner_case(self):
        e = sample()
        e.update(event_type="proposal", basis="agent-inferred", review_state="needs-review",
                 agent_interpretation="Unverified hypothesis", owner_reason=None)
        self.append(e)
        self.assertEqual(self.retrieve()["cases"], [])

    def test_public_worktree_refused(self):
        (self.root / ".git").mkdir()
        self.write(self.eventfile, sample())
        self.runcli("append", "--event", str(self.eventfile), expect=2)
        self.assertFalse(self.journal.exists())

    def test_broken_json_journal_fails_closed(self):
        self.append(sample())
        with self.journal.open("ab") as f:
            f.write(b'{"partial":')
        initial = self.journal.read_bytes()
        self.runcli("validate", expect=2)
        self.append(sample("e2", "f2"), expect=2)
        self.assertEqual(self.journal.read_bytes(), initial)

    def test_parallel_append(self):
        files = []
        for i in range(5):
            p = self.root / f"parallel-{i}.json"
            self.write(p, sample(f"e{i}", f"f{i}"))
            files.append(p)
        processes = [subprocess.Popen([sys.executable, str(CLI), "--authorized-local",
                                       "--journal", str(self.journal), "append", "--event", str(p)],
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for p in files]
        for p in processes:
            out, err = p.communicate(timeout=15)
            self.assertEqual(p.returncode, 0, out + err)
        self.assertEqual(self.runcli("validate")["events"], 5)

if __name__ == "__main__":
    unittest.main(verbosity=2)
