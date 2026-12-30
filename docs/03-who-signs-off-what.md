# 3. Deciding who signs off what

Good deals should pass through sign-off almost unnoticed. Bad ones should stop. Often everything waits, because no one wrote down what makes a deal bad.

## List the dangers, then the people

Ignore job titles for a moment and ask what could do damage.

- **Thin margin.** Triggered by a discount over the limit. Judged by the sales lead, and above that the director.
- **Late cash.** Triggered by payment terms longer than 30 days. Judged by finance.
- **Legal exposure.** Triggered by any edit to your standard terms. Judged by legal or your outside lawyer.
- **A promise you cannot keep.** Triggered by a start date too soon for the team. Judged by the delivery lead.
- **A very large deal.** Triggered by first-year value over a limit. Judged by the director.

A quote that matches none of these is sent without asking anybody. Does that worry you? Then add another trigger. "Use your judgement" is not a trigger.

## Turn it into a table

Copy our [sign-off rules](../templates/sign-off-rules.csv) and replace the limits, which are invented. In short form:

| What is asked for | Who decides | Time to answer | No answer? |
|---|---|---|---|
| Discount of 5% or less | No one, it is free | | |
| Discount above 5% and up to 15% | Sales lead | 4 working hours | Goes to the deputy |
| Discount above 15% and up to 25% | Director | 1 working day | Goes to the deputy |
| Discount above 25% | Refused | | Reduce the scope |
| More than 30 days to pay | Finance | 1 working day | Goes to the deputy |
| Different terms | Legal | 2 working days | Chase higher up. Never passes by itself |

The table depends on four principles:

- **A quiet approver has not agreed.** When time runs out, the request passes to the deputy.
- **There is always a deputy.** You know that people take holidays.
- **You cannot sign off your own quote.** Directors are no exception.
- **Everyone who must decide is asked at once.** Going through two people in turn takes twice as long.

In our [quote script](../examples/price_a_quote.py), the limits sit beside the prices in one rules file. So every quote names the people who have to agree.

## Finding a sensible first limit

Pull out your latest hundred quotes and look at the discount on each. Somewhere there is a level under which the answer has *never* been no. Sign-off below that level adds waiting and nothing else, so make it your free limit.

**A hypothetical case:** 38 quotes in 100 carried a discount. In 21 of them it was 5% or lower, and all 21 were agreed to, typically a day later. Make 5% free, and those 21 requests vanish every period without a single decision turning out differently.

Repeat the exercise every quarter. Someone who agrees 98% of the time needs a higher limit, or no step at all.

## What the approver should see

Assume they are looking at a phone, and give them five facts without scrolling:

```
Hartley & Co would like 12% off (free limit is 5%)
Net value in year one: 7,729.92, down from 8,784.00
Why: both branches sign together, they decide on Friday
Watch for: nothing noted. Standard terms, pays in 30 days
[Agree]  [Refuse]  [Ask something]
```

Offer a short list of reasons with space for a comment, because a list can be counted later. Is "client asked" at the top? Then your sellers are handing out discounts and receiving nothing for them.

Keep the third button. Otherwise questions move to a chat window, where the clock stops and nothing is recorded.

## Tie the sign-off to one version

Here is how it breaks. The director agrees to 12%. A rep then makes "just one tiny edit". The screen still shows a green tick, for a quote the director has never seen.

To prevent it:

1. Store every input to the quote, together with a hash of the content, which acts as its fingerprint.
2. Attach the sign-off to that fingerprint.
3. Work the fingerprint out afresh just before sending. If it no longer matches, the sign-off does not count.
4. Log the person, the time, what was on their screen and their answer.

This belongs in the software that sends the document, not in a checklist. Protect the buttons too. Mail scanners open links, so a machine can "click" a one-click approval. Ask for a sign-in, or show a confirmation page.

## When a deal does not fit

It will happen. Have one way to ask, "Exception requested", which sends a written reason to one named director. Add these up each month. The same one five times is really a rule nobody has written yet.

## What to build it with

You need four parts: a trigger, a timer, a log, and a message with buttons. Most workflow products have them. If your team lives in Slack or Teams, ask there, but treat that message as a *notification* only and keep the record in the CRM. For help choosing, see [how Zapier, Make and n8n differ](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste). For a complete build, follow this [beginner's n8n workflow](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow).

Purchases and leave requests follow much the same path. Before creating another system for those, look at whether an [HR and IT helpdesk for staff](https://hexpilotai.com/solutions/employee-helpdesk-agent) could carry them.

## Is it working?

- **Quotes sent when a required sign-off was missing.** This has to be zero.
- **How many quotes need sign-off.** It should drop as your limits get better.
- **Waiting time, as a median and for the slowest tenth.** Both should be inside the time promised in the table.
- **Share agreed to with no change.** Close to 100% means the limit is too low.

Next: [signing contracts online](04-signing-online.md).
