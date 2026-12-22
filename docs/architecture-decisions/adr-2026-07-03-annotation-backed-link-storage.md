---
type: ADR
id: adr-2026-07-03-annotation-backed-link-storage
title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
description: "Records the coupled decisions that move the durable store for the mutable link fields (commit_refs and the new references) from vector-metadata-only to S3 object annotations, dual-written with vector metadata, generalize link_commit into link_metadata, make reconcile lossless, preserve links across overwrite, and handle annotation availability without a hard startup gate. Supersedes only the vector-only commit_refs storage decision of the 2026-06-16 ADR."
tags: []
status: stable
okf_version: "0.2"
sources:
  - resource: docs/brainstorming/brainstorming-2026-07-01-artifact-cross-referencing.md
    title: Artifact Cross-Referencing (Migration and Ongoing Writes)
    last_modified: 2026-07-02T00:00:00Z
  - resource: docs/planning-artifacts/requirements.md
    title: Arkeology — Requirements
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/planning-artifacts/plan.md
    title: Plan Arkeology
  - resource: docs/architecture-decisions/adr-2026-05-29-tier-based-access-control.md
    title: Tier-Based Cross-Namespace Access Control Model
    last_modified: 2026-09-25T00:00:00Z
  - resource: docs/specs/p12-t45-s3-annotation-client.md
    title: T45 — S3 Object Annotation Client Support + moto Self-Mock Extension
  - resource: docs/specs/p1-t5-startup-validation-sequence.md
    title: T5 — Startup Validation Sequence
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
relationships:
  - to: adr-2026-06-16-artifact-commit-traceability
    type: supersedes
generated:
  by: "axians-architect/claude-opus-4.8"
  at: 2026-07-03T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-5"
  at: 2026-11-15T19:56:23Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
---

# Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)

## Description

Arkeology is growing a first-class `references` field (an artifact pointing to other artifacts by
resolved identifier) alongside the existing `commit_refs` field (an artifact pointing to the git
commits it describes). Both are *mutable, accreting link data*: appended to after the artifact is
first written, deduplicated, and never re-embedded. The 2026-06-16 ADR (ADR-009) stored
`commit_refs` in vector metadata only, which caused `reconcile_index` to silently drop all
backfilled commit links whenever an artifact was re-indexed — a documented V1 limitation.

This ADR records the coupled decisions that close that gap and generalize it to `references`:
the durable copy of both mutable link fields moves to **S3 object annotations**, dual-written with
vector metadata; `link_commit` generalizes into a single `link_metadata` primitive; `reconcile_index`
rebuilds both fields from annotations (resolving the old limitation); overwriting writes read-forward
and re-apply link data; and annotation availability is handled as a feature-level concern, not a hard
server-startup gate. These decisions were taken with the operator in the 2026-07-01 / 2026-07-02
brainstorming session (decisions D11–D15, resolution of OQ2) and correspond to requirements.md
FR-51 through FR-58 and the revisions to FR-32, FR-17, and FR-28.

## Status

Accepted

This ADR supersedes **only** the "vector-only `commit_refs` storage (V1)" decision of ADR-009
(`adr-2026-06-16-artifact-commit-traceability.md`) and its reconcile consequence. The two other
decisions recorded in ADR-009 remain **in force and unchanged**:

- **ULID `last_edited_ulid`** as the write-time timestamp for session-scoped discovery — unaffected;
  the annotation write path is explicitly designed not to disturb `last_edited_ulid`.
- **The agent-driven AGENTS.md post-commit protocol (Path 2)** as the linking trigger — unaffected;
  it now invokes `link_metadata` instead of `link_commit`, but the trigger mechanism itself is
  unchanged.

## Context

Two forces converged to reopen the V1 storage decision:

1. **`references` needs a durable home too.** The cross-referencing work (see the
   2026-07-01 brainstorming) promotes `references: list[str]` to a first-class `Artifact` field,
   dual-stored exactly like `source_artifacts` (FR-51). It is populated at write time (migration or
   ordinary writes) and backfilled after the fact. Deciding where its durable copy lives forced a
   re-examination of where `commit_refs` lives, since both are the same *kind* of field.

2. **The V1 vector-only limitation is real and now avoidable.** ADR-009 accepted that
   `reconcile_index` drops `commit_refs`, with a future mitigation noted (also write S3 object
   metadata). Grounding during the brainstorming revealed the fix is smaller than the ADR-009
   mitigation assumed: `reconcile_index._reindex_artifact` **already** rebuilds `commit_refs` from
   the S3 side and re-adds it to vector metadata; it returns empty today only because `link_commit`
   never writes `commit_refs` to the S3 object at all. The fix therefore belongs on the **write
   side** (make a durable S3-side copy authoritative), not in reconcile — which needs zero change
   for `commit_refs` and only a small addition for `references`.

The operator then raised the storage-*type* question: S3 offers three custom-metadata mechanisms,
and the choice materially changes the design. Research against primary AWS documentation plus
boto3/moto feasibility checks (2026-07-02) established the constraints:

- **User-defined metadata** (`x-amz-meta-*`) — 2 KB total cap, **immutable after upload**; the only
  way to change it is to copy or re-PUT the whole object. This is what the server uses today for
  identity metadata.
- **Object tags** — 10 max, 256-char values. Too small for accreting link lists. Rejected.
- **Object annotations** — a named payload up to 1 MiB, up to 1,000 per object, **mutable in place
  via `PutObjectAnnotation` without re-PUT and without changing the object's ETag**, durable on the
  object. This kills both V1 risks at once (the 2 KB ceiling and the full-body re-PUT / re-embed /
  `last_edited_ulid` disturbance) and matches the feature's intended purpose (data lineage, audit
  trails).

Annotations carry real, verified caveats that shaped the coupled decisions below: moto has no native
annotation support (must be self-mocked); overwriting an object wipes its annotations; annotations
cannot be set during `PutObject` (only after upload); they are unavailable in some regions and bucket
types; and they require IAM actions beyond core storage.

The `references` reverse-lookup for the delete/archive warning (D13 / FR-56) queries **vector
metadata**, where `references` is stored as `list[str]`; it is therefore independent of the S3
storage-type decision and is recorded here only for completeness. This ADR is about durable link
storage; it does not re-open the tier-based access-control model (ADR-007) — every gate remains
own-namespace only.

## Decision

The six decisions below are coupled: they only make sense together.

### 1. Annotation-backed durable storage for `commit_refs` and `references` (FR-54)

The durable copy of both mutable link fields is stored as an **S3 object annotation** — a named
payload, mutable in place via `PutObjectAnnotation`, ~1 MiB, ETag-stable, that does not disturb the
object body, its write-time timestamp, or its embeddings. The division of responsibility across the
three stores is:

| Store | Holds | Mutability |
|---|---|---|
| S3 user-defined object metadata | Immutable identity metadata (type, title, date, tier, visibility, …) | Immutable after upload |
| **S3 object annotations** | **`commit_refs`, `references` (durable copy)** | **Mutable in place** |
| S3 Vectors metadata | `commit_refs`, `references` as `list[str]` (for `$eq` list-membership filtering) + identity metadata | Rewritten on re-put |

This is a deliberate refinement of the intentional S3-vs-vector dual-encoding already documented in
AGENTS.md: immutable identity stays in user-defined metadata; mutable, accreting link data moves to
annotations; vector metadata keeps both fields as lists so filtering (FR-28, FR-51) is unchanged.

### 2. `link_metadata` generalizes `link_commit` (FR-53, supersedes FR-32)

`link_commit` becomes a single `link_metadata` primitive that backfills **both** `commit_refs` and
`references`. Its mechanism is unchanged in spirit — fetch current vectors + embeddings → merge and
deduplicate the supplied values → write back with the same embeddings, so there is **no Bedrock call,
no content mutation, and no change to `last_edited_ulid`** — but the write is now a **dual-write**:
the durable annotation copy is written **first**, vector metadata **second**. This ordering mirrors
`delete_artifact`'s recoverable-state reasoning: if the vector write fails, the durable side is
already correct and a later `reconcile_index` rebuilds vectors from it and self-heals. Merge-and-
deduplicate makes re-runs idempotent. The operation is own-namespace only; foreign-namespace identifiers are
skipped and counted, exactly as `link_commit` did. `propose_commit_links` (FR-31) is retained
unchanged.

### 3. `reconcile_index` rebuilds both fields from annotations (FR-17, FR-54 — resolves OQ2)

When re-indexing an artifact, `reconcile_index` restores both `commit_refs` and `references` into
rebuilt vector metadata by reading the object's **durable annotations** by name
(`GetObjectAnnotation`), not standard object metadata. Because these fields
are durably present on the object, a reconcile run no longer drops them. This directly resolves the
ADR-009 "reconcile drops commit links" limitation and OQ2.

### 4. Overwrite preservation for `commit_refs`; replace semantics for `references` (FR-55)

Overwriting an S3 object **clears its annotations**. Arkeology's only in-place re-PUT path is a tier-3
living-document update (tier 2 is overwritten only via the explicit opt-in replacement flag). On such
a write, `commit_refs` and `references` are treated differently, because they are not the same
*kind* of field:

- **`commit_refs`** is a durable, backfill-only audit trail with no frontmatter counterpart. On an
  overwriting write, the write path **reads forward** its existing value — the union of both durable
  stores (see the authority model in Consequences) — and **merges** it with any value supplied to
  this write, writing the merged result back to both stores. "Preserve" was chosen over "accept
  clearing" because the silent loss of an append-only link trail is precisely what Arkeology exists to
  prevent.
- **`references`** mirrors the artifact's frontmatter `references:` list — a claim about the
  artifact's *current* outbound links, not an audit trail. On an overwriting write, it is
  **replaced** outright: set to exactly the (resolved) list supplied with that call, with no
  read-forward and no merge against the prior stored value. A call supplying no `references`
  clears the field (operator-confirmed intended) — additions, removals, and swaps in the
  frontmatter are all mirrored one-for-one, and a stale or typo'd reference is shed by editing the
  frontmatter and rewriting; no separate removal primitive is needed on `link_metadata` or
  elsewhere.

Both fields' durable copies still live in the same S3 object annotation mechanism (decision 1) and
are still guarded by the optimistic-concurrency compare-and-swap cycle (decision 6) — only the value
each write computes before handing it to that unchanged mechanism differs per field. `link_metadata`
(decision 2) remains the post-hoc, accretive backfill primitive for **both** fields regardless of
this split: a `references` value it adds to a tier 3 artifact is not durable against a *later*
overwriting write whose supplied `references` does not also carry that value, because that write
replaces the field outright — a natural consequence of `references` being a claim about current
state, not a defect.

### 5. Annotation availability / IAM is not a hard startup gate (FR-57)

Annotations back **only** the `commit_refs` / `references` feature — the core content, vector, and
embedding store operates fully without them. Refusing to boot the whole memory server over an
annotation problem would be disproportionate. Therefore availability and IAM are handled at two
levels instead of a startup gate:

- **One-time setup check** — the `setting-up-arkeology` installation skill (FR-24) probes annotation
  availability and IAM permission alongside its existing resource-reachability checks, giving the
  operator a friendly early failure with remediation guidance.
- **Graceful runtime handling** — annotation-unavailable / `AccessDenied` errors in `link_metadata`
  and the write path are handled gracefully (structured, actionable errors, never a raw exception) to
  cover post-setup drift (an IAM edit, a bucket or region change) that a one-time check cannot catch.

The three IAM actions the deployment policy must grant (verified 2026-07-02 from the CLI operation
help) are:

- `s3:PutObjectAnnotation`
- `s3:GetObjectAnnotation`
- `s3:DeleteObjectAnnotation`

Annotations are **unavailable** in the UAE and Bahrain regions and on **directory buckets** — the
bucket type the **S3 Express One Zone** storage class uses, so these are one category, not two — and
on **Outposts** buckets. These are documented in the README, not enforced at startup.

### 6. Optimistic concurrency (ETag compare-and-swap) for durable read-modify-write cycles

Every read-modify-write cycle on an artifact's durable link-field state — `write.py`'s overwrite
read-forward (decision 4), `link_metadata`'s fetch-merge-reput (decision 2), and
`archive_artifact`'s status re-PUT + link re-apply (which mirrors the same read-forward/re-apply
pattern for its own status-changing re-PUT) — is guarded by ETag-based optimistic concurrency
control, so that a link-field writer racing an object-body write on the same artifact cannot
silently drop that write's contribution: whichever call's read happens first would otherwise compute
a merge against a state the other caller has since changed, and an unconditional write would clobber
the newer state with a stale merge. The guard's boundary — what it does *not* serialise — is stated
in the accepted residual at the end of this decision.

The object's current ETag is captured on read (`head_object`); the subsequent `PutObject` is
conditional (`IfMatch=ETag₀`), so a concurrent writer that already changed the object between the
read and this write is detected as an HTTP 412 `PreconditionFailed` rather than silently
overwritten. The annotation writes that follow a successful conditional `PutObject` use that
`PutObject`'s *new* ETag (`ETag₁`) as `ObjectIfMatch` on `PutObjectAnnotation` /
`DeleteObjectAnnotation`, so a concurrent object-changing operation landing between this call's own
`PutObject` and its annotation write is also detected. On a `412` from either conditional call, the
caller performs a bounded compare-and-swap retry — re-read (fresh ETag, fresh link-field state) →
re-merge this call's own supplied values into that fresh state → re-write conditionally again — for
roughly three attempts, after which it returns a structured error rather than retrying indefinitely
or silently dropping the write: `conflict` when nothing durable was written, or `partial_write` with
a failure-log entry when the final attempt's object PUT landed and only the trailing annotation write
kept conflicting. This applies to `write.py`'s overwrite path, `link_metadata`, and
`archive_artifact`'s status re-PUT — `link_metadata` has no object PUT of its own, so it only ever
returns `conflict`; a fresh (non-overwriting) `write_artifact`
call has nothing to race against and is unaffected (its `IfNoneMatch="*"` guard addresses a
different race — the create-collision guard).

**Vector writes stay unconditional — by design, not oversight.** No S3 Vectors CAS surface exists:
`PutVectors` has no conditional / If-Match parameter. This is acceptable because vector metadata is
the *derived, recoverable* copy — decision 3 already makes `reconcile_index` rebuild it from the
CAS-guarded annotations, so any transient vector-side inconsistency from two racing writers
self-heals on the next reconcile run. On a content-change path (an ordinary `write_artifact`
overwrite), the vector write for that call is already serialized behind its own object's successful
CAS — there is exactly one path to the vector write per successful conditional `PutObject`, so no
additional guard is needed there.

Research basis (verified 2026-07-06): AWS's "Building multi-writer applications on S3 using native
controls" guidance (If-Match/ETag optimistic locking, Scenario 3) and botocore 1.43.36, which
confirms both `PutObject.IfMatch` and `PutObjectAnnotation` / `DeleteObjectAnnotation`'s
`ObjectIfMatch` parameter exist as documented API surface; `S3VectorsClient.PutVectors` has no
equivalent parameter.

**Accepted residual: annotation-only writers to the same field are not serialised against each
other.** `ObjectIfMatch` guards the *object's* ETag, and decision 1 explicitly chose annotations
*because* they are ETag-stable — writing an annotation does not change the object's ETag. The cycle
therefore serialises annotation writers against **object-body writers**: any `put_object` changes the
ETag, so a stale `ObjectIfMatch` fails with 412 and the cycle retries. It does **not** serialise
**annotation-only writes against each other**: any two writers whose reads both post-date the most
recent object-body PUT both pass `ObjectIfMatch`, and the later annotation write replaces the earlier
one's value for that field — with no 412, no failure-log entry, and no second store to recover from.
This class is wider than two simultaneous `link_metadata` calls. It also includes a `link_metadata`
call racing the trailing annotation re-apply of a `write_artifact` overwrite or an `archive_artifact`
status re-PUT, whenever `link_metadata`'s read lands after that PUT: the PUT has already moved the
ETag, both writers hold the new one, and whichever annotation write lands second wins.
Different-field concurrent writers (one touching `commit_refs`, another touching `references`) remain
safe — they write to different annotations and never interfere. A second, annotation-level token is
not available to close this: verified 2026-09-06 against the installed botocore service model,
`PutObjectAnnotation` and `DeleteObjectAnnotation` accept only `ObjectIfMatch`, and although
`GetObjectAnnotation` returns an annotation `ETag`, no annotation operation accepts an
annotation-level precondition. The residual is deliberately **accepted, not further mitigated**: a
heavier mechanism (e.g. per-field versioning, a lock) is not justified against the server's current
low-concurrency deployment profile, so it is documented here rather than engineered away.

### Dual-write and reconcile flow

```mermaid
graph TD
    subgraph Write["link_metadata / write path"]
        M["merge + dedup\n(no re-embed)"]
        A["① PutObjectAnnotation\n(durable, authoritative)"]
        V["② put_vectors_batch\n(same embeddings + list metadata)"]
        M --> A --> V
    end

    subgraph Recover["reconcile_index (self-heal)"]
        R1["read annotations by name\nGetObjectAnnotation"]
        R2["rebuild vector metadata\ncommit_refs + references restored"]
        R1 --> R2
    end

    A -. "if ② fails, durable side is correct" .-> R1
```

## Alternatives Considered

### Durable storage type for the mutable link fields

| Option | Pros | Cons |
|--------|------|------|
| **Chosen** — S3 object annotations | Mutable in place, no full-body re-PUT, ETag-stable, does not disturb body / timestamp / embeddings; ~1 MiB (unbounded link growth); durable on the object so reconcile rebuilds from it; matches the feature's intended lineage/audit purpose | moto has no native support (must self-mock); overwrite wipes them; cannot be set during `PutObject`; region/bucket-type gaps; extra IAM actions |
| User-defined object metadata (`x-amz-meta-*`) | Already used for identity metadata; set atomically in `PutObject`; survives reconcile (reconcile already reads it) | 2 KB total cap (too small for accreting lists); **immutable** — every backfill requires a full `copy_object` / re-PUT, re-triggering re-embed concerns and disturbing `LastModified`; the exact partial-failure and race cost ADR-009 rejected |
| Object tags | Survive reconcile | 10 tags max, 256-char values — far too small for link lists. Rejected outright |
| Vector metadata only (the ADR-009 V1 choice) | Zero extra S3 op in linking; no partial-failure mode beyond the vector write; `read_artifact` already reads vector metadata | Lost on every `reconcile_index` re-index (the limitation being fixed here); no durable record of the link trail |

### Storage mechanism: dual-write vs vector-only

| Option | Pros | Cons |
|--------|------|------|
| **Chosen** — dual-write (durable annotation first, vector second) | `reconcile_index` becomes lossless (rebuilds from the durable side); a failed vector write self-heals on next reconcile; idempotent via merge-dedup; still no content mutation and no re-embed | One extra S3 operation per link; introduces a partial-failure window (mitigated by ordering + reconcile self-heal); depends on annotation availability |
| Vector-metadata-only (V1) | Simplest; no annotation dependency | Reconcile drops the fields — the exact limitation this ADR closes |

### One uniform mechanism for both fields vs a split

| Option | Pros | Cons |
|--------|------|------|
| **Chosen** — annotations for **both** `commit_refs` and `references` | One storage mechanism for two very similar fields; uniform reconcile and IAM story; less code and fewer test surfaces than a split (the write-time merge-vs-replace policy differs per field per decision 4, but the storage mechanism, dual-write ordering, and reconcile path do not) | Both fields inherit the annotation caveats (overwrite wipe, moto gap, availability) |
| Split — `references` → user-defined metadata, `commit_refs` → annotations | `references` is bounded and write-settable, so it could ride in identity metadata set atomically at `PutObject`, avoiding the overwrite-wipe for that field | Two divergent mechanisms for two near-identical fields (double the reconcile, overwrite, and test logic); `references` would still hit the 2 KB cap and immutability for backfill. **Operator explicitly rejected the split** ("let's not use 2 different mechanisms for 2 things very similar") |

### Extending annotations to `source_artifacts` (considered, rejected)

| Option | Pros | Cons |
|--------|------|------|
| **Chosen** — leave `source_artifacts` in user-defined object metadata | `source_artifacts` is **write-time-set** (supplied when a synthesis is written; re-supplied on every tier-3 overwrite), never backfilled post-hoc, and already survives reconcile because reconcile rebuilds it from S3 object metadata like `tags`. It has none of the mutability that motivates annotations | Two mechanisms coexist across reference-like fields (annotations for `commit_refs`/`references`; user-defined metadata for `source_artifacts`) |
| Move `source_artifacts` to annotations too, for one uniform store | Conceptual symmetry — every artifact-to-artifact reference list in one place | Adds the overwrite-wipe hazard (every synthesis re-write clears annotations → read-forward + re-apply) for **zero benefit**, since `source_artifacts` is re-supplied at write time and never appended after the fact; it is not reconcile-fragile today. Over-engineering |

The line is drawn by **mutability, not by whether a field is "a reference"**: annotations are for *post-hoc-mutable, accreting* link data (`commit_refs`, `references`); *write-time-set* lists (`source_artifacts`, `tags`) stay in user-defined metadata. This is orthogonal to the unified `referenced_by` warning (ADR-012 D13 / FR-56), which scans **vector metadata** (where `source_artifacts` and `references` are both `list[str]`) and is therefore independent of where each field's durable copy lives — the warning is uniform across reference-like fields regardless of storage.

### Availability / IAM placement

| Option | Pros | Cons |
|--------|------|------|
| **Chosen** — setup-skill probe + graceful runtime handling, **no** startup gate | Proportionate: annotations back only a feature, not the core store, so the server still boots and serves content/search when annotations are unavailable; catches both first-run misconfiguration and post-setup drift | Two places to maintain the check; a misconfigured deployment discovers the limit at feature-use time rather than boot time |
| Hard server-startup gate (a seventh startup check) | Fails fast and loudly; single enforcement point | Disproportionate — refuses to boot the entire memory server over a feature-only dependency; a region/bucket that cannot do annotations still runs the core product fine |

### Overwrite handling

| Option | Pros | Cons |
|--------|------|------|
| **Chosen** — read-forward and re-apply for `commit_refs`; replace-from-supplied-value for `references`, on overwriting writes | Preserves the append-only `commit_refs` trail across tier-3 living-document updates while keeping `references` an accurate, current mirror of the artifact's frontmatter; consistent with Arkeology's core purpose (never silently lose recalled context, and never claim a reference is current when it is not) | Adds a read-forward step to the `commit_refs` overwrite path; the two fields require separate write-time logic |
| Accept clearing on overwrite for both fields | Simplest write path | Silently drops accumulated `commit_refs` on the next content update — exactly the data loss Arkeology exists to prevent. Rejected for `commit_refs`; the chosen design does clear `references` on a write that omits it, but only as a deliberate mirror of the frontmatter (decision 4), not as unintentional loss |

### Accepted caveats (recorded, not mitigated away)

- **moto has no native annotation support.** The project testing convention mandates moto for S3
  operations. Annotations are self-mocked via a conftest extension, following the exact precedent of
  the `query_vectors` cosine-similarity patch already in `tests/unit/conftest.py`; integration tests
  exercise the real annotation API.
- **Overwrite wipes annotations.** Handled by decision 4 (read-forward), but it is a direct
  interaction with the tier-3 "updated in place" invariant and must be tested explicitly.
- **Deployment-agnostic regional tension.** Arkeology is deployment-agnostic, yet annotations are
  region/bucket-type dependent. Handled by decision 5 (documented constraint + graceful handling)
  rather than by narrowing the server's supported footprint.

## Consequences

- **Authority model: union-of-both stores for `commit_refs`; replace-on-write for `references`.** For
  `commit_refs`, the durable link state is the **union (order-preserving dedup) of the annotation copy
  and the vector-metadata copy**, applied on every read-forward AND on `reconcile_index` restore —
  neither store is sole authority and no path ever *reduces* this field. An annotation-unavailable
  deployment (graceful degrade) writes it to vector metadata only, and an annotations-only reconcile
  would otherwise drop it; a partial `link_metadata` dual-write (annotation newer than vector) would
  otherwise be clobbered by a vector-only read-forward. Under the union rule, `reconcile_index`
  restores `union(annotations, existing vector metadata)` and the write-path read-forward reads the
  union of both stores, so single-store loss self-heals rather than propagating — this is how OQ2
  (reconcile no longer drops link data) stays resolved. **`references` does not carry this same
  non-reducing guarantee**: `reconcile_index` and `link_metadata` still restore/backfill it as the
  union of both stores, so a value is never silently dropped by *those* two operations, but an
  ordinary overwriting write replaces it outright to match the artifact's current frontmatter
  (decision 4) — it is expected to shrink or clear when the frontmatter no longer lists a
  previously-stored value.
  **Residual accepted window:** a process crash *between* `put_object` (which clears annotations) and
  the subsequent `apply_link_annotations`, occurring before the vector write, can lose that single
  write's incremental `commit_refs` additions — there is no distributed transaction across the two AWS
  stores. This narrow mid-write-crash window is accepted and not further mitigated; it never affects
  already-persisted link data, which the union rule preserves for `commit_refs`.

- **A link-field writer racing an object-body write on the same artifact is detected, not silently
  merged past.** The compare-and-swap cycle (decision 6) means a `commit_refs`/`references` update
  whose read predates a concurrent `put_object` surfaces as a bounded retry-then-`conflict` error
  rather than a silent stale overwrite. The accepted residual — annotation-only writers to the same
  field of the same artifact are not serialised against each other, because annotation writes leave
  the object ETag unchanged and no annotation-level precondition exists in the S3 API — is documented
  in decision 6 and is not further mitigated.

- **`link_metadata` remains embedding-free and timestamp-neutral.** The dual-write adds an S3
  annotation operation but still makes zero Bedrock calls, does not mutate content, and does not shift
  `last_edited_ulid` — preserving the freshness signal `check_synthesis_freshness` depends on. This is
  verifiable by a Bedrock-client spy, as `link_commit` was.

- **No legacy re-link sweep needed (pre-launch).** In principle, `commit_refs` backfilled under the
  superseded vector-only `link_commit` would live only in vector metadata and need one-time re-linking
  through `link_metadata` so they land in annotations. In practice Arkeology has no live deployment
  with such data, so no sweep is planned; this would become relevant only if the annotation feature
  were adopted on a deployment that had already accumulated vector-only `commit_refs`.

- **The core store is unaffected by annotation availability.** Content (S3), search (S3 Vectors), and
  embeddings (Bedrock) all function when annotations are unavailable; only the `commit_refs` /
  `references` feature degrades, with structured errors and setup-time guidance.

- **Write path gains a per-field overwrite obligation.** Every in-place re-PUT (tier-3 living
  documents; tier-2 explicit replacement) must read-forward and re-apply `commit_refs` to both
  stores, and must replace `references` outright with the value supplied to that write. Both
  obligations, plus the compare-and-swap retry cycle (decision 6), are new invariants to uphold and
  test whenever the write path changes.

- **New IAM surface for deployments.** The deployment policy must grant the three annotation actions.
  Existing deployments that do not will see the feature degrade gracefully, not a boot failure.

- **Testing cost.** A moto annotation extension must be built and maintained alongside the existing
  `query_vectors` extension — including the `ObjectIfMatch` compare-and-swap check decision 6
  requires — and the overwrite-preservation, reconcile-from-annotation, and conflict-retry paths need
  dedicated coverage. This is the accepted price of the uniform-annotations choice.

- **ADR-009 is partially superseded, not retired.** Its ULID and AGENTS.md-protocol decisions stay in
  force; only the vector-only `commit_refs` storage decision and its reconcile consequence are
  replaced by this ADR.

## Revision — 2026-08-13

The Decision above (decision 1's table, and decision 2) described `commit_refs` and `references` as
dual-written to vector metadata (filterable copy) and annotations, uniformly.
[adr-2026-08-13-vector-metadata-budget-hardening-and-self-heal.md](adr-2026-08-13-vector-metadata-budget-hardening-and-self-heal.md)
changes this: `references` is now annotation-only — no vector-metadata copy exists at all, not merely a
capped one — the S3 object annotation is its sole durable store and read surface. `commit_refs` remains
dual-written, but its vector-metadata copy is now capped at the most-recent 20 entries (calibrated
against a real-AWS-measured rejection boundary); the annotation copy stays the complete, uncapped record
for both fields. See that ADR for the full rationale and the descoped `references`-filtering and
reverse-lookup consequences.

## Revision — 2026-09-05

Two changes, both made on the same day. The first supplies a trigger the ADR assumed existed; the
second reverses decision 5.

### The self-heal claim now has a trigger

Decision 2 and the storage-mechanism alternatives table state that a failed vector write "self-heals
on the next reconcile run". Nothing made that true. `reconcile_index` visits exactly two populations:
artifacts named by a failure-log entry, and S3 keys with **zero** vectors. `link_metadata` wrote no
failure-log entry, and an artifact whose annotation write succeeded but whose vector write failed
still has its (now stale) vectors — so it fell into neither and was never revisited. The two copies
stayed divergent indefinitely: invisible on a read, and silently wrong on every server-side filter of
the linked value.

`link_metadata` now appends a failure-log entry when a vector write fails after a successful
annotation write, recording the values it was applying, in the same reindex-kind shape the write and
archive paths already produce. That puts the artifact in the first population, so the existing replay
re-applies them and re-indexes from the annotation copy. Annotation-first ordering is unchanged; only
the missing trigger was supplied.

### Annotation availability becomes a hard startup gate — this reverses decision 5

Decision 5 made annotation availability "a feature-level concern, not a hard server-startup gate", and
the union-of-both-durable-stores read model existed to serve it: since a deployment might have no
annotations, every read of the link fields also consulted the vector copy in case it was the only one.

The cost was not understood at the time. The vector copy is not addressable by metadata — the index
API has no server-side filter for it — so "read this artifact's vector link fields" is *paginate the
entire index and match in memory*, *once per artifact*. A `list_artifacts` page of 200 artifacts
performed 200 full index scans; a single `read_artifact` performed one. What they returned was at most
the capped most-recent-20 `commit_refs`, and never any `references` — a strictly poorer copy of what
annotations already hold in full.

The operator decided that a supported region and bucket type, with the required permissions, is a
deployment requirement rather than something to degrade around. Requirements C-08 and FR-57 changed
from *Should — degrades gracefully* to *Must — verified before the server accepts any request*.

Consequences:

- Annotations are the **sole source of truth** for both link fields, on every path. The union read
  model is retired, and with it the per-artifact index scan.
- Vector `commit_refs` becomes a **derived filter index**: still written, never read back. Its only
  job is answering "which artifacts carry commit ref X". Its most-recent-20 cap is therefore a
  property of the index, not a limit on stored data.
- **An annotation read failure must raise rather than return empty.** This is the safety-critical
  half. Previously a transient failure degraded silently to empty and the union covered for it. With
  the union gone, an empty result on a read-modify-write path — reconcile rebuilding vector metadata,
  an overwriting write, or an archive restoring after the re-PUT that clears annotations — would be
  written back over good data. Removing the union without this would trade a performance problem for a
  data-loss one.

Decision 5's reasoning still holds for what it optimised: link storage is a narrower capability than
content, vectors and embeddings, and gating startup on it does cost availability. That trade is now
made deliberately the other way, with a deployment lacking annotation support treated as unsupported
rather than degraded.

## Revision — 2026-09-06

Two corrections, both to points this ADR left under-decided rather than decided wrongly. The first
supplies the missing half of decision 4's replace semantics; the second collapses a three-way split
the 2026-09-05 revision's structured-error rule permitted without intending to.

### `references` restored from a failure-log entry only while it has not been superseded

Decision 3 has `reconcile_index` restore both link fields from the durable annotations, and decision
4 makes `references` replace-on-write while `commit_refs` accretes. Neither said what happens when a
failure-log entry's recorded link-field copy is replayed *after* a successful overwriting write has
landed in between. The reconcile contract filled that gap on its own with a union of the entry's copy
and the artifact's current value — reasoning about additions only. Against decision 4 that is a
contradiction: the union resurrects exactly the `references` entries the later write deliberately
removed, and a caller who edits their frontmatter to drop a stale link can have it silently returned
by a repair run.

The rule, which requirements.md AC-68 now pins in both directions:

- A failure-log entry that carries a link-field copy also carries the artifact's `last_edited_ulid`
  as it stood when the failure was recorded.
- On replay, `references` is restored **only while that recorded ULID still equals the artifact's
  current one**. When it differs, a later successful write has already established what the field
  says; the entry's copy is discarded and the current annotation value stands.
- `commit_refs` continues to union unconditionally. It is an append-only audit trail on which removal
  is not a supported operation, so there is no later-write intent for a union to override.
- An entry with no recorded ULID unions, as before. An absent token is missing evidence of
  supersession, not evidence of it, and this store has no second copy to recover a wrongly discarded
  value from.

`last_edited_ulid` was chosen over the object's ETag as the token, which is worth recording because
the ETag is what decision 6's compare-and-swap already uses and is therefore the obvious candidate.
The two answer different questions. The ULID moves on exactly the operation whose `references`
semantics are replacement — a `write_artifact` write — and ADR-009's still-in-force decision (see
Status) deliberately leaves it untouched by a link backfill, an archive status flip, and a reconcile
re-index, none of which replace `references`. An ETag tracks bytes: an overwriting write that changes
only `references` and leaves the body byte-identical carries the same ETag, so it would miss
precisely the supersession being tested for; how an ETag is derived also varies with bucket
encryption, making the token's behaviour deployment-dependent. Compare-and-swap wants "did these
bytes change", which is the ETag's question; this rule wants "did a write happen", which is the
ULID's.

The same union-across-attempts reasoning had been applied inside `archive_artifact`'s
compare-and-swap loop, where the read-forward values accumulate across attempts so that an attempt's
own annotation-clearing re-PUT cannot be mistaken for the field being empty. That accumulation is
still right for its original purpose and is kept — but it is now bounded by the same token: a retry
that re-reads a *different* `last_edited_ulid` adopts the freshly read `references` outright rather
than accumulating into it, because a concurrent write landed and its value is authoritative.

### `AnnotationUnavailableError` surfaces as one code everywhere

The 2026-09-05 revision made annotation availability a hard startup gate and required a runtime
annotation failure to surface as a structured error rather than degrade. It did not say *which*
structured error, and three grew: `internal_error` from `read_artifact` / `list_artifacts` /
`propose_commit_links`, `annotation_unavailable` from `link_metadata`, and `partial_write` from
`write_artifact`. One condition — post-setup IAM drift on the annotation actions — with three names,
and the read-path contracts listing only `credential_error` and `internal_error`, so nothing on that
side pointed a reader at the condition at all.

The single code is **`annotation_unavailable`**, from every tool that can meet the condition. The
remedy for this condition is known and documented; `internal_error` says only "something
unexpected", discarding the very diagnosis the hard startup gate exists to make possible, and an
operator should not need to know which tool they happened to call to recognise a permissions
problem. The mapping
belongs in the shared tool-layer helper module `_errors.py`, which already owns the `CredentialError`
mapping — a mapping duplicated per tool is a mapping that drifts per tool, which is how the split
arose in the first place.

`write_artifact`'s `partial_write` was examined on the possibility that it means something
legitimately different, since it signals durable content with non-durable link fields rather than a
cause. It does mean something different — but it is not in competition, and the write path had
already settled the precedence. Its `CredentialError` branch returns `credential_error`, not
`partial_write`, *after* the object write has landed and *after* the failure-log entry is appended:
where a cause is diagnosable, the write path already reports the cause and leaves the durability
facts to the postcondition. Annotation unavailability is diagnosable on exactly those terms, so it
takes the same branch. `partial_write` keeps its meaning as the residual state where no cause is
separately diagnosable, and the "object durable, failure-log entry appended, artifact unsearchable
until reconciled" guarantee is restated as holding across all three codes rather than as a property
of `partial_write` alone. Nothing about what is durable changes; only what the caller is told about
why.

## Revision — 2026-09-25 (accepted 2026-10-13)

> **Accepted.** Adopted by ADR-017 (accepted 2026-10-13). This ADR's Decision above is
> superseded by the revision below.

[The OKF v0.2 adoption ADR](adr-2026-09-25-okf-v02-adoption.md) proposes changing what the annotations
hold:

- **The link payload becomes structured.** The comma-joined `references` annotation is replaced by
  one structured annotation holding `sources` and `relationships` as distinct lists; the
  comma-joined encoding remains for `commit_refs` only, which is otherwise unchanged in both
  stores.
- **The rejected "extending annotations to `source_artifacts`" alternative is reversed.** Its
  successor, `sources`, lives in the structured annotation, and the `source_artifacts`
  vector-metadata copy is deleted. This follows this ADR's own line — annotations hold post-hoc
  mutable link data — since `sources` can now be backfilled and carries a per-entry `last_modified`
  baseline that lives nowhere else.
- **Two further annotations, each on its own**: revision history (one `{by, at}` per content write)
  and `verified` (one `{by, at}` per verification). They are kept apart from the link annotation
  because each mutates on a different schedule. Decision 6's compare-and-swap guards all of them,
  since it is the object's ETag.
- **Decision 4's replace semantics now apply to `sources` and `relationships`**, and the 2026-09-06
  failure-log supersession rule applies to them exactly as it did to `references`. Every re-PUT —
  update, archive, and the new lifecycle change — must carry forward every annotation, not only
  the link fields, together with `generated` in object metadata.
- **Decision 1's identity metadata changes**: `date` and `author_role` leave; `archived`, OKF
  `status`, `generated` and `revised` join. `link_metadata` is renamed `add_artifact_links`, and
  `add_artifact_verification` appends to the `verified` annotation.

Annotations stay the sole source of truth, and a failed annotation read still raises rather than
returning empty — a rule that now also governs the synthesis delete/archive warning, which decides
on what the `sources` annotation says.

## Revision — 2026-11-15

The server uses three annotation operations — put, get and delete — and never lists an object's
annotations: every flow reads, writes and deletes an annotation by its fixed name.
`ListObjectAnnotations` and the IAM action `s3:ListObjectAnnotations` are removed, and the startup
annotation check round-trips the three. Decision 3's read, decision 5's IAM list, the flow diagram's
reconcile label and the "new IAM surface" consequence were changed in place to name three. Owners:
`p12-t45-s3-annotation-client` R7, `p1-t5-startup-validation-sequence` R11 and the
`s3-annotations.artifact` data contract.
