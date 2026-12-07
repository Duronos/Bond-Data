# Product

## Goal

Show how demand for government debt has changed across rich countries over
20 years. Demand means bid-to-cover, volume, yields and how much central banks
take at auction. Then find out **when and why** auction yields shifted,
and check whether a statistical method can find those shifts on its own.

## What it covers

- **Auction results** for 25 OECD countries plus the EU, for the last 20
  years: every auction, grouped into maturity buckets (up to 2 years,
  2-10 years, over 10 years) and charted per month.
- **The last 12 months, auction by auction,** next to the **daily market
  yield** for the 11 countries that publish one for free.
- **Global charts** that put every country side by side.
- **Break analysis** ([model_testing/](../model_testing/)):
  - ruptures finds the months where yields moved to a new level;
  - those breaks are scored against a researched list of events (precision,
    recall, F1 against random breaks);
  - they're compared with breaks an LLM marked without any results to look at.

## Who it's for

The owner (an analyst, not a full-time developer) and readers of the GitHub
README. Charts and pages should be readable without running any code;
explanations short and in plain English.

## Principles

- **Official sources only,** one loader per country, so a single site
  change breaks only one country.
- **Show the definitions.** Countries define yield and bid-to-cover
  differently (clearing vs average yield, bids over offered vs sold), so
  each chart says how, and cross-country comparisons look at trends, not
  levels a few basis points apart.
- **Don't invent data.** Gaps stay gaps; obvious source typos are dropped
  and listed, not guessed.
- **Score honestly.** Every metric comes with its TP / FP / FN counts and a
  random baseline. No accuracy: almost every month is a true negative.
- **No paid API calls.** LLM analysis is done in a Claude Code session.

## Out of scope / not yet

- OECD countries without a usable free source: see the main README's "Not
  included yet" (partly out of date) and [country_leads.md](country_leads.md).
- Inflation-linked and floating-rate securities are excluded everywhere.
- No forecasting: the analysis explains past shifts; it doesn't predict.
