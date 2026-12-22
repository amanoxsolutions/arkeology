---
type: Contract
id: arkeology.tools.propose_commit_links
title: arkeology.tools.propose_commit_links
description: The propose_commit_links MCP tool — read-only discovery of own-namespace artifacts linked to no commit, optionally bounded to those written at or after a cursor an earlier proposal returned, deciding eligibility from each artifact's durable S3 object annotation and returning the cursor for the next proposal, minted before the scan.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p10-t37-propose-commit-links.md
    title: T37 — propose_commit_links Tool
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p10-t35-filter-range-operators.md
    title: T35 — Filter Range Operators ($gte / $lte)
    last_modified: 2026-11-15T20:19:59Z
  - resource: docs/specs/p12-t58-commit-refs-cap-references-removal.md
    title: T58 — commit_refs Vector-Metadata Cap (20) + references Vector-Metadata Removal + propose_commit_links Multi-Section Fix
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t95-snippet-slimming.md
    title: "T95 — Snippet Slimming: Behaviour Stays in the Project, Mechanics Move to the Server"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and the In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3.artifact.md
    title: s3.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T17:00:50Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.propose_commit_links

## Scope

The discovery half of the commit-linking pair: it proposes, `add_artifact_links` writes. Keeping the
read and write halves separate is what lets an agent surface candidates for approval without any
risk of mutation. The commit reference belongs to the write half alone: which artifacts are unlinked does
not depend on it.

## Symbols

### propose_commit_links

```python
async def propose_commit_links(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    since_ulid: str | None = None,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`, and never a cursor or a
partial `proposed`.

- `validation_error` — nothing was read and no cursor was minted. Returned when:
  - `since_ulid` is supplied and is not the canonical text of a ULID: 26 upper-case Crockford base32
    characters, the first of them `0` to `7`. The message names `since_ulid`. A timestamp, a lower-case
    ULID and the empty string are refused;
  - the tool call passes `commit_sha`. The message says that the parameter was removed and names
    `add_artifact_links`, whose `commit_refs` takes the commit reference. The server refuses it before
    dispatch.
- `credential_error` — a `CredentialError` from any store read aborts the whole call, including a
  per-candidate annotation read.
- `annotation_unavailable` — a candidate's annotation read failed because the annotation store is
  unavailable or access to it is denied. Startup check 8 proves availability before the server accepts a
  request, so at runtime this means post-setup IAM drift.
- `corrupt_metadata` — a candidate's stored `commit_refs` is present and cannot be decoded. The message
  names it and never carries the payload.
- `internal_error` — any otherwise unhandled exception, a throttled per-candidate read and a
  not-found the client could not classify included.

**Invariants**

- **Strictly read-only.** No write to S3, to annotations, or to the vector index, under any
  argument combination. The tool has no confirmation gate because it needs none.
- Own namespace only. A foreign artifact is never proposed, whatever its tier or visibility.
- No view applies: an artifact's archive marker and lifecycle `status` play no part in eligibility.
- Eligibility — whether `commit_refs` is empty — is decided from the artifact's `commit_refs`
  annotation, its sole source of truth, **not** from vector metadata. The vector copy is a capped,
  derived filter index and is never read back as the link's state.
- The `commit_refs` annotation is the only one read, so an unreadable `links` never affects a proposal.
- Per-candidate annotation reads are issued **concurrently**, not one sequential call per candidate.
- A failure on any candidate's annotation read aborts the call rather than degrading that candidate
  to "not yet linked". A degraded candidate would be indistinguishable from a genuinely unlinked one,
  and a commit link, once added, is never removed.
- **A candidate whose object is gone is dropped silently.** A read answering that the candidate's
  S3 object no longer exists (`ObjectNotFoundError`) is not a failed read but a definitive answer:
  the candidate is left out of `proposed`, the call still succeeds, and nothing counts or names the
  drop. A deleted artifact cannot be linked to a commit, and a count would name no action the
  caller of a read-only proposal could take. Only `ObjectNotFoundError` is treated so; a
  not-found the client could not classify fails the call (`s3-annotations.artifact` § Not-Found
  Semantics).
- **The bound is inclusive and applied in process.** With `since_ulid`, only an artifact whose
  `last_edited_ulid` is at or after it is a candidate. The bound runs after the vectors are fetched and
  before any annotation read, so no annotation is read for an artifact outside it. It is never placed in
  a filter expression handed to the vectors client, because the index rejects a range on a string
  (`s3vectors.artifact` § Compatibility Guarantees).
- An accepted `since_ulid` is used as supplied. A malformed one is refused, never normalised: compared as
  text it would give an empty proposal with no error, and a caller that then adopted the new cursor would
  lose every unlinked artifact below it.
- `since_ulid` is optional. When absent, all unlinked own-namespace artifacts are proposed regardless of
  age: absence means "no lower bound", never "none". An artifact with no `last_edited_ulid` is proposed
  only then; every bound excludes it.
- **The cursor is minted once, before the first read of the index.** An artifact written after the call
  began therefore carries a `last_edited_ulid` at or after the cursor, and a proposal bounded by the
  cursor finds it unless it has been linked by then. One written while the scan runs can appear in this
  proposal and in the next, which is correct until it is linked.
- **Three limits of the cursor are accepted, and none is detected:**
  - ULIDs are minted from each server's host clock, so a host whose clock runs behind can write an
    artifact that sorts below a cursor another host minted;
  - a write already running when the proposal starts can carry a `last_edited_ulid` below the cursor and
    reach the index only after the scan;
  - a proposed artifact the caller leaves unlinked falls below the cursor, unless it was written at or
    after it.

  A proposal with no `since_ulid` finds all of them.
- The server keeps no cursor between calls. The caller holds the one it was given.

**Preconditions**

- `since_ulid`, when supplied, is a `next_since_ulid` that an earlier proposal returned.
- A caller adopts a returned cursor as its next `since_ulid` only once the link call for the artifacts it
  confirmed returned no `error`, or at once when it has nothing to link. A caller whose link call failed
  keeps its previous cursor, and the same proposal can then be asked again.

**Postconditions**

- On success, returns `{"proposed": [...], "next_since_ulid": str}` and nothing else. `next_since_ulid` is
  a ULID in canonical text, and is returned whether or not anything is proposed.
- Each entry of `proposed` carries `artifact_id`, `title`, `type`, `last_edited_ulid` and
  `last_edited_at`, the ISO 8601 time derived from that ULID. The last two are `null` for an artifact with
  no `last_edited_ulid`. An entry does not say who wrote the artifact.
- One entry per distinct artifact, never per section vector. No match gives an empty `proposed`, not an
  error.
- `proposed` is not capped. Without a bound it can hold every unlinked artifact in the namespace,
  imported documents and other writers' work included.
- The call has no side effect that would change its own answer: repeated with the same `since_ulid` over an
  unchanged store, it proposes the same artifacts. Only the cursor differs.
