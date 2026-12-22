---
type: Contract
id: arkeology.tools.read
title: arkeology.tools.read
description: The read_artifact MCP tool — fetches one artifact's content, metadata, provenance, links, revision history and verifications by its full key, applying the cross-namespace gate before any content is fetched and withholding from a foreign reader every link to an artifact it could not read.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p2-t9-read-artifact.md
    title: T9 — Read Artifact Tool
    last_modified: 2026-11-10T06:08:45Z
  - resource: docs/specs/p12-t46-references-field.md
    title: T46 — references First-Class Field on Artifact + write/read/list Surfacing + Filter
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/specs/p12-t55-metadata-validation.md
    title: T55 — Write-Path Metadata Size + Charset Validation
    last_modified: 2026-11-15T20:35:38Z
  - resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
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
  - resource: docs/specs/p15-t85-link-gate-withheld.md
    title: "T85 — Cross-Namespace Gate on sources and relationships, with the {withheld: n} Marker"
    last_modified: 2026-12-16T12:04:53Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3.artifact.md
    title: s3.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T21:27:35Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.read

## Scope

The single-artifact read boundary: one artifact's content, metadata, links, history and verifications, by
its full key. It enforces the cross-namespace access gate on a direct fetch and withholds from a foreign
reader every link to an artifact that reader could not read, so its gate and redaction behaviour is a
security contract, not a convenience.

## Symbols

### read_artifact

```python
async def read_artifact(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface | None = None,
    bedrock: BedrockClientInterface | None = None,
    artifact_id: str,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `validation_error` — `artifact_id` contains no `/`, the empty string included. The message names
  `artifact_id` and says that a full key `<namespace>/<id>.<ext>` is required. Returned before the
  namespace test, the gate and any S3 or vector call.
- `access_denied` — `artifact_id` is a full key in no namespace this server may read, or the artifact
  exists in a foreign namespace and fails the tier and visibility gate.
- `not_found` — the artifact does not exist in a readable namespace. Also returned when the object is
  found to be gone part-way through the read: an `ObjectNotFoundError` from an annotation read means it
  was deleted after the metadata fetch. That race reports absence, never empty values. An unclassified
  not-found establishes no absence and is `internal_error`.
- `corrupt_metadata` — a stored value was read and cannot be interpreted. The message names it. Returned
  for:
  - an object-metadata field: `tier`, `archived` (absent included), `generated` (absent included),
    `revised` or `status`. The message carries the raw value only for an own-namespace reader;
  - an annotation: `commit_refs`, `links`, `revision_history` or `verified`. The message gives the
    reason and never the payload, to any reader;
  - on a foreign read only, a link block of the content's frontmatter that cannot be redacted, named
    `frontmatter sources` or `frontmatter relationships`. The block is never echoed.
- `credential_error` — an AWS call raised `CredentialError`, at the metadata fetch, the content fetch, an
  annotation read or the redaction lookup.
- `annotation_unavailable` — an annotation read failed because the annotation store is unavailable or
  access to it is denied. Startup validation proves the store available before the server accepts a
  request, so at runtime this means permission drift after setup.
- `internal_error` — any otherwise unhandled exception, a failed redaction lookup included.

**Invariants**

- **A bare id is a malformed argument, not a gate decision.** It is never answered `access_denied` and
  never looked up in the reader's own namespace, so a bare id that would match an own-namespace artifact
  once the prefix is added is refused as well.
- **The gate runs before anything but the object metadata is fetched.** A denied read never fetches the
  content or an annotation.
- Namespace membership is tested as `artifact_id.startswith(scope + "/")`, never a bare
  `startswith(scope)`.
- A foreign artifact is readable only when its stored `tier` is 3 **and** its `visibility` is `"shared"`.
  An absent or unparseable `tier` or `visibility` is not an affirmative reading and denies; the gate never
  raises over a stored value. A denial is deliberately distinguishable from `not_found`, so a caller can
  tell why retrieval failed. Existence in a foreign namespace is therefore observable; nothing else about
  the artifact is.
- **The gate's verdict pre-empts the corruption report.** A foreign artifact whose `tier` is absent or
  unparseable returns `access_denied`, never `corrupt_metadata`, which would disclose the stored state of
  an artifact the gate has just withheld.
- **No in-force view applies.** An archived, deprecated or draft artifact is read like any other.
- **An uninterpretable stored value fails the read, and is never defaulted.** This tool returns one
  artifact and has nothing to skip. `archived` is never derived from `status`, provenance never from a
  clock or another field, and an undecodable annotation is never an empty list. `internal_error` is
  equally excluded: the cause is known and nameable.
- **An own-namespace read returns everything as stored**: `sources` and `relationships` unfiltered, the
  content byte for byte, no marker, no frontmatter parse and no vector-index call of any kind.
- **A foreign read is redacted, in the fields and in the content's frontmatter alike.** Both go through
  the one redaction in `_reference_filter.py`:
  - every `relationships` entry is checked on the target it resolves to, and an entry without `namespace`
    resolves into the artifact's own namespace, never the reader's. A `sources` entry is checked when its
    `resource`, ignoring surrounding whitespace and letter case, begins with `arkeology:`. Every other
    source is returned unchanged;
  - a checked entry is kept only when its target is in the reader's own namespace, or is foreign and
    passes the gate above. Every other one is withheld: a target that does not exist or has no indexed
    vector, one that resolves to no key, and a malformed frontmatter entry, a forged `withheld` entry
    included;
  - an entry is withheld whole, a relationship's `namespace` included. The kept entries stay in stored
    order;
  - a list that lost entries ends with exactly one `{"withheld": n}`, whose only key is the count. A list
    that lost none carries no marker, and no path omits a marker that is due;
  - `n` counts entries, not distinct targets, separately for each list and separately for the field and
    the frontmatter.
- **The frontmatter is redacted by deleting lines, never by writing it out again.** Every top-level
  `sources` and `relationships` block is parsed on its own, a duplicated key included. A block that loses
  nothing stays byte-identical. A block-style block that loses entries loses exactly their lines and gains
  `- withheld: n` as its last item. A null or empty block is left
  as it is. A block that does not parse, or is neither null nor a list, or that must lose entries and is not
  block-style, fails the read. Content that does not open with a closed `---`
  frontmatter is returned unchanged, and the body is never redacted.
- **Redaction fails closed.** With no vector client, every target outside the reader's own namespace is
  withheld. No error falls back to unredacted fields or content.
- Foreign targets are checked in one batched lookup per call, covering the field and the frontmatter. It
  reads each target's `#0` vector by key, up to 100 targets per `GetVectors` call, and never scans the
  index or queries it by filter.
- A withheld entry's target, namespace, resource, title or timestamp is never logged. The count may be.
- The read writes nothing: no object, annotation or vector.
- A title sourced from object metadata is the decoded value, so it never disagrees with the title
  `search_artifacts` returns for the same artifact.

**Preconditions**

- `artifact_id` is the full key, with its namespace prefix and file extension, as every tool returns it.
  A key with no `/` is refused.

**Postconditions**

- On success, returns `artifact_id`, `content`, `type`, `team`, `project`, `tier`, `archived`, `status`,
  `title`, `visibility`, `tags`, `description`, `generated`, `revised`, `commit_refs`, `sources`,
  `relationships`, `revision_history`, `verified`, `unverified_since_revised` and `last_edited_ulid`.
  Every key is always present.
- `archived` is a boolean. `status` is the stored lifecycle status, or `null` when there is none.
- `generated` is `{"by", "at"}` and `revised` is the same or `null`, each value exactly as stored.
- `commit_refs`, `sources`, `relationships`, `revision_history` and `verified` come from the artifact's
  annotations, their only authority, each `[]` when there is none. `commit_refs` is the complete list, not
  the capped copy the index filters on.
- `unverified_since_revised` is `true` only when `verified` is non-empty, `revised` is present, and the
  latest `verified` time, meaning the maximum over all entries and not the last entry, is strictly earlier
  than `revised.at`, compared as parsed instants. It is `false` in every other case, and `generated.at` is
  never used in its place. It is advisory: it changes no other returned field.
- A reader the gate admits receives `revision_history`, `verified` and `unverified_since_revised` like an
  own-namespace reader.
- For a foreign reader, the returned content differs from the stored content only inside the link blocks
  that lost entries.
- Denial reveals nothing beyond the error code: no title, metadata, content, link, history or
  verification.
