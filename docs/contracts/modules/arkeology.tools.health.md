---
type: Contract
id: arkeology.tools.health
title: arkeology.tools.health
description: The health_check MCP tool — independent per-component connectivity probes for S3, S3 Vectors, Bedrock, the write prefix, the annotation store, and every read prefix, reported as a structured status map that never raises.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p3-t14-health-check.md
    title: T14 — Health Check Tool
    last_modified: 2026-11-09T12:01:40Z
  - resource: docs/specs/p1-t5-startup-validation-sequence.md
    title: T5 — Startup Validation Sequence
    last_modified: 2026-12-16T09:40:02Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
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

# arkeology.tools.health

## Scope

The diagnostic boundary. Its value depends entirely on being able to report a broken component
without itself breaking, so "never raises, and one failure never hides another" is the whole
contract.

## Symbols

### health_check

```python
async def health_check(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
) -> dict[str, Any]: ...
```

**Errors**

Never raises, and never returns a top-level `error` for a component failure — a failing component is
reported *inside* its own entry. Only a failure of the tool itself yields `internal_error`.

**Invariants**
- Every probe runs off the event loop via `asyncio.to_thread`, matching every other tool's
  handling of blocking boto3 calls. Running them inline blocked the loop for the duration of
  the slowest probe, which is the opposite of what a health check should cost.

- Every probe is **independent**. A failing S3 probe must not prevent the Bedrock probe from running
  or being reported. A tool that short-circuited on first failure would hide exactly the correlated
  outage it exists to diagnose.
- Every exception is caught and mapped to a component-level entry. No probe exception escapes.
- A `CredentialError` is distinguished from other failures by a `"cause": "credential_error"` field,
  because credential expiry is the single most common cause and is remediated differently from a
  genuine service or configuration fault.
- `health_check` never writes an artifact, a vector, or an annotation. The write-prefix probe is
  the sole exception to read-only operation: it performs a real PutObject → GetObject →
  DeleteObject cycle on a probe key under the write prefix, because write permission cannot be
  verified without exercising it. The key is **unique per invocation** — a fixed probe marker
  with a ULID appended, the pattern startup validation already uses — because two concurrent
  calls sharing one key would race: one call's delete lands between the other's put and get, and
  the loser reports `write_prefix` in `error` on a deployment whose write permissions are fine.
  The key stays excluded from `reconcile_index`'s orphan scan, which matches the probe marker as
  a **prefix** of the key's final path segment rather than comparing a whole key, so any
  per-invocation suffix is covered. A `finally` block re-attempts the delete if the cycle fails
  part-way, so a failed probe leaves no durable object. An operator granting the health-check
  principal read-only S3 permissions will see `write_prefix` permanently in `error`.

**Preconditions**

- All four clients are required. Passing a client through is what makes the probe meaningful — a
  probe of an unconfigured component would report health it cannot observe.

**Postconditions**

- Returns a dict keyed by `"s3"`, `"vectors"`, `"bedrock"`, `"write_prefix"`, `"annotations"`,
  one `"read_prefix:{prefix}"` entry per configured read prefix, and — only when a text model is
  configured — `"bedrock_text_model"`.
- Each value is `{"status": "ok"}` or `{"status": "error", "message": str}`, the latter optionally
  carrying `"cause"`.
- The key set reflects **configured** components, so a deployment with no read prefixes yields no
  `read_prefix:` keys — their absence means "none configured", not "not checked".
- `"annotations"` is the exception to that rule: it is probed **unconditionally**, where
  `"bedrock_text_model"` appears only when a text model is configured. Annotations are the sole
  durable home of `commit_refs`, `sources`, `relationships`, the revision history and the recorded
  verifications on every deployment, so there is no configuration under which the probe is
  inapplicable — an absent `"annotations"` key means the tool itself failed, never that nothing
  needed checking.
