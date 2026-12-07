# Review: every first LLM list break and the events around it

One row per break the first LLM list marked ([breaks.csv](breaks.csv)), with every event in [events_v2.csv](../../../events/events_v2.csv) for that country within ±3 months of it. Scored one break per event, as in [README.md](README.md).

- **✅ match**: the break was matched to the **bold** event (a true positive).
- **❌ no event**: no event within the window (a false positive).
- **❌ no event left**: events are near, but each was matched to another break (one break per event).
- **– not scored**: within 6 months of the start or end of the data, where ruptures can't place a break, so it isn't counted.
- **Events**: date, name and how far from the break (+2.0 mo = two months after it). Merged events (less than 3 months apart) are dated at the first; the later ones are in brackets with their own dates.
- **Ruptures**: the ruptures break (penalty 2) paired with it, within ±6 months.
- **Missed events** under each country: events no first LLM list break was matched to (false negatives).

| Country | Breaks | ✅ | ❌ | Not scored | Missed events |
|---|:-:|:-:|:-:|:-:|:-:|
| [Austria](#austria) | 5 | 3 | 2 | 0 | 18 |
| [Belgium](#belgium) | 4 | 2 | 1 | 1 | 13 |
| [Canada](#canada) | 9 | 7 | 2 | 0 | 9 |
| [Czech Republic](#czech-republic) | 7 | 3 | 4 | 0 | 13 |
| [Denmark](#denmark) | 7 | 3 | 3 | 1 | 8 |
| [European Union](#european-union) | 3 | 1 | 1 | 1 | 6 |
| [Finland](#finland) | 3 | 2 | 0 | 1 | 11 |
| [France](#france) | 7 | 5 | 2 | 0 | 19 |
| [Germany](#germany) | 8 | 6 | 2 | 0 | 15 |
| [Hungary](#hungary) | 11 | 6 | 5 | 0 | 12 |
| [Ireland](#ireland) | 3 | 0 | 0 | 3 | 4 |
| [Italy](#italy) | 10 | 8 | 2 | 0 | 15 |
| [Japan](#japan) | 8 | 5 | 3 | 0 | 9 |
| [Lithuania](#lithuania) | 8 | 3 | 3 | 2 | 11 |
| [Netherlands](#netherlands) | 6 | 5 | 0 | 1 | 16 |
| [Norway](#norway) | 8 | 7 | 1 | 0 | 8 |
| [Poland](#poland) | 8 | 7 | 0 | 1 | 9 |
| [Slovakia](#slovakia) | 4 | 2 | 1 | 1 | 16 |
| [South Korea](#south-korea) | 6 | 4 | 2 | 0 | 6 |
| [Spain](#spain) | 0 | 0 | 0 | 0 | 2 |
| [Switzerland](#switzerland) | 4 | 2 | 1 | 1 | 8 |
| [United Kingdom](#united-kingdom) | 9 | 5 | 4 | 0 | 13 |
| [United States](#united-states) | 10 | 8 | 1 | 1 | 12 |

## Austria

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2009-07 ↓ | Global financial crisis; ECB cuts to 1% (2009-05, medium) | ❌ no event | – | 2009-10 |
| 2011-07 ↓ | Euro-crisis flight to safety in core countries (2011-07, medium) | ✅ match | 2011-04-07 ECB starts raising rates (-2.8 mo)<br>**2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (+0.2 mo)** |  |
| 2014-05 ↓ | ECB negative rates (Jun 2014) and QE (2015) (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (+1.2 mo)** | 2014-05 |
| 2019-04 ↓ | ECB turns dovish again; new easing package (Sep 2019) (2019-03, medium) | ❌ no event | – |  |
| 2022-04 ↑ | Inflation surge; ECB hiking cycle (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-1.2 mo)**<br>2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+2.3 mo) | 2022-08 |

Missed events (18):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008)
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2015-01-22 ECB announces QE (public sector purchases) + Heta (Hypo Alpe Adria bad bank) debt moratorium (1 Mar 2015)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Belgium

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2009-02 ↓ | Global financial crisis; ECB cuts (2008-10, medium) | ❌ no event | – |  |
| 2012-07 ↓ | ECB 'whatever it takes' (Jul 2012) eases euro-crisis spreads (2012-07, medium) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (+0.8 mo)** | 2012-05 |
| 2015-04 ↓ | ECB starts QE (Mar 2015) (2015-03, high) | ✅ match | **2015-01-22 ECB announces QE (public sector purchases) (-2.3 mo)** | 2014-11 |
| 2026-09 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | – not scored | 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (-2.7 mo) |  |

Missed events (13):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008)
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2014-06-05 ECB introduces negative interest rates
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Canada

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Global financial crisis; Bank of Canada cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) (-1.5 mo)** | 2008-11 |
| 2011-08 ↓ | Global flight to safety (US downgrade, euro crisis) (2011-08, medium) | ❌ no event | – | 2011-08 |
| 2015-01 ↓ | Oil-price collapse; surprise Bank of Canada cut (Jan 2015) (2015-01, high) | ✅ match | **2014-11-27 OPEC declines to cut output; oil price collapse + BoC surprise rate cut (21 Jan 2015) (-1.2 mo)** |  |
| 2017-07 ↑ | Bank of Canada's first hike in seven years (Jul 2017) (2017-07, high) | ✅ match | **2017-07-12 BoC starts raising rates (+0.4 mo)** |  |
| 2018-01 ↑ | Further Bank of Canada hikes (Jan 2018) (2018-01, medium) | ❌ no event | – |  |
| 2020-03 ↓ | COVID-19; Bank of Canada cuts to 0.25% and starts QE (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + BoC starts QE (27 Mar 2020) (-0.2 mo)** |  |
| 2022-04 ↑ | Bank of Canada hiking cycle (from Mar 2022) (2022-03, high) | ✅ match | **2022-02-24 Russia invades Ukraine + BoC starts raising rates (2 Mar 2022) (-1.2 mo)** | 2022-04 |
| 2024-06 ↓ | Bank of Canada starts cutting (Jun 2024) (2024-06, high) | ✅ match | **2024-06-05 BoC starts cutting rates (+0.1 mo)** |  |
| 2026-06 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-3.1 mo)<br>**2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz (+1.2 mo)** |  |

Missed events (9):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2007-12-04 BoC starts cutting rates
- 2010-06-01 BoC starts raising rates
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2021-10-27 BoC ends QE
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges

## Czech Republic

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2010-04 ↓ | Calm returns after the 2009 central European crisis; CNB cuts (May 2010) (2010-05, low) | ❌ no event | – | 2010-04 |
| 2012-11 ↓ | CNB cuts to 0.05% (Nov 2012) (2012-11, medium) | ❌ no event | – | 2012-11 |
| 2014-03 ↓ | CNB currency floor (Nov 2013); ECB easing (2013-11, low) | ❌ no event | – |  |
| 2017-09 ↑ | CNB ends the koruna floor (Apr 2017) and hikes (Aug 2017) (2017-08, high) | ✅ match | **2017-08-03 CNB starts raising rates (-1.0 mo)** |  |
| 2021-10 ↑ | CNB's aggressive hiking cycle (from Jun 2021, +125bp in Nov) (2021-06, high) | ❌ no event | – | 2021-11 |
| 2022-03 ↑ | Inflation surge after Russia invades Ukraine; CNB hikes to 7% (Jun 2022) (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** |  |
| 2024-01 ↓ | CNB starts cutting (Dec 2023) (2023-12, medium) | ✅ match | **2023-12-21 CNB starts cutting rates (-0.4 mo)** |  |

Missed events (13):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-08-07 CNB starts cutting rates + Lehman Brothers collapses (global financial crisis) (15 Sep 2008)
- 2012-06-27 CNB resumes cutting rates (first cut since May 2010)
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2013-11-07 CNB sets koruna floor (27 per euro)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2017-04-06 CNB ends koruna floor
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide
- 2021-06-23 CNB starts raising rates
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-18 CNB starts raising rates + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Denmark

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2011-08 ↓ | Euro-crisis flight to safety (2011-08, medium) | ❌ no event | – | 2011-08 |
| 2012-07 ↓ | Danmarks Nationalbank negative deposit rate (Jul 2012) (2012-07, high) | ✅ match | **2012-07-05 Danmarks Nationalbank introduces negative rates (+0.1 mo)** |  |
| 2014-09 ↓ | ECB negative rates; DN cuts, then defends the krone peg (Jan-Feb 2015) (2014-09, medium) | – not scored | – |  |
| 2019-02 ↓ | ECB turns dovish again; global easing (2019-03, medium) | ❌ no event | – |  |
| 2022-04 ↑ | Inflation surge; ECB and DN hiking cycle (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-1.2 mo)** | 2022-09 |
| 2024-08 ↓ | ECB and DN start cutting (Jun 2024) (2024-06, medium) | ✅ match | **2024-06-06 Nationalbank starts cutting rates (-1.8 mo)** |  |
| 2025-11 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ❌ no event | – |  |

Missed events (8):

- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide
- 2022-07-21 Nationalbank starts raising rates (exits negative rates 8 Sep)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 Nationalbank starts raising rates + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## European Union

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2022-03 ↑ | Inflation surge; ECB hiking cycle (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-09 |
| 2024-01 ↓ | Markets price ECB cuts (first cut Jun 2024) (2023-12, medium) | ❌ no event | – |  |
| 2026-09 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | – not scored | 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (-2.7 mo) |  |

Missed events (6):

- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Finland

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2012-05 ↓ | Euro-crisis flight to safety in core AAA countries (2012-05, low) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (+2.8 mo)** | 2011-11 |
| 2015-02 ↓ | ECB QE (Mar 2015) (2015-01, low) | – not scored | 2015-01-22 ECB announces QE (public sector purchases) (-0.3 mo) |  |
| 2022-03 ↑ | Inflation surge; ECB hiking cycle (2022-02, medium) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-05 |

Missed events (11):

- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## France

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Global financial crisis; ECB cuts (2008-10, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-1.5 mo)** | 2008-12 |
| 2012-07 ↓ | ECB 'whatever it takes' (Jul 2012) (2012-07, medium) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (+0.8 mo)** | 2012-07 |
| 2014-05 ↓ | ECB negative rates (Jun 2014) (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (+1.2 mo)** |  |
| 2016-02 ↓ | ECB deepens negative rates (Mar 2016) (2016-03, low) | ❌ no event | – |  |
| 2019-03 ↓ | ECB turns dovish again; global easing (2019-03, medium) | ❌ no event | – |  |
| 2022-02 ↑ | Inflation surge; ECB signals and starts hiking (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** | 2022-06 |
| 2026-04 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-1.1 mo)**<br>2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (+2.3 mo) |  |

Missed events (19):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2017-04-23 French election first round (Macron v Le Pen); OAT spread narrows sharply
- 2018-06-14 ECB announces end of net asset purchases
- 2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates + Macron calls snap election (9 Jun 2024)
- 2024-12-02 Barnier forces budget; government toppled (4 Dec)
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2025-08-25 Bayrou calls confidence vote; government falls (8 Sep); Lecornu resigns (6 Oct)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Germany

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Global financial crisis; ECB cuts (2008-10, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-1.5 mo)** |  |
| 2011-08 ↓ | Euro-crisis peak: flight to Bunds as a safe haven (2011-08, medium) | ✅ match | **2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (-0.8 mo)**<br>2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011) (+3.0 mo) |  |
| 2014-08 ↓ | ECB negative rates (Jun 2014) and expectations of QE (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (-1.9 mo)** | 2014-11 |
| 2016-02 ↓ | ECB deepens negative rates and expands QE (Mar 2016) (2016-03, medium) | ❌ no event | – |  |
| 2019-05 ↓ | ECB turns dovish again; new easing package (Sep 2019) (2019-06, medium) | ❌ no event | – |  |
| 2022-04 ↑ | Inflation surge after Russia invades Ukraine; ECB signals hikes (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-1.2 mo)**<br>2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+2.3 mo) *matched to the 2022-09 break* |  |
| 2022-09 ↑ | ECB 75bp hike (Sep 2022) (2022-09, medium) | ✅ match | **2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (-2.8 mo)** | 2022-09 |
| 2026-04 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-1.1 mo)**<br>2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (+2.3 mo) |  |

Missed events (15):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Hungary

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-03 ↑ | Global risk-off hits Hungary; forint crisis, then IMF bailout (Oct 2008) (2008-03, medium) | ✅ match | **2008-02-25 Hungary abolishes forint band (free float) + MNB starts raising rates (31 Mar 2008) (-0.2 mo)** |  |
| 2009-07 ↓ | Stabilisation under the IMF programme; MNB cuts (2009-07, medium) | ❌ no event | – |  |
| 2011-11 ↑ | Hungary downgraded to junk; MNB hikes; IMF talks (2011-11, high) | ✅ match | **2011-11-17 Hungary seeks IMF/EU aid; Moody's cuts to junk (24 Nov); MNB hikes (29 Nov) (+0.5 mo)** |  |
| 2012-08 ↓ | MNB easing cycle (from Aug 2012) (2012-08, high) | ✅ match | **2012-08-28 MNB starts cutting rates (+0.9 mo)** | 2012-10 |
| 2014-05 ↓ | MNB cuts to record lows; self-financing programme (2014-05, medium) | ❌ no event | – | 2014-06 |
| 2018-07 ↑ | Emerging-market sell-off (Turkey, Aug 2018) (2018-07, medium) | ❌ no event | – |  |
| 2019-06 ↓ | Global easing; MNB stays loose (2019-06, medium) | ❌ no event | – |  |
| 2021-09 ↑ | MNB hiking cycle (from Jun 2021) (2021-06, high) | ✅ match | **2021-06-22 MNB starts raising rates (-2.3 mo)** |  |
| 2022-03 ↑ | Russia invades Ukraine; MNB hikes to 13%, then an 18% emergency rate (Oct 2022) (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-01 |
| 2023-12 ↓ | MNB cuts as inflation falls (from May 2023) (2023-05, medium) | ❌ no event | – |  |
| 2026-05 ↓ | Possibly the April 2026 parliamentary election; not confident (2026-04, low) | ✅ match | **2026-02-24 MNB starts cutting rates + US and Israel attack Iran; Strait of Hormuz closed, oil surges (28 Feb 2026) + Orban loses election; forint and bonds rally (12 Apr 2026) (-2.2 mo)**<br>2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz (+2.2 mo) |  |

Missed events (12):

- 2007-06-25 MNB starts cutting rates + BNP Paribas freezes funds; global credit crunch begins (9 Aug 2007)
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + MNB emergency hike; IMF/EU bailout for Hungary (28 Oct) (22 Oct 2008)
- 2010-11-29 MNB starts raising rates
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-05-20 Fitch returns Hungary to investment grade
- 2016-11-08 Trump elected US president; global bond sell-off
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + MNB starts government bond purchases (QE) (7 Apr 2020)
- 2020-06-23 MNB cuts base rate (first cut since 2016)
- 2022-10-14 Forint slump; MNB emergency 18% deposit tender
- 2023-03-10 Silicon Valley Bank fails; banking stress + MNB starts easing (cuts top of rate corridor) (25 Apr 2023)
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Ireland

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2010-06 ↑ | Irish banking crisis, then the EU-IMF bailout (Nov 2010) (2010-05, high) | – not scored | 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010) (-1.3 mo) |  |
| 2015-05 ↓ | ECB QE (Mar 2015) after Ireland returns to markets (2015-03, low) | – not scored | – |  |
| 2022-09 ↑ | Inflation surge; ECB hiking cycle (2022-07, medium) | – not scored | 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (-2.8 mo) |  |

Missed events (4):

- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)

## Italy

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2009-06 ↓ | Global financial crisis; ECB cuts to 1% (2009-05, medium) | ❌ no event | – |  |
| 2011-07 ↑ | Euro crisis spreads to Italy (2011-07, high) | ✅ match | 2011-04-07 ECB starts raising rates (-2.8 mo)<br>**2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (+0.2 mo)** |  |
| 2012-09 ↓ | ECB 'whatever it takes' (Jul 2012) and OMT (Sep 2012) (2012-07, high) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (-1.2 mo)** |  |
| 2014-04 ↓ | ECB negative rates (Jun 2014) and QE (2015) (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (+2.1 mo)** | 2013-11 |
| 2018-05 ↑ | Populist coalition and budget clash with the EU (2018-05, high) | ✅ match | **2018-05-27 Italian government crisis (Savona veto); worst bond day since 1992 + ECB announces end of net asset purchases (14 Jun 2018) (+0.9 mo)** |  |
| 2019-07 ↓ | Government change (Aug-Sep 2019); ECB easing (2019-08, high) | ✅ match | **2019-08-08 Salvini pulls support for Italian government + ECB cuts deposit rate to -0.5% and restarts QE (12 Sep 2019) (+1.2 mo)** |  |
| 2020-09 ↓ | ECB pandemic purchases (PEPP) and the EU recovery fund (Jul 2020) (2020-07, medium) | ❌ no event | – |  |
| 2022-02 ↑ | Inflation surge; ECB hiking cycle (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** | 2022-05 |
| 2024-08 ↓ | ECB starts cutting (Jun 2024) (2024-06, medium) | ✅ match | **2024-06-06 ECB starts cutting rates (-1.8 mo)** |  |
| 2026-03 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** |  |

Missed events (15):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008)
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + Italian 10-year yield above 7%; Berlusconi resigns (12 Nov) (9 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2013-02-25 Italian election gives hung parliament + US taper tantrum (Fed signals slower bond buying) (22 May 2013)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-09-27 Italy sets 2.4% deficit target, clash with EU
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2021-02-02 Conte government falls; Draghi asked to form government
- 2022-06-09 ECB announces end of QE and first hike + Draghi government collapses (resigns 21 Jul) (14 Jul 2022) + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Japan

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2009-01 ↓ | Global financial crisis; Bank of Japan cuts to 0.1% (2008-12, medium) | ❌ no event | – | 2009-06 |
| 2010-06 ↓ | Bank of Japan comprehensive easing (Oct 2010); strong yen (2010-10, low) | ❌ no event | – |  |
| 2014-12 ↓ | Bank of Japan expands QQE (Oct 2014) (2014-10, medium) | ❌ no event | – | 2014-06 |
| 2016-02 ↓ | Bank of Japan negative interest rates (Jan 2016) (2016-01, high) | ✅ match | **2016-01-29 BoJ introduces negative interest rates (-0.1 mo)** |  |
| 2023-01 ↑ | Bank of Japan widens the yield-curve-control band (Dec 2022) (2022-12, medium) | ✅ match | **2022-12-20 BoJ widens YCC band (surprise) + Silicon Valley Bank fails; banking stress (10 Mar 2023) (-0.4 mo)** |  |
| 2024-05 ↑ | Bank of Japan ends negative rates and yield-curve control (Mar 2024) (2024-03, medium) | ✅ match | **2024-03-19 BoJ ends negative rates and yield-curve control (-1.4 mo)** | 2024-05 |
| 2025-01 ↑ | Bank of Japan hikes to 0.5% (Jan 2025) (2025-01, medium) | ✅ match | **2025-04-02 US 'Liberation Day' tariffs; global market turmoil (+3.0 mo)** |  |
| 2026-01 ↑ | Fiscal worries under the new Takaichi government; further BoJ hikes (2025-10, low) | ✅ match | **2026-01-13 Takaichi snap-election plan; super-long JGB rout (election 8 Feb) + US and Israel attack Iran; Strait of Hormuz closed, oil surges (28 Feb 2026) (+0.4 mo)** | 2025-12 |

Missed events (9):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + BoJ cuts rates (31 Oct 2008)
- 2010-10-05 BoJ comprehensive easing (asset purchases, zero rates)
- 2013-04-04 BoJ launches QQE + US taper tantrum (Fed signals slower bond buying) (22 May 2013)
- 2016-09-21 BoJ introduces yield-curve control + Trump elected US president; global bond sell-off (8 Nov 2016)
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide
- 2022-02-24 Russia invades Ukraine
- 2025-09-07 Ishiba resigns + Takaichi wins LDP leadership; JGB and yen sell-off (4 Oct 2025)
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Lithuania

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2010-03 ↓ | Recovery after the 2009 Baltic crisis (2009-12, medium) | – not scored | – |  |
| 2011-06 ↑ | Euro-crisis stress (2011-07, low) | ❌ no event | – |  |
| 2012-09 ↓ | ECB 'whatever it takes' (Jul 2012) and OMT (2012-07, medium) | ❌ no event | – | 2012-09 |
| 2014-09 ↓ | ECB negative rates; Lithuania joins the euro (Jan 2015) (2014-07, medium) | ✅ match | **2014-06-04 EU backs Lithuania joining the euro in 2015 (Council decision 23 Jul) (-2.9 mo)** | 2014-09 |
| 2019-07 ↓ | ECB turns dovish again; new easing package (Sep 2019) (2019-06, medium) | ✅ match | **2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE (+2.4 mo)** |  |
| 2022-02 ↑ | Inflation surge; ECB hiking cycle (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** | 2022-06 |
| 2024-01 ↓ | Markets price ECB cuts (first cut Jun 2024) (2023-12, medium) | ❌ no event | – |  |
| 2026-07 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | – not scored | 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (-0.7 mo) |  |

Missed events (11):

- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Netherlands

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Global financial crisis; ECB cuts (2008-10, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-1.5 mo)** | 2008-11 |
| 2012-01 ↓ | Euro-crisis flight to safety; ECB long-term loans (Dec 2011) (2011-12, medium) | ✅ match | **2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011) (-2.0 mo)** | 2011-12 |
| 2015-01 ↓ | ECB QE (Jan-Mar 2015) (2015-01, high) | ✅ match | **2015-01-22 ECB announces QE (public sector purchases) (+0.7 mo)** |  |
| 2019-01 ↓ | ECB turns dovish again (2019-03, low) | – not scored | – |  |
| 2022-03 ↑ | Inflation surge; ECB hiking cycle (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-07 |
| 2026-06 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-3.1 mo)<br>**2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (+0.3 mo)** |  |

Missed events (16):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2012-04-23 Dutch government collapses over budget cuts
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2014-06-05 ECB introduces negative interest rates
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges

## Norway

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Global financial crisis; Norges Bank cuts (2008-10, medium) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + Norges Bank starts cutting rates (15 Oct 2008) (-1.5 mo)** |  |
| 2012-01 ↓ | Euro-crisis flight to safety; Norges Bank cut (Mar 2012) (2011-12, medium) | ✅ match | **2011-12-14 Norges Bank starts cutting rates (-0.6 mo)** |  |
| 2013-06 ↑ | Taper tantrum (2013-05, medium) | ✅ match | **2013-05-22 US taper tantrum (Fed signals slower bond buying) (-0.3 mo)** |  |
| 2014-11 ↓ | Oil-price collapse; Norges Bank cut (Dec 2014) (2014-10, high) | ✅ match | **2014-11-27 OPEC declines to cut output; oil price collapse + Norges Bank resumes cutting rates (11 Dec 2014) (+0.9 mo)** | 2014-11 |
| 2020-03 ↓ | COVID-19; Norges Bank cuts to zero (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2021-03 ↑ | Recovery; Norges Bank signals hikes (first hike Sep 2021) (2021-03, medium) | ❌ no event | – |  |
| 2022-05 ↑ | Norges Bank hiking cycle; inflation (2022-03, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-2.2 mo)** | 2022-05 |
| 2026-04 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges + Norges Bank starts raising rates (7 May 2026) (-1.1 mo)** |  |

Missed events (8):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2009-10-28 Norges Bank starts raising rates
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-09-20 Norges Bank starts raising rates
- 2021-09-23 Norges Bank starts raising rates
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil + Norges Bank starts cutting rates (19 Jun 2025)
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Poland

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2007-06 ↑ | NBP hiking cycle (2007) (2007-04, medium) | – not scored | 2007-04-25 NBP starts raising rates (-1.2 mo)<br>2007-08-09 BNP Paribas freezes funds; global credit crunch begins (+2.3 mo) |  |
| 2013-01 ↓ | NBP cuts (from Nov 2012) (2012-11, high) | ✅ match | **2012-11-07 NBP starts cutting rates (-1.8 mo)** | 2012-12 |
| 2014-10 ↓ | NBP cut (Oct 2014); ECB QE (2014-10, high) | ✅ match | **2014-10-08 NBP resumes cutting rates (+0.2 mo)** |  |
| 2016-11 ↑ | Global reflation after the US election; Polish rating downgrade earlier in 2016 (2016-11, medium) | ✅ match | **2016-11-08 Trump elected US president; global bond sell-off (+0.2 mo)** |  |
| 2020-03 ↓ | COVID-19; NBP cuts to 0.1% and starts QE (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2022-01 ↑ | NBP hiking cycle (from Oct 2021); then the Ukraine war (2021-10, high) | ✅ match | 2021-10-06 NBP starts raising rates (-2.9 mo)<br>**2022-02-24 Russia invades Ukraine (+1.8 mo)** | 2022-02 |
| 2023-07 ↓ | NBP surprise 75bp cut (Sep 2023) (2023-09, medium) | ✅ match | **2023-09-06 NBP starts cutting rates (surprise 75bp) + Polish election: pro-EU opposition wins (15 Oct 2023) (+2.2 mo)** |  |
| 2026-03 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** |  |

Missed events (9):

- 2007-04-25 NBP starts raising rates
- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + NBP starts cutting rates (26 Nov 2008)
- 2011-01-19 NBP starts raising rates
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2021-10-06 NBP starts raising rates
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil + NBP resumes cutting rates (7 May 2025)
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Slovakia

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2019-06 ↓ | ECB turns dovish again; new easing package (Sep 2019) (2019-06, medium) | ❌ no event | – |  |
| 2022-04 ↑ | Inflation surge; ECB hiking cycle (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-1.2 mo)**<br>2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+2.3 mo) | 2022-06 |
| 2024-09 ↓ | ECB cuts (2024-06, low) | ✅ match | **2024-06-06 ECB starts cutting rates (-2.9 mo)** |  |
| 2026-09 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | – not scored | 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (-2.7 mo) |  |

Missed events (16):

- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2014-06-05 ECB introduces negative interest rates
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## South Korea

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2019-07 ↓ | Bank of Korea cut (Jul 2019); trade war (2019-07, high) | ✅ match | **2019-07-18 BoK starts cutting rates (+0.6 mo)** |  |
| 2020-03 ↓ | COVID-19; Bank of Korea cuts to 0.5% (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2021-07 ↑ | Bank of Korea's first hike (Aug 2021) (2021-08, high) | ✅ match | **2021-08-26 BoK starts raising rates (+1.8 mo)** |  |
| 2022-03 ↑ | Bank of Korea hiking cycle; global inflation (2022-01, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-03 |
| 2024-07 ↓ | Markets price Bank of Korea cuts (first cut Oct 2024) (2024-07, medium) | ❌ no event | – |  |
| 2025-11 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ❌ no event | – |  |

Missed events (6):

- 2018-11-30 BoK resumes raising rates (first hike in 12 months)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-10-11 BoK starts cutting rates + Martial law declared in South Korea (3 Dec 2024)
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz + BoK starts raising rates (16 Jul 2026)

## Spain

No first LLM list breaks.

Missed events (2):

- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Switzerland

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2012-09 ↓ | Safe-haven inflows; SNB franc ceiling (Sep 2011) (2011-09, low) | ❌ no event | – | 2013-03 |
| 2016-04 ↓ | SNB negative rates and end of the franc ceiling (Jan 2015) (2015-01, medium) | – not scored | – |  |
| 2022-02 ↑ | Global inflation; SNB hikes (Jun 2022) (2022-06, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** | 2022-04 |
| 2024-02 ↓ | SNB starts cutting (Mar 2024) (2024-03, high) | ✅ match | **2024-03-21 SNB starts cutting rates (+1.6 mo)** | 2024-08 |

Missed events (8):

- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide
- 2022-06-16 SNB first hike since 2007 (exits negative rates Sep)
- 2023-03-10 Silicon Valley Bank fails; banking stress + Credit Suisse rescued by UBS takeover (19 Mar 2023)
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## United Kingdom

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Global financial crisis; Bank of England cuts to 0.5% and starts QE (Mar 2009) (2008-10, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) (-1.5 mo)** | 2008-11 |
| 2011-05 ↓ | Euro crisis spreads; gilts bought as a safe haven (2011-07, low) | ❌ no event | – |  |
| 2013-07 ↑ | Taper tantrum; Bank of England forward guidance (2013-05, medium) | ✅ match | **2013-05-22 US taper tantrum (Fed signals slower bond buying) (-1.3 mo)** |  |
| 2016-03 ↓ | Global fall in yields in early 2016, then the Brexit vote (Jun 2016) and BoE cut + QE (Aug 2016) (2016-06, medium) | ❌ no event | – | 2015-12 |
| 2019-06 ↓ | Global easing; Brexit uncertainty (2019-06, medium) | ❌ no event | – |  |
| 2020-04 ↓ | COVID-19; Bank of England cuts to 0.1% and expands QE (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-1.2 mo)** |  |
| 2022-04 ↑ | Bank of England hiking cycle (from Dec 2021) as inflation surges (2021-12, high) | ❌ no event | – |  |
| 2022-09 ↑ | Mini-budget gilt crisis (Sep 2022) (2022-09, high) | ✅ match | **2022-09-23 UK mini-budget gilt crisis (BoE gilt buying 28 Sep) (+0.7 mo)** | 2022-09 |
| 2026-05 ↑ | No clear cause known (after the LLM's knowledge cutoff) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges + Starmer leadership crisis; gilt yields highest since 2008 (resigns 22 Jun) (12 May 2026) (-2.0 mo)**<br>2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz (+2.2 mo) |  |

Missed events (13):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins + Northern Rock bank run; BoE emergency support (14 Sep 2007)
- 2007-12-06 BoE starts cutting rates
- 2009-03-05 BoE cuts to 0.5% and starts QE
- 2011-10-06 BoE restarts QE
- 2016-06-23 Brexit referendum + BoE cuts rate and restarts QE (4 Aug 2016)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2017-11-02 BoE first hike in a decade
- 2018-08-02 BoE raises rates after a 9-month pause
- 2021-12-16 BoE starts raising rates + Russia invades Ukraine (24 Feb 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-08-01 BoE starts cutting rates
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## United States

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2007-08 ↓ | Subprime crisis begins (BNP Paribas freezes funds); Fed starts cutting in Sep 2007 (2007-08, high) | ✅ match | **2007-08-09 BNP Paribas freezes funds; global credit crunch begins + Fed starts cutting rates (18 Sep 2007) (+0.3 mo)** |  |
| 2008-11 ↓ | Lehman collapse (Sep 2008); Fed cuts to near zero (Dec 2008) (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + Fed announces QE1 (agency debt and MBS) (25 Nov 2008) (-1.5 mo)** | 2008-11 |
| 2011-08 ↓ | S&P downgrades the US; Fed pledges near-zero rates to mid-2013; euro-crisis flight to safety (2011-08, high) | ✅ match | **2011-08-05 S&P downgrades US after debt-ceiling crisis + Fed Operation Twist (21 Sep 2011) (+0.1 mo)** |  |
| 2013-06 ↑ | Taper tantrum (Bernanke signals slower bond buying) (2013-05, high) | ✅ match | **2013-05-22 US taper tantrum (Fed signals slower bond buying) (-0.3 mo)** |  |
| 2016-12 ↑ | Trump election (reflation trade); Fed hike in Dec 2016 (2016-11, medium) | ✅ match | **2016-11-08 Trump elected US president; global bond sell-off (-0.8 mo)** |  |
| 2018-01 ↑ | Fed hiking speeds up; tax cuts widen the deficit (2018-01, medium) | ❌ no event | – |  |
| 2019-06 ↓ | Fed pivots to cuts (first cut Jul 2019); US-China trade war (2019-06, medium) | ✅ match | **2019-07-31 Fed starts cutting rates; ends QT (+2.0 mo)** |  |
| 2020-03 ↓ | COVID-19; Fed cuts to zero and restarts QE (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2022-03 ↑ | Fed starts hiking (Mar 2022) as inflation surges (2022-03, high) | ✅ match | **2022-02-24 Russia invades Ukraine + Fed starts raising rates (16 Mar 2022) + Fed announces QT from June (4 May 2022) (-0.2 mo)** | 2022-06 |
| 2026-09 ↑ | No clear cause known (after the LLM's knowledge cutoff); yields rose in many countries at once (low) | – not scored | 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz + Fed starts raising rates (16 Sep 2026) (-1.8 mo) |  |

Missed events (12):

- 2008-03-16 Bear Stearns rescue; Fed lends to dealers
- 2009-03-18 Fed to buy Treasuries (QE1 expanded)
- 2010-11-03 Fed announces QE2
- 2012-09-13 Fed announces QE3
- 2013-12-18 Fed starts tapering QE3
- 2015-12-16 Fed first rate hike since 2006
- 2021-11-03 Fed starts tapering QE
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-09-18 Fed starts cutting rates + Trump re-elected; Treasury yields jump (5 Nov 2024)
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2025-09-17 Fed resumes cutting after 9-month pause + Fed announces end of QT (1 Dec) (29 Oct 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
