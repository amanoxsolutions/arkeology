---
type: Contract
id: s3-annotations.artifact
title: s3-annotations.artifact
description: The S3 object-annotation store holding an artifact's mutable link fields — the sole authoritative commit_refs and references copies, their comma-joined payload encoding, the raise-never-degrade read rule, and the object-ETag compare-and-swap guard that serialises every mutation against object-body writes but not against other annotation writes.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p12-t45-s3-annotation-client.md
    title: T45 — S3 Object Annotation Client Support + moto Self-Mock Extension
    last_modified: 2026-07-03T00:00:00Z
  - resource: docs/specs/p12-t47-annotation-dual-write.md
    title: T47 — Annotation Dual-Write in the Write Path + Tier-3 Overwrite Preservation
    last_modified: 2026-09-06T00:00:00Z
  - resource: docs/specs/p12-t48-reconcile-from-annotations.md
    title: T48 — reconcile_index Rebuilds commit_refs + references from Annotations
    last_modified: 2026-09-06T00:00:00Z
  - resource: docs/specs/p12-t52-annotation-availability-graceful.md
    title: T52 — Annotation Availability + IAM Probe, Runtime Graceful Handling, README + AGENTS.md
    last_modified: 2026-09-06T00:00:00Z
  - resource: docs/specs/p12-t58-commit-refs-cap-references-removal.md
    title: T58 — commit_refs Vector-Metadata Cap (20) + references Vector-Metadata Removal + propose_commit_links Multi-Section Fix
    last_modified: 2026-08-17T00:00:00Z
  - resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-09-29T00:00:00Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-09-29T00:00:00Z
  - resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-10T16:24:49Z
  - resource: .docs/reviews/architecture-review-2026-11-10-arkeology.md
    title: Architecture review — Arkeology (whole design record)
    last_modified: 2026-11-10T11:21:17Z
  - resource: docs/specs/p12-t55-metadata-validation.md
    title: T55 — Write-Path Metadata Size + Charset Validation
  - resource: docs/specs/p12-t46-references-field.md
    title: T46 — references First-Class Field on Artifact + write/read/list Surfacing + Filter
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html
    title: Amazon S3 User Guide — S3 Vectors limitations and restrictions
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-sonnet-5-5"
  at: 2026-11-29T14:56:56Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
---

# s3-annotations.artifact

## Scope

Annotations attached to an artifact's S3 object, holding the two **mutable** link fields
`commit_refs` and `references`. They exist because these fields change after the artifact is
written — backfilled repeatedly by `link_metadata` — and object metadata cannot be edited in place
while vector metadata is too small to hold them without a cap. This is the complete, uncapped copy;
`s3vectors.artifact` carries a bounded projection of `commit_refs` and none of `references`.

## Symbols

### encode_link_list

```python
def encode_link_list(values: list[str]) -> str: ...
```

**Errors**

None.

**Invariants**

- Comma-joins the values. `[]` encodes to `""`.

**Preconditions**

- No element may itself contain a comma; the payload format has no escaping.

**Postconditions**

- Round-trips through `decode_link_list` for any comma-free element list.

### decode_link_list

```python
def decode_link_list(payload: str) -> list[str]: ...
```

**Errors**

None.

**Invariants**

- An empty payload decodes to `[]`, never `[""]`.
- Empty elements arising from a malformed or hand-edited payload — a double comma, a trailing comma
  — are dropped rather than surfaced as blank entries.

**Preconditions**

- None. Total over its input type, including malformed payloads.

**Postconditions**

- Every element of the result is a non-empty string.

### apply_link_annotations

```python
def apply_link_annotations(
    s3: S3ClientInterface,
    key: str,
    *,
    commit_refs: list[str],
    references: list[str],
    if_match: str | None = None,
) -> None: ...
```

**Errors**

- `ArtifactConflictError` — raised when `if_match` is set and does not match the object's current
  ETag (HTTP 412) on either the put or the delete call.
- `CredentialError` — raised when credentials are invalid or expired.

**Invariants**

- A non-empty list is written as its comma-joined payload; an **empty list deletes** the
  corresponding annotation, mirroring the vector-metadata omit-when-empty rule.
- `delete_object_annotation` is a silent no-op when the annotation is already absent, so this is
  safe to call unconditionally on every write.
- Both fields are always written with their **full, uncapped** values. The 20-entry `commit_refs`
  cap applies to the vector-metadata representation only and must never be applied here.
- Writing an annotation does not change the object's content, its ETag, or require a re-PUT.
- `if_match` is the *object's* ETag, so it guards exactly one race: an object-body `put_object`
  landing after the ETag was captured fails the write with `ArtifactConflictError`. Another
  annotation-only write landing in the same window does **not** fail it — that write left the ETag
  unchanged, so two annotation-only writers to the same field whose reads both post-date the last
  object-body PUT both succeed, and the later one's value stands. No annotation operation in the S3
  API accepts an annotation-level precondition (verified 2026-09-06 against the botocore service
  model), so this is the guard's boundary, not a caller error; it is the accepted residual of the
  annotation-backed link storage ADR's decision 6.

**Preconditions**

- The values passed must already be the final, merged values. This symbol does not merge — callers
  read the current state first, via `read_link_annotations`.
- The object at `key` must exist.
- On any read-modify-write cycle, `if_match` must carry the ETag captured at read time. Omitting it
  reverts to unconditional behaviour and drops the guard against object-body writes; carrying it
  closes that race and only that race (see the annotation-only residual under Invariants).

**Postconditions**

- On success both annotations reflect the supplied values exactly — present with the joined payload,
  or absent where the list was empty.
- On `ArtifactConflictError` the caller must retry the whole read-merge-write cycle, bounded by
  `CAS_MAX_ATTEMPTS` (3), before surfacing a structured error: `conflict` if the caller has written
  nothing durable, `partial_write` with a failure-log entry if its own preceding object PUT already
  landed, its `failure_logged` saying whether that entry was written (see `arkeology.tools.write`
  and `arkeology.tools.archive`).
- Success establishes that no object-body write intervened since the ETag was captured. It does not
  establish that the supplied values were merged over the latest annotation state — an
  annotation-only write by another caller in the same window is neither detected nor logged.

### read_link_annotations

```python
def read_link_annotations(s3: S3ClientInterface, key: str) -> tuple[list[str], list[str]]: ...
```

**Errors**

- `CredentialError` — raised when credentials are invalid or expired.
- `AnnotationUnavailableError` — raised when annotations are unavailable for the bucket or the
  caller lacks the required IAM permission. At runtime this means post-setup drift: startup check 8
  proves availability before the server accepts any request.
- `ObjectNotFoundError` — raised when the object itself no longer exists. It is **not** an absent
  annotation and is never degraded to `[]`; see **Not-Found Semantics** below.
- `KeyError` — raised when the underlying call reported an unclassified not-found. Ambiguous, and
  therefore a failure rather than an absence.
- Any transient failure from the underlying `GetObjectAnnotation` call propagates unchanged.

**Invariants**

- Returns `(commit_refs, references)`, each `[]` when its annotation is absent. An absent annotation
  is indistinguishable from a cleared one by design — both mean "no values".
- **Never degrades a failure to `[]`.** An empty return means the annotations really are absent.
  Every failure raises, because every read-modify-write cycle on the link fields writes what it read
  straight back, and an empty result caused by a transient failure would be written over good data.
- `AnnotationNotFoundError` is the **only** outcome that becomes `[]`. The catch is narrowed to that
  one type: a bare `KeyError` is not caught, and neither is its other subclass. Widening the catch
  back to `KeyError` re-collapses the distinction this contract rests on, and the suite still passes
  while the read-modify-write paths write an empty result over good data.

**Preconditions**

- None beyond the object existing.

**Postconditions**

- This is the sole read surface for the current link-field state, and the only correct input to a
  link-field merge. The vector-metadata copy of `commit_refs` is a derived filter index and must
  never be read back as authority.

## Storage Shape

Two named annotations per object, both optional:

| Annotation name | Payload | Absent when |
|---|---|---|
| `commit_refs` | Comma-joined `list[str]` — full SHA, short SHA, PR URL, or tag; format is opaque | The list is empty |
| `references` | Comma-joined `list[str]` of resolved `artifact_id` values — each the full operative key, scope prefix and file extension included, exactly as the write and read tools return it; never an `arkeology://` URI and never a repository path | The list is empty |

A `references` element is useful only when it equals another artifact's key exactly, so its form is
checked on the way in: every element contains the scope separator `/`, since a full key is the
scope the named artifact was written under, `/`, then its identifier and file extension —
`team-a/payments/adr-use-postgres-abc12345.md`,
never the bare `adr-use-postgres-abc12345`. Every tool that writes the field from a caller-supplied
value — `write_artifact`, the bulk tools that delegate to it, and `link_metadata` — rejects an
element without one with `validation_error`, before anything is written. The check is of form only:
it does not establish that the key names an existing artifact. It applies to supplied values, never
to a value already stored or one `reconcile_index` restores from a failure-log entry, so a reader
must tolerate an element without a separator.

Annotations are mutable in place, do not require re-PUTting the object, leave the ETag stable, and
carry a far larger ceiling than either object metadata (2 KB) or vector filterable metadata (40 KB on
the `ENHANCED` index the server requires, each value at most 2 KB).

`CAS_MAX_ATTEMPTS` = 3 bounds the compare-and-swap retry cycle for every mutation.

## Not-Found Semantics

A read of this store can fail to find something for three different reasons, and they are **not**
interchangeable. `GetObjectAnnotation` reports them as three distinct S3 error codes; the client
preserves that distinction rather than collapsing it:

| S3 error code | Raised | Means | May become `[]` |
|---|---|---|---|
| `NoSuchAnnotation` | `AnnotationNotFoundError` | The object exists; this annotation does not | **Yes** — this is a genuine absence |
| `NoSuchKey` | `ObjectNotFoundError` | The object itself is gone | No |
| bare `404` | `KeyError` | Not found, cause unclassified | No |

Both named types are subclasses of `KeyError`, and the base `KeyError` is deliberately retained for
the unclassified case — the exception type says exactly as much as the response did, and no more.
The unclassified case raises rather than returning empty because the unrecoverable direction is
writing `[]` back over good data: a caller that cannot tell which of the two situations it is in
must not assume the recoverable one.

Each caller is entitled to rely on exactly this much:

- **`read_link_annotations`** (and through it every read-modify-write cycle on the link fields) —
  entitled to treat `AnnotationNotFoundError`, and only that, as "no values". Everything else it
  must propagate.
- **`health_check`'s annotation probe** and **the startup sequence's per-read-prefix annotation
  probe** — entitled to treat *any* `KeyError`, including both subclasses, as proof the call was
  permitted. Both ask only whether the annotation read is reachable, and their probe key need not
  exist. Neither may narrow its catch to one subclass: a probe that reports a drifted annotation
  store because its probe object is absent is a false alarm on every run.
- **The startup sequence's annotation round-trip check** — reads back an annotation it has just
  written, so any not-found of any kind is a real failure of the round trip and fails the check.

A tool that surfaces one of these to its caller reports the cause. It must never report an artifact
as having no links on the strength of a not-found it did not classify.

## Compatibility Guarantees

- This store is the **sole authoritative and only complete** copy of `commit_refs`, and the sole
  durable store and sole read surface for `references`. A consumer needing either field in full must
  read here, never the vector projection.
- `references` may never be written back to vector metadata. Native `$eq`/`$in` filtering on
  `references` was deliberately given up rather than forced into the vector filterable budget; restoring it is a
  graph-technology decision, not a storage tweak.
- **Overwriting the object wipes its annotations.** This is real S3 semantics, not a bug, and the
  write path must always read-forward and re-apply the link fields after an overwriting
  `put_object`. The read-forward runs on **every** overwriting write, keyed on `overwrite` against
  an existing key rather than on tier; any refactor that drops it silently loses link data on a
  tier-3 living-document update and an explicit tier-2 replacement alike.
- Durable-first write ordering must be preserved: annotations are written before vector metadata, so
  a failed vector write self-heals on the next `reconcile_index` rather than losing the value. That
  self-heal depends on the failing writer recording a failure-log entry, which is what makes the
  artifact a replay candidate; ordering alone does not trigger it. The reverse order makes the loss
  permanent.
- The payload format has no escaping, so no element may contain a comma. A future value shape that
  needs commas requires a payload format change, not a workaround at a call site.
- A reader must tolerate both annotations being absent on any artifact written before the annotation
  split shipped, and must treat absence as `[]` rather than as an error.
- Annotations are unavailable in the UAE and Bahrain regions and on directory buckets (the bucket
  type the S3 Express One Zone storage class uses) and Outposts buckets. Such a deployment is
  **unsupported, not degraded**: the startup sequence's annotation check refuses to start the
  server, so no path may carry a fallback for this store being absent. A runtime annotation failure
  therefore means post-setup IAM drift, and surfaces as a structured error — never as a successful
  operation.
- That structured error carries **one** code, `annotation_unavailable`, from every tool that can
  meet the condition: `read_artifact`, `list_artifacts`, `propose_commit_links`, `link_metadata`,
  `write_artifact`, and `archive_artifact` alike. One condition gets one code, because an operator
  diagnosing an IAM drift should not have to know which tool they happened to call to recognise it,
  and because `internal_error` says only "something unexpected" about a condition whose remedy is
  known and documented. The exception-to-code mapping belongs in the shared tool-layer helper
  module `_errors.py`, which already owns the `CredentialError` mapping for exactly this reason —
  a mapping duplicated per tool is a mapping that drifts per tool, which is how the three-code
  split arose. `reconcile_index` is not on the list because an annotation failure there fails one
  artifact rather than the run; that artifact's `failed` entry carries the same code as its
  `error` (`arkeology.tools.reconcile`).
- The code names the **cause**; it does not describe what was written. Where the condition is met
  after a durable store write has already landed, the durability facts — the S3 object is durable,
  and a failure-log entry exists exactly when the response carries `"failure_logged": true` — hold
  exactly as they do under `partial_write`, and are stated as such in `arkeology.tools.write`. `partial_write` is not a synonym for this condition and is not
  reserved against it: it names the residual state where no cause is separately diagnosable, on the
  same footing as the `credential_error` branch that has always pre-empted it.
- `reconcile_index` reads both fields from here to rebuild vector metadata losslessly, and from
  here alone. The union-of-both-durable-stores read model is retired: no path may fall back to a
  vector-metadata copy of either field, because that copy is a derived filter index (capped for
  `commit_refs`, absent for `references`) and never an authority.
