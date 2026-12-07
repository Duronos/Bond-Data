# Project notes

Working notes for anyone (person or AI agent) picking up this project. The
main [README](../README.md) shows the results; these pages explain how the
project works, what has been decided and what's next.

Read [status.md](status.md) first, then only the page your task needs.

| Page | Read it when |
|---|---|
| [status.md](status.md) | Starting a session: where things stand and what's next |
| [product.md](product.md) | You need the goals, the scope or what's deliberately left out |
| [architecture.md](architecture.md) | You're changing code: how the pipeline and the analysis fit together |
| [operations.md](operations.md) | You're refreshing the data, re-running the analysis or adding a country |
| [data_notes.md](data_notes.md) | A number looks odd, or you're touching one country's loader |
| [analysis_decisions.md](analysis_decisions.md) | You're changing how breaks are scored or how events are chosen |
| [country_leads.md](country_leads.md) | You're adding a country, or filling a gap in an existing one |

## Keeping these notes useful

- **Short pages, one topic each.** product.md and architecture.md stay under
  two pages; link to the detail rather than copying it.
- **Update them in the same change as the code.** Stale notes lead to wrong
  work. If a page disagrees with the code, the code wins: fix the page, and
  say so.
- **Date facts that will go stale** ("6 Dec 2026: the US source stops at 15
  Oct") so a reader can tell how old they are.
- **Add a rule only after a real mistake,** not in advance.
- Personal working rules (pushing, commit style, local secrets) are in the
  local, gitignored CLAUDE.md, not here.
