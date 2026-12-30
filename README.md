# Quotes and Contracts Playbook: Proposal Automation from Request to Signature

A client asks for a proposal. Days later somebody finds an old file, changes the name, guesses the total and waits for the boss. This playbook replaces that routine with one you can trust, all the way to a signed contract.

It is for owners and sales operations people in service businesses. Inside are six chapters, a quote outline, sign-off rules, a contract list and a calculator with its own tests.

The maintainer is [HexPilot AI](https://hexpilotai.com). We also set up [proposal and agreement automation](https://hexpilotai.com/solutions/proposal-agreement-automation) for clients.

## Find your slowest gap first

Before choosing software, take your last ten proposals and note how long each stretch lasted:

- **Verbal yes until the draft exists.** Slow when people start from an old document.
- **Draft until sign-off.** Slow when a single approver is busy.
- **Sign-off until sending.** Slow when the approval arrives and no one sees it.
- **Sending until signature.** Slow when reminders are missing, the terms are unclear, or the wrong person was asked to sign.

Work on whichever stretch is longest.

Below five proposals a month, a decent template plus a calendar reminder is probably enough. The case gets stronger once several people write quotes, prices follow rules, or discounts have to be cleared.

## Contents

| Chapter | Read it when you are asking |
|---|---|
| 1. [Writing a quote people can sign](docs/01-writing-a-quote-people-can-sign.md) | What should be in the document, and what can go? |
| 2. [Keeping price rules in one file](docs/02-price-rules-in-one-file.md) | Why do our totals come out wrong? |
| 3. [Deciding who signs off what](docs/03-who-signs-off-what.md) | Which deals need permission, from whom, by when? |
| 4. [Signing contracts online](docs/04-signing-online.md) | Will an electronic signature hold up, and what proof do we store? |
| 5. [Following up and handing over](docs/05-follow-up-and-handover.md) | How can we chase politely and start work on time? |
| 6. [Versions and the contract list](docs/06-versions-and-contract-list.md) | Which terms apply to this client, and until when? |

### Files to take away

- [quote-outline.md](templates/quote-outline.md): a fill-in proposal that shows which parts are fixed and which are yours to write
- [sign-off-rules.csv](templates/sign-off-rules.csv): triggers, deciders, deadlines and deputies
- [contract-list.csv](templates/contract-list.csv): a line for each contract, including its notice period
- [price_a_quote.py](examples/price_a_quote.py): works out tiers, tax, deposit, exact totals and required sign-offs, and tests itself
- [price_list.json](examples/price_list.json): the made-up prices behind that script
- [notice_deadlines.py](examples/notice_deadlines.py): tells you which contracts need a notice decision soon

## Seven habits that keep quotes safe

| Habit | In practice |
|---|---|
| Let the calculator produce every total | No one types a figure into the document |
| Count money in decimals | Floating point stays out of it |
| Number each set of price rules | Every quote notes the set it was priced with |
| Tie a sign-off to a single version | Edit anything and the sign-off lapses |
| Send precisely what was signed off | Not one byte different |
| Have a human write the summary | The remaining sections can be put together automatically |
| Treat the signature as a starting gun | Invoice, kick-off and contract list entry each have an owner |

## The route a deal takes

```mermaid
flowchart LR
  P[Deal is ready for a quote] --> Q{Any details missing?}
  Q -->|Yes| P
  Q -->|No| R[Price worked out by calculator]
  R --> S[Outline filled in, human writes summary]
  S --> T{Needs sign-off?}
  T -->|Yes| U[Named approver answers]
  U -->|Asks for changes| R
  T -->|No| V[Version frozen]
  U -->|Agrees| V
  V --> W[Goes to the signatory]
  W --> X[Signature starts filing, contract list, invoice and kick-off]
```

A requested change returns to the *calculator*. If someone can overwrite the total in the document instead, the other steps protect nothing.

## Where it usually goes wrong

- **Reusing the previous client's file.** Sooner or later their name or their price turns up in somebody else's quote. Fill an outline from CRM fields instead.
- **Routing all discounts through the owner.** This adds days. Set limits, name deputies and put a clock on the answer.
- **Emailing a contact who has no power to sign.** There goes a week. Find out who the signatory is beforehand.
- **Letting AI produce the terms.** You end up with promises that no one has checked. Restrict it to drafting the summary, which a person then approves.
- **Leaving signed PDFs in an inbox.** Renewals slip past. Record notice dates in a contract list.

## More to read

From our site:

- [From quote to signature: the short version](https://hexpilotai.com/blog/proposal-automation-quote-to-signed-contract)
- [Stale deals, and forecasts you can believe](https://hexpilotai.com/blog/crm-pipeline-automation-stale-deals-forecast)
- [Zoho or LeadSquared: a CRM comparison for India](https://hexpilotai.com/blog/zoho-crm-leadsquared-automation-india)
- [Which automation tool: Zapier, Make or n8n?](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste)
- [How to pick the first process to automate](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit)
- [Website prices in India](https://hexpilotai.com/blog/website-cost-india), which doubles as a sample of clear pricing
- [Plain definitions of webhook, idempotency and other workflow words](https://hexpilotai.com/glossary)

Primary sources:

- Signature law: the [ESIGN Act in the US](https://www.law.cornell.edu/uscode/text/15/7001), the [EU's explanation of eSignature](https://ec.europa.eu/digital-building-blocks/sites/display/DIGITAL/What+is+eSignature) and the [Information Technology Act in India](https://indiacode.gov.in/server/api/core/bitstreams/770a7d02-48f2-4274-bab9-10d0f48ee264/content)
- Exact arithmetic: [the decimal module in Python's documentation](https://docs.python.org/3/library/decimal.html)

Before the proposal comes the [CRM and sales pipeline](https://hexpilotai.com/solutions/crm-pipeline-automation). After it come [billing and client onboarding](https://hexpilotai.com/solutions/workflow-automation).

## Who is behind this

HexPilot AI is an automation agency based in India, working with teams worldwide. You can use everything here without hiring us. Got a pricing rule that refuses to behave? [Send it to us](https://hexpilotai.com/contact).

## Help improve it

Spotted an error? Please open an issue. Notes on signature law beyond the US, UK, EU and India are especially useful, with a link to the statute. The legal content was last checked in December 2026 and is not legal advice.

## Licence

Code is under MIT. Text and templates are under CC BY 4.0. Details are in [LICENSE.md](LICENSE.md).
