---
type: Contract
id: arkeology.tools.reconcile
title: arkeology.tools.reconcile
description: "The reconcile_index MCP tool — the repair path: replays the partial-write failure log and restores the annotations it recorded, re-indexes S3 objects absent from the vector index, prunes dangling vectors, repairs a missing or non-boolean archived in place, and gives up loudly on entries that cannot be fixed."
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p5-t21-reconciliation-tool.md
    title: T21 — Reconciliation Tool
    last_modified: 2026-11-09T13:13:28Z
  - resource: docs/specs/p9-t32-reconcile-phase3-dangling-vectors.md
    title: Reconcile Phase 3 — Dangling Vector Pruning
    last_modified: 2026-11-15T20:19:59Z
  - resource: docs/specs/p12-t48-reconcile-from-annotations.md
    title: T48 — reconcile_index Rebuilds commit_refs + references from Annotations
    last_modified: 2026-11-15T20:35:38Z
  - resource: docs/specs/p12-t62-bounded-reconcile-retry.md
    title: T62 — Bounded reconcile_index Failure-Log Retry + Fetch-and-Reindex Dedup
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/specs/p12-t67-orphan-vector-retry-and-selfheal.md
    title: T67 — Orphan-Vector Failure Logging + reconcile_index Self-Heal Repair
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-12T21:20:24Z
  - resource: .docs/reviews/architecture-review-2026-11-10-arkeology.md
    title: Architecture review — Arkeology (whole design record)
    last_modified: 2026-11-10T11:21:17Z
  - resource: docs/architecture-decisions/adr-2026-05-29-aws-backend-selection.md
    title: AWS S3 + S3 Vectors + Bedrock as the Storage and Embedding Backend
    last_modified: 2026-12-16T09:40:02Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p1-t3-aws-client-layer.md
    title: T3 — AWS Client Layer
    last_modified: 2026-12-16T09:42:42Z
  - resource: .docs/reviews/architecture-review-2026-11-10-arkeology-recheck.md
    title: "Architecture review — Arkeology (whole design record), re-check of C-1 to C-3"
    last_modified: 2026-11-10T16:49:29Z
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: docs/specs/p12-t57-guard-coverage.md
    title: T57 — Guard Coverage in link_metadata.py and reconcile.py + Control-Character Validation Fix
    last_modified: 2026-11-15T20:36:28Z
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
  - resource: docs/specs/p15-t78-create-update-split.md
    title: T78 — Split Writing into create_artifact / update_artifact; Drop overwrite
    last_modified: 2026-12-22T14:58:42Z
  - resource: docs/specs/p15-t79-provenance.md
    title: "T79 — Provenance: generated / revised; Drop date, author_role, timestamp"
    last_modified: 2026-12-22T14:46:52Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and the In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - resource: docs/specs/p15-t82-lifecycle-change.md
    title: T82 — Change Lifecycle status Without Re-Embedding
    last_modified: 2026-12-22T21:05:46Z
  - resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/data/s3.artifact.md
    title: s3.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T21:27:35Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.reconcile

## Scope

The repair boundary. Every other tool's partial-failure mode is designed on the assumption that
this one can finish the job, which makes its rebuild fidelity a system-wide invariant rather than a
local one.

## Symbols

### reconcile_index

```python
async def reconcile_index(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying an `"error"` key.

- `credential_error` — an AWS call raised `CredentialError`.
- `internal_error` — any otherwise unhandled exception.

**Invariants**

- S3 is the rebuild source of record. The entire vector index can be reconstructed from S3 objects
  plus their annotations; the reverse is not possible, and no reconcile path may assume otherwise.
- **The rebuild derives every vector value from the artifact's durable stores** and nothing from the vector
  it replaces: object metadata, plus `commit_refs` from its annotation, which is the only annotation a
  rebuild reads. Only the **capped** `commit_refs` value goes into vector metadata, and the annotation is
  left complete and uncapped. No other annotation's value is ever placed there (`s3vectors.artifact`).
- **`archived`, provenance and the lifecycle `status` are copied strictly from the object.** The rebuild
  reads no clock, defaults nothing and translates no legacy value: a legacy `status` never becomes an
  `archived`. An absent `status` or `revised` is legitimate and writes no key. When `archived` or
  `generated` is missing or unreadable, or `revised` or `status` is present but unreadable, no vector is
  written for that artifact and it is reported under `failed` with a `reason` naming the field.
- Re-embedding uses the same shared `_section_pipeline` as `create_artifact` and `update_artifact` — same
  minimum-length filter, same maximum-sections cap, same per-section truncation. Bypassing it would
  re-submit a section that was truncated at write time at full length, failing the embedding input limit
  forever on every replay.
- Metadata budgets are checked before the vector write, exactly as on the write path. Without it
  the repair tool can recreate the very oversize write it exists to fix.
- The automatic retry loop is **bounded for failures no retry can cure**. A failure-log replay that
  fails with a counting code (next invariant) advances the group's `reconcile_attempts`; once that
  count reaches `CAS_MAX_ATTEMPTS` the group is no longer auto-retried and, unless the check of a
  group at its bound below resolves it, is surfaced in `stuck_failures`, so a genuinely unfixable
  entry fails loudly once rather than retrying forever.
- **Every per-artifact failure is classified by an error code, and only a code no retry can cure
  counts toward the bound.** Each `failed` and `stuck_failures` entry carries the code in `error`,
  from the vocabulary the tools' top-level errors use; `reason` beside it is human-readable text,
  and no caller or test branches on its wording. `credential_error` never appears here: it
  abandons the whole run.

  | `error` | The failure | Counts toward `stuck_failures` |
  |---|---|---|
  | `validation_error` | The payload the replay derives can never be accepted: a metadata budget or annotation payload limit breached (`MetadataTooLargeError`), or a request an AWS service rejected as malformed (a `ValidationException`) | Yes |
  | `corrupt_metadata` | A stored value the run needs cannot be read: the object's `archived`, `generated`, `revised` or `status`, or an annotation payload. Also a vector the `archived` repair meets at a key an earlier release wrote, whose `reason` names `arkeology-migrate-store` | No |
  | `annotation_unavailable` | The annotation store is unavailable or access to it is denied — post-setup IAM drift; the one code every tool gives this condition (`s3-annotations.artifact`) | No |
  | `internal_error` | Any other failure: a throttle or timeout that outlasted the client's own retry, a transient network failure, a not-found the client could not classify | No |

  A counting failure increments the group's `reconcile_attempts` and records its code on the group's
  entries beside the counter, as `reconcile_error`; a non-counting failure changes neither, and the group
  is reported in `failed` and replayed on the next run. A `stuck_failures` entry for a group not
  attempted on this run reports the recorded `reconcile_error`, or `internal_error` when the log records
  none — a count reached before codes were recorded — except a superseded group whose saved annotation
  values failed to re-apply on this run, as the check below states. Orphan-scan, dangling-vector-prune
  and `archived`-repair failures carry `error` from the same table and count toward nothing, since none
  keeps a counter. **Why the split:** a replay can succeed only if something changes between runs.
  Re-indexing an unchanged artifact derives the identical payload every time, so a validation failure
  recurs exactly, while a throttle passes and IAM drift is fixed by an operator — counting either would
  mark stuck, and stop retrying, an entry the next run could resolve. An unreadable stored value fails
  before any embedding call, so a retry costs a read, and the first run after the value is repaired or
  the store migrated resolves it; counted, the group would stay at its bound after the repair. Accepted
  cost: a deterministic failure no code above names surfaces as `internal_error` and is never bounded; it
  is reported in `failed` on every run and re-attempted each time — loud, never silent, at the cost of
  one re-attempt per run.
- **A group at its bound is never attempted, but its artifact is checked before the group is
  reported stuck.** For a group whose `reconcile_attempts` has reached `CAS_MAX_ATTEMPTS`, of either
  kind, the run reads the object's metadata (`head_object`) and `{artifact_id}#0` with metadata by
  one `GetVectors`, and nothing else, to decide the outcome:

  | What the check finds | Outcome |
  |---|---|
  | The object no longer exists | Resolved and pruned by the obsolete-entry rule below, reported in `reconciled` with the `failure_log_obsolete` source |
  | A write made after the group's newest entry has indexed the artifact: the object carries a `last_edited_ulid`, `#0` carries the same one, and that ULID's time is later than the newest member's recorded `timestamp` | Its saved annotation values re-applied (below), then resolved and pruned, nothing re-indexed or deleted, reported in `reconciled` with the `failure_log_superseded` source |
  | Anything else | Reported in `stuck_failures` (Postconditions) |

  The superseding write rebuilt every vector of the artifact and pruned the keys above its own set
  (`arkeology.tools.write`), which is the repair either kind of group was waiting for. Vectors merely
  being present is not the test: an artifact whose `add_artifact_links`, `archive_artifact` or
  `set_artifact_status` vector write failed, or whose update failed after its object was stored, keeps
  its earlier vectors throughout, and resolving on their presence would prune the only record that those
  vectors are stale. An object carrying no token never passes the second row. A group resolved this way
  leaves the log with all its members, its counter and its recorded `reconcile_error` included.
  **A superseded group's saved annotation values are re-applied before it is pruned.** The object write of
  a failed update, archive or lifecycle change cleared the object's annotations, and the later write that
  superseded the group carried that emptiness forward, so the group's entries may hold the only copy of
  what they recorded. Before pruning, the run restores every member of the carried set the entries
  recorded, by the restore rules and in the order stated below for a replay, never clearing one and leaving
  an annotation no entry records exactly as it is. Of `links`, only the tokenless entries' copies count: a
  tokened entry's token predates the write that superseded the group. A group that records no annotation
  value writes nothing. When that annotation read or write fails, the group is not resolved: it stays in
  the log with its members, its counter and its recorded `reconcile_error` unchanged — the check is not a
  replay, so nothing is counted — and is reported in `stuck_failures` with that failure's code, from the
  table above, as `error`; the next run checks it again. A `CredentialError` abandons the run, as from
  every other phase. Accepted cost: one `head_object` and one `GetVectors` by key per group at its bound,
  on every run, and the annotation reads and writes of each superseded group that records a value. A
  second accepted cost: re-applying a superseded group's `commit_refs` updates the annotation but not the
  capped `commit_refs` copy in vector metadata, so a `commit_refs` filter misses the restored refs until
  the artifact's next update. The event is rare, and the gap is accepted.
- A failure-log entry whose S3 object **no longer exists** is **resolved, not retried** — it is pruned
  from the log and reported in `reconciled` with the `failure_log_obsolete` source. There is nothing left
  to reconcile: the artifact is gone, and the dangling-vector prune removes any vectors it left behind.
  This is deliberately not routed through the attempt counter, because `stuck_failures` asks an operator
  to fix an underlying cause and a deleted artifact presents none. Classifying it `failed` instead would
  breach the bounded-retry invariant above: `failed` entries are retained in the rewritten log and do not
  increment the counter, so such an entry would be replayed and re-reported on every run forever and
  `failure_log_entries_after` would never drop. Safety rests on three properties that must hold together
  — the absence check distinguishes a genuine 404 from a transient or credential failure, which keep
  their existing counter-bearing paths; the dangling-vector prune re-checks existence at prune time, so
  it cannot race a concurrent write; and if the object reappears after the entry is pruned, the orphan
  scan re-indexes any S3 key carrying zero vectors on the following run. Weakening any one of the three
  invalidates this classification.
- **Entries outside the own write prefix are left exactly as read.** One per-user failure log for each
  artifact bucket holds the entries of every project and write prefix the user runs against that bucket —
  its default path names the bucket, `$XDG_STATE_HOME/arkeology/<ARTIFACT_BUCKET>/failures.jsonl`, so
  another bucket's entries are in another file and never reach this run — and an entry whose
  `artifact_id` does not start with `write_prefix + "/"` is therefore expected rather than a
  misconfiguration. It is never re-indexed, pruned or stamped with a retry count, never appears in
  `reconciled`, `failed` or `stuck_failures`, and is carried through the end-of-run rewrite unchanged.
- **An entry's `failure_step` names the step that failed, and the set of values is open.** Nothing
  in this tool branches on it: an entry's kind is derived from whether it carries `orphan_keys`, and
  its identity for pruning is the whole entry as read back from disk. A producer may therefore split
  one step name into several without a schema change here, and an entry written before such a split
  keeps its own value through both the replay and the prune, because both sides read it from the same
  bytes. The field exists for the operator reading the log to learn why a given artifact is in it, so
  a producer that can tell its steps apart is expected to stamp them apart rather than fix one value
  standing for all of them.
- **A failure-log entry may carry a copy of any annotation of the carried set** (`s3-annotations.artifact`),
  each optional and under its annotation's name, recorded when a step failed after the object had been
  re-PUT. The replay re-applies them before re-indexing, so the rebuilt vector metadata is derived from the
  restored value. This is the only path by which they can come back: the re-PUT cleared the annotations,
  and no other store holds a complete copy of any of them. An entry's legacy `references` key is ignored.
- **The replay writes the annotations in the carried set's order, `revision_history` last**, so a crash
  between two of its writes never leaves a history without its links.
- **Reconcile adds nothing of its own to an annotation.** It writes one only to restore what an entry
  recorded: no revision-history entry, no verification and no link originates here, and an artifact with
  nothing to restore keeps its annotations untouched.
- An entry carrying a copy also records, as another **optional** field, the artifact's `last_edited_ulid` as
  it stood when the failure was recorded. It is the supersession token the `links` restore rule below is
  decided on, and nothing else reads it. See `s3.artifact` for the field itself.
- **Absence of a copy means "nothing to restore", never "clear the annotation".** An entry that carries none
  replays leaving the object's annotations exactly as they are.
- **`commit_refs`, `revision_history` and `verified` are restored unconditionally**, with no supersession
  test, as an ordered union: the entries' copies in log order, then any currently stored values not already
  present. All three only accrue, so a value recorded between the failure and the replay lives only in the
  current copy, and it belongs after the failed write's values, never in place of them.
- **`links` is restored only while the entry's recorded `last_edited_ulid` still equals the artifact's
  current one**, and is then merged with the current value by `merge_links`, the
  current value as `existing` and the entry's copy as `supplied`. When the two differ, the
  entry's copy is discarded and the current value is left exactly as it stands. Every update replaces
  `sources` and `relationships` outright (see `arkeology.tools.write`), so a differing token means a later
  write has already established what they say, and restoring over it would resurrect links that write
  deliberately removed.
- The supersession token is `last_edited_ulid`, never the object's ETag. The ULID changes on exactly
  the operations that establish the links, a create and an update, and is deliberately left untouched by an
  archive, a lifecycle change, a link backfill, a verification and a reconcile re-index, none of which
  replaces them. An ETag tracks bytes rather than writes: an update that changes only the links and leaves
  the body byte-identical carries the **same** ETag, so an ETag comparison would miss precisely the
  supersession this rule exists to detect. How an ETag is derived at all also varies with bucket
  encryption, making it deployment-dependent where the ULID is not.
- An entry recording **no** `last_edited_ulid`, because its artifact carries none, restores `links` with no
  supersession test. An absent token is missing evidence of supersession, not evidence of it, and
  discarding on it would destroy the only surviving copy of a value no later write had touched.
- **A failed archive or lifecycle change is repaired as a failed update is**: its entry's annotations are
  restored and its vectors are rebuilt from the object, which already holds the new `archived` or `status`.
- The rebuilt vector metadata's `commit_refs` is derived from the artifact's annotation, its sole
  source of truth, never carried over from the vector being replaced. A failed annotation read fails
  that artifact — it is reported under `failed` and no vectors are written for it — because
  rebuilding from a spurious empty would drop the artifact's real `commit_refs` from the index. The run
  itself still completes; the failure is per artifact.
- Failure-log entries are classified by their own shape — the presence of `orphan_keys` marks the
  cheap orphan-cleanup kind — so a reindex-kind and an orphan-cleanup-kind entry for the same
  artifact are processed and pruned independently.
- **Several entries sharing one `(artifact_id, kind)` are resolved together, never first-one-wins.**
  Consecutive failed writes to one artifact each record the annotation values they were applying, and each
  re-PUT cleared what the previous entry had recorded, so no single entry holds the whole value and the
  annotations hold none of it. The replay therefore restores the **union of every such entry's
  `commit_refs`, `revision_history` and `verified`** and, for `links`, the **union of every tokened entry
  whose recorded `last_edited_ulid` still equals the artifact's current one**, **plus the union of every
  tokenless entry's copy**. A group may mix the two halves. The tokened half answers "has a later write
  superseded this?"; the tokenless half cannot be asked that question (`s3.artifact` states when the token
  is absent) and holds the only surviving copy of a value no later write touched, so it is never discarded
  on the strength of a sibling's token.
  **Tokened siblings recording the *same* token union with each other, and a sibling recording a
  different one never suppresses them.** Equal tokens mean no write intervened between those entries, so
  there is no supersession between them; resolving the tie by read order would discard the only copy of
  the loser's `links`. This is the ordinary shape rather than an exotic one: only a create and an update
  mint a token, while an archive and a lifecycle change preserve it across the re-PUT that clears the
  annotations, so a run of those failures leaves several entries all carrying one token. A recorded token
  *above* the artifact's current one is a clock skew across hosts or a hand-edited log rather than
  evidence of a later write, so the equality test discards it like any other mismatch and it cannot
  decide the fate of a sibling whose token *is* current. The two rules are different on purpose and must
  not be collapsed into one: the three accruing annotations keep every entry's contribution, while
  `links` is replaced outright by every update, so a tokened entry the current token no longer matches
  has been superseded, and unioning it in would resurrect links the artifact had already dropped. The
  group's other properties fold the same way: its retry budget is the **highest** `reconcile_attempts`
  any member carries, and the code it reports when stuck is the `reconcile_error` recorded with that
  count, so whether an artifact reaches `stuck_failures` does not depend on which line an appender
  happened to write first; an orphan-cleanup group's recorded keys are the **union** of every member's
  `orphan_keys`, because two failed cleanups may have recorded different stale sets and pruning the group
  as resolved while deleting only one set would leak the other with no record left that it should go; and
  the descriptive fields a group reports — the `reason` and `title` on its `stuck_failures` entry, and
  the `title` on the `reconciled` entry of an orphan-cleanup or obsolete-object resolution — are the
  **newest member's** by recorded timestamp. `reason` is precisely the field that differs between
  members, so taking it from whichever line an appender happened to write first would report the oldest
  failure of a group whose budget the newest member exhausted. All entries sharing the key resolve and
  are pruned together; an entry restored to a partially different value than it recorded is still
  resolved, because the combined value is what the artifact should hold.
- **A re-index replaces the artifact's vector set; it never merges into it.** After a re-index the
  vectors keyed under the artifact — `{artifact_id}#0` to `{artifact_id}#99` (`s3vectors.artifact`) — are
  exactly the rebuilt set, `#0` to `#{k-1}`. The order is fixed: the rebuilt vectors are written first;
  **then** the keys above them, `#k` to `#99`, are read with one `GetVectors`; and only keys **that**
  read returned are deleted. The read is always taken after the write, never before it — a read taken
  before the write would prune a key a concurrent writer re-created in the window, re-opening the defect
  the orphan-cleanup replay rule below closes. A returned key whose vector's `last_edited_ulid` is
  **strictly newer** than the token this re-index wrote belongs to a later write and is not deleted; a
  key carrying the **same** token is deleted — it was written under the current version but is not one of
  its slots, which two runs under different section caps can produce under one ULID. This is where the
  two prune paths part, and **not** over which token they compare against: both compare against the
  object's current one — this rebuild reads it from the same `head_object` metadata and writes it into
  the vectors it creates, so "the token it wrote itself" and "the object's current token" are one value.
  They part on the *other* side of the test. The re-index has just rebuilt the artifact's entire key set,
  so a same-token key outside that set is provably not a slot of the current content and is stale. The
  orphan-cleanup replay has only a key list some earlier write recorded, and no knowledge of which slots
  the current content fills, so a same-token key there must be assumed live (see that rule); unifying the
  two breaks one of them. When the object carries no token (`s3.artifact` states when) the rebuild has
  nothing to order against, so the newer-token exemption does not apply and every returned key above the
  rebuilt set is deleted — the same boundary decision the orphan-cleanup replay makes for a tokenless
  object. So a slot the current content no longer fills does not survive as a searchable vector, while a
  repaired artifact is never left with zero vectors mid-run. Without the prune a repaired artifact is
  neither an orphan nor dangling, so no later pass would ever remove the stale sections and only an
  update could. `update_artifact` prunes in the same order.
  **A failed prune does not fail the re-index.** By the time the delete runs the rebuilt vectors are
  written and the artifact is correctly indexed; only the removal of leftovers failed. The re-index
  therefore resolves as normal and the keys that could not be deleted are recorded in a new failure-log
  entry carrying `orphan_keys` with `failure_step` `orphan_vector_cleanup` — the orphan-cleanup kind,
  whose replay on the next run is the cheap delete, no re-embedding — as `update_artifact` records on the
  same failure. Neither retries the delete beyond the SDK client's own retries: the next run's cheap
  delete is the retry. Failing the re-index instead would keep a budget-consuming entry that can reach
  `stuck_failures` for a correctly indexed artifact and re-embed every section on each retry to redo work
  that already landed; resolving with only a log line would prune the record and leave the stale vectors
  permanently, since an artifact with vectors is neither an orphan nor dangling. A failure of that *read*
  itself still fails the re-index: without it there are no keys to record, and the re-index retry is the
  only path that re-derives them. **A `CredentialError` from the delete is not a failed prune and is not
  recorded** — it propagates and abandons the whole run, as it does from every other phase of this tool.
  Recording it would report per-artifact success and append one spurious entry per artifact for the
  duration of a credential outage, of keys that were never proven stale. **A failure of the *append*
  itself does not invert the re-index either**: the artifact is indexed, so reporting it `failed` would
  be untrue and would re-embed it next run to fix something re-embedding cannot fix, and the orphan scan
  would never revisit it in any case. The stale keys are then leaked, and one logged error naming both
  failures and the leaked keys is their only remaining record — the one outcome the paragraph above
  rejects, admitted here only because it requires the failure log to be unwritable, which is also what
  defeats every alternative to it. The appended entry is not one this run read, so the end-of-run rewrite
  passes it through, and on the next run it is grouped with any orphan-cleanup entry already recorded for
  the artifact under the grouping rule above. The log cannot grow without bound from this: the appended
  entry resolves on the first run whose delete succeeds, and a re-index that keeps failing its prune is
  bounded by its own entry's retry budget. One case does accumulate, bounded by events rather than by
  runs: once an orphan-cleanup group has reached `CAS_MAX_ATTEMPTS`, a freshly appended entry joins that
  group, inherits the group's exhausted budget under the highest-counter rule above, and — unless the
  check of a group at its bound resolves the group — goes straight to `stuck_already` without ever being
  attempted, so every later re-index whose prune fails adds one more never-attempted entry. That is
  contract-compliant and loud rather than silent: the group is reported in `stuck_failures` on every run
  with the union of every member's `orphan_keys`, which is exactly the state an operator is being asked
  to fix. Accepted cost: on every re-index, in both the failure-log replay and the orphan scan, one
  `GetVectors` over `#k` to `#99` with metadata — the same-token test needs each leftover vector's
  metadata, where `update_artifact`'s own prune deletes every returned key without testing it; and, in
  the orphan-cleanup replay, one `head_object` plus one `GetVectors` of the recorded keys per entry, to
  learn the reference token and the vectors it decides over.
- **An absent `visibility` rebuilds as `"hidden"`, never `"shared"`.** When the S3 object metadata
  carries no `visibility`, the rebuilt vector metadata gets `"hidden"`. `visibility` is one of the two
  fields the cross-scope gate keys on, and the in-process predicate `is_cross_scope_readable` in
  `_scope.py` — the gate's authority — denies an absent value, so the rebuilt metadata must not be given
  a value that admits the same artifact. Defaulting to `"shared"` here would let `search_artifacts` and
  `list_artifacts` return cross-scope an artifact that `read_artifact` then refuses. Failing closed is
  the only default consistent with both forms; the S3 object is left as it is (see `s3.artifact`), and no
  response field reports the substitution.
- Dangling vectors, whose S3 object no longer exists, are pruned rather than re-indexed.
- **A vector whose `archived` is absent or is not a boolean is repaired in place.** After the replay, the
  orphan scan and the dangling-vector prune, the run examines every own-namespace vector with a strict type
  test, under which `0` and `1` are not booleans. For each affected artifact whose object still exists:

  | The affected vectors' keys | The object's `archived` | Outcome |
  |---|---|---|
  | All numbered, `#0` to `#99` | Readable | Each affected vector is rewritten with that value, its embedding and every other metadata key kept, and no embedding call is made. Reported in `reconciled` with the `archived_repair` source |
  | All numbered | Unreadable | Nothing is written. Reported in `failed`, the `reason` naming `archived` |
  | Any at a key an earlier release wrote | Either | Nothing is written for the artifact. Reported in `failed`, the `reason` naming `arkeology-migrate-store` |

  Every default view filters such a vector out inside the index, before any reader can count it, so this
  pass is what makes it visible. Stamping `archived` on a vector at an earlier key would silence the
  store-shape check at startup while leaving a vector no by-key path reads; re-keying it is the store
  migration's. There is no such repair for `status`, whose absence is legitimate.
- **An orphan-cleanup replay re-checks each recorded key at prune time, as the dangling-vector prune
  re-checks existence at prune time.** A recorded `orphan_keys` list describes what was stale when the
  entry was written, not what is stale now: a later successful update may have re-created one of the
  slots, and that vector is live. Before deleting, the replay reads the object's current
  `last_edited_ulid` as its reference token and reads the recorded keys with metadata by one
  `GetVectors`. A recorded key that read did not return is already gone and needs no delete. Presence in
  the index alone cannot tell a stale key from a re-created one — both are present — so the token
  decides: a returned key is deleted only when its vector's `last_edited_ulid` is **strictly older** than
  the reference token; a key whose token is equal to or newer than the reference is spared. Equal means
  the vector was written under the content version the artifact holds now. Newer means a write landed
  between the token read and the prune and re-created the key, and deleting on an equals-only test would
  destroy exactly the live vector this rule exists to protect. ULIDs sort lexicographically by generation
  time, so the comparison is a plain string ordering, as in the re-index prune above — and both rules
  compare against the same value, the object's current token, so the equal case does not part on that. It
  parts on what each side knows about the key set. The re-index has just rebuilt the artifact's whole key
  set and can therefore prove an equal-token leftover is not one of the current content's slots. This
  replay knows only a key list an earlier write recorded as stale, and cannot tell a key that is still
  stale from one a later successful update re-created under the same token, so an equal token is read as
  live and the key is spared. An artifact whose object no longer exists has no live vectors, so every
  recorded key the read returns is deleted, as before; an object that carries no token (`s3.artifact`
  states when) offers nothing for a vector to match, so every recorded key the read returns is deleted. A
  recorded key from before the numbered keys — a heading-slug key — is gone once the store migration has
  re-keyed the artifact, so its entry resolves with nothing deleted. The `reconciled` entry's
  `orphan_keys_deleted` counts the keys actually deleted, so a recorded key spared as live, or already
  gone, shows as the difference from the entry's recorded list; no separate counter reports it.
- **Re-indexing an artifact reads its vectors by key.** The read of `#k` to `#99` taken after its rebuilt
  vectors are written, and the prune-time re-check of an orphan-cleanup entry's recorded keys, are each
  one `GetVectors` by key; neither is a scan or a filtered query. The run's whole-index scan is its one
  own-namespace sweep per run, fetched with its metadata — the one its orphan scan, dangling-vector prune
  and `archived` repair work from — whose number does not grow with how many artifacts it re-indexes, so
  a run re-indexing a thousand artifacts makes no more whole-index scans than a run re-indexing one. A
  scan or a filtered enumeration per rebuilt artifact is the regression this forbids: a scan pages an
  index that grows with the store once for each artifact the store holds, and a filtered query silently
  returns only part of an artifact's vectors above 10.
- The orphan scan indexes **artifacts only**. A candidate key is re-indexed only when its S3 object
  metadata carries a non-empty `type`, whatever its value; anything else under the write prefix — a
  manual upload, a `.DS_Store`, a partial multipart artefact — is skipped and reported. The discriminator
  is the object's metadata, not its key shape: an id may be the writer's own and says nothing about its
  type, and a stray file can look like one by coincidence. Metadata is also free here — the scan already
  fetches it, so the check happens before any embedding or index write.
- Accepted trade-off: an artifact whose `type` metadata is missing or empty is skipped rather than
  indexed with an empty type. Such an artifact is already broken — `read_artifact` reports a blank
  type for it — and reporting it as unrecognisable is more honest than silently adding a typeless,
  titleless entry that then surfaces in searches and listings. `skipped_non_artifacts` is what keeps
  that case recoverable.

**Preconditions**

- All four clients required; re-indexing embeds, so `bedrock` is mandatory.
- Safe to run at any time, including concurrently with normal writes — it is idempotent with
  respect to already-consistent artifacts.

**Postconditions**

- Every `reconciled` entry carries a `source` discriminator naming which mechanism dealt with it:
  `failure_log` (replayed from the failure log and re-indexed), `orphan_scan` (an S3 key found with no
  vectors and re-indexed), `orphan_vector_cleanup` (leftover orphan vector keys deleted, nothing
  re-indexed), `failure_log_obsolete` (entry dropped because its artifact no longer exists, nothing
  re-indexed), `failure_log_superseded` (a group at its bound dropped, once its saved annotation values
  are re-applied, because a later write has indexed its artifact, nothing re-indexed), or
  `archived_repair` (vectors whose `archived` was missing or not a boolean rewritten in place, nothing
  re-indexed; the entry carries `vectors_repaired`, the count of vectors rewritten). `reconciled`
  therefore means "this entry was dealt with", not "this artifact was re-indexed" — four of the six
  sources index nothing, and a consumer counting re-index work must filter on `source` rather than on the
  list's length.

- Returns `reconciled`, `failed`, `failure_log_entries_before`, `failure_log_entries_after`,
  `orphans_found`, `total_reconciled`, `dangling_artifacts_found`, `dangling_vectors_pruned`, and
  `dangling_artifacts`.
- `stuck_failures` is present **only when non-empty**, so its presence is itself the signal that
  manual intervention is required.
- Each `failed` entry carries `artifact_id`, `error` and `reason`; each `stuck_failures` entry
  carries those and `reconcile_attempts`; an orphan-cleanup entry's report in either list also
  carries `orphan_keys`. `error` is the code the classification invariant above assigns. A
  `stuck_failures` entry's `reason` ends with the path of the failure log this run read, so an
  operator can find the group's entries without knowing where the log lives.
- `skipped_non_artifacts` — the own-namespace keys the orphan scan found without vectors and declined to
  index, per the artifacts-only invariant above — is present **only when non-empty**, on the same
  terms as `stuck_failures`. Probe keys are excluded from the scan entirely and never appear in it.
  A skipped key does **not** count towards `orphans_found`, which counts artifact orphans needing
  re-index rather than every candidate key the scan examined. Probe keys are already excluded before
  that count for the same reason, and the two categories of "not an artifact" must agree: a permanent
  stray object would otherwise hold `orphans_found` at a non-zero floor on every future run, so an
  operator watching it trend to zero would never see it arrive. Strays are reported in
  `skipped_non_artifacts` instead, where their persistence is the point rather than a false signal.
- A successfully reconciled entry is pruned from the failure log. `failure_log_entries_before` and
  `failure_log_entries_after` count only the entries whose `artifact_id` starts with
  `write_prefix + "/"`; an entry of another write prefix in the same log is counted in neither, so
  a run that resolved every entry of its own reports a `failure_log_entries_after` of zero whatever
  other prefixes' entries the log still holds. `failure_log_entries_after` counts the own-prefix
  entries the log holds after the end-of-run rewrite, which re-reads it under the appender's lock
  and removes only the entries this run resolved — so an own-prefix entry another writer appended
  while the run was in flight is retained and counted, and `failure_log_entries_after` is not
  guaranteed to be lower than `failure_log_entries_before` when that happens.
- An artifact rejected by the budget check is not silently retried into the same failure; it lands
  in `failed` or `stuck_failures` with `error` `validation_error`, and each such run counts toward
  its bound.
