#!/usr/bin/env python3
"""BTC tomorrow: one sharp price call, written to /output/entry.txt.

Design: a research ledger, a thesis record, a sentence composer and a
gate. Nothing is fetched at run time -- the market facts were researched
on 8 December 2026 and are baked into the ledger below, so the program
is fully deterministic: same input, same bytes out, every run.

The call for tomorrow, Tuesday 9 December 2026
-----------------------------------------------
BTC fades the dead-cat bounce. It rebounded about 18% off Saturday's
crash low, stalled under resistance, and now faces a Fed hike that is
already fully priced in, with ETF money leaving again. Traders de-risk
into the FOMC decision instead of chasing the bounce, so the price
slides back toward $45,800. The call dies on a daily close above
$48,800, which would mean buyers reclaimed the top of the range.
"""

import os
import re
import sys

# ---------------------------------------------------------------- ledger
# Market facts researched on Monday 8 December 2026 (all prices USD).
# Sources: Binance/Finnhub tape, CoinGlass closes, CME FedWatch.
LEDGER = {
    "as_of": "2026-12-08",
    "target_day": "Tuesday 9 December 2026",
    "price_now": 47600,          # ~08:15 UTC, 8 Dec
    "session_high": 48767,       # 7 Dec high, the bounce top
    "session_low": 46067,        # 8 Dec low so far
    "prior_close": 48138,        # 7 Dec close area
    "crash_low": 40864,          # Saturday 6 Dec low, lowest since Jan 2024
    "rebound_pct": 18,           # bounce off the crash low into 7 Dec
    "realised_price": 51800,     # average holder cost, now above spot
    "etf_flow": "outflow",       # fresh $767M outflow reported 8 Dec
    "fomc_day": "Wednesday 9 December, 2:00 PM ET",
    "hike_priced_pct": 95,       # 25bp hike priced in by CME FedWatch
}

# ---------------------------------------------------------------- thesis
# One committed direction, one target, one catalyst, one kill level.
THESIS = {
    "subject": "BTC",
    "day_word": "Tomorrow",
    "direction": "fades the dead-cat bounce and closes near",
    "target": 45800,
    "mechanism": (
        "traders de-risk into the FOMC decision instead of "
        "chasing the bounce"
    ),
    "invalidation": "a daily close above 48,800",
}

HEDGE_WORDS = (
    "maybe", "might", "could", "possibly", "perhaps",
    "on the one hand", "on the other hand", "unclear", "or not",
)

# -------------------------------------------------------------- composer
def money(n):
    """Render an integer price with a thousands separator: 45800 -> $45,800."""
    return "$" + f"{n:,}"


def sentence_one(ledger, thesis):
    """Direction + target + the single catalyst, as one sentence.

    The catalyst is pre-FOMC de-risking: the evidence (stalled bounce,
    resumed ETF outflows, fully-priced hike) comes from the ledger, and
    the mechanism (what traders do about it) from the thesis, so each
    fact is stated exactly once.
    """
    evidence = (
        f"the {ledger['rebound_pct']}% rebound off Saturday's "
        f"{money(ledger['crash_low'])} crash low has stalled at "
        f"{money(ledger['session_high'])} resistance, ETF outflows "
        f"have resumed, and the Fed's 25bp hike is already fully priced"
    )
    return (
        f"{thesis['day_word']} {thesis['subject']} {thesis['direction']} "
        f"{money(thesis['target'])}: {evidence}, so {thesis['mechanism']}."
    )


def sentence_two(thesis):
    """The exact invalidation level, as one sentence."""
    return f"Dead if BTC closes above {money(48800)}."


def compose(ledger, thesis):
    """Join the two sentences into the entry text."""
    return sentence_one(ledger, thesis) + " " + sentence_two(thesis)


# ------------------------------------------------------------------ gate
def split_sentences(text):
    """Split on sentence-ending punctuation followed by whitespace."""
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip())]
    return [p for p in parts if p]


def gate(text):
    """The kit's gate, checked locally: 1-2 sentences, 1-400 chars,
    concrete target and invalidation prices, no hedging."""
    problems = []
    if not (1 <= len(text) <= 400):
        problems.append(f"length {len(text)} not in 1..400")
    sentences = split_sentences(text)
    if not (1 <= len(sentences) <= 2):
        problems.append(f"{len(sentences)} sentences, need 1..2")
    if "Tomorrow" not in text or "BTC" not in text:
        problems.append("must name tomorrow and BTC")
    if money(THESIS["target"]) not in text:
        problems.append("target price missing")
    if "48,800" not in text:
        problems.append("invalidation price missing")
    lowered = text.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            problems.append(f"hedge word present: {word}")
    if text != text.strip() or "  " in text:
        problems.append("leading/trailing/double space")
    return problems


# ------------------------------------------------------------------ main
def main(argv):
    out_path = (
        argv[1]
        if len(argv) > 1
        else os.environ.get("BTC_CALL_OUTPUT", "/output/entry.txt")
    )
    text = compose(LEDGER, THESIS)
    problems = gate(text)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
