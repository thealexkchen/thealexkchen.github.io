# Offline decision journal CLI (prototype)

This standard-library Python 3.10+ tool operationalizes the [decision capture contract](decision-capture.md) and [schema](decision-event.schema.json). Copy those files and **decision_journal.py** together. Use it only with data that you are authorized to store/read, in a private directory outside every Git worktree and outside public/synced shares. There is no automatic Notion sync, network call, model inference, authentication, or publication. On POSIX the tool checks file permission bits and rejects symlink or multi-link data files; on Windows you must verify the directory and file ACLs yourself. The caller must protect the entire containing directory, command output and backups.

## Capture a decision

Save a JSON object that conforms to the schema in a permission-restricted local file. Prefer stable, unique event IDs, a fork key shared by related events, actual alternatives, separate agent interpretation, and a direct authorized source locator. The reason field is null unless explicitly stated by the owner. Inferred choices are proposals, not owner instructions. Corrections append a new event with the same fork key and scope, pointing via supersedes_event_id to the earlier event. Record source versions when available; never paste confidential transcripts into public repositories.

    chmod 600 ~/private-research/event.json
    python decision_journal.py --authorized-local --journal ~/private-research/decisions.jsonl append --event ~/private-research/event.json
    python decision_journal.py --authorized-local --journal ~/private-research/decisions.jsonl validate

The first successful append creates a permission-restricted JSONL file. The parent directory must already exist. Exact duplicate event IDs/payloads are idempotent; conflicting IDs and repeated payloads with different IDs fail closed. The CLI validates the entire existing journal before writing a new record, rejects invalid or incomplete lines, and serializes cooperating readers/writers using a sibling lock directory. If interrupted and the lock remains, inspect it and verify no writer is active before removing the empty lock directory manually. The lock is not a distributed lock and cannot protect against other programs bypassing it. Back up the journal securely; do not treat append-only by convention as immutable or tamper-proof storage.

## Retrieve structurally relevant cases

Construct a local query JSON with your actual decision context. **Synthetic example only:**

    {"scope":"documentation","stage":"review","pattern_tags":["publication-threshold","evidence-fit"],"constraints":["primary-source-only"],"risk":"material","project_url":"https://example.invalid/project"}

    chmod 600 ~/private-research/query.json
    python decision_journal.py --authorized-local --journal ~/private-research/decisions.jsonl retrieve --query ~/private-research/query.json --budget-bytes 7000 --limit 4

Retrieval prefers same scope, exact project, same stage, matched risk and overlapping structural tags/constraint terms. The default returns only records labeled authorized-agents-only; select other permitted visibility labels explicitly with repeatable --visibility flags. Labels are not access checks. Cross-scope examples require --cross-scope and are marked with their differences. Unsupported or disputed cases are excluded. The current source-linked historical case and a different-context or alternative-outcome case are favored when available, within a hard UTF-8 byte budget (not a tokenizer count). Missing cases and omissions are indicated; no examples are synthesized. Relevant fields and source locators are retained intact. The result always abstains from declaring a current owner's choice. Verify the actual source and current scope before treating it as instruction.

For temporal/cluster holdouts, use --as-of with a timezone-aware RFC3339 timestamp and repeat --exclude-fork for held-out clusters. Filtering precedes supersession and retrieval. A later correction is not visible before the cutoff. This is a retrieval mechanism, not a validated prediction of the owner's decisions.

## Test, maintain and integrate

    python test_decision_journal.py

The CLI tests use synthetic data only. They check authorization, POSIX permission handling, correction provenance, held-out cutoffs, record collision, idempotency, structural retrieval, contrasts, bounded output, audience filtering, concurrent append, worktree exclusion, unknown and disputed handling, and fail-closed behavior for malformed records. The local CLI uses the concrete vocabulary of the sibling schema rather than a general JSON Schema implementation. Review and extend validation and tests together if changing the schema. The event label owner-confirmed is never independently verified by this CLI; a trusted service must authenticate the owner explicitly. Never publish this local journal, even records with a cleared-public-summary label, without separate disclosure clearance. Do not configure a persistent external service or credentials just to use this tool.

For multi-agent coordination, store the authoritative record in an existing permission-controlled shared journal (for example, a Notion database), have authorized agents use the same event schema, and make correction events additive. Export a deliberately authorized subset to JSONL for local retrieval; use the shared system's actual write authorization and preserve event IDs for handoff. Do not duplicate the same event in multiple sources without its original ID. This tool provides offline interoperation, not a live shared database.
