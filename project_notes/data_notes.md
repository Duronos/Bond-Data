# Data notes

Quirks of the sources and the fixes made for them. Date anything that may
change.

## Across countries

- **Definitions differ:** clearing vs average yield, and bid-to-cover over
  amount offered vs amount sold. The gap is a few basis points, so compare
  trends, not levels.
- **Sanity limits** in `common.prepare`: yields outside -3% to 25% and
  bid-to-cover above 50 are treated as source typos and dropped. Example:
  Finland's 17 Nov 2026 auction is published at a 3,389% yield.
- **Half-finished last month:** `treasurydata.table_end` drops a source's
  latest month if the source stopped partway through it. The test is a gap
  over 3 times the usual spacing, and at least 7 days. US and Spain were
  cut this way in Oct 2026.
- **Market yields:** most euro countries have no free daily source. France
  (Banque de France Webstat) and South Korea (BoK ECOS) need a free API key.
  Switzerland's SNB data updates monthly, so it lags by about a month.

## By country

- **United States:** the Fiscal Data API fills in results a few days after
  each auction. On 6 Dec 2026 it had no results after 15 Oct 2026; later
  rows were announcements with empty results.
- **Australia** (added 7 Dec 2026): aofm.gov.au refuses automated requests
  (HTTP/2 error, then a timeout). The loader tries it for 20 seconds, then
  takes the Internet Archive's latest copy of the two files, which is
  usually under a week old. AOFM overwrites the same file address, so a
  copy holds every tender up to the day it was saved; the run log prints
  the date each copy was saved. Syndications (tender numbers with "SYN")
  have no bids and are dropped. Inflation-linked bonds are in a separate
  file that isn't loaded. AOFM's own file lists offered and allotted
  differences as RBA take-up; since 2006 there are only rounding
  differences, so there's no central bank share. There were no Treasury
  Notes in 2004-08. In 14 bond tenders from 2006-2012, AOFM's published
  coverage ratio is 0.03-0.5 above bids / offered from the same row. The
  loader uses the published ratio. Not in the break analysis yet (no
  Australian events or blind LLM breaks).
- **Czech Republic:** T-bills exclude the Ministry's own purchases
  (`issuer_retained` column). Bills after 2021 are a known gap.
- **Slovakia:** the 2009-2016 PDFs call the clearing yield "Maximum interest
  rate (% p.a.)" in the accepted-bids section. These have been parsed since
  21 Nov 2026 (cache file `parsed_v2.json`). Bump that name whenever
  `parse_pdf` changes. The early values look round; check one PDF.
- **South Korea:** the page's own ratio is bids / amount **offered**, not
  sold. The loader cross-checks the amount received against it. There's no
  data before 2018 yet.
- **Lithuania:** amounts before 2015 may be unconverted litas, even though
  the source labels everything EUR. This is documented, not converted.
- **Ireland:** auctions are rare, with a 2010-2014 gap, so breaks there are
  dated loosely. Bills after 2022 are a gap.
- **Belgium:** there were no 2-10 year auctions in 2020-2022, so the 2022
  rise falls in a gap.
- **Spain:** there's no data before 2025 yet.
- **Sep-Oct 2026:** yields jumped in most countries at once.

## Fixed in the code reviews of 21-22 Nov 2026

- **Country fixes:**
  - Italy: day and month were swapped;
  - Denmark: "1.700" is a thousands separator;
  - Czech: EUR-denominated bonds;
  - Greece: decimal commas;
  - Spain: security codes;
  - Ireland: total amount.
- **Charts and tables:**
  - 3-month averages are over calendar months;
  - chart lines break at gaps of more than 6 months;
  - 20-year tables stop at the last full month;
  - CSVs are written before the charts.
- **Analysis:**
  - ruptures PELT uses `jump=1`, because the default of 5 forced breaks
    onto a 5-month grid;
  - breaks.py analyses every stretch of data and invents no months;
  - fair chance rate.

Known and not fixed (minor):
- the first month of the 20-year window is partial;
- a Slovak yield written "3.5," would raise an error;
- the Lithuania bot page doesn't always contain "incapsula".
