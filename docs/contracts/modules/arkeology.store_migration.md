---
type: Contract
id: arkeology.store_migration
title: arkeology.store_migration
description: The arkeology-migrate-store console command — reports, and with --apply performs, the one-time conversion of a deployment's own namespace from an earlier release's shape, with its flags, exit codes, JSON report, recovery journal and the invariants that make an interrupted run recoverable.
tags: []
status: stable
okf_version: "0.2"
sources:
  - resource: docs/specs/p15-t90-store-migration.md
    title: T90 — Store Migration Skill and Command
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t82-lifecycle-change.md
    title: T82 — Change Lifecycle status Without Re-Embedding
    last_modified: 2026-12-22T21:05:46Z
  - resource: docs/specs/p1-t5-startup-validation-sequence.md
    title: T5 — Startup Validation Sequence
    last_modified: 2026-12-16T09:40:02Z
  - resource: docs/contracts/data/s3.artifact.md
    title: s3.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T16:09:57Z
revised:
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T21:27:35Z
verified:
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.store_migration

## Scope

The operator-run boundary that brings the artifacts of one write prefix from an earlier release's shape to
the shape the data contracts define. It runs outside the MCP server, and its callers are the operator and
the `migrating-arkeology-store` skill. What a migrated object, annotation or vector looks like is the data
contracts' matter and is not repeated here.

## Symbols

### main

```python
# arkeology-migrate-store [--apply] [--journal PATH]
# exit codes: 0 clean | 1 a report with entries to act on | 2 could not proceed, no report
def main() -> None: ...
```

`main` is the entry point of the console command `arkeology-migrate-store`. It takes its input from the
command line and from the server's own settings (`.env` plus environment), and its result is the process
exit code and the report.

- With no flag it is a dry run: it reports and writes nothing.
- `--apply` performs the migration.
- `--journal PATH` names the recovery journal, read by both modes. The default is
  `.arkeology_store_migration.jsonl` in the working directory.

**Errors**

The process exit code:

- `0` — the report holds no entry that sets code 1. A dry run that found artifacts to migrate, or dangling
  vectors to delete, and nothing else exits 0. After `--apply` it also means the verification scan ran and
  found nothing left to migrate.
- `1` — the report was printed, and at least one of `cannot_migrate`, `failed`, `conflict`, `remaining`,
  `interrupted_without_journal` and `outside_write_prefix` is non-empty.
- `2` — the call could not proceed. A message is logged on stderr, no report is printed, and this
  call changed no artifact, no vector and no journal record. Returned when:
  - the settings or the command line are invalid;
  - the write prefix contains `*` or `?`, with or without `--apply`. The message names the character, and
    no scan and no write is made;
  - a line of the journal other than the last does not parse. The message names the journal and the line
    number and never prints any part of the line. No write to either store is made, a startup probe
    included;
  - with `--apply`, one of startup checks 1, 2, 4 and 8 failed. Check 2 proves the write fence, so an
    absent fence is reported here: its message names the statement to apply, and the check has deleted its
    probe;
  - a credential or AWS failure stopped the planning sweep, in either mode.

What `--apply` does when something fails after planning:

- **An artifact that cannot be migrated is reported, never guessed.** It is listed under `cannot_migrate`
  with its reason, nothing is written for it, and the run continues. The reasons are: no usable archive
  marker; no valid `date` while it lacks `generated_at`; a link entry that fails validation; an annotation
  that cannot be read; any carried annotation that cannot be
  parsed; migrated metadata over a
  budget; content that cannot be fetched; and more vectors to re-key than there are numbered keys.
- **Any other failure in one artifact before its object write**, in a re-key of vectors alone, or in the
  deletion of a dangling vector is listed under `failed`, and the run continues.
- **An object that keeps changing** between the read and the conditional object write is retried from a
  fresh read, at most `CAS_MAX_ATTEMPTS` times, then listed under `conflict`, and the run continues.
- **The run stops**, with the failure under `failed`, the report printed and exit code 1, on a credential
  failure, on a failed journal append, and on the failure of any step after an artifact's object write
  has landed, the restore of an interrupted artifact included. A stopped run makes no verification scan.
- **A credential or AWS failure that stops the verification scan itself** is listed under `failed`, with
  `verification_run` `false`, the run's report printed and exit code 1. The run's changes stand; only the
  check of them is missing.

**Invariants**

- **A dry run writes nothing**: no object, annotation, vector or probe, and no journal record. It
  therefore cannot prove the write fence.
- **`--apply` changes nothing before the fence is proved.** The journal is read, and the startup checks
  pass, before any artifact is touched. The command never reads, writes or applies a bucket policy.
- No Bedrock client is constructed and no embedding call is made. Embeddings, content bytes and
  `last_edited_ulid` are never changed.
- It calls no MCP tool, runs neither the full startup sequence nor the store-shape check, and neither
  reads nor changes the index mode. It never appends to the server's failure log.
- **Only the configured write prefix is written**, tested via `startswith(write_prefix + "/")`. A vector is
  the command's own only when its `scope` equals the write prefix and its key is under it. One whose
  `scope` matches and whose key does not is reported and never re-keyed or deleted. A lookup of another
  team's artifact passes the cross-namespace gate.
- Every object write carries the store-schema tag, the fence probe of check 2 excepted.
- **The object write wipes the object's annotations, so a `start` record is flushed to the journal before
  it.** The write is conditional on the ETag of the state read, and the restore on the ETag that write
  returned.
- **The migration carries the fixed carried set of `s3-annotations.artifact`**, plus the legacy
  `references`, which it converts and does not restore. An annotation outside the set is not carried, as on
  any server re-PUT.
- **At most one artifact is ever between its object write and its restore**, because a failure there stops
  the run.
- **The object's `revision_history`, not the journal, says whether a restore finished.** It is the last
  annotation written. On `--apply`, once the planning sweep has completed and before any other change, each
  artifact of this bucket and write prefix whose last record is `start` is settled by reading its object:
  - migrated, with no `revision_history`: the annotations are restored from the record, then `done` is
    recorded. The record's `unconverted_references` and `sources_without_baseline` are listed in this run's
    report. Its vectors are re-keyed as those of any migrated object;
  - migrated, with a `revision_history`: `done` is recorded and nothing else is written, because the
    record's values would overwrite live ones;
  - still in the earlier shape: nothing is done here, and the run migrates it as usual;
  - gone: `done` is recorded and the artifact is listed under `restore_object_gone`.
- **An object that looks migrated and holds no `revision_history`, with no record to finish it from, is
  never counted as migrated.** It is listed under `interrupted_without_journal`, and neither it nor its
  vectors are written.
- **Vectors are re-keyed by copy, then delete.** A crash leaves each vector at its earlier key, at its
  numbered key or at both, never at neither, and a resumed re-key deletes an earlier key whose copy exists
  without writing a second copy. An object that is already migrated gets only its vectors re-keyed, with
  no journal record.
- A dangling vector, one in the earlier shape whose object is gone, is deleted only after a fresh read
  confirms the object is gone.
- One sweep of the own namespace plans a run, and the verification makes one more. No scan and no filtered
  query is made per artifact.
- An artifact that is already migrated is not touched, so a later run never fills a baseline an earlier one
  left absent.

**The report** is one JSON document on stdout, and nothing else is written there. Progress, warnings and
failures are logged on stderr. The lists are always present, empty when there is nothing to list, except
where the table says otherwise. One artifact may appear in more than one list.

| Field | Mode | Holds |
|---|---|---|
| `nothing_to_change` | both | `true` exactly when `to_migrate`, `cannot_migrate`, `dangling_vectors`, `interrupted_without_journal` and `outside_write_prefix` are all empty |
| `already_migrated` | both | The number of artifacts found already migrated |
| `to_migrate` | both | One `{artifact_id, changes, vector_moves}` per artifact the run found to migrate. `changes` is a list of strings and `vector_moves` a list of `{from, to}` keys. An object whose restore the journal can finish is one of them, with the change `restore annotations from the journal`. `unconverted_references` is added when there are any: the legacy `references` elements that cannot become a relationship, exactly as stored |
| `cannot_migrate` | both | `{artifact_id, reason}` |
| `dangling_vectors` | both | The keys of the vectors in the earlier shape whose object is gone |
| `interrupted_without_journal` | both | `{artifact_id, source_artifacts, references}`: the legacy link values its vectors still carry |
| `outside_write_prefix` | both | The keys of the vectors whose `scope` is the write prefix and whose key is not under it |
| `sources_without_baseline` | both | `{artifact_id, source, reason}`: a citing artifact, the key of another team's source left without `last_modified`, and the reason `source's team not migrated` |
| `restore_object_gone` | both | The ids of the artifacts whose last journal record is `start` and whose object is gone |
| `write_fence` | dry run only | The bucket-policy statement for the configured bucket and write prefix, ready to add: `Sid` `ArkeologyStoreSchemaFence`, a `Deny` of `s3:PutObject` to every principal under `{write_prefix}/*`, unless the request carries the store-schema tag |
| `failed` | `--apply` only | `{artifact_id, step, cause}`. `artifact_id` is `null` when the failure belongs to no artifact |
| `conflict` | `--apply` only | The ids of the artifacts whose object kept changing |
| `remaining` | `--apply` only | `{artifacts, vectors}`: the ids and the vector keys the verification scan found still to migrate, one that appeared during the run included. Both are empty when `verification_run` is `false` |
| `verification_run` | `--apply` only | `true` when the verification scan completed; `false` when the run stopped before it or the scan itself failed |

- `unconverted_references`, `sources_without_baseline` and `restore_object_gone` never change the exit
  code. The first two are the only record of what they list, and a run that finishes an interrupted
  artifact lists them from its journal record.
- A `sources_without_baseline` entry is something to check, not a verdict: a source that was deleted or
  never indexed looks the same as one whose team has not migrated. An own-namespace source is never
  listed.

**The journal** is a local JSONL file, one record per line, that no server path reads. Every record holds
`bucket`, `artifact_id` and `kind`.

- `kind` `start` also holds the values to restore, each under its annotation's name: the target
  `commit_refs`, `links` and `revision_history`, and every other member of the carried set as read. It
  holds the artifact's `unconverted_references` and `sources_without_baseline` too.
- `kind` `done` holds nothing more.
- The last record of an artifact decides. A record for another bucket, or for an id outside the write
  prefix, is ignored.
- An unparseable last line is a cut-short append. It is ignored with a warning, and `--apply` truncates it
  away before its first append.
- A record holds the bucket name and annotation payloads, so its content is never logged.

**Preconditions**

- Every server that writes the write prefix is stopped. The fence refuses object writes only: an annotation
  or vector write by a running server of an earlier release can be overwritten, or can leave the prefix to
  migrate again.
- Before `--apply`, the `write_fence` statement is in the bucket policy, and it stays there afterwards.
- `--apply` is passed only after the operator has read a dry-run report and confirmed. The command does not
  prompt and cannot check this. The migration cannot be reverted.
- An interrupted run is resumed with the journal that run wrote: from the same working directory, or with
  the same `--journal`.
- The settings are the ones the server uses. The credentials need no access to another team's write
  prefix; several prefixes are migrated by one call each.
- A caller reads `nothing_to_change` together with the exit code. Where `verification_run` is
  `false`, an empty `remaining` does not say that nothing is left.

**Postconditions**

- After `--apply` exits 0, every artifact and every vector under the write prefix is in the data contracts'
  shape, and a further run reports `nothing_to_change: true` and writes to no artifact.
- After an interruption at any point, or an exit code 1 caused by a stopped run, running `--apply` again
  with the same journal ends in the state an uninterrupted run leaves.
- An artifact that appeared in the earlier shape after the plan was made is not migrated in that run. It is
  listed under `remaining`, and the next `--apply` migrates it.
