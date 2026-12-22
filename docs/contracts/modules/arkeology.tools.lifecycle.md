---
type: Contract
id: arkeology.tools.lifecycle
title: arkeology.tools.lifecycle
description: The set_artifact_status MCP tool — sets, changes or clears an own-namespace artifact's lifecycle status in its object and every one of its vectors, without an embedding call, a revision or any change to content, provenance, links or the write token.
tags: []
status: stable
okf_version: "0.2"
sources:
  - resource: docs/specs/p15-t82-lifecycle-change.md
    title: T82 — Change Lifecycle status Without Re-Embedding
    last_modified: 2026-12-22T21:05:46Z
  - resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and the In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-12T21:20:24Z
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
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T15:02:54Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T16:09:57Z
verified:
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.lifecycle

## Scope

The lifecycle boundary: the only way to change an artifact's lifecycle `status` without a content write.
It is separate from archiving. `archive_artifact` owns the archive marker, and neither tool takes the
other's value.

## Symbols

### set_artifact_status

```python
async def set_artifact_status(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    artifact_id: str,
    status: str | None,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `access_denied` — `artifact_id` is not in the server's own write prefix. Returned before any storage
  call.
- `validation_error` — nothing was written to any store and no failure-log entry was created. Returned
  when:
  - `status` is a string other than `draft`, `stable` or `deprecated`, letter case, the empty string and
    `all` included. The message names the three values and `archive_artifact`. Returned before any storage
    call;
  - the change would take the object metadata, or the metadata of a vector it would write, over a budget
    that `check_metadata_budgets` enforces. The message names the budget. Removing `status`, or leaving
    it as stored, never fails this check.
- `not_found` — no object exists at `artifact_id`, or it was deleted while the call ran, before any
  object write of this call had landed. Nothing was written and no failure-log entry is appended.
- `corrupt_metadata` — a stored value cannot be read, and nothing was written: the object's `status` is
  present and is not one of the three values, or a carried annotation is unreadable. The message names the
  value and never carries an annotation's payload. The archive marker of an artifact in an earlier
  release's shape, `active` or `inactive`, is such a `status`.
- `conflict` — every attempt of the bounded compare-and-swap cycle had its object write refused. Nothing
  this call wrote is durable and no failure-log entry is appended.
- `partial_write` — an object write of this call landed, and a later step failed for any cause but the two
  below: the annotation restore, the vector update, or the retry cycle running out; or a later attempt
  that failed to read, that found the object gone or a stored value unreadable, or that breached a size
  or budget limit. Carries `failure_logged`.
- `annotation_unavailable` — the annotation store is unavailable or access to it is denied, on the read
  or on the restore. The response carries `failure_logged` when, and only when, an object write of this
  call had landed.
- `credential_error` — an AWS call raised `CredentialError`, on any attempt. It carries `failure_logged`
  on the same terms.
- `internal_error` — any otherwise unhandled exception raised while nothing this call wrote is durable.

**Invariants**

- Own namespace only, tested via `startswith(scope + "/")`. A foreign artifact is refused whatever its
  tier or visibility.
- **`None` clears the status.** It removes the key from the object and from every vector, and no empty
  string or default is written in its place. Any of the three values, or none, can follow any other.
- `status` has no default: a call that omits it is rejected before dispatch, so a clear is always
  explicit. It is a plain nullable string on the wire, so an unaccepted value reaches this tool's own
  check.
- **Nothing else changes.** The content bytes and every other object-metadata key are written back exactly
  as read, `generated`, `revised`, `last_edited_ulid` and `archived` included. The reserved `ETag` entry
  is never written. An archived artifact can be changed and stays archived.
- **A lifecycle change is not a revision.** It adds no entry to the revision history and moves neither
  `revised` nor `last_edited_ulid`. It therefore never makes a citing synthesis look stale, and an
  update's `if_match` does not detect it.
- No Bedrock call is made. Each vector is put back with its stored embedding.
- **The object write wipes the object's annotations, so every member of the carried set
  (`s3-annotations.artifact`) is read before it and restored after it**, conditional on the ETag that
  object write returned. A member that was absent stays absent. This tool names no member individually, so
  an annotation added to the set is preserved here with no change to this tool.
- **The object write and the annotation restore share one bounded compare-and-swap cycle**, of
  `CAS_MAX_ATTEMPTS` attempts, and it is the cycle `archive_artifact` uses. The object write is
  conditional on the ETag read in the same attempt, and a conflict from either write retries the whole
  cycle. Annotation values are carried from one attempt to the next by each member's own merge rule,
  because a later read may follow this call's own wipe.
- The residuals accepted in `s3-annotations.artifact` apply unmitigated. A process death between the
  object write and the restore loses the artifact's whole annotation set.
- **The artifact's vectors are read by key**: one `GetVectors` over `{artifact_id}#0` to
  `{artifact_id}#99`, with data and metadata, after which exactly the keys it returned are put back in one
  `PutVectors`. No `ListVectors` scan and no filtered query looks for them, not even when that read fails
  or returns nothing.
- **The code follows durability.** While nothing this call wrote is durable, each failure takes its own
  code and appends no failure-log entry. Once any attempt's object write has landed, **every** later
  failure appends an entry and returns `partial_write`, or `credential_error` / `annotation_unavailable`
  when that is the cause. No `validation_error`, `corrupt_metadata`, `not_found`, `conflict` or
  `internal_error` follows an object write that landed, even when a later attempt's object write was the
  one refused. The object is never recreated when it is found gone.
- The entry's `failure_step` is one of `lifecycle_cas_reread`, `annotation_read`,
  `lifecycle_content_fetch`, `lifecycle_reput`, `annotation_write` and `lifecycle_vector_update`. An object
  found gone on a retry's re-read, and a budget breach found on a retry, are `lifecycle_cas_reread`.
  Nothing branches on the value.
- **A state already in place writes nothing.** That needs the object and every one of the artifact's
  vectors to hold the requested status, or all to hold none for `None`. When the object agrees and any
  vector does not, the full change runs, so repeating an interrupted call completes it.
- A deprecation gives no referrer or synthesis warning.

**Preconditions**

- `artifact_id` is a full own-namespace key, as the write and read tools return it.
- A caller retiring an artifact in favour of another sets its status here or through an update. A
  `supersedes` relationship on the replacement changes nothing on the retired artifact.

**Postconditions**

- On success, returns `{"artifact_id": str, "status": str | None}`, with the status in place. It also
  carries `"already_set": True` when, and only when, the state was already in place and nothing was
  written.
- On success the object and every vector of the artifact hold the same lifecycle status, or none.
- A deprecated artifact is left out of the default listing, search and synthesis views. Reading it by id
  is unaffected.
- Every response returned as an error after an object write of this call landed carries
  `failure_logged: bool`: `true` when the failure-log entry was appended, `false` when the append itself
  failed. No other response carries it. On `true`, `reconcile_index` can complete the change: it restores
  the annotations and rebuilds the vectors with the object's `status`. On `false` no entry exists,
  `message` does not claim one was recorded, and `reconcile_index` cannot complete the change from the
  log; the server's stderr ERROR record names the artifact and the failed step but holds none of the
  entry.
- The entry carries every non-empty carried annotation value under its annotation's name, and the
  preserved `last_edited_ulid`. An absent value means there is nothing to restore, never "clear the
  field".
