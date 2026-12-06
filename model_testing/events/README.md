# Events lists

The known events that breaks are scored against. Each row has a date, the
event, the countries it applies to (`all`, `euro`, or country names separated
by `;`) and, in events_v2.csv, its type and a source.

| File | What it is | Window |
|---|---|:-:|
| [events_v2.csv](events_v2.csv) | **Main list.** 133 events (162 rows: merged events name only the parts that apply to each country), 2007-2026, built by separate agents that saw no results | ±3 months |
| [events.csv](events.csv) | The first list: 14 global and regional events, kept for comparison | ±6 months |

## How events_v2.csv was made: [building_v2/](building_v2/)

| File | What it is |
|---|---|
| [rules.md](building_v2/rules.md) | The rules, fixed before any research: period, event types, dating, scope, merging |
| [draft.csv](building_v2/draft.csv) | The research agent's list |
| [research_notes.md](building_v2/research_notes.md) | Its notes, with the full list of raw events before merging |
| [review.csv](building_v2/review.csv) | The review agent's verdict on every row |
| [review_notes.md](building_v2/review_notes.md) | Its notes |
| [decisions.md](building_v2/decisions.md) | How the draft and the review were combined into events_v2.csv |

The agents' notes use the files' original names: `event_rules.md` is now
rules.md, `events_v2_draft.csv` draft.csv and `events_v2_review.csv`
review.csv.
