# Analysis decisions

Choices behind the break analysis, with the reason for each. Change one only
on purpose, and record the change here.

## Metrics (owner's choice, 22 Nov 2026)

- **Precision, recall and F1, always shown with their TP / FP / FN.** Every
  chart that shows a metric also shows the counts it comes from.
- **One-to-one matching** (`scoring.py`): each break matches at most one
  event, and each event at most one break.
- **Random baseline:** 1,000 draws with the same number of breaks per
  stretch and the same spacing rules. p-value = (1 + draws with F1 at least
  as high) / 1,001.
- **No accuracy.** Almost every month is a true negative, so any model would
  score 92-97%. The owner agreed.

## Events

- **events_v2.csv is the main list** (133 events, 2007-2026). It was built on
  23 Nov 2026 by a research agent and a separate review agent. Neither saw
  any results. They worked under rules fixed beforehand
  ([rules.md](../model_testing/events/building_v2/rules.md)); how the
  reviewer's changes were taken is in
  [decisions.md](../model_testing/events/building_v2/decisions.md).
- **New events must come from agents that haven't seen the results.** A
  session that has seen the breaks would bias the list.
- **Matching window ±3 months for events_v2** (owner's choice). With about
  one event per country per year, ±6 months lets random breaks reach about
  72% precision. events.csv keeps ±6.
- **Merge rule:** events less than 3 months apart are one event, dated at the
  first. Since 6 Dec 2026 each row names only the parts that apply to its
  countries (162 rows). Known cost: the US break of June 2022 misses the
  Fed's first hike, which is merged into the Ukraine invasion (Feb 2022).
  Idea: date a cluster at its biggest event.
- **Scope:** euro events apply to each country only from the date it joined
  the euro: Greece 2001, Slovenia 2007, Slovakia 2009, Lithuania 2015, the
  others 1999.
- **Events no break can reach are left out** (6 Dec 2026). These are events
  closer than 6 months to the edge of a data stretch. They are listed in each
  setting's README.

## Ruptures settings

- PELT with `jump=1`, `min_size=6`, penalty = factor × log(n).
- Stretches: gaps of up to 6 months are filled; each stretch of at least 18
  months is analysed.
- Main setting: 2-10 year auction yields at penalty 2. Penalty 0.5 has the
  best F1, so it's worth reporting alongside.

## LLM checks

- **Main: [llm/blind/](../model_testing/results/llm/blind/)** (6 Dec 2026).
  A fresh agent got only the monthly yields and was told not to use the
  internet or open anything else. Its activity log was audited afterwards.
- **[llm/first_list/](../model_testing/results/llm/first_list/)** was made
  in the session that built the analysis, after it had seen earlier results.
  It's kept for comparison.
- **Neither break list is ever edited.** Their hashes are in each METHOD.md.
- **No paid API calls.** LLM work happens in a Claude Code session.
