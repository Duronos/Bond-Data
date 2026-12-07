# Blind LLM vs ruptures

A fresh agent (Claude Opus 5.5, no conversation history) read every
country's monthly 2-10 year auction yields and marked break dates and their
causes **from the numbers and its own knowledge only**: no internet, no
ruptures results, no events lists, no earlier LLM list. How it was set up
and checked: [METHOD.md](METHOD.md). Its instructions: [TASK.md](TASK.md).

This replaces the [first LLM list](../first_list/) as the main LLM check:
that one was made in the session that built the analysis, after earlier
ruptures results had been seen.

- [breaks.csv](breaks.csv): 234 breaks in 22 countries, each with a cause
  and a confidence (50 high, 120 medium, 64 low)
- [review.md](review.md): **every break with the events around it**: its
  cause, whether it matched an event, every event within ±3 months, and
  per country the events it missed ([review.csv](review.csv) for a spreadsheet)
- [notes.md](notes.md): the agent's notes on spikes, gaps and doubts
- [comparison.csv](comparison.csv): its breaks and ruptures' side by side (penalty 2)
- [comparison.json](comparison.json): the numbers below
- Rebuild: `python model_testing/compare_llm.py blind`

Scoring is the same as everywhere else ([scoring.py](../../../scoring.py)):
one break per event, within ±3 months of an event in
[events_v2.csv](../../../events/events_v2.csv) or ±6 months in
[events.csv](../../../events/events.csv), each against random breaks (same number per
stretch, 1,000 draws). Events no break could reach (too close to the start
or end of the data) are left out, and so are two breaks (Czech Republic
May 2007, Poland June 2007) that are too close to the start of the data to score. The list
was made from the run of 22 November 2026 and is scored on the run of
7 December 2026.

![Ruptures and the blind LLM, against events and against each other](llm_vs_ruptures.png)

## Against known events, events_v2.csv (±3 months, 347 country-event pairs)

| | TP | FP | FN | Precision | Recall | F1 | Random precision | Random F1 | p-value |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Ruptures, penalty 2 (59 breaks) | 40 | 19 | 307 | 68% | 12% | 0.20 | 46% | 0.13 | ≤ 0.001 |
| Blind LLM, all scored (232) | 142 | 90 | 205 | 61% | 41% | 0.49 | 47% | 0.37 | ≤ 0.001 |
| Blind LLM, high confidence (50) | 47 | 3 | 300 | 94% | 14% | 0.24 | 45% | 0.11 | ≤ 0.001 |
| Blind LLM, medium confidence (118) | 65 | 53 | 282 | 55% | 19% | 0.28 | 46% | 0.24 | 0.025 |
| Blind LLM, low confidence (64) | 32 | 32 | 315 | 50% | 9% | 0.16 | 48% | 0.15 | 0.39 |

Against the first list, events.csv (±6 months): ruptures 37 TP / 22 FP /
99 FN (F1 0.38, random 0.19); blind LLM 91 / 141 / 45 (F1 0.49, random
0.36); high confidence 36 / 14 / 100 (precision 72%).

## Agreement with ruptures (±6 months, the blind list as reference)

TP = break in both, FP = ruptures only, FN = blind LLM only.

| Ruptures setting | TP | FP | FN | Precision | Recall | F1 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Penalty 0.5 | 106 | 17 | 126 | 86% | 46% | 0.60 |
| Penalty 1 | 80 | 12 | 152 | 87% | 34% | 0.49 |
| Penalty 2 | 54 | 5 | 178 | 92% | 23% | 0.37 |

## What it shows

- **Confidence means something.** High-confidence breaks are almost all
  real events (47 of 50 within 3 months of one; random: 45%). Medium ones
  are a little better than random (p = 0.03); low ones are not.
- **It finds far more than ruptures.** 41% recall against 12%, at a little
  lower precision (61% vs 68%), so F1 0.49 against 0.20. It marks smaller
  moves (234 breaks against ruptures' 59); both beat random.
- **Ruptures' breaks are nearly all in the blind list.** 54 of ruptures' 59
  breaks at penalty 2 are within 6 months of a blind break (92%). The 5
  others: Finland Nov 2017 and Nov 2018 (few auctions), Germany Oct 2009,
  Japan Jun 2009 and Switzerland Mar 2013.
- **Causes agree where both match an event:** for 32 of the 39 pairs where
  ruptures' break matches an event in events_v2.csv, the blind LLM's cause
  is dated within 3 months of that event (82%).
- **Its 3 high-confidence misses** are plausible but not in events_v2.csv:
  Canada Aug 2011 (US downgrade, flight to safety), Hungary Jul 2009
  (crisis easing) and Poland Jul 2012 ("whatever it takes" and the NBP's
  cuts; events_v2.csv dates the NBP's cycle from November).
- **The first LLM list was not much helped by having seen results:** its
  high-confidence breaks scored 96% precision, the blind list's 94%.

## Caveats

- events_v2.csv was made by agents of the same model, with the same
  knowledge of history; the blind agent saw neither the list nor its
  rules, but both draw on the same memory of events, which favours the LLM
  over ruptures.
- 15 breaks have no known cause (most of them the 2026 rise, after the
  model's knowledge ends); they count like any other break.
- Judging breaks by eye can't be rerun to give the same answer; ruptures
  can.
