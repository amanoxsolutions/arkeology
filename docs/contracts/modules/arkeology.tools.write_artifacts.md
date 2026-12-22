---
type: Contract
id: arkeology.tools.write_artifacts
title: arkeology.tools.write_artifacts
description: The create_artifacts and update_artifacts MCP tools — bulk concurrent creates and updates, bounded by a caller-supplied concurrency, isolating each entry and delegating it to the single-artifact implementation so no write-path logic is duplicated.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p9-t30-write-artifacts.md
    title: Write Performance Z1 — write_artifacts + migrate_artifacts + P4 Section Truncation
    last_modified: 2026-11-15T20:19:59Z
  - resource: docs/specs/p2-t7-write-artifact.md
    title: T7 — Write Artifact Tool
    last_modified: 2026-11-09T11:30:23Z
  - resource: docs/specs/p10-t39-caller-controlled-artifact-concurrency.md
    title: T39 — Caller-Controlled artifact_concurrency on write_artifacts and migrate_artifacts
    last_modified: 2026-11-15T20:19:59Z
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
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
  - resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t87-supplied-ids.md
    title: T87 — Producer-Supplied id Becomes the Artifact Id
    last_modified: 2026-12-15T10:01:45Z
  - resource: docs/specs/p15-t88-migration-frontmatter.md
    title: T88 — Migration Skill for OKF v0.2 Frontmatter
    last_modified: 2026-12-22T14:57:13Z
  - resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-12T21:20:24Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T14:58:53Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.write_artifacts

## Scope

The bulk write boundary: `create_artifacts` creates many artifacts and `update_artifacts` updates many.
Its contract is mostly a promise about what it does **not** do: it adds concurrency and per-entry
isolation over `create_artifact` and `update_artifact` and reimplements none of their logic.

## Symbols

### create_artifacts

```python
async def create_artifacts(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
    artifacts: list[dict[str, Any]],
    artifact_concurrency: int = 3,
    file_extension: str = ".md",
    allow_import: bool = False,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. A whole-call failure is a returned dict carrying an `"error"` key; a per-descriptor
failure is reported inside that entry's own result.

- `validation_error`, for one entry — the descriptor lacks a required key; it carries a removed key; it
  resolves to the key of an earlier descriptor in the call, naming that descriptor's index; or
  `create_artifact` refuses its values, an invalid `id` or `revised` included. The removed keys and the
  replacement each message names are: `overwrite` → `update_artifacts`; `date` and `timestamp` →
  `generated.at`; `author_role` → `generated.by`; `source_artifacts` → `sources`; `references` →
  `relationships`; `verified`, unless `allow_import` is true → `add_artifact_verification`.
- `validation_error`, for the whole call — the tool call passes an `overwrite` argument, naming
  `update_artifacts`. The server refuses it before dispatch, as it refuses a call to the tool name
  `write_artifacts`, naming `create_artifacts` and `update_artifacts`.
- Any other error `create_artifact` returns, for one entry.
- `credential_error` or `internal_error`, for the whole call — the one lookup that completes the
  `last_modified` of every entry's sources failed, for a credential fault or for any other cause,
  throttling included. Nothing was written for any entry.
- `internal_error` — any otherwise unhandled exception, for the entry it concerns or for the whole call.

**Invariants**

- Every entry is created by the implementation behind `create_artifact`. Validation, link completion and
  rewrite, section embedding, the collision guard, the revision history and failure logging are
  **inherited**, never re-expressed here. A behaviour that differs between this tool and
  `create_artifact` is a defect in this tool, the import channel below aside.
- **It never replaces an artifact.** An entry whose key already exists is that entry's
  `validation_error`, and nothing in the call or in a descriptor changes that.
- **Partial failures are isolated.** A failed descriptor is recorded with its error while every other
  descriptor continues. One bad entry never aborts the batch.
- **The baseline lookup is shared.** One batched lookup, before the first write, serves every entry's
  sources. A target it finds without an indexed vector, not readable or with unreadable provenance
  affects nothing but that source, which is stored without `last_modified` and unreported. A lookup that
  itself fails belongs to no entry, so it fails the call.
- Results are **positionally aligned** with the input descriptors, so a caller can map outcome to input
  by index without matching on ids.
- **Two descriptors that resolve to one key never race.** The first is processed and every later one
  fails before anything is written for it. The keys compared are the resolved ones, whether each id is
  supplied or generated.
- Each descriptor's `generated` is resolved once, and that value serves the duplicate check and the
  write.
- **`allow_import` opens one channel: an entry's `verified`.** `migrate_artifacts` is the only caller that
  passes `True`, and the MCP tool never forwards it. It gates `verified` alone: `revised` is accepted on
  every create. With it true:
  - `verified` is a list of `{by, at}` blocks, or one such block, which counts as a list of one. Each
    needs both keys, validated as `revised` is, with no clock fallback;
  - the list is recorded with the create, in the order supplied. Two blocks with the same `by` and the
    same instant are recorded once;
  - an invalid block, a `verified` of any other type or a list over the annotation payload limit fails
    that entry with `validation_error` naming `verified`, before any storage call, and no artifact is
    created for it;
  - a failure-log entry the create records carries the list.
- `artifact_concurrency` bounds concurrent artifact writes. It composes with the per-artifact section
  concurrency, so effective peak embed concurrency is the product of the two. There is deliberately
  **no** compound ceiling validation, which means a caller can configure a combination that exceeds
  service limits.
- An out-of-range `artifact_concurrency` is clamped rather than rejected, and the response carries a
  top-level `concurrency_warning`.
- `file_extension` is the batch default. A descriptor's own `file_extension` takes precedence for that
  entry.

**Preconditions**

- Each descriptor carries `type`, `team`, `project`, `tier`, `title`, `description`, `content`,
  `visibility` and `generated`, and may carry `id`, `revised`, `status`, `tags`, `commit_refs`,
  `sources`, `relationships` and `file_extension`, each as `create_artifact`'s parameter of the same
  name. There is no batch-level `id`.
- `path` has no meaning here: this tool reads no file, so a descriptor carrying `path` in place of
  `content` lacks a required key.
- The caller is responsible for choosing an `artifact_concurrency` that, multiplied by section
  concurrency, stays within its Bedrock and S3 Vectors throughput.

**Postconditions**

- Returns `{"results": [...]}`, one entry per input descriptor, positionally aligned.
- A successful entry is `{"written": True, "artifact_id": str, "sections_indexed": int}`. It carries
  neither `last_edited_ulid` nor the links. A failed entry carries `error` and `message`, and
  `failure_logged` on the terms `create_artifact` states.
- A top-level `concurrency_warning` is present only when `artifact_concurrency` was out of range.
- The batch is not transactional. There is no rollback: successful entries stay written when others
  fail.

### update_artifacts

```python
async def update_artifacts(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
    artifacts: list[dict[str, Any]],
    artifact_concurrency: int = 3,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. A whole-call failure is a returned dict carrying an `"error"` key; a per-descriptor
failure is reported inside that entry's own result.

- `validation_error`, for one entry — the descriptor lacks a required key; it names the `artifact_id` of
  an earlier descriptor in the call, naming that descriptor's index; it carries a removed key; or
  `update_artifact` refuses its values. The removed keys and the replacement each message names are:
  `overwrite` → `update_artifacts`; `date` and `timestamp` → `revised.at`; `author_role` → `revised.by`;
  `generated` → `revised`; `source_artifacts` → `sources`; `references` → `relationships`; `verified` →
  `add_artifact_verification`.
- `validation_error`, for the whole call — the tool call passes an `overwrite` argument, naming
  `update_artifacts`. The server refuses it before dispatch.
- Any other error `update_artifact` returns, for one entry: `not_found`, `access_denied` and `conflict`
  among them.
- `credential_error` or `internal_error`, for the whole call — the one lookup that completes the
  `last_modified` of every entry's sources failed, for a credential fault or for any other cause,
  throttling included. Nothing was written for any entry.
- `internal_error` — any otherwise unhandled exception, for the entry it concerns or for the whole call.

**Invariants**

- Every entry is updated by the implementation behind `update_artifact`, and inherits all of its
  behaviour. A difference between the two is a defect in this tool.
- **It never creates an artifact.** An entry whose `artifact_id` does not exist is that entry's
  `not_found`.
- **Partial failures are isolated**, results are **positionally aligned**, and the baseline lookup is
  shared and fails the whole call, as in `create_artifacts`.
- An entry whose own object write had landed when it failed reports `partial_write`, `credential_error` or
  `annotation_unavailable`, and never `validation_error`, `corrupt_metadata`, `not_found` or `conflict`,
  as `update_artifact` states.
- When descriptors repeat an `artifact_id`, every one after the first fails, so one call never applies
  two updates to one artifact.
- `if_match` is per entry. A conflict fails that entry alone.
- A descriptor without a `status` key keeps the stored lifecycle status, and one whose `status` is `None`
  removes it. The two are never treated alike.
- `artifact_concurrency` is bounded, clamped and reported as in `create_artifacts`.

**Preconditions**

- Each descriptor carries `artifact_id`, `title`, `description`, `content`, `visibility` and `revised`,
  and may carry `type`, `team`, `project`, `tier`, `status`, `tags`, `commit_refs`, `sources`,
  `relationships` and `if_match`, each as `update_artifact`'s parameter of the same name.
- The caller is responsible for its `artifact_concurrency` as in `create_artifacts`.

**Postconditions**

- Returns the same response shape as `create_artifacts`: `results`, positionally aligned, with
  `written`, `artifact_id` and `sections_indexed` on a successful entry, `error` and `message` on a failed
  one, `failure_logged` on the terms `update_artifact` states, and `concurrency_warning` only when the
  value was out of range.
- The batch is not transactional. Successful entries stay updated when others fail.
