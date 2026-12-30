# 6. Versions and the contract list

Pick a client. Which terms did you agree, and when do they run out? Each answer should take under a minute. In many companies each takes a day.

## Keep three version numbers

Version control is not only for programmers. Three things change at different speeds.

- **The template**, for example `service-agreement-v7`. Legal or the owner changes it a few times each year.
- **The price rules**, for example `2026-12-A`. The price owner updates them every quarter.
- **The document for one client**, for example `HART-014 v3`. The seller revises it while the deal is open.

Record on every document which template and which price rules it came from. If someone then wants to know who still has the old liability clause, you filter a column. Nobody has to open PDFs.

**House rules**

| Rule | Detail |
|---|---|
| Leave sent versions alone | Any change gets the next number |
| Keep just one open for signing | Withdraw the earlier link, then send the new one |
| Say why | One line for each new version |
| Name files by a pattern | Reference, client, version, as in `HART-014_Hartley_v3.pdf`. If you own a "Final_FINAL2", you need this rule |
| Let software compare v3 with v2 before sign-off | A Word file can come back with altered terms and no mention of it |

Git suits templates kept as text. For anything else, a document system with history is good enough, provided that staff cannot turn it off.

## When a template needs to change

1. Note the change and the reason for it.
2. If terms are affected, a lawyer reads them.
3. Produce three trial documents: your simplest case, your most complex one, and one full of very long names.
4. Choose the day it takes effect. Then archive the previous template. Deleting it would be a mistake, because signed contracts still point to it.

## Changes after signature

From this point the only way to change the contract is an amendment that both sides sign. Give each a number, store it with the contract and add it to the list. An agreement made by email might be binding as well. So put that email on file.

## What the contract list holds

A spreadsheet is a fine beginning. Our [contract-list.csv](../templates/contract-list.csv) gives each contract one row, and comes with two made-up examples. Its columns answer these questions:

- **Who is bound?** Our reference, the client's legal name, and which of our entities signed.
- **Who looks after it?** A named person. A department does not count.
- **How long does it run?** Start, end, and whether renewal is fixed, automatic or open.
- **How much warning is required?** The notice period, in days. The most important date depends on it.
- **What is it worth?** The value, and when the price is due for review, in case you are forgetting to ask for money.
- **Which wording was used?** Template and price versions, so that you can find every contract containing a certain clause.
- **What is odd about it?** One simple sentence for each unusual term.
- **Is there a data processing agreement?** Yes, no or not needed.
- **Where is it, and is it genuine?** The file's location and its fingerprint.

Do not stop at your own clients. List the contracts in which *you* are the buyer. Self-renewing software is often the first thing to repay the time you spend.

### Notice comes before the end

The date to put in your calendar is not the end date. It is the final day on which you can give notice:

```
last day for notice = end of contract - days of notice
```

Point [notice_deadlines.py](../examples/notice_deadlines.py) at the list and it shows which contracts are waiting for a decision:

```bash
python examples/notice_deadlines.py templates/contract-list.csv --today 2027-01-04 --within 90
```

```
2027-01-30   26 days left  EX-002  Example Software Ltd  (renewal: auto, owner: Jo)
```

Leave out the file name and it tests itself instead. Only the contract can tell you how notice has to be given. "Letter received by" and "email sent by" are different deadlines, so allow some slack.

Remind the owner 90, 60 and 30 days ahead of the *notice* date. With 14 days to go, tell their manager.

## Catching up on old contracts

1. Think of every hiding place: the filing cabinet, shared drives, inboxes, signing tools.
2. Take contracts with automatic renewal first. After those, take the biggest.
3. Let AI pick out the dates, notice periods and strange clauses. It must give the exact quote and page each time, and a person checks these against the original.
4. Fill in who confirmed the row, and when. Until somebody has, the notice date is only a guess.

You will find holes: lost annexes, absent signatures, a company that now has another name. Better to learn that today.

Next, people will ask things like whether a contract has an exit clause. An [assistant that shows its sources](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions) can reply using the list and the files, on condition that it obeys the rules about who may see which contract.

## Who sees contracts, and for how long

Prices, names and now and then salaries appear in contracts, so base access on people's roles. Hold on to each contract while it runs, and afterwards for as long as claims are possible. Countries differ on how long that is, so ask your lawyer. Delete lost proposals and drafts to a timetable, because they hold personal data you no longer need. Once a year, prove that you can restore the files from a backup.

## A plan for the first month

- **Week 1.** Settle the template and the price rules, then try them on twenty past quotes.
- **Week 2.** Produce drafts for live deals. Someone still sends them by hand.
- **Week 3.** Bring in sign-off and electronic signature.
- **Week 4.** Switch on reminders, contract list entries and handover.

You could stop after any of the four and still be better off. Not certain that proposals deserve to go first? This piece on [choosing what to automate first](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit) helps you check. For how an outside team would stage it, see [how we run projects](https://hexpilotai.com/process).

Back to the [contents](../README.md#contents).
