# Analysis results

| Folder | What's in it |
|---|---|
| [events_v2/](events_v2/) | **Main.** Ruptures breaks scored against [events_v2.csv](../events/events_v2.csv) (±3 months), one folder per setting; the folder's README compares the settings |
| [events_v1/](events_v1/) | The same breaks scored against the first list, [events.csv](../events/events.csv) (±6 months) |
| [llm/blind/](llm/blind/) | **Main LLM check.** Breaks marked by a fresh LLM agent with only the data and its own knowledge, scored and compared with ruptures. [review.md](llm/blind/review.md) shows every break with the events around it |
| [llm/first_list/](llm/first_list/) | The first LLM list (made after seeing earlier results), kept for comparison |

Each setting folder (e.g. `events_v2/auction_yield_intermediate_pen2/`) has:
a README with the scores, `breaks.csv` (every break, TP or FP),
`event_outcomes.csv` (every event checked, TP or FN), `event_recall.csv`,
`country_scores.csv`, `summary.json` and a chart per country in `charts/`.

Rebuild everything from the project root:

```bash
python model_testing/breaks.py --events events_v2.csv   # add --penalty / --bucket / --measure for other settings
python model_testing/breaks.py                          # events.csv
python model_testing/compare_llm.py                     # both LLM lists
```
