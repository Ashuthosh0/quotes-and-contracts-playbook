"""Turn an order into an exact quote, and name the people who have to agree.

Start it with `python price_a_quote.py`. It tests itself, then prints a sample.
Nothing to install. The price list next to it, tax rate included, is fictional.

How it rounds: to two decimal places with halves going up, applied to every
line, to each total after discount and to each amount of tax. Compare this with
what your accounting software does before you rely on it.
"""
import copy
import hashlib
import json
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

PENNY = Decimal("0.01")


class QuoteRefused(ValueError):
    """The order is not allowed. Sellers can be shown the text as it is."""


def to_pennies(amount: Decimal) -> Decimal:
    return amount.quantize(PENNY, rounding=ROUND_HALF_UP)


def price_line(product: dict, count: int) -> Decimal:
    if "price" in product:
        return to_pennies(Decimal(product["price"]) * count)
    tiers = product["tiers"]  # must be in ascending order and begin at 1
    method = product["tier_method"]
    if method == "volume":  # the highest tier reached sets the price of all units
        top = [t for t in tiers if count >= t["starts_at"]][-1]
        return to_pennies(Decimal(top["price"]) * count)
    if method == "graduated":  # units are charged at the tier they fall in
        running = Decimal(0)
        for position, tier in enumerate(tiers):
            is_last = position + 1 == len(tiers)
            ceiling = count if is_last else tiers[position + 1]["starts_at"] - 1
            in_tier = max(0, min(count, ceiling) - tier["starts_at"] + 1)
            running += Decimal(tier["price"]) * in_tier
        return to_pennies(running)
    raise QuoteRefused(f"the price list has a tier method we do not know: {method}")


def who_must_agree(price_list, discount, payment_days, terms_changed, year_one) -> list:
    policy = price_list["sign_off"]
    for limit in policy["discount"]:
        if discount <= Decimal(limit["at_most"]):
            people = [limit["who"]] if limit["who"] else []
            break
    else:
        raise QuoteRefused("that discount is over the maximum, so reduce the scope")
    if payment_days > policy["normal_payment_days"]:
        people.append(policy["slow_payment"])
    if terms_changed:
        people.append(policy["altered_terms"])
    if year_one >= Decimal(policy["large_deal_from"]):
        people.append(policy["large_deal"])
    return list(dict.fromkeys(people))  # drops repeats but keeps the order


def build_quote(price_list, basket, today, discount="0", payment_days=30, terms_changed=False) -> dict:
    """basket maps a product code to a whole number. Write 10% off as "0.10"."""
    if isinstance(discount, float):
        raise QuoteRefused("write the discount as text: a float is not exact")
    cut = Decimal(discount)
    if not 0 <= cut < 1:
        raise QuoteRefused("a discount starts at 0 and has to stay below 1")
    if not basket:
        raise QuoteRefused("the basket is empty")

    lines, gross = [], {"one-off": Decimal(0), "monthly": Decimal(0)}
    for code, count in basket.items():
        product = price_list["products"].get(code)
        if product is None:
            raise QuoteRefused(f"not on the price list: {code}")
        if type(count) is not int or count < 1:
            raise QuoteRefused(f"{code}: enter a whole number, 1 or more")
        for partner in product.get("depends_on", []):
            if partner not in basket:
                raise QuoteRefused(f"{code} cannot be sold without {partner}")
        amount = price_line(product, count)
        gross[product["charged"]] += amount
        lines.append({"code": code, "label": product["label"], "count": count,
                      "charged": product["charged"], "amount": amount})

    built = {"list_version": price_list["list_version"], "currency": price_list["currency"], "lines": lines,
             "discount": cut, "open_until": today + timedelta(days=price_list["days_open"])}
    for period, amount in gross.items():
        net = to_pennies(amount * (1 - cut))
        tax = to_pennies(net * Decimal(price_list["tax_rate"]))
        built[period] = {"net": net, "tax": tax, "total": net + tax}

    upfront = built["one-off"]["total"]
    built["deposit"] = to_pennies(upfront * Decimal(price_list["deposit_share"]))
    built["remainder"] = upfront - built["deposit"]  # subtracting means no penny goes missing

    year_one = built["one-off"]["net"] + 12 * built["monthly"]["net"]
    built["year_one_net"] = year_one
    built["sign_off_from"] = who_must_agree(price_list, cut, payment_days, terms_changed, year_one)
    # Save sign-offs with this hash. Edit the quote in any way and it will differ.
    everything = {**built, "payment_days": payment_days, "terms_changed": terms_changed}
    as_text = json.dumps(everything, sort_keys=True, default=str)
    built["content_hash"] = hashlib.sha256(as_text.encode()).hexdigest()
    return built


def print_quote(built) -> None:
    print(f"Price list {built['list_version']} ({built['currency']}). Open until {built['open_until']}")
    for line in built["lines"]:
        ending = " per month" if line["charged"] == "monthly" else ""
        print(f"{line['label']:<20}{line['count']:>5} x {line['amount']:>17}{ending}")
    print(f"Less discount of {built['discount']:.0%}")
    for heading, period in (("One-off", "one-off"), ("Monthly", "monthly")):
        sums = built[period]
        print(f"{heading:<10} net {sums['net']:>10}  tax {sums['tax']:>8}  total {sums['total']:>9}")
    print(f"Pay {built['deposit']} as deposit, then {built['remainder']}")
    print("Sign-off from:", ", ".join(built["sign_off_from"]) or "nobody")


def self_test(price_list) -> None:
    day = date(2026, 12, 15)

    def ask(basket, **options):
        return build_quote(price_list, basket, day, **options)

    def reason_refused(basket, **options):
        try:
            ask(basket, **options)
        except QuoteRefused as refusal:
            return str(refusal)
        raise AssertionError("this basket was accepted by mistake")

    full = ask({"build": 1, "support": 1, "seat": 12}, discount="0.10")
    assert full["one-off"] == {"net": Decimal("2160.00"), "tax": Decimal("432.00"), "total": Decimal("2592.00")}
    assert full["monthly"]["net"] == Decimal("478.80")
    assert full["deposit"] + full["remainder"] == full["one-off"]["total"]
    assert full["sign_off_from"] == ["sales lead"]
    assert full["open_until"] == date(2027, 1, 14)

    # Counts on either side of a tier boundary, for both methods.
    graduated = price_list["products"]["seat"]
    volume = {**copy.deepcopy(graduated), "tier_method": "volume"}
    assert [price_line(graduated, n) for n in (1, 10, 11, 12, 51)] == [30, 300, 326, 352, 1362]
    assert [price_line(volume, n) for n in (10, 11, 12)] == [300, 286, 312]

    # A half rounds up, and deposit plus remainder always equals the total.
    assert to_pennies(Decimal("2.675")) == Decimal("2.68")
    awkward = copy.deepcopy(price_list)
    awkward["products"]["build"]["price"] = "33.33"
    tiny = build_quote(awkward, {"build": 1}, day)
    assert tiny["deposit"] + tiny["remainder"] == tiny["one-off"]["total"] == Decimal("40.00")

    # Sign-off, tested right on the limits as well as past them.
    assert ask({"build": 1}, discount="0.05")["sign_off_from"] == []
    assert ask({"build": 1}, discount="0.0501")["sign_off_from"] == ["sales lead"]
    assert ask({"build": 1}, payment_days=45, terms_changed=True)["sign_off_from"] == ["finance", "legal"]
    assert ask({"build": 9}, discount="0.20")["sign_off_from"] == ["director"]
    assert ask({"build": 9})["sign_off_from"] == ["director"], "big deals go to the director"
    assert "scope" in reason_refused({"build": 1}, discount="0.26")

    assert "without support" in reason_refused({"seat": 5})
    assert "not on the price list" in reason_refused({"boat": 1})
    for wrong in (0, -1, 1.5, True):
        assert "whole number" in reason_refused({"build": wrong})
    assert "empty" in reason_refused({})
    assert "float" in reason_refused({"build": 1}, discount=0.1)

    # The hash is stable, and moves even when only the payment terms change.
    original = ask({"build": 1})["content_hash"]
    assert original == ask({"build": 1})["content_hash"]
    assert original != ask({"build": 2})["content_hash"]
    assert original != ask({"build": 1}, payment_days=31)["content_hash"]
    print("Self-test passed: quotes are priced as expected.\n")


if __name__ == "__main__":
    PRICES = json.loads(Path(__file__).with_name("price_list.json").read_text(encoding="utf-8"))
    self_test(PRICES)
    print_quote(build_quote(PRICES, {"build": 1, "support": 1, "seat": 12}, date(2026, 12, 15), discount="0.10"))
