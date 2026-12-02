# Implementer map

Status: **planned; only the scaffold exists, with no product behaviour.** This page maps the boundaries that [PROJECT-PLAN.md](PROJECT-PLAN.md) requires onto a module layout so that parallel tickets do not collide. It adds no requirement; the plan wins where they differ. The names are the orchestrator's proposal, fixed by the scaffold; a ticket that changes one corrects this page in the same pull request.

## Planned module map

| Boundary | Module | Owns | Parent ticket |
|---|---|---|---|
| Command line | `batch_rename/cli.py`, `batch_rename/__main__.py` | `--help`, `--version`, `seed` and `serve` entry points (scaffold stubs until their ticket) | #2 |
| Contracts | `batch_rename/contracts.py` | Name envelope, error codes, row, rule and plan shapes, schema version, limits | #2 |
| Workspace | `batch_rename/workspace.py` | Seed command, app-owned layout, capability probe, workspace lock, fixture intake checks | #2 |
| Storage | `batch_rename/store.py` | SQLite schema, revisions, rule versions, immutable job plans, journal steps, audit results, idempotency keys | #2 (revisions, rule versions), #4, #5 |
| Rules | `batch_rename/rules.py` | Prefix, substring, case and sequence operations, parameter validation, extension handling | #3 |
| Inventory | `batch_rename/inventory.py` | Snapshot of ID, name, size and SHA-256, entry type checks, case-fold key | #2, #3 |
| Planner | `batch_rename/planner.py` | Pure preview, owner groups, blocked reasons, canonical fingerprint | #3 |
| Executor | `batch_rename/executor.py` | Two-phase staged moves, no-clobber link, journaling, reconciliation, resume, undo | #4, #5 |
| Report | `batch_rename/report.py` | JSON proof export without host paths | #6 |
| HTTP | `batch_rename/server.py` | Loopback bind, request guards, typed endpoints, static assets | #2 (page), #4, #5, #6 |
| Browser assets | `batch_rename/static/` | Design tokens (scaffold), read-only status page, rule editor, preview table, confirmations, job page, recovery choice | #2 (status page), #6 |
| Fixture verifier | `tests/verify_fixtures.py` | Independent manifest for fixtures A, B and C and name and hash comparison | #2, #7 |

Dependency direction: `cli` depends on `workspace` and `server`; `server` depends on `executor`, `planner`, `store` and `report`; `executor` on `store`, `workspace` and `inventory`; `planner` on `rules` and `inventory`; `inventory`, `rules`, `store` and `workspace` on `contracts`. `tests/verify_fixtures.py` imports nothing from the package.

## Freeze points

Parallel tickets rely on these shapes. A ticket that changes a frozen shape updates this page and every dependent ticket in the same pull request.

- **Rule version, inventory row, plan row and error-code shapes** (schema version 1): ticket #2 writes them down here before #3 and #4 build on them.
- **Plan fingerprint input and canonical JSON**: #3 documents it before #4 stores a job plan.
- **Journal step kinds and the four-state reconciliation table**: #4 documents them before #5 resumes from them.
- **Job status and report JSON**: #5 documents them before #6 reads them; #6 may start from fixture results of the same shape.

## What is verified where

Python tests run locally and in CI on Linux, which is the plan's target filesystem; CI runs only the standard-library tests and no browser step. Browser checks are manual in Chrome unless a ticket states a headless run.
