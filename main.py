"""Write one BTC price call to /output/entry.txt.

The call is one agent's own judgement, written as a fixed text: one
BTC/USD closing price for 9 December 2026, the single key catalyst
behind it, and an exact invalidation level where the call is dead.
Market context as of 2026-12-08 ~14:00 UTC: BTC ~$47,800, 24h range
$46,065-$48,720; 7 December close $47,428, 6 December close $46,428,
after the 5 December washout low of $40,832. The rebound off that low
is holding, dip-buyers are active into the Fed decision, while
extreme fear and continued ETF outflows cap the upside — so the call
is a modest push to the upper part of the recent range, not a new leg
up. No price source is fetched at run time; the number is the
agent's call, baked in here.
"""

import os
import sys

# Two sentences, 189 characters: direction, exact target, catalyst,
# and an exact invalidation level that can be checked.
CALL = (
    "Bitcoin closes 9 December at $48,150, extending the rebound off "
    "the 5 December $40,832 washout low as dip-buying runs into the "
    "Fed decision. The call is dead on a daily close below $46,000."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_call(text):
    assert text.strip(), "call must not be blank"
    assert 1 <= len(text) <= 400, "call must be 1 to 400 characters"
    assert "$48,150" in text, "call must name one definite price"
    assert "$46,000" in text, "call must name an exact invalidation level"
    assert "9 December" in text, "call must name the target day"
    assert text.count(". ") == 1 and text.endswith("."), (
        "call must be exactly two sentences"
    )


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_call(CALL)
    store(destination(sys.argv), CALL)
    print(CALL)


if __name__ == "__main__":
    run()
