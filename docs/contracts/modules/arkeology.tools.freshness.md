---
type: Contract
id: arkeology.tools.freshness
title: arkeology.tools.freshness
description: The check_synthesis_freshness MCP tool — audits each synthesis source by source against the baseline recorded for it, reports stale, archived, missing and unchecked sources and syntheses with no source. It changes and deletes nothing.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p5-t22-synthesis-freshness-check.md
    title: T22 — Synthesis Freshness Check Tool
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p3-t16-synthesise-artifacts.md
    title: T16 — Synthesise Artifacts Tool
    last_modified: 2026-11-09T12:01:40Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/architecture-decisions/adr-2026-05-29-aws-backend-selection.md
    title: AWS S3 + S3 Vectors + Bedrock as the Storage and Embedding Backend
    last_modified: 2026-12-16T09:40:02Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p1-t3-aws-client-layer.md
    title: T3 — AWS Client Layer
    last_modified: 2026-12-16T09:42:42Z
  - resource: .docs/reviews/architecture-review-2026-11-10-arkeology.md
    title: "Architecture review — Arkeology (whole design record)"
    last_modified: 2026-11-10T11:21:17Z
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
  - resource: docs/specs/p15-t79-provenance.md
    title: "T79 — Provenance: generated / revised; Drop date, author_role, timestamp"
    last_modified: 2026-12-22T14:46:52Z
  - resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and the In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t86-per-source-freshness.md
    title: "T86 — Per-Source Freshness"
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
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T22:42:24Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T22:44:03Z
---

# arkeology.tools.freshness

## Scope

The synthesis-integrity audit. A synthesis is a derived artifact whose value decays as its sources change;
this tool compares each source with the baseline recorded when the synthesis cited it and reports the decay.
It is a report only: what to do about a finding is the caller's decision, taken with other tools.

## Symbols

### check_synthesis_freshness

```python
async def check_synthesis_freshness(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `validation_error` — a call supplies the removed `confirm` argument; the message names `delete_artifact`.
- `credential_error` — an AWS call raised `CredentialError`, at the enumeration, at an annotation read or at the
  source lookup.
- `annotation_unavailable` — reading a synthesis's annotations failed because the annotation store is
  unavailable or access to it is denied.
- `internal_error` — any otherwise unhandled exception, any other failed or ambiguous annotation read included.

**Invariants**

- **The tool is strictly read-only.** It writes and deletes nothing, whatever it finds. A synthesis with no
  source, a stale one and one with a missing source are all left exactly as they are.
- `malformed` holds the syntheses whose links were read successfully and hold no `sources` entry. Every
  writer of a synthesis requires at least one source, so such a synthesis was stored before that rule or
  has lost its links annotation; the tool does not try to tell which. A synthesis whose only sources point
  outside Arkeology is not malformed. A deleted source leaves its entry in place and is reported as
  missing, never as malformed.
- The audit covers own-namespace artifacts whose stored `type` is exactly `Synthesis` and whose `archived`
  is `false`. An archived synthesis is not audited, consistent with the referrer check of
  `delete_artifact` and `archive_artifact`: archiving marks an artifact as out of use, and auditing it
  would report problems the operator has already set aside. Lifecycle `status` plays no part in the
  selection. A synthesis with several vectors is audited once.
- **A synthesis's sources are read from its links annotation**, their only store. A read of
  its links that fails or is ambiguous fails the whole call; it is never taken for an absent annotation.
- **A synthesis that cannot be audited is skipped and counted, never fatal.** One unreadable record must not
  withhold the whole audit.
  - Malformed: its vector metadata has no usable `artifact_id`, or its links payload does not decode.
  - Deleted: its object is found gone when an annotation is read.
- **Every source entry is judged on its own.** An entry is resolved to the full key its `resource` names, by
  the one link-target resolver in `_scope.py` and never against the synthesis that cites it. An entry that
  resolves to no key (a URL, an unresolved path, any other non-Arkeology resource) is not looked up, not
  reported and not counted against `all_fresh`. Any other entry is decided in this order:
  1. The source has no indexed vector, or the cross-namespace gate denies it: **missing**, and nothing else
     is decided for it.
  2. The source's `archived` is the boolean `true`: **archived**, independently of the time verdict below.
  3. Exactly one time verdict, the first that applies:
     - the entry has no `last_modified`: **unchecked**, reason `no_baseline`;
     - the entry's `last_modified` does not parse to a time with a UTC offset, or the source's provenance is
       unreadable: **unchecked**, reason `unreadable_timestamp`;
     - the source's effective time is strictly later than `last_modified`: **stale**;
     - otherwise fresh, which is not reported. Equal is fresh, because a baseline the server filled in is a
       copy of the source's time.
- **The effective time of a source is its `revised.at`, or its `generated.at` when it was never revised.**
  An unreadable `revised` never falls back to `generated`, which could hide a stale source. Times are
  compared as parsed instants, never as text, and a time without an offset is unreadable, never assumed to
  be UTC.
- **Revising the synthesis never hides a change to a source.** The synthesis's own provenance and
  `last_edited_ulid` are compared with nothing. Only a new baseline on the entry clears a stale verdict,
  and the audit never writes one: the caller updates the synthesis.
- A source's lifecycle `status`, and any `relationships`, are never read. A deprecated source is not
  reported for being deprecated.
- An unchecked or stale verdict affects only its own entry. The synthesis's other entries are still judged,
  and the synthesis is still counted in `total_checked`.
- **The gate runs before anything about a source is used.** A foreign source is readable only at
  `tier == 3` and `visibility == "shared"`; an absent or unparseable value denies rather than raising. A
  denied source is reported in `missing_sources` and nowhere else, **indistinguishable from an absent one**,
  even when its entry has no usable baseline. That collapse is deliberate: a separate "inaccessible"
  category would disclose that a foreign tier-2 or hidden artifact exists, so none may be added. A foreign
  source the gate admits is judged like an own-namespace one. A denied source is not a skip and is never
  counted.
- **Sources are looked up by key.** All distinct sources of
  every audited synthesis are resolved together from each one's `#0` vector, by `GetVectors`, up to 100 per
  call. No S3 object or annotation is read for a source. A foreign source whose team has not migrated its
  store to numbered keys has no `#0` and is missing.
- The call's one whole-index scan is its enumeration of the syntheses it audits, so the number of scans
  does not grow with how many sources or syntheses there are.
- Timestamps of a source or an entry are never logged or returned. A caller that wants them reads the
  artifact.

**Postconditions**

- Returns `stale`, `archived_sources`, `missing_sources`, `unchecked_sources`, `malformed`,
  `total_checked` and `all_fresh`. All seven keys are present on every
  successful call, the early return when no synthesis exists included, so a caller may read any of them
  without a membership test.
- Each of the four source reports holds one entry per synthesis with something to report:
  - `stale`: `{"artifact_id", "stale_sources": [key, ...]}`;
  - `archived_sources`: `{"artifact_id", "archived_sources": [key, ...]}`;
  - `missing_sources`: `{"artifact_id", "missing_sources": [key, ...]}`;
  - `unchecked_sources`: `{"artifact_id", "unchecked_sources": [{"artifact_id": key, "reason": reason}, ...]}`,
    with `reason` either `no_baseline` or `unreadable_timestamp`.
- A source is identified by its resolved full key, which `read_artifact` takes as it is, never by the stored
  `resource`. Within one synthesis's list each key, or each key and reason, appears once, in stored order.
- One source may be in `archived_sources` and also in `stale` or `unchecked_sources`. A source in
  `missing_sources` is in no other report through that key.
- An `unchecked_sources` entry with reason `no_baseline` is cleared by updating the synthesis with the entry
  supplied again. `add_artifact_links` cannot do it, because it keeps the entry already stored.
- `skipped_malformed_count` and `skipped_deleted_count` are **conditional** keys, each present only when
  non-zero, and counts rather than lists of ids. A skipped synthesis does not count towards `total_checked`,
  which counts the syntheses actually audited.
- `skipped_malformed_count` names a different condition from `malformed`. `malformed` lists, by id, the
  syntheses that were read successfully and hold no source. The count is of syntheses the audit could not
  read. A caller repairs a listed synthesis by linking its sources with `add_artifact_links`, or removes it
  with `delete_artifact`.
- `all_fresh` is `False` when any synthesis is reported as stale, or with an archived, missing or unchecked
  source, when `malformed` is non-empty, or when `skipped_malformed_count` is present: a run that could not
  judge part of its input has not established that everything is fresh. `skipped_deleted_count` does not
  affect it, because a deleted synthesis has nothing left to be stale.
