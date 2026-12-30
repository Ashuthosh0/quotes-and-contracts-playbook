# 2. Keeping price rules in one file

Ask two colleagues to price the same job. If you get two answers, what you have is a set of habits, not a price list. The cure is a single file of rules and one short program that applies them.

## See it work

```bash
python examples/price_a_quote.py
```

Nothing needs installing beyond Python itself. The script checks its own logic, then reads [price_list.json](../examples/price_list.json) and prices a quote we made up:

```
Price list 2026-12-A (GBP). Open until 2027-01-14
Setup and build         1 x           2400.00
Support plan            1 x            180.00 per month
User seats             12 x            352.00 per month
Less discount of 10%
One-off    net    2160.00  tax   432.00  total   2592.00
Monthly    net     478.80  tax    95.76  total    574.56
Pay 1036.80 as deposit, then 1555.20
Sign-off from: sales lead
```

Neither the prices nor the 20% tax rate is real. Put in your own. Which tax goes on which item, and for which client, is a question for your accountant.

## What a separate file gives you

| Benefit | How |
|---|---|
| One set of answers | The CRM, web forms and proposals all read the same rules |
| Old quotes stay explainable | Each one stores the version of the rules it used |
| A history | You can see when a rule changed, and why |
| Control for the right person | Whoever owns pricing can read and edit it without programming |

## Pennies and floating point

Computers hold ordinary fractions in binary, so `0.1 + 0.2` comes out as `0.30000000000000004`. On an invoice, that is a penny gone astray and an embarrassing email. The [decimal type in Python](https://docs.python.org/3/library/decimal.html) does sums the way you would by hand.

Adopt two habits with it. First, write prices as text (`"30.00"`) in the file, so they are never turned into floating-point numbers along the way. Second, choose the points at which you round. Our script rounds to two places, halves upwards, for every line, for the total after discount and for the tax. Accounting packages do not all agree on this. Copy yours, and test for any difference.

One more tip: get the balance by taking the deposit from the total. Working out 40% and 60% as two separate sums can leave you a penny out.

## The odd thing about tiers

Suppose seats 1 to 10 are 30 each, and 26 each from 11 on. You can read that in two ways. Under "volume" pricing, reaching the tier lowers the price of every seat. Under "graduated" pricing, only the seats above the line are cheaper.

| Method | 10 seats | 11 seats | 12 seats |
|---|---|---|---|
| Volume | 300 | **286** | 312 |
| Graduated | 300 | 326 | 352 |

So the volume method makes 11 seats *cheaper* than 10. Sharp clients spot this and add a seat. No harm done, provided you meant it to work that way. The script handles either method, and the price list has to state which applies.

## Questions for whoever sets prices now

Get a single decision on each point. Ours are only examples.

- **Which charges does a discount reduce: one-off, monthly or both?** Both, at the same rate.
- **May two discounts be added together?** No. One for each quote.
- **Do we have a smallest order?** Yes, and it is written in the rules file.
- **Does any item depend on another?** Seats require a support plan.
- **How many days does a quote last?** 30.
- **Prices rise before the client signs. Now what?** The quote is honoured until its expiry date.
- **What about currencies?** Each rules file has one. Nothing is converted without saying so.
- **Somebody enters zero, or a minus number?** The quote is refused, with an explanation.

Often one person carries all this in memory. Getting it onto paper is the best hour of the project. If they cannot spare it, hold off on software and [map how the process works today](https://hexpilotai.com/solutions/business-automation-audit).

## Check it against history

Dig out twenty old quotes, the strangest included, and price each again. There are three possible results:

1. **The totals match.** Keep the quote as a permanent test.
2. **They differ, and the script has it right.** You made a mistake back then. Decide whether the client should hear about it.
3. **They differ, and the old quote has it right.** Your file lacks a rule, so write it in.

After every rule change, run the full twenty again. It takes seconds, and catches the edit that only looked harmless.

## A limited role for AI

Reading call notes and *proposing* what to quote, and how many, is a fair job for a language model. Setting or calculating a price is not. Supply your item codes, reject any code that is not on the list, have a person confirm the choice, and leave the arithmetic to the script. We draw the same line for [assistants that work from approved facts](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions): choosing among approved things is allowed, making things up is not.

## Should you buy a pricing tool?

- **Under 10 items and no tiers:** the product list inside your CRM will do.
- **Tiers, items that need each other, sign-offs:** use a rules file and a small script such as ours.
- **Several currencies, partner prices, hundreds of products:** look at software built for quoting.

Check your CRM first, since many have quotes built in. Two that Indian companies often use are covered in our [Zoho CRM and LeadSquared comparison](https://hexpilotai.com/blog/zoho-crm-leadsquared-automation-india). With any product, find out if the pricing rules can be exported. Leaving is hard if your price list cannot come with you.

Next: [deciding who signs off what](03-who-signs-off-what.md).
