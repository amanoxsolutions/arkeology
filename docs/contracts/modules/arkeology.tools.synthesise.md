---
type: Contract
id: arkeology.tools.synthesise
title: arkeology.tools.synthesise
description: The synthesise_artifacts MCP tool — combines semantic search with S3 content retrieval to return full content for the top-k matching artifacts in one call, redacting foreign content's frontmatter links, assembling source material only.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p3-t16-synthesise-artifacts.md
    title: T16 — Synthesise Artifacts Tool
    last_modified: 2026-11-09T12:01:40Z
  - resource: docs/specs/p2-t8-search-artifacts.md
    title: T8 — Search Artifacts Tool
    last_modified: 2026-11-10T06:08:45Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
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
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.synthesise

## Scope

The bulk-recall boundary: one call that returns enough full content for a caller to synthesise across
artifacts. The synthesis itself is explicitly **not** this tool's job: it assembles source material and
stops. It returns foreign content, so it carries the same redaction as a single read.

## Symbols

### synthesise_artifacts

```python
async def synthesise_artifacts(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
    query: str,
    top_k: int = 10,
    type: str | None = None,
    tags: list[str] | None = None,
    team: str | None = None,
    project: str | None = None,
    archived: bool | Literal["all"] = False,
    status: str | None = None,
    exclude_drafts: bool = False,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `validation_error` — `top_k` is not positive, or `archived`, `status` or the pair
  `exclude_drafts=True` with `status="draft"` is refused on the terms `search_artifacts` states. A view
  input is refused before any embedding or vector call. A `type` is never refused.
- `credential_error` — an AWS call raised `CredentialError`, at the embed call, inside the shared
  `_search_helper.run_search_loop` re-fetch loop, at a content fetch or at a redaction lookup.
- `internal_error` — any otherwise unhandled exception, a failed redaction lookup included.

**Invariants**

- This tool performs **no** synthesis, summarisation, or model inference over the retrieved content. It
  retrieves and returns.
- **The default is the in-force view, and `archived`, `status` and `exclude_drafts` widen or narrow it**
  exactly as in `search_artifacts`, through the same helper. Full lineage is `archived="all"` with
  `status="all"`.
- The same cross-namespace gate as `search_artifacts` applies, under every view: own-namespace
  unrestricted, foreign restricted to `tier == 3` and `visibility == "shared"`. An absent or unparseable
  value denies; the gate never raises over a stored value.
- `type` is matched exactly and case-sensitively, and never checked against a list.
- **A malformed candidate is skipped, never fatal**, on the same terms as `search_artifacts`: same causes,
  same shared helpers, same reported key. A candidate the gate denied is not a skip and is never counted.
- **A foreign result's content is redacted** by the rule `read_artifact` states for a foreign read's
  frontmatter: in each `sources` and `relationships` block, an entry whose target this reader could not
  read is removed whole and `- withheld: n` ends the block. Every other byte is as stored, and an
  own-namespace result's content is returned byte for byte with no lookup.
  - A foreign result whose block cannot be redacted is **skipped and counted** under
    `skipped_malformed_count`, never returned unredacted.
  - The lookup reads each foreign target's `#0` vector by key, up to 100 per `GetVectors` call. At most one
    batched lookup is made per foreign result, and none for a result that names no foreign target.
  - A withheld entry's target is never logged.
- The re-fetch loop is the shared `_search_helper.run_search_loop`, identical to `search_artifacts`. Fixes
  belong in that helper, never here.
- Content is fetched from S3 **per result, inside the budget loop**, deliberately not batched ahead of it.
  The running byte total decides whether the next candidate is fetched at all, so a batch fetch would
  retrieve content the budget then discards. The serial shape is what makes the budget a bound on work
  done rather than only on the response size.
- **The budget measures the content returned**, so a foreign result is redacted before it is measured.
- `score` follows the same `1.0 - cosine_distance` convention as `search_artifacts`.

**Preconditions**

- `query` is a natural-language string.
- All four clients are required. Unlike in `search_artifacts`, `s3` is mandatory because content retrieval
  is the point.

**Postconditions**

- Returns `{"artifacts": [...]}` where each entry carries every key a `search_artifacts` entry carries,
  `score` and `last_edited_at` included, **plus** `content`. The metadata comes from the same shared
  helper, so the two tools cannot report different fields for the same artifact. No entry carries
  `sources`, `relationships`, a revision history or a verification as a field.
- `fetch_exhausted: True` is included when the re-fetch loop ran out of candidates before filling `top_k`,
  under the same key and with the same meaning as in `search_artifacts`. Omitting it would silently
  convert an incomplete result set into one indistinguishable from an exhaustive one.
- `index_corruption_detected: True` is included when the loop stopped because a vector result was missing
  its `distance` field. Whatever was already collected is still returned, never a hard error.
- `zero_results: True` is returned, alongside an empty `artifacts` list, when the search loop found no
  candidate at all. On that path `artifacts` and `zero_results` (plus `index_corruption_detected` and
  `skipped_malformed_count`, when they apply) are the only keys present. `skipped_malformed_count` is on
  that short list deliberately: a zero result reached because every candidate was unreadable is precisely
  the case a caller must not mistake for "no such artifact exists". No clamp or budget key appears,
  because no assembly ran, and `fetch_exhausted` is **not** reported either: the zero-result return is a
  deliberate short-circuit taken before the full response is assembled.
- `clamped: True` and `effective_top_k` are included together, and only when the supplied `top_k` was
  above the ceiling of 100. `effective_top_k` is the value actually used.
- `truncated: True` and `included` are included together, and only when the response-byte budget stopped
  assembly before every candidate was added. `included` is the number of artifacts returned. The
  highest-ranked candidates are the ones kept, and a single first result that exceeds the budget alone is
  still returned rather than dropped, so `truncated` accompanies a non-empty `artifacts` list, never an
  empty one.
- `skipped_count` is included only when at least one candidate's S3 content read failed and that candidate
  was dropped from the response. A skip is not an error and never aborts the call, so without this key a
  caller cannot tell a short result set from a partially unreadable one.
- `skipped_malformed_count` is included only when non-zero. It counts candidates dropped because their
  stored metadata could not be read into a result, and foreign results whose frontmatter could not be
  redacted. The repair differs: `reconcile_index` rebuilds corrupt index metadata, while an unredactable
  block is corrected in the content by the namespace that owns it.
- `skipped_count` and `skipped_malformed_count` are deliberately two counters, because a failed content
  read is a transient or permissions problem and neither repair above addresses it. A candidate is counted
  in at most one: malformed metadata is found before the content is fetched, and an unredactable block only
  in content that was fetched successfully.
- Every key in this section except `artifacts` is **conditional**, absent rather than falsy when it does
  not apply. A caller must test for presence, not truth.
- Result count may be below `top_k` without that meaning fewer matches exist.
