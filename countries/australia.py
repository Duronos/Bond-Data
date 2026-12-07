"""
Australia: AOFM (Australian Office of Financial Management) tender results
for Treasury Bonds (since 1982) and Treasury Notes, the government's bills
(since 1989); daily market yields from the Reserve Bank of Australia (F2).

aofm.gov.au doesn't answer automated requests (it times out), so when it
doesn't, the files come from the Internet Archive's Wayback Machine, which
saves a fresh copy of them about once a week. AOFM keeps each file's address
and overwrites its contents, so the newest copy has every tender up to the
day it was saved.
"""

import io
import re
from urllib.parse import urljoin

import pandas as pd
import requests

from common import Country
from countries._http import HEADERS, get

AOFM = "https://www.aofm.gov.au"
DATA_HUB = AOFM + "/data-hub"
# "2" stands for the latest snapshot; "id_" asks for the file as saved,
# without the Wayback page around it.
WAYBACK = "https://web.archive.org/web/2id_/"

# How the data hub names the two files, e.g.
# /sites/default/files/2025-06-20/treasury%20bonds%20-%20issuance.xlsx
BOND_LINK = r"treasury(%20| )bonds(%20| )-(%20| )issuance[^/]*\.xlsx$"
NOTE_LINK = r"treasury(%20| )notes(%20| )-(%20| )issuance[^/]*\.xlsx$"


def data_hub() -> tuple[str, bool]:
    """The data hub page's HTML, and whether it came from aofm.gov.au itself."""
    try:
        response = requests.get(DATA_HUB, headers=HEADERS, timeout=20)
        response.raise_for_status()
        return response.text, True
    except requests.RequestException:
        return get(WAYBACK + DATA_HUB).text, False


def download(html: str, pattern: str, live: bool) -> bytes:
    hrefs = re.findall(r'href=["\']([^"\']+)["\']', html)
    links = [h for h in hrefs if re.search(pattern, h, re.IGNORECASE)]
    if not links:
        raise RuntimeError(f"No link matching {pattern!r} on the AOFM data hub")
    url = urljoin(AOFM, links[0])
    if live:
        return get(url).content
    response = get(WAYBACK + url)
    # The final address carries the snapshot's timestamp.
    saved = re.search(r"/web/(\d{8})", response.url)
    if saved:
        print(f"  AOFM file from the Wayback Machine, saved {pd.Timestamp(saved[1]).date()}: "
              f"{url.rsplit('/', 1)[-1]}")
    return response.content


def read_tenders(content: bytes) -> pd.DataFrame:
    """
    Sheet "Transactions": a title row, a header row, a units row ($, %),
    then one row per line of stock sold (a tender can sell several lines).
    """
    df = pd.read_excel(io.BytesIO(content), sheet_name="Transactions", header=1).iloc[1:]
    df.columns = df.columns.astype(str).str.strip()
    num = lambda col: pd.to_numeric(df[col], errors="coerce")

    # Tenders only: syndications (tender number "TBSYN..", also on green
    # bonds) have no bids.
    tender = df["Tender Number"].astype(str)
    keep = ~tender.str.contains("SYN", case=False)

    out = pd.DataFrame(
        {
            "auction_date": pd.to_datetime(df["Date Held"], errors="coerce"),
            "maturity_date": pd.to_datetime(df["Maturity"], errors="coerce"),
            # Published coverage ratio = amount bid / amount offered.
            "bid_to_cover": num("Coverage Ratio"),
            "accepted": num("Amount Allotted"),  # A$
            "auction_yield": num("Weighted Average Issue Yield"),
            "tender": tender,
        }
    )
    return out[keep]


def fetch(start: pd.Timestamp, end: pd.Timestamp) -> pd.DataFrame:
    html, live = data_hub()
    df = pd.concat(
        [read_tenders(download(html, pattern, live)) for pattern in (BOND_LINK, NOTE_LINK)],
        ignore_index=True,
    )
    # Before 2006 the RBA sometimes took up stock the market didn't buy
    # (allotted < offered); since then the two differ only by rounding, so
    # there's no central bank share to chart.
    df["cb_accepted"] = float("nan")
    return df


# RBA table F2, daily: interpolated yields on Australian Government bonds.
MARKET_URL = "https://www.rba.gov.au/statistics/tables/xls/f02d.xlsx"
MARKET_SERIES = {"FCMYGBAG2D": 24, "FCMYGBAG3D": 36, "FCMYGBAG5D": 60, "FCMYGBAG10D": 120}


def fetch_market(start: pd.Timestamp, end: pd.Timestamp) -> pd.DataFrame:
    sheet = pd.read_excel(io.BytesIO(get(MARKET_URL).content), header=None)
    # Metadata rows (title, description, units...) end with "Series ID";
    # the data follow, one row per day.
    ids = sheet.index[sheet[0].astype(str).str.strip() == "Series ID"][0]
    header = sheet.iloc[ids].astype(str).str.strip()
    data = sheet.iloc[ids + 1:]
    dates = pd.to_datetime(data[0], errors="coerce")
    frames = [
        pd.DataFrame(
            {
                "date": dates,
                "tenor_months": float(MARKET_SERIES[series]),
                "market_yield": pd.to_numeric(data[col], errors="coerce"),
            }
        )
        for col, series in header.items()
        if series in MARKET_SERIES
    ]
    df = pd.concat(frames, ignore_index=True).dropna()
    return df[df["date"] >= start]


COUNTRY = Country(
    code="australia",
    name="Australia",
    fetch=fetch,
    volume_label="Amount allotted (A$ billions)",
    volume_divisor=1e9,
    source="Australian Office of Financial Management (via the Wayback Machine)",
    yield_note="Weighted average issue yield. Bid-to-cover = bids ÷ amount offered. "
               "Treasury Bonds and Treasury Notes; syndications and indexed bonds excluded. "
               "Few tenders before 2009: no Treasury Notes were issued 2004-08.",
    fetch_market=fetch_market,
    market_source="RBA table F2: interpolated yields on Australian Government bonds",
)
