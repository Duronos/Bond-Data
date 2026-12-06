"""
Compare an LLM's own break list (results/llm/<folder>/breaks.csv, made by
reading the data without ruptures) with the breaks ruptures found. Two lists:

    blind          a fresh agent with only the yield data and its own
                   knowledge: no internet, no results, no events lists (main)
    first_list     the first list, made in the session that built the
                   analysis (it had seen earlier ruptures results)

Run from the project root, after breaks.py:
    python model_testing/compare_llm.py                  # both lists
    python model_testing/compare_llm.py blind            # one list

Two comparisons, both with the one-to-one matching of scoring.py:

1. Against each events list (events.csv within ±6 months, events_v2.csv
   within ±3): precision, recall and F1 for ruptures (main setting), all
   LLM breaks and the LLM's breaks by confidence, each against its own
   random baseline. The side-by-side table uses events_v2.csv.
2. Agreement within ±6 months, the LLM's list as the reference: TP = a ruptures break
   the LLM also marked, FP = ruptures only, FN = LLM only.

Only LLM breaks that ruptures could have found count: inside a stretch it
analysed, and not within 6 months of the stretch's start or end. The others
are listed with ruptures_could_see = False.

Writes into each list's folder: comparison.json (the numbers),
comparison.csv (every break side by side, main setting),
llm_vs_ruptures.png, and review.md / review.csv (every LLM break with the
events_v2.csv events within ±3 months of it, and the events it missed).
"""

import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import breaks  # noqa: E402  (load_stretches, COUNTRIES, in_scope)
import scoring  # noqa: E402

RESULTS = HERE / "results"
EVENTS = HERE / "events"
RUPTURES = RESULTS / "events_v2"  # ruptures' breaks (the same for every events list)
LISTS = {"blind": "blind LLM", "first_list": "first LLM list"}  # folder in results/llm/: name on charts
MAIN = "auction_yield_intermediate_pen2"
SETTINGS = ["auction_yield_intermediate_pen0.5", "auction_yield_intermediate_pen1", MAIN]
CAUSE_MONTHS = 3  # LLM cause within this many months of the matched event = same cause
EVENT_LISTS = [(f, breaks.WINDOWS[f]) for f in ["events.csv", "events_v2.csv"]]  # (file, ± months)


def load_breaks(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path).fillna("")
    df["break_month"] = pd.to_datetime(df["break_month"].astype(str).str[:7])
    return df.reset_index(drop=True)


def pair(a: pd.DataFrame, b: pd.DataFrame) -> list[tuple[int, int]]:
    """One-to-one matches (index in a, index in b) within ±6 months, per country."""
    pairs = []
    for country in set(a["country"]) & set(b["country"]):
        x, y = a[a["country"] == country], b[b["country"] == country]
        pairs += [(x.index[i], y.index[j]) for i, j in scoring.match(list(x["break_month"]), list(y["break_month"]))]
    return pairs


def visible(country: str, month: pd.Timestamp, stretches: dict, min_months: int = 6) -> bool:
    """
    Could ruptures have put a break here? Only inside a stretch it analysed,
    and not within min_months of the stretch's start or end (no segment may
    be shorter than that).
    """
    return any(s.index[0] + pd.DateOffset(months=min_months) <= month
               <= s.index[-1] - pd.DateOffset(months=min_months - 1)
               for s in stretches.get(country, []))


def by_country(df: pd.DataFrame) -> dict:
    return {c: list(g["break_month"]) for c, g in df.groupby("country")}


def agreement(llm: pd.DataFrame, rup: pd.DataFrame) -> dict:
    """Ruptures scored against the LLM's list as the reference."""
    pairs = pair(llm, rup)
    tp = len(pairs)
    fp, fn = len(rup) - tp, len(llm) - tp
    precision, recall, f1 = scoring.prf(tp, fp, fn)
    matched = {i for i, _ in pairs}
    by_conf = {}
    for c in ["high", "medium", "low"]:
        idx = llm.index[llm["confidence"] == c]
        by_conf[f"recall_llm_{c}"] = sum(i in matched for i in idx) / len(idx) if len(idx) else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "precision": precision, "recall": recall, "f1": f1, **by_conf}


def main():
    for folder in sys.argv[1:] or LISTS:
        if (RESULTS / "llm" / folder / "breaks.csv").exists():
            compare(RESULTS / "llm" / folder, LISTS.get(folder, folder))


def compare(LLM: Path, name: str):
    all_llm = load_breaks(LLM / "breaks.csv")
    # Every country with 2-10 year yields, including any where the LLM found
    # no break; the same stretches breaks.py analyses, in the same order (so
    # the random baseline draws, and the p-values, come out the same).
    stretches = {c: parts for code, c in breaks.COUNTRIES.items()
                 if (parts := breaks.load_stretches(code, "auction_yield", "Intermediate", 18))}
    seen = all_llm.apply(lambda r: visible(r["country"], r["break_month"], stretches), axis=1)
    llm, unseen = all_llm[seen], all_llm[~seen]

    # 1. Each method against each events list (the last one, events_v2, is
    # used for the side-by-side table).
    rup = load_breaks(RUPTURES / MAIN / "breaks.csv")
    rup = rup[rup["country"].isin(stretches)]
    scores = {}
    for events_file, months in EVENT_LISTS:
        events = pd.read_csv(EVENTS / events_file, parse_dates=["date"])
        relevant = {c: breaks.relevant_events(events, c) for c in stretches}
        scores[events_file], outcomes, event_outcomes = {}, {}, {}
        for key, found in [("ruptures", rup), ("llm", llm), ("llm_high_confidence", llm[llm["confidence"] == "high"]),
                           ("llm_medium_confidence", llm[llm["confidence"] == "medium"]),
                           ("llm_low_confidence", llm[llm["confidence"] == "low"])]:
            stats, rows, event_rows = scoring.evaluate(by_country(found), stretches, relevant,
                                                       tolerance=pd.Timedelta(days=31 * months))
            scores[events_file][key] = stats
            outcomes[key] = {(r["country"], pd.Timestamp(r["break_month"])): r for r in rows}
            event_outcomes[key] = event_rows

    # 2. Agreement at each penalty, the LLM's list as reference.
    overlap = []
    for setting in SETTINGS:
        r = load_breaks(RUPTURES / setting / "breaks.csv")
        overlap.append({"setting": setting, **agreement(llm, r[r["country"].isin(stretches)])})

    # Side by side, main setting.
    pairs = pair(llm, rup)
    side = []

    def row(country, r=None, l=None, could_see=True):
        ro = outcomes["ruptures"].get((country, r["break_month"])) if r is not None else None
        lo = outcomes["llm"].get((country, l["break_month"])) if l is not None and could_see else None
        same = ""
        if ro and ro["outcome"] == "TP" and l is not None and l["cause_month"]:
            same = abs(pd.Timestamp(l["cause_month"]) - pd.Timestamp(ro["event_date"])) <= pd.Timedelta(days=31 * CAUSE_MONTHS)
        return {
            "country": country,
            "agreement": "both" if r is not None and l is not None else ("ruptures only (FP)" if r is not None else "LLM only (FN)"),
            "ruptures_break": r["break_month"].date() if r is not None else "",
            "ruptures_vs_events": ro["outcome"] if ro else "",
            "ruptures_event": ro["event"] if ro else "",
            "llm_break": l["break_month"].date() if l is not None else "",
            "llm_vs_events": lo["outcome"] if lo else "",
            "llm_event": lo["event"] if lo else "",
            "llm_cause": l["cause"] if l is not None else "",
            "llm_cause_month": l["cause_month"] if l is not None else "",
            "llm_confidence": l["confidence"] if l is not None else "",
            "same_cause": same,
            "ruptures_could_see": could_see,
        }

    for i, j in pairs:
        side.append(row(llm.loc[i, "country"], r=rup.loc[j], l=llm.loc[i]))
    for j in sorted(set(rup.index) - {j for _, j in pairs}):
        side.append(row(rup.loc[j, "country"], r=rup.loc[j]))
    for i in sorted(set(llm.index) - {i for i, _ in pairs}):
        side.append(row(llm.loc[i, "country"], l=llm.loc[i]))
    for i in unseen.index:
        side.append(row(all_llm.loc[i, "country"], l=all_llm.loc[i], could_see=False) | {"agreement": "not comparable"})
    side = pd.DataFrame(side).sort_values(["country", "llm_break", "ruptures_break"], key=lambda s: s.astype(str))
    side.to_csv(LLM / "comparison.csv", index=False)

    both = side[side["agreement"] == "both"]
    with_event = both[both["ruptures_vs_events"] == "TP"]
    summary = {
        "llm_breaks_total": len(all_llm),
        "llm_breaks_ruptures_could_not_see": len(unseen),
        "windows_months": dict(EVENT_LISTS),
        "vs_events": scores,
        "agreement_main": next(o for o in overlap if o["setting"] == MAIN),
        "cause_agreement": {"events_file": EVENT_LISTS[-1][0], "pairs_with_event": len(with_event),
                            "same_cause": int((with_event["same_cause"] == True).sum())},  # noqa: E712
        "agreement_by_setting": overlap,
    }
    (LLM / "comparison.json").write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    chart(scores, overlap, LLM / "llm_vs_ruptures.png", name)
    review(LLM, name, all_llm, seen, outcomes["llm"], event_outcomes["llm"], dict(pairs), rup)
    print(name, json.dumps(summary, indent=2, default=str))


def cell(text) -> str:
    """Text safe inside a markdown table cell."""
    return str(text).replace("|", "/").replace("\n", " ")


def review(folder: Path, name: str, all_llm: pd.DataFrame, seen: pd.Series, outcomes: dict,
           event_rows: list, paired: dict, rup: pd.DataFrame):
    """
    review.md / review.csv: every LLM break next to every events_v2.csv event
    within the window (the one it was matched to marked), the ruptures break
    it pairs with, and per country the events no LLM break matched.
    """
    events_file, months = EVENT_LISTS[-1]
    window = pd.Timedelta(days=31 * months)
    events = pd.read_csv(EVENTS / events_file, parse_dates=["date"])
    events_link = Path(os.path.relpath(EVENTS / events_file, folder)).as_posix()
    # Which LLM break each event went to (one-to-one), to show "taken by" on the others.
    taken = {(r["country"], pd.Timestamp(r["event_date"]), r["event"]): pd.Timestamp(r["break_month"])
             for r in outcomes.values() if r["outcome"] == "TP"}

    rows = []
    for i, b in all_llm.sort_values(["country", "break_month"]).iterrows():
        country, month = b["country"], b["break_month"]
        o = outcomes.get((country, month)) if seen[i] else None
        if o is None:
            result = "not scored (edge of data)"
        elif o["outcome"] == "TP":
            result = "match"
        else:
            result = "no event left" if o["note"] else "no event"
        near = breaks.relevant_events(events, country)
        near = near[(near["date"] - month).abs() <= window].sort_values("date")
        listed = []
        for ev in near.itertuples():
            off = (ev.date - month).days / 30.4
            tag = ""
            if o is not None and o["outcome"] == "TP" and o["event"] == ev.event \
                    and pd.Timestamp(o["event_date"]) == ev.date:
                tag = "matched"
            elif (owner := taken.get((country, ev.date, ev.event))) is not None:
                tag = f"matched to the {owner:%Y-%m} break"
            listed.append({"date": ev.date, "event": ev.event, "months_off": off, "tag": tag})
        r = rup.loc[paired[i], "break_month"] if i in paired else None
        rows.append({"country": country, "break_month": month, "direction": b["direction"],
                     "cause": b["cause"], "cause_month": b["cause_month"], "confidence": b["confidence"],
                     "result": result, "events": listed, "ruptures_break": r})

    # review.csv: flat, events joined.
    flat = pd.DataFrame([{
        **{k: v for k, v in r.items() if k != "events"},
        "break_month": f"{r['break_month']:%Y-%m}",
        "ruptures_break": f"{r['ruptures_break']:%Y-%m}" if r["ruptures_break"] is not None else "",
        "events_within_window": " | ".join(f"{e['date']:%Y-%m-%d} {e['event']}"
                                           + (f" [{e['tag']}]" if e["tag"] else "") for e in r["events"]),
    } for r in rows])
    flat.to_csv(folder / "review.csv", index=False)

    # review.md
    missed = pd.DataFrame(event_rows)
    missed = missed[missed["outcome"] == "FN"] if len(missed) else missed
    icon = {"match": "✅ match", "no event": "❌ no event", "no event left": "❌ no event left",
            "not scored (edge of data)": "– not scored"}
    countries = sorted({r["country"] for r in rows} | set(missed["country"] if len(missed) else []))
    out = [f"# Review: every {name} break and the events around it", "",
           f"One row per break the {name} marked ([breaks.csv](breaks.csv)), with every event in "
           f"[{events_file}]({events_link}) for that country within ±{months} months of it. "
           "Scored one break per event, as in [README.md](README.md).", "",
           "- **✅ match**: the break was matched to the **bold** event (a true positive).",
           "- **❌ no event**: no event within the window (a false positive).",
           "- **❌ no event left**: events are near, but each was matched to another break "
           "(one break per event).",
           "- **– not scored**: within 6 months of the start or end of the data, where ruptures "
           "can't place a break, so it isn't counted.",
           "- **Events**: date, name and how far from the break (+2.0 mo = two months after it). "
           "Merged events (less than 3 months apart) are dated at the first; the later ones are "
           "in brackets with their own dates.",
           "- **Ruptures**: the ruptures break (penalty 2) paired with it, within ±6 months.",
           f"- **Missed events** under each country: events no {name} break was matched to "
           "(false negatives).", "",
           "| Country | Breaks | ✅ | ❌ | Not scored | Missed events |", "|---|:-:|:-:|:-:|:-:|:-:|"]
    for c in countries:
        mine = [r for r in rows if r["country"] == c]
        n_miss = int((missed["country"] == c).sum()) if len(missed) else 0
        anchor = c.lower().replace(" ", "-")
        out.append(f"| [{c}](#{anchor}) | {len(mine)} | {sum(r['result'] == 'match' for r in mine)} | "
                   f"{sum(r['result'].startswith('no event') for r in mine)} | "
                   f"{sum(r['result'].startswith('not scored') for r in mine)} | {n_miss} |")
    for c in countries:
        mine = [r for r in rows if r["country"] == c]
        out += ["", f"## {c}", ""]
        if mine:
            out += ["| Break | LLM's cause (its date, confidence) | Result | Events within "
                    f"±{months} months | Ruptures |", "|---|---|---|---|---|"]
            for r in mine:
                arrow = "↑" if r["direction"] == "up" else "↓"
                cause = cell(r["cause"]) + (f" ({r['cause_month']}, {r['confidence']})" if r["cause_month"]
                                            else f" ({r['confidence']})")
                evs = []
                for e in r["events"]:
                    text = f"{e['date']:%Y-%m-%d} {cell(e['event'])} ({e['months_off']:+.1f} mo)"
                    if e["tag"] == "matched":
                        text = f"**{text}**"
                    elif e["tag"]:
                        text += f" *{e['tag']}*"
                    evs.append(text)
                rb = f"{r['ruptures_break']:%Y-%m}" if r["ruptures_break"] is not None else ""
                out.append(f"| {r['break_month']:%Y-%m} {arrow} | {cause} | {icon[r['result']]} | "
                           f"{'<br>'.join(evs) or '–'} | {rb} |")
        else:
            out.append(f"No {name} breaks.")
        if len(missed):
            m = missed[missed["country"] == c].sort_values("date")
            if len(m):
                out += ["", f"Missed events ({len(m)}):", ""]
                out += [f"- {pd.Timestamp(d):%Y-%m-%d} {cell(e)}" for d, e in zip(m["date"], m["event"])]
    (folder / "review.md").write_text("\n".join(out) + "\n", encoding="utf-8")


def chart(scores: dict, overlap: list, path: Path, name: str):
    fig, (*lefts, right) = plt.subplots(1, len(EVENT_LISTS) + 1, figsize=(20, 6.6),
                                        gridspec_kw={"width_ratios": [1.15] * len(EVENT_LISTS) + [1]})
    metrics = [("precision", "Precision"), ("recall", "Recall"), ("f1", "F1")]
    width = 0.26

    # Left panels: each method against each events list, with its random baseline.
    label = name[0].upper() + name[1:]
    names = [("ruptures", "Ruptures (penalty 2)"), ("llm", f"{label}, all"),
             ("llm_high_confidence", f"{label}, high confidence")]
    for left, (events_file, months) in zip(lefts, EVENT_LISTS):
        scoring.style(left)
        for k, (key, label) in enumerate(names):
            s = scores[events_file][key]
            xs = [m + (k - 1) * width for m in range(len(metrics))]
            values = [s[m] for m, _ in metrics]
            left.bar(xs, values, width=width - 0.03, color=scoring.SERIES[k], zorder=2,
                     label=f"{label}: {scoring.counts(s)}")
            for x, v, (m, _) in zip(xs, values, metrics):
                left.text(x, v + 0.015, f"{v:.0%}" if m != "f1" else f"{v:.2f}", ha="center",
                          fontsize=8, color=scoring.INK_2)
                base = s[f"baseline_{m}"]
                left.plot([x - width / 2.4, x + width / 2.4], [base, base], color=scoring.INK, lw=2, zorder=3)
        left.plot([], [], color=scoring.INK, lw=2, label="Random baseline (same number of breaks)")
        left.set_xticks(range(len(metrics)), [m for _, m in metrics])
        left.set_ylim(0, 1.05)
        left.set_ylabel("Score (0 to 1)", color=scoring.INK_2)
        left.set_title(f"Against {events_file}, within ±{months} months", loc="left",
                       color=scoring.INK, fontsize=11)
        left.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), frameon=False, fontsize=8.5,
                    labelcolor=scoring.INK_2)

    # Right: agreement, the LLM's list as reference.
    scoring.style(right)
    xs = range(len(overlap))
    for k, (m, label) in enumerate(metrics):
        values = [o[m] for o in overlap]
        right.bar([x + (k - 1) * width for x in xs], values, width=width - 0.03,
                  color=["#eda100", "#e87ba4", "#6250d6"][k], zorder=2, label=label)
        for x, v in zip(xs, values):
            right.text(x + (k - 1) * width, v + 0.015, f"{v:.0%}" if m != "f1" else f"{v:.2f}",
                       ha="center", fontsize=8, color=scoring.INK_2)
    right.set_xticks(list(xs), [f"penalty {o['setting'].split('pen')[-1]}\n{scoring.counts(o)}" for o in overlap],
                     fontsize=8.5)
    right.set_ylim(0, 1)
    right.set_ylabel("Score (0 to 1)", color=scoring.INK_2)
    right.set_title(f"Ruptures vs the {name} (reference), within ±6 months", loc="left",
                    color=scoring.INK, fontsize=11)
    right.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=3, frameon=False, fontsize=8.5,
                 labelcolor=scoring.INK_2)
    right.text(0, -0.36, "TP = break in both lists · FP = ruptures only · FN = LLM only\n"
               "Precision = share of ruptures' breaks the LLM also marked; recall = share of the LLM's breaks ruptures found",
               transform=right.transAxes, fontsize=8, color=scoring.INK_2, va="top")
    fig.suptitle(f"Break detection: ruptures and the {name} ({path.parent.name}/breaks.csv), "
                 "scored one break per event",
                 x=0.01, ha="left", color=scoring.INK, fontsize=12)
    fig.tight_layout()
    fig.savefig(path, dpi=120, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    sys.exit(main())
