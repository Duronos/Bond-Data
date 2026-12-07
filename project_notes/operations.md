# Operations

## Refresh the data

1. `PYTHONIOENCODING=utf-8 python -W ignore treasurydata.py` (about 10 min
   with a warm cache). Writes `runs/<timestamp>_20y/{auctions,market_yields}/`.
2. Check the log for `FAILED` / `unavailable`. If one source is down (e.g.
   France's AFT returned 503 all morning on 23 Nov 2026), either wait or
   skip the refresh: a run without a country also drops it from the global
   charts.
3. Compare auction counts and last dates per country with the current
   `results/`. A drop in the 12-month files is normal (the window moves);
   a source that stops early is not. Check the source itself before
   blaming the loader.
4. `rm -rf results && cp -r runs/<newest> results`
5. Copy into `docs/images/`: `results/auctions/global/{global_auction_yield_grid_20y,
   global_bid_to_cover_20y,global_central_bank_share_20y}.png`,
   `results/auctions/us/us_bid_to_cover_20y.png`,
   `results/auctions/eu/eu_auction_yield_20y.png`.
6. `python local/make_readme_blocks.py <run_folder> "<D Month YYYY>"`:
   rebuilds the README's per-country sections and `results/README.md`.
7. Update the "Data as of" note, the run folder name and the run date in
   README.md.
8. Re-run the analysis (below): new data changes every score.

## Re-run the analysis

From the project root, with `PYTHONIOENCODING=utf-8` (about 5 minutes):

```bash
for ev in events.csv events_v2.csv; do
  for opts in "--penalty 0.5" "--penalty 1" "" "--bucket Long" "--measure bid_to_cover"; do
    python -W ignore model_testing/breaks.py --events $ev $opts > /dev/null
  done
done
python -W ignore model_testing/compare_llm.py   # both LLM lists, charts, review pages
```

Everything in the setting folders, `comparison.json` and the review pages is
regenerated. **Numbers quoted by hand must then be updated** from
`summary.json` / `comparison.json`:
- README.md: "Results", the settings table and "LLM analysis vs ruptures";
- `model_testing/results/llm/blind/README.md`;
- `model_testing/results/llm/first_list/README.md`.

Never edit `results/llm/*/breaks.csv`: their SHA-256 hashes are recorded in
each folder's METHOD.md.

## Before committing

- Every relative link in the changed `.md` files resolves. A short Python
  script over `README.md`, `results/README.md` and `model_testing/**/*.md`
  does it.
- Check the README for numbers that no longer match the results.
- Plain commit messages. The owner pushes.

## Add a country

Write `countries/<name>.py` with `fetch(start, end)` returning one row per
auction with the standard columns (README "Adding a country"), plus a
`COUNTRY`, and add it to `ALL` in `countries/__init__.py`. Add
`fetch_market` if there's a free daily yield source. Record the source's
quirks in [data_notes.md](data_notes.md) and remove the lead from
[country_leads.md](country_leads.md).

## Environment gotchas

- **Windows.** Set `PYTHONIOENCODING=utf-8` when printing. HTTPS goes
  through `truststore`.
- **No BOM in source files.** Don't write them with PowerShell
  `Set-Content -Encoding utf8`, which adds one.
- **Git Bash and "±" / "≤".** Commands or heredocs containing these
  characters fail with exit 127. Write the text to a file first and run a
  script.
- **plotnine themes.** `plot += theme(...)` changes a full theme object in
  place, so use `copy.deepcopy(BASE_THEME)` in any new chart. Otherwise
  later charts change size.
- **Sites that aren't real APIs** (Hungary's ÁKK endpoint, Belgian and
  Slovak PDFs, EU and Korea per-auction pages) can break when the site
  changes. The run reports the failure and carries on.
