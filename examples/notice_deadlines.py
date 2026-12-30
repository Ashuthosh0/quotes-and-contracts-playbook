"""Show which contracts need a decision about notice, soonest first.

    python notice_deadlines.py contracts.csv [--today 2027-01-04] [--within 90]

Run it with no file and it tests itself. Needs nothing beyond Python.

Columns used: ref, counterparty, looked_after_by, ends_on, renewal_type and
notice_period_days. Rows it cannot understand are printed for you to check, so
nothing drops out unseen. The contract says how notice must be given; this
script does not know.
"""
import argparse
import csv
from datetime import date, timedelta


def find_deadlines(contracts, today: date, within: int):
    """Give back (soon, unclear). soon holds (last day, days left, contract) in date order."""
    soon, unclear = [], []
    for contract in contracts:
        ends = contract["ends_on"].strip()
        if not ends and contract["renewal_type"].strip().lower() == "open":
            continue  # runs until someone ends it, so there is no date to count from
        try:
            period = timedelta(days=int(contract["notice_period_days"]))
            last_day = date.fromisoformat(ends) - period
        except ValueError as problem:
            unclear.append(f"{contract['ref']}: {problem}")
            continue
        left = (last_day - today).days
        if last_day + period < today:
            unclear.append(f"{contract['ref']}: this has already ended. Was it renewed or closed?")
        elif left <= within:
            soon.append((last_day, left, contract))
    return sorted(soon, key=lambda item: item[0]), unclear


def self_test() -> None:
    def contract(ref, ends, period, renewal="auto"):
        return {"ref": ref, "ends_on": ends, "notice_period_days": period, "renewal_type": renewal}

    sample = [contract("A", "2027-03-31", "60"), contract("B", "2027-12-31", "30"),
              contract("C", "2027-01-20", "30"), contract("D", "2026-12-31", "0"),
              contract("E", "31/03/2027", "30"), contract("F", "", "30", "open")]
    soon, unclear = find_deadlines(sample, date(2027, 1, 4), 90)
    assert [(c["ref"], left) for _, left, c in soon] == [("C", -14), ("A", 26)]
    assert [text[0] for text in unclear] == ["D", "E"]
    print("Self-test passed: notice deadlines are correct.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("file", nargs="?")
    cli.add_argument("--today", type=date.fromisoformat, default=date.today())
    cli.add_argument("--within", type=int, default=90)
    options = cli.parse_args()
    if not options.file:
        self_test()
    else:
        with open(options.file, encoding="utf-8-sig", newline="") as source:
            soon, unclear = find_deadlines(csv.DictReader(source), options.today, options.within)
        for last_day, left, c in soon:
            timing = f"{left:>3} days left" if left >= 0 else f"{-left:>3} days late"
            print(f"{last_day}  {timing}  {c['ref']}  {c['counterparty']}  "
                  f"(renewal: {c['renewal_type']}, owner: {c['looked_after_by']})")
        for text in unclear:
            print("PLEASE CHECK", text)
        if not soon and not unclear:
            print("No notice decisions are due.")
