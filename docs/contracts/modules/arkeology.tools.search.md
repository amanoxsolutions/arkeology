---
type: Contract
id: arkeology.tools.search
title: arkeology.tools.search
description: The search_artifacts MCP tool — embeds a natural-language query and returns the most semantically similar artifacts in the in-force default view, subject to the cross-namespace gate, with explicit transparency flags when the result set was limited by something other than the true match count.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p2-t8-search-artifacts.md
    title: T8 — Search Artifacts Tool
    last_modified: 2026-11-10T06:08:45Z
  - resource: docs/specs/p12-t54-search-age-transparency.md
    title: Surface artifact last-edited age in search results (Option A)
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/specs/p10-t41-rename-feature-tags-to-tags.md
    title: "T41: Rename feature_tags → tags"
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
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

# arkeology.tools.search

## Scope

The semantic recall boundary: the primary way an agent finds artifacts it cannot name. Its default is the
in-force view. Its transparency flags are part of the contract: a caller must be able to distinguish
"nothing matched" from "the loop gave up".

## Symbols

### search_artifacts

```python
async def search_artifacts(
    *,
    settings: Settings,
    s3: S3ClientInterface | None = None,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
    query: str,
    top_k: int | None = None,
    type: str | None = None,
    tags: list[str] | None = None,
    team: str | None = None,
    project: str | None = None,
    tier: int | None = None,
    archived: bool | Literal["all"] = False,
    status: str | None = None,
    exclude_drafts: bool = False,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `validation_error` — returned when:
  - `top_k` is not positive, or `tier` is neither 2 nor 3;
  - `archived` is neither a boolean nor `"all"`; the message names the value. `None` is refused, never
    read as "all". Through MCP the input schema refuses such a value first, with an argument error that
    is not this structured one;
  - `status` is a value other than `"all"`, `draft`, `stable` or `deprecated`, letter case included. The
    message names the accepted values and `archived`. The input schema accepts any string, so this check
    is the one an MCP caller meets;
  - `exclude_drafts` is true with `status="draft"`, a combination that could only match nothing.

  A view input is refused before any embedding or vector call. A `type` is never refused.
- `credential_error` — an AWS call raised `CredentialError`, at the embed call or inside the shared
  `_search_helper.run_search_loop` re-fetch loop.
- `internal_error` — any otherwise unhandled exception.

**Invariants**

- `top_k` omitted uses the configured default. `top_k` above the 100 ceiling is **clamped, not
  rejected**, and the response says so via `clamped` and `effective_top_k`.
- **The default is the in-force view**: not archived and not `deprecated`. An artifact in `draft`, or with
  no lifecycle status, is in force. `archived`, `status` and `exclude_drafts` have the meaning, the clauses
  and the shared helper `list_artifacts` states, so one view selects the same artifacts in both tools:
  - `archived` takes `False`, `True` or `"all"`;
  - `status` omitted or `None` applies the in-force lifecycle rule, `"all"` drops it, and `draft`,
    `stable` or `deprecated` matches exactly;
  - `exclude_drafts` also leaves drafts out;
  - `"all"` is recognised before a value is validated;
  - full lineage is `archived="all"` with `status="all"`.
- The view depends only on the artifact's own `status` and `archived`. A `supersedes` relationship on
  another artifact never excludes anything, and no annotation is read.
- **The cross-namespace gate applies to every candidate, under every view.** Own-namespace results pass no
  gate; foreign ones are restricted to `tier == 3` and `visibility == "shared"`. An absent or unparseable
  value denies; the gate never raises over a stored value. The namespace filter is its own conjunct and is
  never altered by a view.
- `type` is matched exactly and case-sensitively, and never checked against a list. A type no artifact
  carries gives zero results, not an error.
- **A malformed candidate is skipped, never fatal, and counted.** One unreadable record must not withhold
  every readable one beside it. A candidate is malformed when its vector metadata has no usable
  `artifact_id`, a `tier` that will not coerce, an `archived` that is not a boolean, a `status` present
  and not one of the three values, or provenance that is missing or unreadable. No value is defaulted.
- Under `archived=False` or `True`, a vector whose `archived` is missing or not a boolean matches nothing
  and is not counted. Only `archived="all"` meets it.
- A candidate the gate denied is **not** a skip and is never counted. Counting it would disclose that a
  foreign artifact exists, which is the disclosure the gate exists to prevent.
- Own-namespace and foreign results are merged and **re-ranked together**, so a caller never sees
  namespace-ordered output masquerading as relevance-ordered.
- Multiple section vectors for one artifact collapse to a single result. The response is per artifact,
  never per section.
- `score` is `1.0 - cosine_distance`, i.e. cosine similarity in `[-1, 1]` where `1.0` is most similar. It
  is **not** a distance. The conversion is applied before results are returned; a caller must not negate
  it or re-interpret it.
- The re-fetch loop stops early when a full iteration yields no new artifact ids, and stops at the
  configured maximum iterations, returning whatever it has rather than erroring.
- The loop's shared implementation lives in `_search_helper.run_search_loop` and is used by this tool and
  `synthesise_artifacts` alike. The loop is fixed there, never patched per tool.

**Preconditions**

- `query` is a natural-language string; it is embedded, so an empty query is not meaningful.
- `bedrock` and `vectors` are required. `s3` is optional because this tool returns metadata and scores,
  not content.

**Postconditions**

- Returns `{"artifacts": [...]}`. Every entry carries `artifact_id`, `type`, `team`, `project`, `tier`,
  `archived`, `status`, `title`, `visibility`, `tags`, `description`, `generated`, `revised`,
  `last_edited_ulid`, `last_edited_at` and `score`. `archived` is a boolean; `status` is `null` when the
  artifact has no lifecycle status; `generated` is `{"by", "at"}` and `revised` the same or `null`, each
  value as stored.
- No entry carries content, `sources`, `relationships`, a revision history or a verification. They are
  `read_artifact`'s to return.
- `last_edited_ulid` is the raw token, `null` when absent, and `last_edited_at` the ISO 8601 time it
  encodes, `null` when the token is absent or will not parse. A malformed token is logged and returned
  raw, never an error and never a reason to drop the result. Neither changes ranking or which results are
  returned. `last_edited_at` is when the store last wrote the content, so for an imported document it is
  the import time: how recent the content is, is `revised.at`, or `generated.at` when `revised` is `null`.
- Zero matches returns `{"artifacts": [], "zero_results": True}`, an explicit signal and not an ambiguous
  empty list. `skipped_malformed_count` accompanies it when it applies, alongside
  `index_corruption_detected`: a zero result reached because every candidate was unreadable is precisely
  the case a caller must not mistake for "no such artifact exists".
- `fetch_exhausted: True` is included when the loop's own fetch budget, rather than the true number of
  matches, limited the count below `top_k`. More matches may exist.
- `index_corruption_detected: True` is included when the loop stopped because a vector result was missing
  its `distance` field. Whatever results were already collected are still returned; this is a soft signal,
  never a hard error.
- `skipped_malformed_count` is included **only when non-zero**, so its presence is itself the signal that
  the index holds records this call could not read. It is a count, not a list of ids: the identifier is
  often the very field that is missing, and an id list is the one place a denied foreign artifact could be
  named. A skipped candidate does not count towards the returned artifact total.
- These flags are the only way a caller can tell a short result set apart from an exhaustive one. Dropping
  any of them silently converts "incomplete" into "complete".
