# 4. Signing contracts online

Electronic signatures are widely accepted for ordinary business contracts. Put your effort into knowing the exceptions, and into being able to show later who agreed to which document.

What follows is general information, not legal advice. We checked it in December 2026. For your own country and type of contract, speak to a lawyer.

## Which level fits which contract?

The words "simple" and "advanced" come from EU law, explained further down.

- **A small service agreement between two businesses:** begin with a simple signature, made in a signing tool that keeps an audit trail.
- **A contract that is big, long, or likely to end in an argument:** go for advanced, or check identity more strictly.
- **Property, credit, employment or consumer finance:** talk to a lawyer before anything else.
- **Anything the law lists as an exception:** use paper, or the form the law prescribes.

## What the law says in four places

### India

The statute is the [Information Technology Act, 2000](https://indiacode.gov.in/server/api/core/bitstreams/770a7d02-48f2-4274-bab9-10d0f48ee264/content).

| Part | Effect |
|---|---|
| Section 5 | If a law calls for a signature, an electronic one meets that need when it is applied in the prescribed manner |
| Section 10A | Having been formed electronically is not, on its own, a ground for calling a contract unenforceable |
| Section 3A, Second Schedule | List the accepted techniques. Some rely on Aadhaar or other e-KYC |
| First Schedule | Names what falls outside the Act: wills, trusts, powers of attorney and most negotiable instruments. Property sale contracts were taken off this list in September 2022 |

This has two consequences. Typing your name in a signing tool may be evidence that you agreed, and still fall short of what the Act means by an "electronic signature". Also, signing electronically leaves the question of stamp duty open. Put both to a local lawyer. We cover the surrounding systems under [workflow automation for businesses in India](https://hexpilotai.com/locations/india/workflow-automation).

### United States

Under the ESIGN Act, being electronic cannot be the *sole* reason to deny a contract or signature its legal effect ([15 U.S.C. 7001](https://www.law.cornell.edu/uscode/text/15/7001)). The definition is wide. Any sound, symbol or process counts if it is attached to a record and the person adopted it intending to sign ([section 7006](https://www.law.cornell.edu/uscode/text/15/7006)).

Not everything is covered. Among the exceptions in [section 7003](https://www.law.cornell.edu/uscode/text/15/7003) are court documents, family law matters, wills, and some notices, for instance of eviction or of utilities being cancelled. There are additional steps to follow before sending a *consumer* something electronically that a law says they must receive in writing. Individual states also have their own laws.

### United Kingdom

In 2019 the Law Commission reached the view that documents, including deeds, can be executed with an electronic signature, so long as the person signing intends to authenticate the document and any required formalities are observed ([see the project](https://www.lawcom.gov.uk/project/electronic-execution-of-documents/)). A deed also needs a witness. Get your lawyer's advice on how to do that.

### European Union

The eIDAS Regulation sets out [three kinds of signature](https://ec.europa.eu/digital-building-blocks/sites/display/DIGITAL/What+is+eSignature):

1. **Simple.** Any electronic data used for signing. A typed name can be enough. Common for agreements where little is at risk.
2. **Advanced.** Tied to the signer, able to identify them, controlled by them, and able to reveal later changes. Common for valuable business contracts.
3. **Qualified.** An advanced signature that also uses a certified device and a certificate issued by a qualified provider. Used where the law requires it.

By law, a qualified signature has the same standing as one made by hand, and it is the only one of the three that does ([Article 25](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014R0910)). Being electronic is not enough reason to reject the other two, though you may need more proof to support them. Each country's own law settles which level a given document requires.

## The evidence file

The argument is seldom about whether e-signatures are allowed. People say "I never signed that", or "this is not the version I signed". Be ready with:

- [ ] The finished, signed document and its hash
- [ ] The log of opening, viewing and signing, with times and places
- [ ] The method used to identify every signer
- [ ] Proof that the signer had authority to act for the company
- [ ] Which version of your terms applied
- [ ] A copy of all this stored elsewhere, for the day you change tools

Authority is the one people forget. If the person had no power to bind the company, you hold a genuine signature on a shaky contract. Add a question to the form, such as "Do you have authority to sign on the company's behalf?", and look at the company register when a deal is large.

## Make signing easy

- Give each person a link of their own, in the correct sequence. You can go last, and automatically where your policy permits.
- Address it to the *signatory*. Copy in your usual contact.
- Say how long it takes and what comes afterwards.
- Allow comments and refusals. You can learn from a refusal that gives its reason.
- Try it on a phone first, as lots of people will use one.
- Never request that somebody forward their link or a code.

Criminals like to imitate signing requests. Tell clients in advance which service you use and what sender name will appear. That matters more if you also send outreach. Our article on [considerate business email](https://hexpilotai.com/blog/ai-sales-outreach-personalised-email-linkedin) has more.

## Hooking it up to your systems

A webhook is how a signing service tells you that something happened. Expect repeats. [Docusign Connect](https://developers.docusign.com/platform/webhooks/connect/), to take one, keeps retrying failed notices for days, so at some point an event *will* reach you twice. So:

| Rule | Reason |
|---|---|
| Verify each message by the vendor's documented method | It might be forged |
| Save events under a unique key, and skip any you have seen | Repeats do no harm |
| Raise the invoice once everybody has completed, not after the first signature | A half-signed contract is not a deal |
| Every day, fetch the list of documents completed the day before and compare | It reveals a notice that got lost |

Unsure about "webhook" or "idempotency"? Both are in the [glossary](https://hexpilotai.com/glossary). To join tools together, read our [introduction to workflow automation](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste).

Next: [following up and handing over](05-follow-up-and-handover.md).
