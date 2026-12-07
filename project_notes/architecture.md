# Architecture

Two independent parts: the **pipeline** downloads and charts the data; the
**analysis** in `model_testing/` reads the pipeline's CSVs and nothing else.
Nothing in the pipeline imports `model_testing/`.

## Pipeline

```
countries/<x>.py  fetch(start, end)            one row per auction, standard columns
        |         fetch_market(start, end)     optional: daily market yields
        v
treasurydata.py   for each country in countries.ALL:
        |           common.prepare()           clean, bucket by maturity, drop source typos
        |           table_end()                drop a source's half-finished last month
        |           common.make_monthly_data() monthly totals, averages, bid-to-cover
        |           save CSVs, then charts     (CSVs first, so a chart bug can't lose data)
        |         then global charts across countries
        v
runs/<timestamp>_20y/{auctions,market_yields}/   one folder per run (gitignored)
        |  copied by hand
        v
results/  +  docs/images/  +  README per-country blocks (local/make_readme_blocks.py)
```

- **`common.Country`** (a dataclass) is everything the pipeline knows about a
  country: code, name, `fetch`, volume label and divisor, source caption,
  yield definition, central bank, optional `fetch_market` and extra charts.
  Each `countries/<x>.py` builds one `COUNTRY`; `countries/__init__.py`
  lists them in `ALL` (the order fixes legend order and each country's colour).
- **A failing country doesn't stop the run:** its error is printed as
  `FAILED` and the rest carry on.
- **`countries/_http.py`**: shared download helper with a browser-like
  User-Agent (some agency sites reject anything else). `treasurydata.py`
  turns on `truststore`, so HTTPS uses the Windows certificate store.
- **`cache/`** (gitignored) keeps slow per-auction pages and PDFs (EU, South
  Korea, Slovakia, Lithuania), so reruns take about 10 minutes.
- **Windows:** `YEARS = 20` and `RECENT_MONTHS = 12` in `treasurydata.py`.
- **Charts:** plotnine, all built in `common.py`. Lines break at gaps of over
  6 months; 20-year charts use 3-month averages over calendar months.

## Analysis (`model_testing/`)

```
results/auctions/<x>/<x>_auction_20y_monthly.csv
        |
breaks.py      ruptures PELT per stretch of data (gaps <= 6 months filled,
        |      stretches >= 18 months), penalty x log(n), segments >= 6 months
        |      --events picks the list in events/; --measure/--bucket/--penalty
        v
scoring.py     one-to-one matching of breaks to events (Hungarian algorithm),
        |      TP/FP/FN, precision/recall/F1, random baseline + p-value
        v
results/events_v2/<setting>/   (or events_v1/ for events.csv)
        |
compare_llm.py the LLM break lists in results/llm/{blind,first_list}/ against
               the same events and against ruptures; review.md per list
```

- **Events** live in `model_testing/events/`: `events_v2.csv` (main, ±3
  months) and `events.csv` (first list, ±6). Scope per row: `all`, `euro`
  (from each country's joining date) or `;`-separated countries.
- **Every setting folder is generated:** README, breaks.csv,
  event_outcomes.csv, event_recall.csv, country_scores.csv, summary.json,
  charts/. Only the LLM folders' breaks.csv, METHOD.md, TASK.md, notes.md
  and README.md are written by hand.
- Dependencies: `model_testing/requirements.txt` (ruptures, scipy).

## Where to change what

| To change | Edit |
|---|---|
| One country's data | `countries/<x>.py` |
| Cleaning, buckets, sanity limits, any chart | `common.py` |
| Run window, output folders, the run loop | `treasurydata.py` |
| README per-country blocks | `local/make_readme_blocks.py` (gitignored) |
| Break detection | `model_testing/breaks.py` |
| Matching and metrics | `model_testing/scoring.py` |
| LLM comparison and review pages | `model_testing/compare_llm.py` |
