# Task: mark the turning points in government bond auction yields

You get one CSV per country in `data/`: the monthly median yield (in %) at
that country's government bond auctions for bonds with 2 to 10 years to
maturity, from late 2006 to October 2026. A blank `yield_pct` means the
country held no such auction that month.

## Rules

- Work only from the files in this folder and your own knowledge.
- Do **not** use the internet (no WebSearch, no WebFetch, no curl or other
  downloads) and do not open any file outside this folder.
- Read the numbers themselves (you may use small scripts to print, smooth
  or summarise them); don't look for charts or other material.

## What to do, per country

1. Read the monthly numbers.
2. Mark each **break**: the first month of a lasting move to a new level
   (roughly 6 months or more), not a one-off spike. Judge it from the
   numbers. A break can't be placed in the first or last 6 months of a run
   of data, and long blank stretches (more than 6 months) split a series
   into separate runs.
3. For each break, name the most likely cause from your own knowledge, the
   month that cause started, and your confidence: high, medium or low.
   "No clear cause known" is allowed (for example after your knowledge
   ends).
4. Note anything in the data that isn't a break: spikes, gaps, values that
   look wrong.

## Output (write these two files in this folder, UTF-8)

`breaks.csv`, one row per break, with exactly these columns:

```
country,break_month,direction,cause,cause_month,confidence
Italy,2011-07,up,"Short description of the cause",2011-07,high
```

- `country` as in the file name, with spaces instead of underscores.
- `break_month` and `cause_month` as YYYY-MM (`cause_month` blank if no
  cause); `direction` up or down; `confidence` high, medium or low.
- Quote any field that contains a comma.

`notes.md`: per country, a line or two on anything notable that isn't a
break, and anything you were unsure about.

Finish with a short summary: breaks per country and per confidence level.
