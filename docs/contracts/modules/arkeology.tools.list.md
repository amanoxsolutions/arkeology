---
type: Contract
id: arkeology.tools.list
title: arkeology.tools.list
description: The list_artifacts MCP tool — metadata-only listings from the vector index under the in-force default view, with metadata filtering and cross-namespace gate enforcement, plus, only when the caller asks, links or revision history read from each artifact's S3 object annotations.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p3-t10-list-artifacts.md
    title: T10 — List Artifacts Tool
    last_modified: 2026-11-15T18:56:17Z
  - resource: docs/specs/p10-t41-rename-feature-tags-to-tags.md
    title: "T41: Rename feature_tags → tags"
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/specs/p12-t58-commit-refs-cap-references-removal.md
    title: T58 — commit_refs Vector-Metadata Cap (20) + references Vector-Metadata Removal + propose_commit_links Multi-Section Fix
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p12-t59-remove-references-filter-param.md
    title: T59 — Remove the references= Filter Parameter from list_artifacts
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/specs/p10-t36-commit-refs-metadata-fields.md
    title: T36 — commit_refs and last_edited_ulid Metadata Fields
  - resource: docs/specs/p12-t46-references-field.md
    title: T46 — references First-Class Field on Artifact + write/read/list Surfacing + Filter
  - resource: docs/planning-artifacts/requirements.md
    title: Arkeology — Requirements
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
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
  - resource: docs/specs/p15-t85-link-gate-withheld.md
    title: "T85 — Cross-Namespace Gate on sources and relationships, with the {withheld: n} Marker"
    last_modified: 2026-12-16T12:04:53Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T16:16:03Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.list

## Scope

The browse boundary: filtered, metadata-only enumeration with no embedding call and no content fetch.
Distinct from `search_artifacts`, which ranks by meaning. Its default is the in-force view, and its
default cost is one enumeration of the index, whatever the page holds.

## Symbols

### list_artifacts

```python
async def list_artifacts(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    type: str | None = None,
    tags: list[str] | None = None,
    commit_refs: list[str] | None = None,
    team: str | None = None,
    project: str | None = None,
    tier: int | None = None,
    archived: bool | Literal["all"] = False,
    status: str | None = None,
    exclude_drafts: bool = False,
    include_links: bool = False,
    include_revision_history: bool = False,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `validation_error` — nothing was read. Returned when:
  - `tier` is neither 2 nor 3;
  - `archived` is neither a boolean nor `"all"`; the message names the value. `None` is refused, never
    read as "all". Through MCP the input schema refuses such a value first, with an argument error that
    is not this structured one;
  - `status` is a value other than `"all"`, `draft`, `stable` or `deprecated`, letter case included. The
    message names the accepted values and `archived`. The input schema accepts any string, so this check
    is the one an MCP caller meets;
  - `exclude_drafts` is true with `status="draft"`, a combination that could only match nothing.

  A `type` is never refused.
- `credential_error` — an AWS call raised `CredentialError`, at the index read, an annotation read or the
  redaction lookup.
- `annotation_unavailable` — an annotation read failed because the annotation store is unavailable or
  access to it is denied. Only a call with `include_links` or `include_revision_history` reads an
  annotation, so only such a call can return it.
- `internal_error` — any otherwise unhandled exception, any other failed or ambiguous annotation read and
  a failed redaction lookup included.

**Invariants**

- Metadata-only. No Bedrock call is made, and no object body is fetched.
- **The view is three independent inputs, each controlling exactly one clause.** The default is the
  in-force view: not archived and not `deprecated`. An artifact in `draft`, or with no lifecycle status,
  is in force.
  - `archived`: `False` adds `archived $eq false`, `True` adds `archived $eq true`, `"all"` adds nothing.
  - `status` with `exclude_drafts`:

    | `status` | `exclude_drafts` | Lifecycle clause |
    |---|---|---|
    | omitted or `None` | false | `{"$or": [{"status": {"$exists": false}}, {"status": {"$nin": ["deprecated"]}}]}` |
    | omitted or `None` | true | the same, with `$nin: ["deprecated", "draft"]` |
    | `"all"` | false | none |
    | `"all"` | true | the same, with `$nin: ["draft"]` |
    | `draft`, `stable` or `deprecated` | false, or true except with `draft` | `{"status": {"$eq": <value>}}` |

  - Full lineage is `archived="all"` with `status="all"`. Either one alone widens only its own clause.
  - `"all"` is recognised before a value is validated.
  - `None` does not select the artifacts without a status: it is the same as leaving `status` out. The
    missing key is admitted through `$exists`, never by relying on what `$nin` does with it.
- The view depends only on the artifact's own `status` and `archived`. A `supersedes` relationship on
  another artifact never excludes anything, and no annotation or other artifact is read to decide it.
- The view clauses come from the one helper `search_artifacts` and `synthesise_artifacts` use, so the
  three tools cannot disagree about a view.
- **The cross-namespace gate applies to every candidate, under every view.** Own-namespace artifacts are
  always listable; a foreign one only at `tier == 3` and `visibility == "shared"`. An absent or
  unparseable value denies; the gate never raises over a stored value. The namespace filter is its own
  conjunct and is never altered, so `"all"` widens a view and never the access.
- `type` is matched exactly and case-sensitively, and never checked against a list. A type no artifact
  carries gives an empty listing, not an error.
- `tags` matches individual elements; every tag given must match.
- **The `commit_refs` filter searches a bounded window.** It is a server-side match on the index copy,
  which holds only an artifact's most recent 20 references, and every reference given must match. An
  artifact linked to 25 commits is not returned for its five oldest, although `read_artifact`, and this
  tool with `include_links=True`, show them. The filter behaves the same whatever `include_links` is. A
  caller that needs an exhaustive commit lookup reads candidates and matches `commit_refs` itself.
- There is no filter on `sources` or `relationships`.
- **Links and history are returned only on request.** Without its option, a key is absent from every
  entry, never `[]`, so a value that was not fetched is never mistaken for an empty one.
  - `include_links=True` gives every entry `commit_refs`, `sources` and `relationships`.
  - `include_revision_history=True` gives every entry `revision_history`.
  - The two are independent. With neither, the call makes no S3 request of any kind and no redaction
    lookup: its one enumeration of the index is the whole cost.
  - Each value comes from the artifact's annotations, their only authority, and never from the section
    vector that happened to be returned. It is `[]` when the artifact has none. The reads are bounded in
    concurrency.
- **A foreign artifact's `sources` and `relationships` are redacted** by the rule `read_artifact` states
  for its fields: an entry whose target this reader could not read is removed whole, and a list that lost
  entries ends with one `{"withheld": n}`. Own-namespace entries are returned as stored. The targets of
  the whole page are checked in one batched lookup, which reads each foreign target's `#0` vector by key,
  up to 100 per `GetVectors` call. No error falls back to unredacted links, and a withheld target is never
  logged.
- **A malformed candidate is skipped, never fatal, and counted.** One unreadable record must not withhold
  every readable one on the page. A candidate is malformed when its vector metadata has no usable
  `artifact_id`, a `tier` that will not coerce, an `archived` that is not a boolean, a `status` present
  and not one of the three values, or provenance that is missing or unreadable; or when an annotation the
  call asked for is present and does not decode. No value is defaulted.
- A candidate the gate denied is not a skip and is never counted: the count would disclose that a foreign
  artifact exists.
- **A filter can leave a malformed artifact out before anything counts it.** Under `archived=False` or
  `True`, a vector whose `archived` is missing or not a boolean matches nothing. Only `archived="all"`
  meets it and counts it.
- **An artifact whose object an annotation read finds gone is omitted and counted; a failed or ambiguous
  annotation read fails the whole listing.** An `ObjectNotFoundError` answers definitively that the
  artifact no longer exists. A transient failure, a permission denial or an unclassified not-found
  establishes nothing, so none may become an artifact listed with empty links or history. The page is
  recoverable by asking again.
- With neither option, a gone object is not detected: the artifact is listed from its vector metadata
  until `reconcile_index` prunes its vectors, and a `read_artifact` of it returns `not_found`.
- The call enumerates the index **exactly once**, whatever the page size. No per-artifact scan is made.

**Preconditions**

- Filter values are well-formed for their field.
- A caller that wants archived or deprecated artifacts asks for them.

**Postconditions**

- Returns `{"artifacts": [...]}`: metadata per artifact, never `content`. One entry per artifact, however
  many section vectors it has.
- Every entry carries `artifact_id`, `type`, `team`, `project`, `tier`, `archived`, `status`, `title`,
  `visibility`, `tags`, `description`, `generated`, `revised` and `last_edited_ulid`. `archived` is a
  boolean; `status` is `null` when the artifact has no lifecycle status; `generated` is `{"by", "at"}` and
  `revised` the same or `null`, each value as stored.
- No entry carries verifications or a flag computed from them.
- `skipped_malformed_count` is included **only when non-zero**, so its presence is itself the signal that
  the page omits records this call could not read. It is a count, not a list of ids: the identifier is
  often the very field that is missing, and an id list is the one place a denied foreign artifact could
  be named.
- `skipped_deleted_count` is included on the same terms, counting the artifacts omitted because their
  object was gone. Only a call with `include_links` or `include_revision_history` can carry it. An artifact
  is counted once, whichever of its reads found it gone.
- The two counts are never merged. A gone object is ordinary churn that `reconcile_index` prunes; a
  malformed record is corrupt stored data that wants investigation, and a shared number would hide it.
- `artifacts` is unconditional, and these two are the only conditional keys.
