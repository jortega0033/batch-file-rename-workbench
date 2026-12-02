# Owner decisions

A dated record of the decisions made for this repository, so the rules do not depend on anyone's memory of a conversation. Changing any entry needs the owner. An agent that finds a decision blocking a ticket stops and says so.

The owner made decisions 1 to 10 and 12 for all repositories that get the SDLC kit (on 2026-11-22; 4, 5 and 9 changed on 2026-11-27), and asked on 2026-12-02 to apply the kit here (jortega0033/sdlc-kit v1.4.0). Each row says who decided.

| # | Decision | Source | Date | Implemented in |
|---|---|---|---|---|
| 1 | The instructions, tooling and playbook live on the default branch (`main`). | decided by the owner | 2026-11-22 | `CLAUDE.md`, `.claude/`, `.github/` |
| 2 | Persona agents run automatically during ticket work and carry instructions tailored to this project. | decided by the owner | 2026-11-22 | `.claude/agents/`, `.claude/agency-agents/README.md`, `CLAUDE.md` "Agent roles" |
| 3 | Every open ticket is about app implementation; tooling is installed, not ticketed. | decided by the owner | 2026-11-22 | `.claude/`, `.github/`, `docs/` |
| 4 | Agents take tickets to a pull request and merge the small, low-risk ones themselves; anything critical (business, cost, security, dependencies, CI, agent configuration, hard decisions) waits for the owner's review. Only the owner releases. | decided by the owner | 2026-11-27 | `CLAUDE.md` "Merge rule", `.claude/skills/next-ticket/SKILL.md`, `docs/RELEASING.md` |
| 5 | No scheduler. Ticket work starts only on the owner's go signal (`/next-ticket`), because the repository is used to train AI models. Once started, a run goes on ticket after ticket without stopping. | decided by the owner | 2026-11-27 | `.claude/skills/next-ticket/SKILL.md` |
| 6 | A review gate hook blocks opening, readying or merging a pull request until the gate roles have run after the last code edit. | decided by the owner | 2026-11-22 | `.claude/hooks/role_gate.py`, `.claude/settings.json` |
| 7 | Loop Engineering stays at L1, report-only and unscheduled. | decided by the owner | 2026-11-22 | `LOOP.md`, `loop-constraints.md`, `loop-budget.md` |
| 8 | Continuous integration runs on Linux and Windows; the default branch requires a pull request and green checks. | decided by the owner | 2026-11-22 | `.github/workflows/ci.yml`; branch protection is a repository setting |
| 9 | Permission rules: documented commands and merges are allowed, and nothing asks first, so a started run is not interrupted. Denied: force pushes, pushes to the default branch, merges with `--admin`, `git reset --hard`, `git clean`, deleting the repository, releases and reads of secrets. | decided by the owner | 2026-11-27 | `.claude/settings.json` |
| 10 | Open decisions on tickets are settled with the ticket's stated default; where a ticket states none, the conservative option is taken and flagged in the issue. | decided by the owner | 2026-11-22 | The list below; the issues themselves |
| 11 | Nothing is installed on the owner's PC for this project: Python is already there. No third-party Python package is used, in the application or in tests. | recommended by the orchestrator, following the plan ("Python 3 standard-library HTTP, SQLite, hashing, and filesystem modules", no runtime downloads) | 2026-12-02 | `CLAUDE.md` "Commands", `.github/workflows/ci.yml` |
| 12 | The ten UI rules in `docs/ui-quality.md` are binding, and the `ui-ux-pro-max` and `unslop` skills are installed in the repository and used for UI work and for copy. | decided by the owner | 2026-11-22 | `docs/ui-quality.md`, `.claude/skills/` |
| 13 | Visual system: the Pipenzo Flow look tokens. | decided by the owner | 2026-11-23 | `batch_rename/static/tokens.css`, `docs/design-tokens.md` |
| 14 | Token rules 14-D1 to 14-D4. | 14-D1 use of yellow decided by the owner; how it is drawn, and 14-D2 to 14-D4, recommended by the orchestrator and adopted under the owner's delegation of 2026-11-23 | 2026-11-23 | `docs/design-tokens.md`; applied in UI tickets |

## Open ticket decisions settled by default (entry 10)

The plan leaves these open. Each is a recommendation by the orchestrator, adopted under entry 10 on 2026-12-02, and holds unless the owner changes it in the issue. None blocks a ticket.

| Issue | Decision | Default |
|---|---|---|
| all | Python versions | 3.12 and 3.13 in CI; the code uses nothing newer than 3.12. The plan says only "Python 3". |
| all | Ticket numbers | FR-01 to FR-06 of the plan are tickets #2 to #7 in that order. |
| all | Platforms | Linux is the plan's target. The code is written for Linux hard-link and directory-sync semantics; where the startup capability check fails, the application refuses to start and says why. CI runs the product tests on ubuntu-latest only; the hook self-test keeps Linux and Windows (entry 8). |
| #2 | Package and workspace | Package `batch_rename`; seed with `python -m batch_rename seed --workspace <new dir>`. `--workspace` is required with no default, and the command refuses an existing directory. The plan asks for a "documented command" without naming it. |
| #2 | Address | `http://127.0.0.1:8768`, changed with `--port`; the plan names only 127.0.0.1. |
| #2 | Workspace layout | `collection/`, `staging/` and one SQLite file, named `control.sqlite3`, under the workspace root. The plan names `collection` and `staging` only. |
| #2 | Rule label | 1 to 40 characters of letters, digits, hyphen and underscore, as in earlier planners; the plan does not set a label format. |
| #4 | Request bounds | 64 KiB request body, 40 characters for an idempotency key; the plan requires bounded bodies without a figure. |
| #4 | Staging slot names | `<job id>/<logical ID>`, one private directory per job; the plan says only "deterministic slots paired with their logical IDs". |
| #4 | Fault injection | A test-only hook takes a named checkpoint and stops the process or raises; it is unreachable from the HTTP API and the command line. |
| #6 | Selection | Rows are chosen explicitly by checkbox; none is selected by default, following the plan's "selections explicit". |
| #6 | Report download name | Made by the server from the job ID, never from input. |
| #7 | Network block in Chrome | Recorded as an owner check with the steps, or a headless run with a blocking host rule; the pull request says which. |
| none | Licence | MIT, already in the repository (`LICENSE`). No ticket changes it. |
