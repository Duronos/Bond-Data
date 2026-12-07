# Review: every blind LLM break and the events around it

One row per break the blind LLM marked ([breaks.csv](breaks.csv)), with every event in [events_v2.csv](../../../events/events_v2.csv) for that country within ±3 months of it. Scored one break per event, as in [README.md](README.md).

- **✅ match**: the break was matched to the **bold** event (a true positive).
- **❌ no event**: no event within the window (a false positive).
- **❌ no event left**: events are near, but each was matched to another break (one break per event).
- **– not scored**: within 6 months of the start or end of the data, where ruptures can't place a break, so it isn't counted.
- **Events**: date, name and how far from the break (+2.0 mo = two months after it). Merged events (less than 3 months apart) are dated at the first; the later ones are in brackets with their own dates.
- **Ruptures**: the ruptures break (penalty 2) paired with it, within ±6 months.
- **Missed events** under each country: events no blind LLM break was matched to (false negatives).

| Country | Breaks | ✅ | ❌ | Not scored | Missed events |
|---|:-:|:-:|:-:|:-:|:-:|
| [Austria](#austria) | 10 | 4 | 6 | 0 | 17 |
| [Belgium](#belgium) | 8 | 6 | 2 | 0 | 9 |
| [Canada](#canada) | 13 | 10 | 3 | 0 | 6 |
| [Czech Republic](#czech-republic) | 14 | 5 | 8 | 1 | 11 |
| [Denmark](#denmark) | 12 | 5 | 7 | 0 | 6 |
| [European Union](#european-union) | 4 | 4 | 0 | 0 | 3 |
| [Finland](#finland) | 4 | 3 | 1 | 0 | 10 |
| [France](#france) | 13 | 8 | 5 | 0 | 16 |
| [Germany](#germany) | 15 | 9 | 6 | 0 | 12 |
| [Hungary](#hungary) | 19 | 6 | 13 | 0 | 12 |
| [Ireland](#ireland) | 0 | 0 | 0 | 0 | 4 |
| [Italy](#italy) | 16 | 11 | 5 | 0 | 12 |
| [Japan](#japan) | 9 | 8 | 1 | 0 | 6 |
| [Lithuania](#lithuania) | 7 | 4 | 3 | 0 | 10 |
| [Netherlands](#netherlands) | 10 | 6 | 4 | 0 | 15 |
| [Norway](#norway) | 10 | 7 | 3 | 0 | 8 |
| [Poland](#poland) | 14 | 9 | 4 | 1 | 7 |
| [Slovakia](#slovakia) | 8 | 6 | 2 | 0 | 12 |
| [South Korea](#south-korea) | 8 | 4 | 4 | 0 | 6 |
| [Spain](#spain) | 1 | 1 | 0 | 0 | 1 |
| [Switzerland](#switzerland) | 5 | 3 | 2 | 0 | 7 |
| [United Kingdom](#united-kingdom) | 17 | 10 | 7 | 0 | 8 |
| [United States](#united-states) | 17 | 13 | 4 | 0 | 7 |

## Austria

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2009-07 ↓ | ECB cuts to 1% and 12-month LTROs after the 2008 crisis (2009-05, medium) | ❌ no event | – | 2009-10 |
| 2011-07 ↓ | Euro crisis spreads to Italy and Spain; flight to safe core bonds (2011-07, medium) | ✅ match | 2011-04-07 ECB starts raising rates (-2.8 mo)<br>**2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (+0.2 mo)** |  |
| 2012-04 ↓ | Euro crisis flare-up (Spain) and ECB rate cuts (2012-04, low) | ❌ no event | – |  |
| 2014-05 ↓ | ECB negative deposit rate and QE expectations (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (+1.2 mo)** | 2014-05 |
| 2016-03 ↓ | ECB deposit cut and expanded QE; BoJ negative rates (2016-03, medium) | ❌ no event | – |  |
| 2016-12 ↑ | Global reflation after US election; ECB slows QE pace (2016-11, low) | ✅ match | **2016-11-08 Trump elected US president; global bond sell-off (-0.8 mo)** |  |
| 2019-04 ↓ | ECB dovish turn and global easing (2019-03, medium) | ❌ no event | – |  |
| 2022-04 ↑ | Inflation surge after Russia's invasion of Ukraine; ECB moves to end QE and hike (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-1.2 mo)**<br>2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+2.3 mo) |  |
| 2022-10 ↑ | ECB 75bp hikes (2022-09, medium) | ❌ no event | – | 2022-08 |
| 2023-12 ↓ | Falling inflation; markets price ECB cuts (2023-11, low) | ❌ no event | – |  |

Missed events (17):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008)
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2015-01-22 ECB announces QE (public sector purchases) + Heta (Hypo Alpe Adria bad bank) debt moratorium (1 Mar 2015)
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
| 2008-11 ↓ | Lehman Brothers collapse and central bank rate cuts (2008-09, medium) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-1.5 mo)** |  |
| 2009-11 ↓ | Low ECB rates and abundant liquidity after the crisis (2009-06, low) | ❌ no event | – |  |
| 2011-07 ↑ | Euro crisis contagion and Belgian political/Dexia stress (2011-07, low) | ✅ match | 2011-04-07 ECB starts raising rates (-2.8 mo)<br>**2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (+0.2 mo)** |  |
| 2012-07 ↓ | Draghi 'whatever it takes' and OMT (2012-07, high) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (+0.8 mo)** | 2012-05 |
| 2013-06 ↑ | Fed taper tantrum (2013-05, low) | ✅ match | **2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013) (-1.0 mo)** |  |
| 2014-11 ↓ | ECB negative rates and QE (announced Jan 2015) (2014-09, medium) | ✅ match | **2015-01-22 ECB announces QE (public sector purchases) (+2.7 mo)** | 2014-11 |
| 2019-03 ↓ | ECB dovish turn (TLTRO-III) and global easing (2019-03, medium) | ❌ no event | – |  |
| 2026-03 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** | 2026-03 |

Missed events (9):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2014-06-05 ECB introduces negative interest rates
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Canada

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2007-11 ↓ | Global credit crunch; BoC begins cutting (2007-08, medium) | ✅ match | 2007-08-09 BNP Paribas freezes funds; global credit crunch begins (-2.8 mo)<br>**2007-12-04 BoC starts cutting rates (+1.1 mo)** |  |
| 2008-11 ↓ | Lehman Brothers collapse and central bank rate cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) (-1.5 mo)** | 2008-11 |
| 2011-08 ↓ | US downgrade and euro crisis; flight to safety (2011-08, high) | ❌ no event | – | 2011-08 |
| 2015-01 ↓ | Oil price collapse and surprise BoC rate cut (2015-01, high) | ✅ match | **2014-11-27 OPEC declines to cut output; oil price collapse + BoC surprise rate cut (21 Jan 2015) (-1.2 mo)** |  |
| 2017-07 ↑ | BoC first rate hike since 2010 (2017-07, high) | ✅ match | **2017-07-12 BoC starts raising rates (+0.4 mo)** |  |
| 2018-01 ↑ | Further BoC hikes (Jan 2018) and global rise in yields (2018-01, medium) | ❌ no event | – |  |
| 2019-03 ↓ | BoC and Fed turn dovish (2019-01, medium) | ❌ no event | – |  |
| 2020-03 ↓ | COVID-19 shock; BoC cuts to 0.25% (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + BoC starts QE (27 Mar 2020) (-0.2 mo)** |  |
| 2022-01 ↑ | Inflation surge; BoC signals and starts hikes (2022-01, high) | ✅ match | **2021-10-27 BoC ends QE (-2.2 mo)**<br>2022-02-24 Russia invades Ukraine + BoC starts raising rates (2 Mar 2022) (+1.8 mo) *matched to the 2022-04 break* |  |
| 2022-04 ↑ | BoC 50bp hikes (2022-04, medium) | ✅ match | **2022-02-24 Russia invades Ukraine + BoC starts raising rates (2 Mar 2022) (-1.2 mo)** | 2022-04 |
| 2024-06 ↓ | BoC first rate cut (2024-06, high) | ✅ match | **2024-06-05 BoC starts cutting rates (+0.1 mo)** |  |
| 2025-02 ↓ | Continued BoC cuts and US tariff threats (2025-01, medium) | ✅ match | **2025-04-02 US 'Liberation Day' tariffs; global market turmoil (+2.0 mo)** |  |
| 2026-03 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** |  |

Missed events (6):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-06-01 BoC starts raising rates
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Czech Republic

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2007-05 ↑ | CNB rate hikes and global rise in yields (2007-05, medium) | – not scored | – |  |
| 2009-04 ↑ | CEE risk aversion in early 2009 (2009-02, low) | ❌ no event | – |  |
| 2009-11 ↓ | Easing of CEE crisis stress and CNB cuts (2009-12, medium) | ❌ no event | – | 2010-04 |
| 2012-07 ↓ | Euro-area relief (Draghi) and CNB cuts towards zero (2012-07, medium) | ✅ match | **2012-06-27 CNB resumes cutting rates (first cut since May 2010) (-0.1 mo)** | 2012-11 |
| 2014-03 ↓ | Euro-area disinflation and ECB easing; CNB at zero with koruna cap (2014-06, low) | ❌ no event | – |  |
| 2017-08 ↑ | CNB exits koruna floor and starts hiking (2017-08, high) | ✅ match | **2017-08-03 CNB starts raising rates (+0.1 mo)** |  |
| 2018-07 ↑ | Further CNB hikes (2018-06, low) | ❌ no event | – |  |
| 2019-06 ↓ | Global easing (ECB, Fed) (2019-06, medium) | ❌ no event | – |  |
| 2020-05 ↓ | COVID-19; CNB cuts to 0.25% (2020-03, medium) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-2.2 mo)** |  |
| 2021-03 ↑ | Global reflation trade (2021-02, low) | ❌ no event | – |  |
| 2021-10 ↑ | Large CNB hikes as inflation surges (2021-09, medium) | ❌ no event | – | 2021-11 |
| 2022-03 ↑ | Russia's invasion of Ukraine and further CNB hikes (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** |  |
| 2024-01 ↓ | CNB starts cutting rates (2023-12, medium) | ✅ match | **2023-12-21 CNB starts cutting rates (-0.4 mo)** |  |
| 2025-10 ↑ | Czech election won by ANO; looser fiscal outlook (2025-10, low) | ❌ no event | – |  |

Missed events (11):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2008-08-07 CNB starts cutting rates + Lehman Brothers collapses (global financial crisis) (15 Sep 2008)
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2013-11-07 CNB sets koruna floor (27 per euro)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2017-04-06 CNB ends koruna floor
- 2021-06-23 CNB starts raising rates
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-18 CNB starts raising rates + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Denmark

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2011-08 ↓ | Euro crisis safe-haven flows into Danish bonds (2011-08, medium) | ❌ no event | – | 2011-08 |
| 2012-07 ↓ | Danmarks Nationalbank sets negative CD rate (2012-07, high) | ✅ match | **2012-07-05 Danmarks Nationalbank introduces negative rates (+0.1 mo)** |  |
| 2016-06 ↓ | Brexit vote and ECB QE (2016-06, medium) | ❌ no event | – |  |
| 2018-01 ↑ | ECB halves QE purchases; global rise in yields (2018-01, low) | ❌ no event | – |  |
| 2019-02 ↓ | ECB dovish turn and global easing (2019-01, medium) | ❌ no event | – |  |
| 2022-01 ↑ | Global inflation; Fed hawkish pivot (2021-12, medium) | ❌ no event left | 2022-02-24 Russia invades Ukraine (+1.8 mo) *matched to the 2022-04 break* |  |
| 2022-04 ↑ | Inflation after Russia's invasion; ECB moves to hike (2022-02, medium) | ✅ match | **2022-02-24 Russia invades Ukraine (-1.2 mo)** |  |
| 2022-09 ↑ | ECB 75bp hikes (2022-09, medium) | ✅ match | **2022-07-21 Nationalbank starts raising rates (exits negative rates 8 Sep) (-1.4 mo)** | 2022-09 |
| 2023-12 ↓ | Falling inflation; markets price cuts (2023-11, medium) | ❌ no event | – |  |
| 2024-08 ↓ | ECB/Danmarks Nationalbank cuts and global rally (2024-06, medium) | ✅ match | **2024-06-06 Nationalbank starts cutting rates (-1.8 mo)** |  |
| 2025-11 ↑ | No clear cause known (possibly longer maturities auctioned) (low) | ❌ no event | – |  |
| 2026-04 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-1.1 mo)**<br>2026-06-11 Nationalbank starts raising rates + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (+2.3 mo) |  |

Missed events (6):

- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-06-11 Nationalbank starts raising rates + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## European Union

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2022-03 ↑ | Inflation after Russia's invasion; ECB moves to hike (2022-02, medium) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** |  |
| 2022-09 ↑ | ECB 75bp hikes (2022-09, medium) | ✅ match | **2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (-2.8 mo)** | 2022-09 |
| 2024-08 ↓ | ECB rate cuts and global rally (2024-06, medium) | ✅ match | **2024-06-06 ECB starts cutting rates (-1.8 mo)** |  |
| 2026-03 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** |  |

Missed events (3):

- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Finland

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2011-11 ↓ | Euro crisis safe-haven flows and ECB cuts (2011-11, low) | ✅ match | **2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011) (-0.0 mo)** | 2011-11 |
| 2022-03 ↑ | Inflation after Russia's invasion; ECB moves to hike (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-05 |
| 2022-09 ↑ | ECB 75bp hikes (2022-09, medium) | ✅ match | **2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (-2.8 mo)** |  |
| 2023-12 ↓ | Falling inflation; markets price ECB cuts (2023-11, low) | ❌ no event | – |  |

Missed events (10):

- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## France

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Lehman Brothers collapse and central bank rate cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-1.5 mo)** | 2008-12 |
| 2010-02 ↓ | Greek debt crisis; flight to core bonds (2009-12, medium) | ✅ match | **2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010) (+2.7 mo)** |  |
| 2011-01 ↑ | Global bond sell-off and ECB move to hike (Apr 2011) (2010-11, medium) | ❌ no event | – |  |
| 2011-06 ↓ | Euro crisis deepens; growth slowdown (2011-07, low) | ✅ match | 2011-04-07 ECB starts raising rates (-1.8 mo)<br>**2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (+1.2 mo)** |  |
| 2012-06 ↓ | Draghi 'whatever it takes' and ECB cut to 0.75% (2012-07, medium) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (+1.8 mo)** | 2012-07 |
| 2014-05 ↓ | ECB negative deposit rate and QE expectations (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (+1.2 mo)** |  |
| 2016-02 ↓ | ECB deposit cuts and BoJ negative rates (2015-12, low) | ❌ no event | – |  |
| 2019-03 ↓ | ECB dovish turn and global easing (2019-03, medium) | ❌ no event | – |  |
| 2022-02 ↑ | Inflation surge, Russia's invasion; ECB hawkish turn (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** |  |
| 2022-06 ↑ | ECB announces end of QE and hikes (2022-06, medium) | ✅ match | **2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+0.3 mo)** | 2022-06 |
| 2022-09 ↑ | ECB 75bp hikes (2022-09, low) | ❌ no event left | 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (-2.8 mo) *matched to the 2022-06 break* |  |
| 2023-11 ↓ | Falling inflation; markets price ECB cuts (2023-11, low) | ❌ no event | – |  |
| 2026-04 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-1.1 mo)**<br>2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (+2.3 mo) |  |

Missed events (16):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2017-04-23 French election first round (Macron v Le Pen); OAT spread narrows sharply
- 2018-06-14 ECB announces end of net asset purchases
- 2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates + Macron calls snap election (9 Jun 2024)
- 2024-12-02 Barnier forces budget; government toppled (4 Dec)
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2025-08-25 Bayrou calls confidence vote; government falls (8 Sep); Lecornu resigns (6 Oct)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Germany

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-10 ↓ | Lehman Brothers collapse and central bank rate cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-0.5 mo)** |  |
| 2010-05 ↓ | Greek bailout and euro crisis; flight to Bunds (2010-05, medium) | ✅ match | **2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010) (-0.3 mo)** |  |
| 2011-01 ↑ | Global bond sell-off and ECB move to hike (Apr 2011) (2010-11, medium) | ❌ no event | – |  |
| 2011-08 ↓ | Euro crisis spreads and US downgrade; flight to Bunds (2011-08, high) | ✅ match | **2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (-0.8 mo)**<br>2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011) (+3.0 mo) |  |
| 2013-06 ↑ | Fed taper tantrum (2013-05, low) | ✅ match | **2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013) (-1.0 mo)** |  |
| 2014-08 ↓ | ECB negative rates and QE expectations (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (-1.9 mo)** | 2014-11 |
| 2015-12 ↓ | ECB deposit rate cut (2015-12, low) | ❌ no event | – |  |
| 2017-03 ↑ | Global reflation; euro-area recovery (2016-11, low) | ❌ no event | – |  |
| 2018-12 ↓ | Global sell-off and central banks turn dovish (2018-12, medium) | ❌ no event | – |  |
| 2019-05 ↓ | Trade war escalation and ECB easing signals (2019-05, medium) | ❌ no event | – |  |
| 2022-02 ↑ | Inflation surge, Russia's invasion; ECB hawkish turn (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** |  |
| 2022-04 ↑ | ECB moves to end QE and hike (2022-04, medium) | ✅ match | 2022-02-24 Russia invades Ukraine (-1.2 mo) *matched to the 2022-02 break*<br>**2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+2.3 mo)** |  |
| 2022-09 ↑ | ECB 75bp hikes (2022-09, medium) | ❌ no event left | 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (-2.8 mo) *matched to the 2022-04 break* | 2022-09 |
| 2024-08 ↓ | ECB rate cuts and global rally (2024-06, low) | ✅ match | **2024-06-06 ECB starts cutting rates (-1.8 mo)** |  |
| 2026-02 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (+0.9 mo)** |  |

Missed events (12):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Hungary

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-02 ↑ | Global credit stress; MNB drops forint band, inflation (2008-02, medium) | ✅ match | **2008-02-25 Hungary abolishes forint band (free float) + MNB starts raising rates (31 Mar 2008) (+0.8 mo)** |  |
| 2009-02 ↑ | Hungarian bond market freeze and IMF/EU rescue (2008-10, medium) | ❌ no event | – |  |
| 2009-07 ↓ | Crisis eases; MNB starts cutting (2009-07, high) | ❌ no event | – |  |
| 2011-11 ↑ | Downgrade to junk and clash with EU/IMF (2011-11, high) | ✅ match | **2011-11-17 Hungary seeks IMF/EU aid; Moody's cuts to junk (24 Nov); MNB hikes (29 Nov) (+0.5 mo)** |  |
| 2012-07 ↓ | Global relief (Draghi) and MNB cutting cycle (2012-08, medium) | ✅ match | **2012-08-28 MNB starts cutting rates (+1.9 mo)** | 2012-10 |
| 2014-05 ↓ | Continued MNB cuts and ECB easing (2014-06, medium) | ❌ no event | – | 2014-06 |
| 2014-11 ↓ | ECB QE expectations (2014-11, low) | ❌ no event | – |  |
| 2016-02 ↓ | New MNB easing cycle (2016-03, medium) | ❌ no event | – |  |
| 2017-09 ↓ | MNB unconventional easing (IRS, mortgage bond purchases) (2017-09, low) | ❌ no event | – |  |
| 2018-07 ↑ | Emerging market sell-off (2018-05, medium) | ❌ no event | – |  |
| 2019-02 ↓ | Global easing (Fed pivot) (2019-01, medium) | ❌ no event | – |  |
| 2019-06 ↓ | ECB/Fed easing; MNB dovish (2019-06, low) | ❌ no event | – |  |
| 2021-03 ↑ | Global reflation trade (2021-02, low) | ❌ no event | – |  |
| 2021-10 ↑ | MNB hikes as inflation rises (2021-06, medium) | ❌ no event | – |  |
| 2022-03 ↑ | Russia's invasion of Ukraine; inflation, forint slide (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-01 |
| 2022-07 ↑ | Forint crisis; MNB hikes base rate to 10.75% (2022-07, medium) | ❌ no event | – |  |
| 2023-05 ↓ | MNB starts easing (2023-05, medium) | ✅ match | **2023-03-10 Silicon Valley Bank fails; banking stress + MNB starts easing (cuts top of rate corridor) (25 Apr 2023) (-1.7 mo)** |  |
| 2023-12 ↓ | MNB cuts and global rally (2023-11, medium) | ❌ no event | – |  |
| 2026-04 ↓ | April 2026 parliamentary election; market rally on the outcome (2026-04, low) | ✅ match | **2026-02-24 MNB starts cutting rates + US and Israel attack Iran; Strait of Hormuz closed, oil surges (28 Feb 2026) + Orban loses election; forint and bonds rally (12 Apr 2026) (-1.2 mo)** |  |

Missed events (12):

- 2007-06-25 MNB starts cutting rates + BNP Paribas freezes funds; global credit crunch begins (9 Aug 2007)
- 2008-09-15 Lehman Brothers collapses (global financial crisis) + MNB emergency hike; IMF/EU bailout for Hungary (28 Oct) (22 Oct 2008)
- 2010-11-29 MNB starts raising rates
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-05-20 Fitch returns Hungary to investment grade
- 2016-11-08 Trump elected US president; global bond sell-off
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + MNB starts government bond purchases (QE) (7 Apr 2020)
- 2020-06-23 MNB cuts base rate (first cut since 2016)
- 2021-06-22 MNB starts raising rates
- 2022-10-14 Forint slump; MNB emergency 18% deposit tender
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Ireland

No blind LLM breaks.

Missed events (4):

- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)

## Italy

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Lehman Brothers collapse and central bank rate cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-1.5 mo)** |  |
| 2009-06 ↓ | ECB cuts to 1% and 12-month LTROs (2009-05, medium) | ❌ no event | – |  |
| 2010-11 ↑ | Irish crisis contagion (2010-11, medium) | ❌ no event | – |  |
| 2011-07 ↑ | Euro crisis spreads to Italy (2011-07, high) | ✅ match | 2011-04-07 ECB starts raising rates (-2.8 mo)<br>**2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011) (+0.2 mo)** |  |
| 2012-09 ↓ | Draghi 'whatever it takes' and OMT (2012-07, high) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (-1.2 mo)** |  |
| 2013-11 ↓ | ECB rate cut to 0.25%; spreads tighten (2013-11, medium) | ❌ no event | – | 2013-11 |
| 2014-08 ↓ | ECB negative rates and QE expectations (2014-06, medium) | ✅ match | **2014-06-05 ECB introduces negative interest rates (-1.9 mo)** |  |
| 2016-11 ↑ | US election and Italian referendum risk (2016-11, medium) | ✅ match | **2016-11-08 Trump elected US president; global bond sell-off (+0.2 mo)** |  |
| 2018-05 ↑ | Populist coalition government (2018-05, high) | ✅ match | **2018-05-27 Italian government crisis (Savona veto); worst bond day since 1992 + ECB announces end of net asset purchases (14 Jun 2018) (+0.9 mo)** |  |
| 2019-07 ↓ | ECB easing signals; then new PD-M5S government (2019-06, high) | ✅ match | **2019-08-08 Salvini pulls support for Italian government + ECB cuts deposit rate to -0.5% and restarts QE (12 Sep 2019) (+1.2 mo)** |  |
| 2020-09 ↓ | EU Recovery Fund and PEPP (2020-07, medium) | ❌ no event | – |  |
| 2022-01 ↑ | Global inflation; ECB hawkish turn (2021-12, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+1.8 mo)** |  |
| 2022-06 ↑ | ECB announces hikes; Italian spread widening (2022-06, medium) | ✅ match | **2022-06-09 ECB announces end of QE and first hike + Draghi government collapses (resigns 21 Jul) (14 Jul 2022) + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+0.3 mo)** | 2022-05 |
| 2023-12 ↓ | Falling inflation; markets price ECB cuts (2023-11, medium) | ❌ no event | – |  |
| 2024-08 ↓ | ECB rate cuts and global rally (2024-06, medium) | ✅ match | **2024-06-06 ECB starts cutting rates (-1.8 mo)** |  |
| 2026-03 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** |  |

Missed events (12):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + Italian 10-year yield above 7%; Berlusconi resigns (12 Nov) (9 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011)
- 2013-02-25 Italian election gives hung parliament + US taper tantrum (Fed signals slower bond buying) (22 May 2013)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2018-09-27 Italy sets 2.4% deficit target, clash with EU
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2021-02-02 Conte government falls; Draghi asked to form government
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Japan

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Lehman Brothers collapse and central bank rate cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + BoJ cuts rates (31 Oct 2008) (-1.5 mo)** |  |
| 2014-12 ↓ | BoJ expands QQE (2014-10, low) | ❌ no event | – | 2014-06 |
| 2016-02 ↓ | BoJ negative interest rate (2016-01, high) | ✅ match | **2016-01-29 BoJ introduces negative interest rates (-0.1 mo)** |  |
| 2016-08 ↑ | JGB sell-off before BoJ yield curve control (2016-07, low) | ✅ match | **2016-09-21 BoJ introduces yield-curve control + Trump elected US president; global bond sell-off (8 Nov 2016) (+1.7 mo)** |  |
| 2023-01 ↑ | BoJ widens YCC band (2022-12, medium) | ✅ match | **2022-12-20 BoJ widens YCC band (surprise) + Silicon Valley Bank fails; banking stress (10 Mar 2023) (-0.4 mo)** |  |
| 2024-05 ↑ | BoJ ends negative rates and YCC (2024-03, medium) | ✅ match | **2024-03-19 BoJ ends negative rates and yield-curve control (-1.4 mo)** | 2024-05 |
| 2025-01 ↑ | BoJ hikes to 0.5% (2025-01, medium) | ✅ match | **2025-04-02 US 'Liberation Day' tariffs; global market turmoil (+3.0 mo)** |  |
| 2025-10 ↑ | Takaichi becomes LDP leader; fiscal expansion fears (2025-10, medium) | ✅ match | **2025-09-07 Ishiba resigns + Takaichi wins LDP leadership; JGB and yen sell-off (4 Oct 2025) (-0.8 mo)** |  |
| 2026-01 ↑ | BoJ hike (Dec 2025) and fiscal worries (2025-12, low) | ✅ match | **2026-01-13 Takaichi snap-election plan; super-long JGB rout (election 8 Feb) + US and Israel attack Iran; Strait of Hormuz closed, oil surges (28 Feb 2026) (+0.4 mo)** | 2025-12 |

Missed events (6):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-10-05 BoJ comprehensive easing (asset purchases, zero rates)
- 2013-04-04 BoJ launches QQE + US taper tantrum (Fed signals slower bond buying) (22 May 2013)
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide
- 2022-02-24 Russia invades Ukraine
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Lithuania

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2012-09 ↓ | Draghi 'whatever it takes' and OMT (2012-07, medium) | ❌ no event | – | 2012-09 |
| 2014-09 ↓ | Euro adoption approved and ECB negative rates/QE (2014-07, medium) | ✅ match | **2014-06-04 EU backs Lithuania joining the euro in 2015 (Council decision 23 Jul) (-2.9 mo)** | 2014-09 |
| 2019-07 ↓ | ECB easing signals (2019-06, medium) | ✅ match | **2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE (+2.4 mo)** |  |
| 2022-02 ↑ | Inflation surge, Russia's invasion; ECB hawkish turn (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** | 2022-06 |
| 2022-10 ↑ | ECB 75bp hikes (2022-09, medium) | ❌ no event | – |  |
| 2024-01 ↓ | Falling inflation; markets price ECB cuts (2023-11, medium) | ❌ no event | – |  |
| 2024-09 ↓ | ECB rate cuts (2024-06, low) | ✅ match | **2024-06-06 ECB starts cutting rates (-2.9 mo)** |  |

Missed events (10):

- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2015-01-22 ECB announces QE (public sector purchases)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Netherlands

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Lehman Brothers collapse and central bank rate cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + ECB starts cutting rates (coordinated cut) (8 Oct 2008) (-1.5 mo)** | 2008-11 |
| 2010-01 ↓ | Greek debt crisis; flight to core bonds (2009-12, medium) | ❌ no event | – |  |
| 2012-01 ↓ | Euro crisis safe-haven flows; ECB cuts (2011-11, medium) | ✅ match | **2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011) (-2.0 mo)** | 2011-12 |
| 2013-07 ↑ | Fed taper tantrum (2013-05, low) | ✅ match | **2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013) (-2.0 mo)** |  |
| 2015-01 ↓ | ECB QE announced (2015-01, medium) | ✅ match | **2015-01-22 ECB announces QE (public sector purchases) (+0.7 mo)** |  |
| 2017-09 ↑ | ECB signals QE taper (2017-06, low) | ❌ no event | – |  |
| 2022-03 ↑ | Inflation after Russia's invasion; ECB moves to hike (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** |  |
| 2022-10 ↑ | ECB 75bp hikes (2022-09, medium) | ❌ no event | – | 2022-07 |
| 2024-01 ↓ | Falling inflation; markets price ECB cuts (2023-11, medium) | ❌ no event | – |  |
| 2026-04 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-1.1 mo)**<br>2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026) (+2.3 mo) |  |

Missed events (15):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2012-04-23 Dutch government collapses over budget cuts
- 2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012)
- 2014-06-05 ECB introduces negative interest rates
- 2016-11-08 Trump elected US president; global bond sell-off
- 2018-06-14 ECB announces end of net asset purchases
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Norway

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2008-11 ↓ | Lehman Brothers collapse and Norges Bank cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + Norges Bank starts cutting rates (15 Oct 2008) (-1.5 mo)** |  |
| 2010-03 ↓ | Euro crisis and low global yields (2010-05, low) | ❌ no event | – | 2010-03 |
| 2012-01 ↓ | Euro crisis safe-haven flows; Norges Bank cuts (2011-12, medium) | ✅ match | **2011-12-14 Norges Bank starts cutting rates (-0.6 mo)** |  |
| 2013-06 ↑ | Fed taper tantrum (2013-05, medium) | ✅ match | **2013-05-22 US taper tantrum (Fed signals slower bond buying) (-0.3 mo)** |  |
| 2014-11 ↓ | Oil price collapse; Norges Bank cut (2014-11, high) | ✅ match | **2014-11-27 OPEC declines to cut output; oil price collapse + Norges Bank resumes cutting rates (11 Dec 2014) (+0.9 mo)** | 2014-11 |
| 2020-03 ↓ | COVID-19 shock; Norges Bank cuts to zero (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2021-03 ↑ | Global reflation; Norges Bank signals hikes (2021-02, medium) | ❌ no event | – |  |
| 2022-05 ↑ | Inflation surge; Norges Bank hikes (2022-03, medium) | ✅ match | **2022-02-24 Russia invades Ukraine (-2.2 mo)** | 2022-05 |
| 2022-08 ↑ | Larger Norges Bank hikes (2022-06, low) | ❌ no event | – |  |
| 2026-04 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges + Norges Bank starts raising rates (7 May 2026) (-1.1 mo)** |  |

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
| 2007-06 ↑ | NBP rate hikes (2007-04, medium) | – not scored | 2007-04-25 NBP starts raising rates (-1.2 mo)<br>2007-08-09 BNP Paribas freezes funds; global credit crunch begins (+2.3 mo) |  |
| 2008-12 ↓ | Lehman Brothers collapse and NBP cuts (2008-11, medium) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + NBP starts cutting rates (26 Nov 2008) (-2.5 mo)** |  |
| 2010-03 ↓ | No clear cause known (improving sentiment after the crisis) (low) | ❌ no event | – |  |
| 2012-07 ↓ | Draghi 'whatever it takes'; NBP cuts (2012-07, high) | ❌ no event | – | 2012-12 |
| 2014-10 ↓ | NBP cut and ECB QE expectations (2014-10, medium) | ✅ match | **2014-10-08 NBP resumes cutting rates (+0.2 mo)** |  |
| 2016-11 ↑ | US election and global reflation (2016-11, medium) | ✅ match | **2016-11-08 Trump elected US president; global bond sell-off (+0.2 mo)** |  |
| 2019-02 ↓ | Global easing (Fed pivot) (2019-01, medium) | ❌ no event | – |  |
| 2020-03 ↓ | COVID-19; NBP cuts to near zero (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2021-05 ↑ | Global reflation; inflation picks up (2021-02, low) | ❌ no event | – |  |
| 2022-01 ↑ | NBP hiking cycle (2021-10, high) | ✅ match | **2021-10-06 NBP starts raising rates (-2.9 mo)**<br>2022-02-24 Russia invades Ukraine (+1.8 mo) *matched to the 2022-03 break* |  |
| 2022-03 ↑ | Russia's invasion of Ukraine; large NBP hikes (2022-02, medium) | ✅ match | **2022-02-24 Russia invades Ukraine (-0.2 mo)** | 2022-02 |
| 2023-07 ↓ | Disinflation; NBP starts cutting (Sep 2023) (2023-09, medium) | ✅ match | **2023-09-06 NBP starts cutting rates (surprise 75bp) + Polish election: pro-EU opposition wins (15 Oct 2023) (+2.2 mo)** |  |
| 2025-04 ↓ | NBP starts new cutting cycle (2025-05, medium) | ✅ match | **2025-04-02 US 'Liberation Day' tariffs; global market turmoil + NBP resumes cutting rates (7 May 2025) (+0.0 mo)** |  |
| 2026-03 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** |  |

Missed events (7):

- 2007-04-25 NBP starts raising rates
- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins
- 2011-01-19 NBP starts raising rates
- 2012-11-07 NBP starts cutting rates
- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## Slovakia

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2012-02 ↓ | ECB three-year LTROs (2011-12, low) | ✅ match | **2011-10-31 Greek PM calls bailout referendum; euro crisis peaks + ECB starts cutting rates (Draghi) (3 Nov 2011) + ECB announces 3-year LTROs (8 Dec 2011) (-3.1 mo)** | 2012-02 |
| 2012-09 ↓ | Draghi 'whatever it takes' and OMT (2012-07, medium) | ✅ match | **2012-07-26 ECB 'whatever it takes' (Draghi) + ECB announces OMT (6 Sep 2012) (-1.2 mo)** |  |
| 2014-03 ↓ | ECB easing and negative rates (2014-06, medium) | ❌ no event | – | 2014-03 |
| 2015-01 ↓ | ECB QE announced (2015-01, low) | ✅ match | **2015-01-22 ECB announces QE (public sector purchases) (+0.7 mo)** |  |
| 2016-11 ↑ | US election and global reflation (2016-11, medium) | ✅ match | **2016-11-08 Trump elected US president; global bond sell-off (+0.2 mo)** |  |
| 2019-06 ↓ | ECB easing signals (2019-06, medium) | ❌ no event | – |  |
| 2022-02 ↑ | Inflation surge, Russia's invasion; ECB hawkish turn (2022-02, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** |  |
| 2022-06 ↑ | ECB announces hikes (2022-06, medium) | ✅ match | **2022-06-09 ECB announces end of QE and first hike + ECB first hike since 2011; TPI anti-fragmentation tool (21 Jul 2022) (+0.3 mo)** | 2022-06 |

Missed events (12):

- 2010-04-23 Greece requests EU/IMF bailout; euro debt crisis begins (S&P cuts Greece to junk 27 Apr) + ECB starts buying government bonds (SMP); EFSF agreed (10 May 2010)
- 2011-04-07 ECB starts raising rates
- 2011-07-08 Euro crisis spreads to Italy and Spain + Second Greek bailout with private-sector losses (21 Jul 2011) + ECB extends bond buying to Italy and Spain (7 Aug 2011)
- 2013-05-02 ECB resumes cutting rates (first cut since Jul 2012) + US taper tantrum (22 May 2013)
- 2014-06-05 ECB introduces negative interest rates
- 2019-09-12 ECB cuts deposit rate to -0.5% and restarts QE
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide + ECB launches PEPP (18 Mar 2020) + Franco-German proposal for joint EU recovery fund (NGEU) (18 May 2020)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-06-06 ECB starts cutting rates
- 2025-03-04 Germany agrees debt-brake reform and EUR 500bn fund; worst Bund sell-off since 1990 + US 'Liberation Day' tariffs; global market turmoil (2 Apr 2025)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## South Korea

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2018-07 ↓ | US-China trade war and domestic slowdown (2018-07, low) | ❌ no event | – |  |
| 2019-06 ↓ | BoK cuts and trade war (2019-07, medium) | ✅ match | **2019-07-18 BoK starts cutting rates (+1.5 mo)** |  |
| 2020-03 ↓ | COVID-19; BoK emergency cut (2020-03, medium) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2021-07 ↑ | BoK starts hiking (2021-08, medium) | ✅ match | **2021-08-26 BoK starts raising rates (+1.8 mo)** |  |
| 2022-01 ↑ | Global inflation; further BoK hikes (2022-01, medium) | ✅ match | **2022-02-24 Russia invades Ukraine (+1.8 mo)** | 2022-03 |
| 2022-09 ↑ | BoK 50bp hike and credit-market stress (2022-10, low) | ❌ no event | – |  |
| 2024-07 ↓ | Markets price BoK cuts (first cut Oct 2024) (2024-10, medium) | ❌ no event | – |  |
| 2025-11 ↑ | BoK signals end of easing; global rise in yields (2025-11, low) | ❌ no event | – |  |

Missed events (6):

- 2018-11-30 BoK resumes raising rates (first hike in 12 months)
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-10-11 BoK starts cutting rates + Martial law declared in South Korea (3 Dec 2024)
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz + BoK starts raising rates (16 Jul 2026)

## Spain

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2026-03 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** | 2026-06 |

Missed events (1):

- 2026-06-11 ECB starts raising rates (energy-driven inflation) + US-Iran ceasefire collapses; new attacks in Strait of Hormuz (8 Jul 2026)

## Switzerland

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2017-03 ↑ | Global reflation after US election (2016-11, low) | ❌ no event | – | 2016-10 |
| 2022-02 ↑ | Global inflation; SNB tightening (first hike Jun 2022) (2022-01, high) | ✅ match | **2022-02-24 Russia invades Ukraine (+0.8 mo)** | 2022-04 |
| 2024-02 ↓ | SNB starts cutting (2024-03, medium) | ✅ match | **2024-03-21 SNB starts cutting rates (+1.6 mo)** |  |
| 2024-09 ↓ | Further SNB cuts (2024-09, low) | ❌ no event | – | 2024-08 |
| 2025-07 ↓ | SNB cuts to 0% (2025-06, low) | ✅ match | **2025-04-02 US 'Liberation Day' tariffs; global market turmoil (-3.0 mo)** |  |

Missed events (7):

- 2013-05-22 US taper tantrum (Fed signals slower bond buying)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide
- 2022-06-16 SNB first hike since 2007 (exits negative rates Sep)
- 2023-03-10 Silicon Valley Bank fails; banking stress + Credit Suisse rescued by UBS takeover (19 Mar 2023)
- 2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## United Kingdom

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2007-12 ↓ | Credit crunch; BoE starts cutting (2007-12, low) | ✅ match | **2007-12-06 BoE starts cutting rates (+0.2 mo)** |  |
| 2008-11 ↓ | Lehman Brothers collapse and BoE cuts (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) (-1.5 mo)** | 2008-11 |
| 2009-07 ↑ | Recovery hopes and heavy gilt supply (2009-03, low) | ❌ no event | – |  |
| 2011-08 ↓ | Euro crisis and US downgrade; BoE QE2 (2011-08, medium) | ✅ match | **2011-10-06 BoE restarts QE (+2.2 mo)** |  |
| 2013-07 ↑ | Fed taper tantrum and recovery (2013-05, high) | ✅ match | **2013-05-22 US taper tantrum (Fed signals slower bond buying) (-1.3 mo)** |  |
| 2014-12 ↓ | Oil price collapse and global yield fall (2014-11, medium) | ❌ no event | – |  |
| 2016-03 ↓ | Brexit referendum risk and global risk-off (2016-02, medium) | ❌ no event | – | 2015-12 |
| 2019-06 ↓ | Global easing and no-deal Brexit fears (2019-05, medium) | ❌ no event | – |  |
| 2020-04 ↓ | COVID-19; BoE cuts to 0.1% and QE (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-1.2 mo)** |  |
| 2021-03 ↑ | Global reflation trade (2021-02, medium) | ❌ no event | – |  |
| 2021-10 ↑ | BoE signals hikes (first hike Dec 2021) (2021-09, medium) | ✅ match | **2021-12-16 BoE starts raising rates + Russia invades Ukraine (24 Feb 2022) (+2.5 mo)** |  |
| 2022-04 ↑ | BoE hiking cycle (2022-02, medium) | ❌ no event | – |  |
| 2022-09 ↑ | Mini-budget gilt crisis (2022-09, high) | ✅ match | **2022-09-23 UK mini-budget gilt crisis (BoE gilt buying 28 Sep) (+0.7 mo)** | 2022-09 |
| 2023-06 ↑ | UK inflation surprise; BoE 50bp hike (2023-05, medium) | ✅ match | **2023-03-10 Silicon Valley Bank fails; banking stress (-2.7 mo)** |  |
| 2023-12 ↓ | Falling inflation; markets price cuts (2023-11, low) | ❌ no event | – |  |
| 2024-11 ↑ | Autumn Budget raises borrowing (2024-10, low) | ✅ match | **2024-08-01 BoE starts cutting rates (-3.0 mo)** |  |
| 2026-04 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges + Starmer leadership crisis; gilt yields highest since 2008 (resigns 22 Jun) (12 May 2026) (-1.1 mo)** |  |

Missed events (8):

- 2007-08-09 BNP Paribas freezes funds; global credit crunch begins + Northern Rock bank run; BoE emergency support (14 Sep 2007)
- 2009-03-05 BoE cuts to 0.5% and starts QE
- 2016-06-23 Brexit referendum + BoE cuts rate and restarts QE (4 Aug 2016)
- 2016-11-08 Trump elected US president; global bond sell-off
- 2017-11-02 BoE first hike in a decade
- 2018-08-02 BoE raises rates after a 9-month pause
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
- 2026-07-08 US-Iran ceasefire collapses; new attacks in Strait of Hormuz

## United States

| Break | LLM's cause (its date, confidence) | Result | Events within ±3 months | Ruptures |
|---|---|---|---|---|
| 2007-08 ↓ | Subprime credit crunch; Fed starts cutting (2007-08, high) | ✅ match | **2007-08-09 BNP Paribas freezes funds; global credit crunch begins + Fed starts cutting rates (18 Sep 2007) (+0.3 mo)** |  |
| 2008-01 ↓ | Fed emergency and large rate cuts (2008-01, medium) | ✅ match | **2008-03-16 Bear Stearns rescue; Fed lends to dealers (+2.5 mo)** |  |
| 2008-11 ↓ | Lehman Brothers collapse; Fed cuts to zero (2008-09, high) | ✅ match | **2008-09-15 Lehman Brothers collapses (global financial crisis) + Fed announces QE1 (agency debt and MBS) (25 Nov 2008) (-1.5 mo)** | 2008-11 |
| 2009-06 ↑ | Recovery hopes and heavy Treasury supply (2009-03, medium) | ✅ match | **2009-03-18 Fed to buy Treasuries (QE1 expanded) (-2.5 mo)** |  |
| 2010-05 ↓ | Euro crisis flight to safety (2010-05, medium) | ❌ no event | – |  |
| 2010-12 ↑ | Post-QE2 sell-off and tax-cut extension (2010-11, medium) | ✅ match | **2010-11-03 Fed announces QE2 (-0.9 mo)** |  |
| 2011-08 ↓ | US downgrade, euro crisis; Fed date-based guidance (2011-08, high) | ✅ match | **2011-08-05 S&P downgrades US after debt-ceiling crisis + Fed Operation Twist (21 Sep 2011) (+0.1 mo)** |  |
| 2013-06 ↑ | Fed taper tantrum (2013-05, high) | ✅ match | **2013-05-22 US taper tantrum (Fed signals slower bond buying) (-0.3 mo)** |  |
| 2016-12 ↑ | US election and Fed hike (2016-11, medium) | ✅ match | **2016-11-08 Trump elected US president; global bond sell-off (-0.8 mo)** |  |
| 2018-01 ↑ | Fed hikes and tax cuts (2017-12, medium) | ❌ no event | – |  |
| 2019-06 ↓ | Fed pivots to cuts amid trade war (2019-05, medium) | ✅ match | **2019-07-31 Fed starts cutting rates; ends QT (+2.0 mo)** |  |
| 2020-03 ↓ | COVID-19; Fed cuts to zero and QE (2020-03, high) | ✅ match | **2020-02-24 COVID-19 market crash (pandemic declared 11 Mar); emergency rate cuts and QE worldwide (-0.2 mo)** |  |
| 2021-03 ↑ | Reflation trade, vaccines and fiscal stimulus (2021-02, medium) | ❌ no event | – |  |
| 2022-01 ↑ | Fed hawkish pivot; hikes from Mar 2022 (2021-12, high) | ✅ match | 2021-11-03 Fed starts tapering QE (-1.9 mo)<br>**2022-02-24 Russia invades Ukraine + Fed starts raising rates (16 Mar 2022) + Fed announces QT from June (4 May 2022) (+1.8 mo)** |  |
| 2022-09 ↑ | Fed 75bp hikes; Jackson Hole (2022-08, medium) | ❌ no event | – | 2022-06 |
| 2025-08 ↓ | Weak jobs data; Fed resumes cuts (2025-08, low) | ✅ match | **2025-09-17 Fed resumes cutting after 9-month pause + Fed announces end of QT (1 Dec) (29 Oct 2025) (+1.5 mo)** |  |
| 2026-03 ↑ | No clear cause known (broad rise in yields in 2026) (low) | ✅ match | **2026-02-28 US and Israel attack Iran; Strait of Hormuz closed, oil surges (-0.0 mo)** |  |

Missed events (7):

- 2012-09-13 Fed announces QE3
- 2013-12-18 Fed starts tapering QE3
- 2015-12-16 Fed first rate hike since 2006
- 2021-11-03 Fed starts tapering QE
- 2023-03-10 Silicon Valley Bank fails; banking stress
- 2024-09-18 Fed starts cutting rates + Trump re-elected; Treasury yields jump (5 Nov 2024)
- 2025-04-02 US 'Liberation Day' tariffs; global market turmoil
