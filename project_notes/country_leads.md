# Country leads

Where to get data for countries (or gaps) not loaded yet, from searches on
26 Oct 2026. Sites change: re-check a lead before building on it, and
remove it here once its loader exists.

Owner's plan: build Sweden, Australia, New Zealand, Portugal first, then the
gaps in existing countries (Spain pre-2025, Korea pre-2018, Czech bills
post-2021, Irish bills post-2022, UK T-bills: not re-searched yet).

- **Sweden (full, 1996-now, 2,865 auctions incl. T-bills).** Riksgälden's
  "Auktionsresultat - historik" is a QlikView AJAX doc. POST XML to
  `https://www.riksgalden.se/QvAJAXZfc/QvsViewClient.aspx?mark=&view=webb%20auktionsresultat.qvw&platform=Browser.chrome&dpi=96&xrfkey=<16 chars>`
  with header `xrfkey: <same>`; no `host=` param (gives "No connection").
  First body: `<update mark="" stamp="" cookie="true" scope="Document" view="webb auktionsresultat.qvw" ident="null" start="document"><add name="Document.ActiveSheet" /></update>`,
  then reuse mark/stamp from each response. Table = `CH926` (15 cols: Datum,
  Typ E/B/U, Auktionstyp, Serie, Löptid, offered, bids, sold, bid/offered,
  #bids, avg yield, highest yield...), read with `<poll name="CH926" clearcache="true" />`
  until mode="enabled"; cells are `<element position="top">` headers then
  values, column by column. Max 100 rows per view, so slice: 
  `<set name="Document.StandardActions.CLEARSTATE" action="" />` then
  `<set name="Fields.År" select="<value index>" toggle="false" />` (and
  `Fields.Månad` if >100). Re-selecting a selected value toggles it off;
  selecting an empty month drops the year (check dates). STB = T-bills,
  SGB = nominal, SGB IL = linkers (exclude). Volumes in SEK m.
  Daily market yields: Riksbank API (api.riksbank.se/swea/v1) works.
- **Australia (full, 1982-now; loader in progress as of 7 Dec 2026,
  `countries/australia.py`).** aofm.gov.au refuses us (HTTP/2 INTERNAL_ERROR,
  HTTP/1.1 times out). Wayback Machine keeps fresh copies: data hub page
  links `sites/default/files/2025-06-20/treasury%20bonds%20-%20issuance.xlsx`
  (+ `2025-06-05/Treasury%20Notes%20-%20Issuance.xlsx`); fetch latest snapshot
  via `archive.org/wayback/available` then `web/<ts>id_/<url>`. Has coverage
  ratio, weighted avg + highest accepted yield, secondary market mid rate.
  Note: allotted < offered = RBA take-up. Market yields: RBA F2 CSV works.
- **New Zealand.** NZDM site behind Cloudflare. Wayback has
  `debtmanagement.treasury.govt.nz/sites/default/files/2025-03/govtbonds-tender-history-2025-03-27_1.xlsx`
  (bonds 1983-Mar 2025, sheet Nominals; coverage ratio, yields) and
  `2026-02/Tbills-tender-history-2026-02-03.xlsx` (1993-Feb 2026). File names
  change per update (find via CDX). interest.co.nz/bonds posts each tender.
- **Portugal.** igcp.pt responds again (new site has no auction files). Old
  yearly files in Wayback: `igcp.pt/fotos/editor2/<year>/<folder>/ResLeiloes_OT_<year>.xls`
  and `ResLeiloes_BT_<year>.xls` (2009-mid 2024; folder names vary, list via
  CDX `igcp.pt/fotos/*`); wide layout, one column per auction, demand,
  allotted, yields. Later: monthly bulletins `sites/default/files/<yyyy-mm>/BM_<mmm><yy>.pdf`
  ("latest allotments" table, messy text).
- **Mexico (partial).** Banxico SIE table CF107 exports without a token:
  `.../consultarDirectorioInternetAction.do?sector=22&accion=consultarCuadro&idCuadro=CF107&locale=en&formatoXLS.x=1&fechaInicio=<epoch ms>&fechaFin=<epoch ms>`.
  Amount allotted + rate per Cetes/Bonos auction since 1978; no bid amounts.
- **Iceland.** lanamal.is/fagfjarfestar/tolfraedi/utbod-rikisverdbrefa: table
  of bond auctions (date, series, yield, total bids, accepted, #bids), current
  year only so far; per-auction result pages under /frettir/nidurstodur-utboda.
- **Latvia.** ~250 review PDFs (~2016-2026) with auction tables incl.
  bid-to-cover, listed at kase.gov.lv .../market-reviews-and-statistics?disclaimer_agree=true.
  Not on Nasdaq Baltic's auction stats (only Vilnius).
- **Weak / blocked:** Chile (hacienda.cl shows only the latest auction; older
  = BCCh PDFs), Turkey (ms.hmb.gov.tr 403 here; one PDF per auction), Israel
  (boi.org.il Radware bot check), Colombia (403), Costa Rica (nothing found).
  Estonia, Luxembourg: no real auctions.
