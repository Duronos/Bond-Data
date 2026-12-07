# Status

*Last updated 7 December 2026.*

## Where things stand

- **Data:** [results/](../results/) is the run of 6 December 2026
  (`runs/2026-12-06_041851_20y`), with every country loaded. US auction
  results stop at 15 October 2026: the Treasury's Fiscal Data API had
  published nothing newer (checked 6 Dec; later rows are announcements with
  no results).
- **Analysis** ([model_testing/](../model_testing/)): rerun on that data.
  - ruptures scored against [events_v2.csv](../model_testing/events/events_v2.csv) (±3 months);
  - a blind LLM break list ([results/llm/blind/](../model_testing/results/llm/blind/)) as an independent check;
  - a review page with every LLM break and the events around it.
  - Headline: ruptures (penalty 2) has 68% precision and 12% recall (F1 0.20,
    random 0.13). The blind LLM's high-confidence breaks are 94% precise.
- **Repo:** everything is pushed to github.com/Duronos/Bond-Data (renamed
  from Bond-Auction-Data in December 2026).
- **In progress (7 Dec):** an Australia loader (`countries/australia.py`)
  is being written; not committed yet.

## Next

1. **Go through the data together** (owner's goal for the next session):
   the owner leads, Claude explains. Places to start: the
   [review page](../model_testing/results/llm/blind/review.md), a country's
   charts, or the US gap.
2. New countries in the owner's order: Sweden, Australia, New Zealand,
   Portugal. Then the gaps in existing countries: Spain before 2025, Korea
   before 2018, Czech bills after 2021, Irish bills after 2022, UK T-bills.
   Leads: [country_leads.md](country_leads.md).
3. Open analysis ideas: report penalty 0.5 or 1 next to penalty 2, and date
   a merged event cluster at its biggest event rather than its first (see
   [analysis_decisions.md](analysis_decisions.md)).

## Recent history

- 7 Dec 2026: these notes set up; the old CLAUDE.md content split into
  these pages.
- 6 Dec 2026: data refresh; blind LLM list; events no break can reach left
  out of scoring; model_testing reorganised into `events/` and
  `results/{events_v2,events_v1,llm}/`.
- 23 Nov 2026: events_v2.csv (133 events) built by blind research and
  review agents; scoring switched to ±3 months for it.
- 21-22 Nov 2026: two code reviews; fixes listed in
  [data_notes.md](data_notes.md).
