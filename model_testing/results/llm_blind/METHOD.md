# Blind LLM break list: method

A second LLM break list, made to fix the main weakness of the first one
([../llm_analysis/](../llm_analysis/)): that list was made in the same
conversation that built the analysis, after earlier ruptures results had
been seen, and by the model that wrote `events.csv`.

## Isolation

- **A fresh agent** (Claude Opus 5.5, started with no conversation history)
  was given a folder containing only [TASK.md](TASK.md) (its instructions)
  and one CSV per country: the monthly median auction yield, 2-10 year
  bucket, from the run of 22 November 2026 (the same series `breaks.py`
  analyses), with months without an auction left blank.
- **It did not get** the events lists, any ruptures results, the first LLM
  list, the READMEs or the rest of the project, and was told not to open
  anything outside its folder.
- **No internet:** it was told not to use web search, web fetch or any
  download, so causes come only from its own knowledge (which ends around
  mid-2026).
- **Checked afterwards** from its activity log: 11 tool calls, none of them
  web lookups; it read only TASK.md, its data files and its own printed
  output, and listed no other folder. (It wrote small helper scripts in the
  folder above its own and deleted them.)

## Task

The same as the first list ([TASK.md](TASK.md)): per country, mark each
break (the first month of a lasting move to a new level, about 6 months or
more, not a spike), name the most likely cause from its own knowledge, the
month the cause started, and a confidence (high / medium / low).

## Record

- Finished 6 December 2026: **234 breaks in 22 countries** (none in
  Ireland: too few auctions after the 2010-2014 gap); 50 high, 120 medium,
  64 low confidence. Its notes on spikes, gaps and doubts: [notes.md](notes.md).
- SHA-256 of `breaks.csv` as delivered (LF line endings):
  `4fd95d888a49bba21d71ecf7856c925a51b46f0e5403c67e3916f8ab766ed38c`
  (check with `git show HEAD:model_testing/results/llm_blind/breaks.csv | sha256sum`).
- Scored afterwards by `compare_llm.py`, the same way as the first list.
