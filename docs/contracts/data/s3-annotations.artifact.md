---
type: Contract
id: s3-annotations.artifact
title: s3-annotations.artifact
description: The S3 object-annotation store holding everything about an artifact that changes or accumulates after it is written — commit_refs, the links annotation (sources and relationships), the revision history and the verification events — with their payload encodings and size limit, the raise-never-degrade read rule, the set every object re-PUT must carry forward, the object-ETag compare-and-swap guard and the races it leaves open, and how a store written by an earlier release reaches this shape.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p12-t45-s3-annotation-client.md
    title: T45 — S3 Object Annotation Client Support + moto Self-Mock Extension
    last_modified: 2026-11-15T20:35:38Z
  - resource: docs/specs/p12-t47-annotation-dual-write.md
    title: T47 — Annotation Dual-Write in the Write Path + Tier-3 Overwrite Preservation
    last_modified: 2026-11-15T20:35:38Z
  - resource: docs/specs/p12-t48-reconcile-from-annotations.md
    title: T48 — reconcile_index Rebuilds commit_refs + references from Annotations
    last_modified: 2026-11-15T20:35:38Z
  - resource: docs/specs/p12-t52-annotation-availability-graceful.md
    title: T52 — Annotation Availability + IAM Probe, Runtime Graceful Handling, README + AGENTS.md
    last_modified: 2026-11-15T16:04:49Z
  - resource: docs/specs/p12-t58-commit-refs-cap-references-removal.md
    title: T58 — commit_refs Vector-Metadata Cap (20) + references Vector-Metadata Removal + propose_commit_links Multi-Section Fix
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-12T21:20:24Z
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
  - resource: docs/specs/p15-t78-create-update-split.md
    title: T78 — Split Writing into create_artifact / update_artifact; Drop overwrite
    last_modified: 2026-12-22T14:58:42Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t82-lifecycle-change.md
    title: T82 — Change Lifecycle status Without Re-Embedding
    last_modified: 2026-12-22T21:05:46Z
  - resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t85-link-gate-withheld.md
    title: "T85 — Cross-Namespace Gate on sources and relationships, with the {withheld: n} Marker"
    last_modified: 2026-12-16T12:04:53Z
  - resource: docs/specs/p15-t88-migration-frontmatter.md
    title: T88 — Migration Skill for OKF v0.2 Frontmatter
    last_modified: 2026-12-22T14:57:13Z
  - resource: docs/specs/p15-t90-store-migration.md
    title: T90 — Store Migration Skill and Command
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

# s3-annotations.artifact

## Scope

Annotations attached to an artifact's S3 object, holding the values that change, or accumulate, after
the artifact is written: the link fields `commit_refs`, `sources` and `relationships`, the revision
history, and the verification events. Object metadata cannot be edited in place and is too small to
hold them, and vector metadata is too small to hold them without a cap. This is the complete, uncapped
copy of each. The vector index carries a bounded projection of `commit_refs` and nothing of the
others.

## Symbols

### encode_link_list

```python
def encode_link_list(values: list[str]) -> str: ...
```

**Errors**

None.

**Invariants**

- Comma-joins the values. `[]` encodes to `""`.
- It is the encoding of `commit_refs` alone. Every other annotation is JSON.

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

### merge_link_field

```python
def merge_link_field(existing: list[str], supplied: list[str]) -> list[str]: ...
```

**Errors**

None.

**Invariants**

- The ordered union of two `commit_refs` lists: existing values first, then each supplied value not
  already present. Each value appears once.

**Preconditions**

- None.

**Postconditions**

- Every value of both inputs is in the result. Merging the same `supplied` again changes nothing.

### encode_links

```python
def encode_links(
    sources: list[dict[str, Any]], relationships: list[dict[str, Any]]
) -> str: ...
```

**Errors**

- `MetadataTooLargeError` — raised when the encoded payload exceeds `ANNOTATION_PAYLOAD_MAX_BYTES`.

**Invariants**

- Produces the `links` payload defined under **Storage Shape**, with non-ASCII characters escaped, so
  the bytes are stable.
- Entries keep the order, the keys and the key order they were supplied in. Nothing is normalised,
  deduplicated, added or dropped, and unknown keys are kept.
- The size limit is the only cap. No count or per-entry length limit applies.

**Preconditions**

- Every entry has passed the write path's entry validation, and every bare Arkeology target has been
  expanded to a full key. This symbol checks neither.
- At least one list is non-empty. Two empty lists are represented by the annotation's absence, never by
  a payload.

**Postconditions**

- Round-trips through `decode_links`.
- A caller that encodes before its object write learns of an oversized payload before anything is
  written.

### decode_links

```python
def decode_links(
    key: str, payload: str
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]: ...
```

**Errors**

- `CorruptAnnotationError` — raised, naming `key`, `links` and the reason, when the payload is not a
  JSON object with exactly the two keys `sources` and `relationships`, when either is not a list, when
  an entry is not an object, when a source lacks a string `resource`, when a relationship lacks a
  string `to` or `type`, or when a relationship's `namespace` is present and is not a string.

**Invariants**

- Checks shape and types only. It never parses `last_modified`, so one unusable timestamp affects only
  its own source and never makes the payload unreadable.
- Unknown keys on an entry are returned as stored.
- The error never carries the payload.

**Preconditions**

- None.

**Postconditions**

- Returns `(sources, relationships)` in stored order.

### merge_links

```python
def merge_links(
    key: str,
    existing: tuple[list[dict[str, Any]], list[dict[str, Any]]],
    supplied: tuple[list[dict[str, Any]], list[dict[str, Any]]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]: ...
```

**Errors**

None.

**Invariants**

- A source's merge key is its `resource`. A relationship's merge key is its resolved target key
  together with its `type`, so a relationship without `namespace` and one naming the artifact's own
  namespace are the same entry, and the same `to` in another namespace is a different one.
- Existing entries come first and are never changed or removed. A supplied entry is added only when no
  earlier entry has its merge key, so the first entry seen for a key stands, whatever other keys the
  later one carries.
- Relationship targets are resolved by the one link-target resolver in `_scope.py`, never inline.

**Preconditions**

- `key` is the full key of the artifact that carries the links; a relationship without `namespace`
  resolves against it.
- Supplied sources have been expanded to full keys, so a bare and a full-key spelling of one target
  cannot arrive as two entries.

**Postconditions**

- Merging the same `supplied` again changes nothing.

### apply_link_annotations

```python
def apply_link_annotations(
    s3: S3ClientInterface,
    key: str,
    *,
    commit_refs: list[str] | None,
    sources: list[dict[str, Any]] | None,
    relationships: list[dict[str, Any]] | None,
    if_match: str | None = None,
) -> None: ...
```

**Errors**

- `MetadataTooLargeError` — raised when the encoded `links` payload exceeds
  `ANNOTATION_PAYLOAD_MAX_BYTES`, before any annotation is written or deleted.
- `ArtifactConflictError` — raised when `if_match` is set and does not match the object's current
  ETag (HTTP 412) on either the put or the delete call.
- `CredentialError` — raised when credentials are invalid or expired.
- `AnnotationUnavailableError` — raised when annotations are unavailable for the bucket or the caller
  lacks the required IAM permission.

**Invariants**

- Writes at most two annotations: `commit_refs`, and `links` holding both `sources` and `relationships`.
- `commit_refs` `None` leaves its annotation untouched: neither written nor deleted. It is the form for a
  caller that adds no commit reference.
- An empty `commit_refs` **deletes** its annotation. `links` is deleted when both of its lists are
  empty, and is written with both lists when either is non-empty.
- `sources` and `relationships` both `None` leaves `links` untouched: neither written nor deleted. It is
  the form for a caller that has only `commit_refs` to write, so it cannot overwrite or delete links it was
  not asked to change.
- `delete_object_annotation` is a silent no-op when the annotation is already absent, so a deletion
  is safe on every write.
- All values are written **full and uncapped**. The 20-entry `commit_refs` cap applies to the
  vector-metadata representation only and must never be applied here.
- Writing an annotation does not change the object's content, its ETag, or require a re-PUT.
- `if_match` is the *object's* ETag. What it guards, and what it does not, is stated under
  **Concurrency**.

**Preconditions**

- The values passed must already be the final values. This symbol does not merge — a caller that merges
  reads the current state first, via `read_commit_refs` and `read_links`.
- `sources` and `relationships` are both lists or both `None`. They share one annotation, so a caller
  changing one passes the other as it read it.
- A caller that adds to one annotation only passes `None` for the other, and never writes back a value it
  only read.
- The object at `key` must exist.
- On any read-modify-write cycle, `if_match` must carry the ETag captured at read time. Omitting it
  reverts to unconditional behaviour and drops the guard against object-body writes.

**Postconditions**

- On success each annotation written reflects the supplied values exactly — present with the encoded
  payload, or absent where there was nothing to hold.
- On `ArtifactConflictError` the caller must retry the whole read-merge-write cycle, bounded by
  `CAS_MAX_ATTEMPTS` (3), before surfacing a structured error: `conflict` if the caller has written
  nothing durable, `partial_write` with a failure-log entry if its own preceding object PUT already
  landed, its `failure_logged` saying whether that entry was written.
- Success establishes that no object-body write intervened since the ETag was captured. It does not
  establish that the supplied values were merged over the latest annotation state.

### read_commit_refs

```python
def read_commit_refs(s3: S3ClientInterface, key: str) -> list[str]: ...
```

**Errors**

- `CorruptAnnotationError` — raised, naming `commit_refs`, when the stored payload is not valid UTF-8.
  Every UTF-8 payload decodes.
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

- Returns `[]` when the annotation is absent. An absent annotation is indistinguishable from a cleared
  one by design — both mean "no values".
- **Never degrades a failure to an empty value.** An empty return means the annotation really is
  absent. Every failure raises, because every read-modify-write cycle writes what it read straight
  back, and an empty result caused by a transient failure would be written over good data.
- `AnnotationNotFoundError` is the **only** outcome that becomes `[]`. The catch is narrowed to that
  one type: a bare `KeyError` is not caught, and neither is its other subclass. Widening the catch
  back to `KeyError` re-collapses the distinction this contract rests on, and the suite still passes
  while the read-modify-write paths write an empty result over good data.
- Reads the `commit_refs` annotation and no other, so a corrupt `links` payload never affects a caller
  that needs only `commit_refs`.

**Preconditions**

- None beyond the object existing.

**Postconditions**

- This is the sole read surface for `commit_refs`, and the only correct input to a merge of it. The
  vector-metadata copy is a derived filter index and must never be read back as authority.

### read_links

```python
def read_links(
    s3: S3ClientInterface, key: str
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]: ...
```

**Errors**

- `CorruptAnnotationError` — raised, naming `links`, when the stored payload is not valid UTF-8 or
  does not satisfy `decode_links`.
- `CredentialError`, `AnnotationUnavailableError`, `ObjectNotFoundError`, `KeyError` and transient
  failures — raised exactly as `read_commit_refs` raises them.

**Invariants**

- Returns `(sources, relationships)`, or `([], [])` when the annotation is absent. As for
  `read_commit_refs`, `AnnotationNotFoundError` is the only outcome that becomes empty.
- Returns entries as stored. It applies no access filtering: a caller returning them to a
  foreign-namespace reader applies the cross-namespace gate itself.

**Preconditions**

- None beyond the object existing.

**Postconditions**

- This is the sole read surface for `sources` and `relationships`. No other store holds either.

### read_legacy_references

```python
def read_legacy_references(s3: S3ClientInterface, key: str) -> list[str]: ...
```

**Errors**

- `CorruptAnnotationError` — raised, naming `references`, when the stored payload is not valid UTF-8.
- `CredentialError`, `AnnotationUnavailableError`, `ObjectNotFoundError`, `KeyError` and transient
  failures — raised exactly as `read_commit_refs` raises them.

**Invariants**

- Reads the comma-joined `references` annotation that an earlier release wrote, each element a full
  artifact key. Returns `[]` when it is absent, and `AnnotationNotFoundError` is the only outcome that
  becomes `[]`.
- Only the store-migration command calls it. No server path reads this annotation, as a fallback or
  otherwise.

**Preconditions**

- None beyond the object existing.

**Postconditions**

- Returns the elements in stored order, exactly as stored.

### encode_entry_log

```python
def encode_entry_log(annotation_name: str, entries: list[dict[str, str]]) -> str: ...
```

**Errors**

- `MetadataTooLargeError` — raised when the encoded payload exceeds `ANNOTATION_PAYLOAD_MAX_BYTES`.

**Invariants**

- Produces the `{by, at}` log payload defined under **Storage Shape**, with non-ASCII characters
  escaped. `by` and `at` are copied byte-for-byte from the entries supplied.
- Never caps, truncates, compacts, reorders or deduplicates. The limit refuses the payload; it does
  not shorten it.
- One encoding serves every log annotation: `revision_history` and `verified` differ by name only.

**Preconditions**

- `entries` is non-empty, and each entry is a provenance block the write path has already resolved.

**Postconditions**

- Round-trips through `decode_entry_log`, non-ASCII actors included.
- A caller that encodes before its object write learns of an oversized log before that write wipes the
  stored one.

### decode_entry_log

```python
def decode_entry_log(key: str, annotation_name: str, payload: str) -> list[dict[str, str]]: ...
```

**Errors**

- `CorruptAnnotationError` — raised, naming `key`, `annotation_name` and the reason, unless the payload
  is a JSON array in which every element is an object with exactly two keys: `by`, a non-empty string,
  and `at`, a string that parses as an offset-aware timestamp.

**Invariants**

- All or nothing: one malformed entry makes the whole payload unreadable. No entry is skipped or
  repaired.
- The error never carries the payload.

**Preconditions**

- None.

**Postconditions**

- Returns the entries in stored order, each value exactly as stored.

### merge_entry_logs

```python
def merge_entry_logs(
    first: list[dict[str, str]], later: list[dict[str, str]]
) -> list[dict[str, str]]: ...
```

**Errors**

None.

**Invariants**

- Ordered union: `first` unchanged, followed by the entries of `later` that are not already in it, in
  their order. Two entries are the same when both `by` and `at` are equal.

**Preconditions**

- The caller puts the earlier writes in `first`. A log is append-only, so the entries of a later write
  belong after those of an earlier one, never in place of them.

**Postconditions**

- Every entry of both inputs is in the result.

### read_entry_log

```python
def read_entry_log(
    s3: S3ClientInterface, key: str, annotation_name: str
) -> list[dict[str, str]]: ...
```

**Errors**

- `CorruptAnnotationError` — raised, naming `annotation_name`, when the stored payload is not valid
  UTF-8 or does not satisfy `decode_entry_log`.
- `CredentialError`, `AnnotationUnavailableError`, `ObjectNotFoundError`, `KeyError` and transient
  failures — raised exactly as `read_commit_refs` raises them.

**Invariants**

- An absent annotation is `[]`, and `AnnotationNotFoundError` is the only outcome that becomes `[]`.
- An absent `revision_history` is returned as `[]`. It is never rebuilt from the artifact's
  `generated` and `revised`, and neither of those is ever derived from it.

**Preconditions**

- None beyond the object existing.

**Postconditions**

- This is the sole read surface for both logs. No copy exists in object or vector metadata, and
  `verified` is never read from the artifact's content.

### write_entry_log

```python
def write_entry_log(
    s3: S3ClientInterface,
    key: str,
    annotation_name: str,
    entries: list[dict[str, str]],
    *,
    if_match: str | None = None,
) -> None: ...
```

**Errors**

- `MetadataTooLargeError` — raised when the encoded payload exceeds `ANNOTATION_PAYLOAD_MAX_BYTES`,
  before any call to the store.
- `ArtifactConflictError` — raised when `if_match` is set and does not match the object's current ETag.
- `CredentialError` — raised when credentials are invalid or expired.
- `AnnotationUnavailableError` — raised when annotations are unavailable for the bucket or the caller
  lacks the required IAM permission.

**Invariants**

- Replaces the whole log with `entries`. It neither reads nor merges the stored one.
- Does not change the object's content or its ETag.

**Preconditions**

- `entries` is non-empty. A log with no entries is an absent annotation.
- On any read-modify-write cycle, `if_match` carries the ETag captured for that cycle.

**Postconditions**

- `read_entry_log` returns `entries`.

### append_entry_log

```python
def append_entry_log(
    s3: S3ClientInterface,
    key: str,
    annotation_name: str,
    entry: dict[str, str],
    *,
    skip: Callable[[list[dict[str, str]]], bool] | None = None,
) -> list[dict[str, str]]: ...
```

**Errors**

- `ArtifactConflictError` — raised when `CAS_MAX_ATTEMPTS` attempts all failed their precondition.
  Nothing was written.
- `ObjectNotFoundError` or `KeyError` — raised when the object is gone.
- `CorruptAnnotationError` — raised when the stored log is unreadable. Nothing was written.
- `MetadataTooLargeError` — raised when the log with the entry added exceeds
  `ANNOTATION_PAYLOAD_MAX_BYTES`. Nothing was written.
- `CredentialError` and `AnnotationUnavailableError` — propagate unchanged.

**Invariants**

- Each attempt reads the object's ETag, then the log, appends `entry`, and writes with `if_match` on
  that ETag. A failed precondition starts again from the ETag read.
- `skip` is evaluated on the list read inside **each** attempt. When it returns true, nothing is
  written. With no `skip` the entry is always appended, even when an identical one is stored.
- The write is the annotation alone: the object is never re-PUT, so its ETag, content and metadata,
  and every other annotation, stay as they were.

**Preconditions**

- `entry` is resolved once by the caller, so every attempt appends the same `by` and `at`.

**Postconditions**

- Returns the list it wrote: the entries read, followed by `entry`. When `skip` held, returns the list
  it read.

### CARRIED_ANNOTATIONS

```python
CARRIED_ANNOTATIONS: tuple[CarriedAnnotation, ...]
```

**Errors**

None.

**Invariants**

- The normative list of the annotations a server re-PUT must preserve: `commit_refs`, `links`,
  `verified` and `revision_history`. It is fixed by name and never discovered from the object.
- The set is ordered, and `revision_history` is its last member; a member added later goes before it.
- Each member holds its annotation's name, its decoder, its encoder and its rule for merging one
  attempt's read into the next.
- Adding an annotation to this tuple is all it takes for the shared re-PUT cycle to preserve it. An
  annotation outside it is lost on the next re-PUT.

**Preconditions**

- A caller iterates the tuple. The shared re-PUT cycle, and the archive and lifecycle tools that call
  it, never name a member individually.

**Postconditions**

- None.

### read_carried_annotations

```python
def read_carried_annotations(s3: S3ClientInterface, key: str) -> dict[str, Any]: ...
```

**Errors**

- `CorruptAnnotationError` — raised, naming the annotation, when any member's payload is unreadable.
- `CredentialError`, `AnnotationUnavailableError`, `ObjectNotFoundError`, `KeyError` and transient
  failures — raised exactly as `read_commit_refs` raises them.

**Invariants**

- Reads every member of `CARRIED_ANNOTATIONS`. One failed read fails the whole call; there is no
  partial result.

**Preconditions**

- Called before the re-PUT, which removes every annotation from the object.

**Postconditions**

- Returns each member's decoded value under its annotation name, with an absent annotation as its empty
  value.

### merge_carried_annotations

```python
def merge_carried_annotations(
    key: str,
    carried: dict[str, Any],
    fresh: dict[str, Any],
    *,
    token_moved: bool,
) -> dict[str, Any]: ...
```

**Errors**

None.

**Invariants**

- Merges a later compare-and-swap attempt's read into what earlier attempts read, because the later
  read may follow a re-PUT that wiped the annotations:
  - `commit_refs` accumulates by `merge_link_field`;
  - `revision_history` and `verified` accumulate by `merge_entry_logs`, the earlier read first;
  - `links` accumulates by `merge_links` while `token_moved` is false, and is reset to the fresh read
    when it is true. A moved token means a content write replaced the links, and accumulating across it
    would undo the removals that write made.

**Preconditions**

- `token_moved` is true exactly when the object's `last_edited_ulid` differs from the one the carried
  values were read under.

**Postconditions**

- The result is the value to restore if this attempt's re-PUT lands.

### restore_carried_annotations

```python
def restore_carried_annotations(
    s3: S3ClientInterface, key: str, values: dict[str, Any], *, if_match: str
) -> None: ...
```

**Errors**

- `ArtifactConflictError` — raised when `if_match` does not match the object's current ETag.
- `MetadataTooLargeError` — raised when a merged value exceeds `ANNOTATION_PAYLOAD_MAX_BYTES`.
- `CredentialError` — raised when credentials are invalid or expired.
- `AnnotationUnavailableError` — raised when annotations are unavailable for the bucket or the caller
  lacks the required IAM permission.

**Invariants**

- Writes each non-empty value to its annotation. An empty value writes nothing, so an annotation that
  was absent before the re-PUT stays absent.
- Writes in the order of `CARRIED_ANNOTATIONS`, so a crash between two writes never leaves
  `revision_history` present with another annotation missing, and its presence says the restore finished.
- Adds no entry of its own to either log.

**Preconditions**

- `if_match` is the ETag the caller's own re-PUT returned.

**Postconditions**

- On success every member reads back as the value supplied.
- On any failure the re-PUT is already durable and the object's annotations are incomplete, so the
  caller must append a failure-log entry carrying every non-empty value under its annotation name.

## Storage Shape

Four named annotations per object:

| Annotation name | Payload | Absent when |
|---|---|---|
| `commit_refs` | Comma-joined `list[str]` — full SHA, short SHA, PR URL, or tag; format is opaque | The list is empty |
| `links` | JSON object with exactly two keys, `sources` and `relationships`, each an array of objects | Both lists are empty |
| `revision_history` | JSON array of `{"by", "at"}` objects, oldest first, one per content write | Never on an intact artifact: every completed create writes it |
| `verified` | JSON array of `{"by", "at"}` objects, in the order recorded | No verification is recorded |

In every JSON payload non-ASCII characters are escaped. A payload may hold at most
`ANNOTATION_PAYLOAD_MAX_BYTES` = 1,048,576 bytes; a larger one is refused before anything is written,
never truncated.

**A `sources` entry** records something the artifact was built from:

| Key | Type | Notes |
|---|---|---|
| `resource` | `str`, required, non-empty | An Arkeology target is always the full-key URI `arkeology://artifact/{namespace}/{id}.{ext}`, with no fragment and no query. A bare id is accepted on input only and is never stored. Any other value (a URL, an unresolved path, an OKF scope descriptor) is stored as given and never interpreted |
| `last_modified` | `str`, optional | The source's revision time as observed when the entry was written: an offset-aware ISO 8601 timestamp, stored as supplied and not normalised |
| `id`, `title` | `str`, optional | Non-empty, no control characters |
| any other key | any JSON value | Stored as supplied, unvalidated |

An Arkeology source supplied without `last_modified` is stored with the target's `revised` time, or its
`generated` time if it was never revised, when the writer may read the target. Otherwise the key is
absent, and the write reports nothing, because distinguishing the cases would reveal whether a foreign
artifact exists.

**A `relationships` entry** records a typed assertion about another artifact:

| Key | Type | Notes |
|---|---|---|
| `to` | `str`, required | The target's id: never a key, never a path, and never containing `/` |
| `type` | `str`, required, non-empty | Stored as given; case-sensitive; an open list |
| `namespace` | `str`, optional | The namespace that holds `to`: non-empty, no whitespace or control character, no leading or trailing `/`. Absent means the carrying artifact's own namespace, and the server never adds it |
| any other key | any JSON value | Stored as supplied, unvalidated |

A relationship names the artifact `{namespace}/{to}.md`. A target stored under another extension has no
relationship form.

No entry in either list ever carries a `withheld` key. The name is reserved for the marker a
cross-namespace read puts in its response, so a write supplying it is refused and no stored entry can
be mistaken for that marker.

Entry validation applies to supplied values. A reader relies only on what `decode_links` checks, and
must tolerate a `last_modified` that does not parse.

**A log entry** has exactly the two keys `by` and `at`, byte-identical to the provenance block the
write resolved, whose `at` is in the form `YYYY-MM-DDTHH:MM:SSZ`.

- `revision_history` starts as `[generated]`, or as `[generated, revised]` when the create carries the
  document's own `revised`. Every update adds exactly one entry, equal to its resolved `revised`,
  however many attempts the update takes. Nothing else adds one: not an archive, a lifecycle change, a
  link backfill, a verification or a reconciliation.
- `verified` gains one entry per verification recorded. The same event, meaning the same `by` and the
  same instant, is stored once. Entries are in the order recorded, which need not be time order.
  `create_artifact` writes none. The one create that does is an import through `migrate_artifacts`
  whose descriptor carries `verified`: it seeds the validated list in file order.

Annotations are mutable in place, do not require re-PUTting the object, leave the ETag stable, and
carry a far larger ceiling than either object metadata (2 KB) or vector filterable metadata (40 KB on
the `ENHANCED` index the server requires, each value at most 2 KB).

`CAS_MAX_ATTEMPTS` = 3 bounds the compare-and-swap retry cycle for every mutation.

## Concurrency

Every conditional annotation write is conditional on the **object's** ETag. No annotation operation in
the S3 API accepts an annotation-level precondition (verified 2026-09-06 against the botocore service
model), and an annotation write never changes the object's ETag.

**Guarded.** A writer that read before another writer's object PUT fails its own conditional write and
retries from a fresh read. For an update, an archive or a lifecycle change that write is the object PUT;
for an annotation-only writer it is the annotation write. Two updates that both read before either PUT
therefore serialise, and the history holds both entries.

**Not guarded.** These residuals are accepted, neither detected nor logged:

1. **A read inside another writer's wipe window.** Between an object PUT and its annotation restore the
   annotations are genuinely absent, so a read there returns empty rather than failing. The restore
   does not move the ETag, so the second writer's conditional write still matches and replaces what the
   first restored. The same holds for an update that lands between a create's object write and its
   annotation write.
2. **An annotation-only write just before a re-PUT.** A verification or a link backfill that lands
   between a re-PUT's read and its object write is lost when that re-PUT restores what it read.
3. **Two annotation-only writes to one annotation.** Both succeed and the later one's value stands.
   `sources` and `relationships` share the `links` annotation, so a call adding only a source and one
   adding only a relationship race each other; `commit_refs` is a separate annotation.
4. **A process death between an object PUT and its restore.** The artifact's whole annotation set is
   lost: commit references, sources, relationships, revision history and verifications. No failure-log
   entry exists and the artifact still has vectors, so reconciliation never visits it. The
   store-migration command is the exception: it journals the values before its re-PUT.

## Not-Found Semantics

A read of this store can fail to find something for three different reasons, and they are **not**
interchangeable. `GetObjectAnnotation` reports them as three distinct S3 error codes; the client
preserves that distinction rather than collapsing it:

| S3 error code | Raised | Means | May become empty |
|---|---|---|---|
| `NoSuchAnnotation` | `AnnotationNotFoundError` | The object exists; this annotation does not | **Yes** — this is a genuine absence |
| `NoSuchKey` | `ObjectNotFoundError` | The object itself is gone | No |
| bare `404` | `KeyError` | Not found, cause unclassified | No |

Both named types are subclasses of `KeyError`, and the base `KeyError` is deliberately retained for
the unclassified case — the exception type says exactly as much as the response did, and no more.
The unclassified case raises rather than returning empty because the unrecoverable direction is
writing an empty value back over good data: a caller that cannot tell which of the two situations it
is in must not assume the recoverable one.

Each caller is entitled to rely on exactly this much:

- **The readers in this contract** (and through them every read-modify-write cycle, the
  store-migration command's included) — entitled to treat `AnnotationNotFoundError`, and only that, as
  "no values". Everything else they must propagate.
- **A caller of those readers** — entitled to treat `ObjectNotFoundError` as the artifact being gone, and
  to report or skip it as such. It may never treat it as an artifact with no values.
- **`health_check`'s annotation probe** and **the startup sequence's per-read-prefix annotation
  probe** — entitled to treat *any* `KeyError`, including both subclasses, as proof the call was
  permitted. Both ask only whether the annotation read is reachable, and their probe key need not
  exist. Neither may narrow its catch to one subclass: a probe that reports a drifted annotation
  store because its probe object is absent is a false alarm on every run.
- **The startup sequence's annotation round-trip check** — reads back an annotation it has just
  written, so any not-found of any kind is a real failure of the round trip and fails the check.

A tool that surfaces one of these to its caller reports the cause. It must never report an artifact
as having no links, no history or no verifications on the strength of a not-found it did not classify.

**An unreadable payload is not a not-found.** A payload that is present and does not decode raises
`CorruptAnnotationError`, which a tool that fails on it reports as `corrupt_metadata`, naming the
annotation and the reason and never echoing the payload, to any reader. A write never proceeds over a
value it had to read and could not: it writes nothing, unless its own object PUT has already landed, in
which case the failure-log path applies. An update does not read `links`, so an unreadable `links` does
not block the update that replaces it.

## Compatibility Guarantees

- This store is the **sole authoritative and only complete** copy of `commit_refs`, and the sole
  durable store and sole read surface for `sources`, `relationships`, the revision history and the
  verification events. A consumer needing any of them must read here, never the vector projection.
- `sources`, `relationships`, `revision_history` and `verified` may never be written to object metadata
  or vector metadata, and none of them is filterable. Restoring a filter on the link fields is a
  graph-technology decision, not a storage tweak.
- **A re-PUT of the object wipes all its annotations.** This is real S3 semantics, not a bug. Every
  server path that re-PUTs an existing object — an update, an archive, a lifecycle change — must leave
  every member of the carried set (`CARRIED_ANNOTATIONS`) written again after the PUT, conditional on
  the new ETag, with each value it carries forward read before the PUT in the same compare-and-swap
  cycle. This is keyed on the path being a re-PUT, never on tier. Any refactor that drops a member
  silently loses that data.
- An archive and a lifecycle change read and restore every member unchanged. An update does not treat
  them all alike:
  - `commit_refs` is the stored value merged with the supplied one, and `revision_history` gains the
    update's entry; `verified` is restored unchanged;
  - `links` is **replaced** by exactly the `sources` and `relationships` the call supplies, without
    deduplication, and an omitted field is cleared. The stored `links` is never read forward.
- An annotation outside the carried set has no decoder and no merge rule, and no server re-PUT preserves
  it. A new annotation joins the set or is lost on the next re-PUT.
- **A failure after an object PUT leaves the failure-log entry as the only copy.** The entry carries every
  non-empty value the write was applying, each under its annotation's name, with `links` as one object in
  the annotation's own shape. An absent field means there is nothing to restore, never "clear the
  field". A create records its history the same way, and an import create the `verified` list it was
  seeding.
- Durable-first write ordering must be preserved: annotations are written before vector metadata, so
  a failed vector write self-heals on the next `reconcile_index` rather than losing the value. That
  self-heal depends on the failing writer recording a failure-log entry, which is what makes the
  artifact a replay candidate; ordering alone does not trigger it. The reverse order makes the loss
  permanent.
- The `commit_refs` payload format has no escaping, so no element may contain a comma. A future value
  shape that needs commas requires a payload format change, not a workaround at a call site.
- A reader must tolerate any annotation being absent, and must treat absence as empty rather than as an
  error.
- **A store written by an earlier release reaches this shape only through the store-migration command**,
  `arkeology-migrate-store`. The server never reads the `references` annotation or the
  `source_artifacts` metadata key, and never translates either. On an object the command has migrated:
  - `links` holds each legacy `source_artifacts` entry as a source whose `resource` is the full-key URI,
    and each legacy `references` entry as a relationship of type `references`, with the bare id in `to`
    and `namespace` only when the target is in another namespace. Both are in stored order, merged by
    `merge_links` after the entries of a `links` annotation already present;
  - a converted source carries as `last_modified` the earlier of its own and the citing artifact's
    effective time, and none when its own cannot be read or derived;
  - a legacy `references` entry that does not end in `.md` is in no annotation. The command's report is
    its only record;
  - `commit_refs` holds the annotation's values followed by any found only in a legacy object-metadata
    copy;
  - `revision_history` is kept where one was present. Otherwise it is seeded with the artifact's
    `generated`, followed by its `revised` when it has one;
  - `verified` is unchanged, and the `references` annotation is gone.
- The command writes `revision_history` **last**, so on a migrated object its presence says the restore
  finished and its absence says it did not. No other annotation carries that meaning. The command
  restores an interrupted artifact from its own journal, never from a failure-log entry, and never
  while `revision_history` is present, because the journal's values would then overwrite live ones.
- Annotations are unavailable in the UAE and Bahrain regions and on directory buckets (the bucket
  type the S3 Express One Zone storage class uses) and Outposts buckets. Such a deployment is
  **unsupported, not degraded**: the startup sequence's annotation check refuses to start the
  server, so no path may carry a fallback for this store being absent. A runtime annotation failure
  therefore means post-setup IAM drift, and surfaces as a structured error — never as a successful
  operation.
- That structured error carries **one** code, `annotation_unavailable`, from every tool that can
  meet the condition, whether it reads or writes this store: the create, update, archive and lifecycle
  tools, `add_artifact_links`, `add_artifact_verification`, `read_artifact`, `list_artifacts`,
  `propose_commit_links`, and the delete, purge and freshness tools that read `links` alike. One
  condition gets one code, because an operator diagnosing an IAM drift should not have to know which
  tool they happened to call to recognise it, and because `internal_error` says only "something unexpected" about a condition whose remedy is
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
- `reconcile_index` rebuilds the vector copy of `commit_refs` from here, and from here alone, and reads
  no other annotation to do it. No path may fall back to a vector-metadata copy of any value, because
  that copy is a derived filter index (capped for `commit_refs`, absent for the rest) and never an
  authority.
- `reconcile_index` writes an annotation only to restore what a failure-log entry recorded, and never
  adds a value of its own:
  - `commit_refs`, `revision_history` and `verified` are restored unconditionally, by ordered union: the
    entries' copies in log order, then any stored values not already present;
  - `links` is restored by `merge_links`, the stored value as `existing` and the entry's copy as
    `supplied`. A copy whose entry records a
    `last_edited_ulid` counts only while that token equals the object's own; a copy with no token always
    counts. A later update's replacement is therefore never undone;
  - a legacy `references` key on an entry is ignored.
