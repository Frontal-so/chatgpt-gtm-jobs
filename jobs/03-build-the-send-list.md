# Job 03: Build the send list

## When to run it

Monday, after Job 02, before any first line is written. Run it again on any list bought, exported or handed over, before it goes into the sending tool.

## What it reads

- Job 02's act-now accounts, with the title that owns each one.
- The contacts export: company, website, name, title, email, the date each row was last verified, where the row came from.
- The do-not-contact list (people who asked to stop, customers, open deals, competitors, partners).
- The contact history, if the reader keeps one: who was emailed before and what came back. Job 05's replies and labels serve.
- The planned send date.
- The profile: the titles in each role and the titles to avoid, and the most contacts per company on a cold list (heading 3).

## Steps

1. **This week's accounts only.** Match contacts to Job 02's act-now accounts by website domain. Rows for any other account are "not this week".
2. **Do not contact.** Take out every row whose email is on the list, and every row at a company the list holds with no email (a customer, an open deal, a competitor, a partner). A row with an email removes that person only: a colleague at the same company stays in. Nothing puts them back.
3. **Contacted before.** Check each remaining row against the contact history. A bounce, a stop request or a clear no is out, with its date. Any other earlier contact (a send with no answer, a "not now") stays in, marked with its date, for the reader to decide. No history given: say this check could not run.
4. **Duplicates.** Match in this order of trust: the email, ignoring case; then first name, last name and company domain (the same person under two addresses). Keep one row per person: the most recently verified. List every row taken out with the row kept and the key that matched. A match on name and title alone is only a "possible duplicate" for the reader to confirm; move nothing for it.
5. **Titles.** Out: any title heading 3 rules out.
6. **Missing data.** A row with no email or no title goes to "needs data". Never guess an email.
7. **Data age, against the planned send date.** Days since verified = send date minus last verified. More than 42 days, or no date: re-verify. Exactly 42 is fresh. Re-verifying happens in the reader's own verifier, in the 48 hours before the send (from two days before the send date to the send date). Only rows that come back verified go out.
8. **Who gets the first email.** Per account, the contact whose title owns the problem in Job 02's card, the champion first. If that person is out, the next champion title in heading 3. The others (who signs, who checks the systems, who uses it every day) are the buying group, held until the champion is warm, within the profile's most contacts per company.

## What you get back

1. **Send-ready:** account, name, title, email, verified on, days old at the send date, and why this person.
2. **To re-verify** by the send date: the same columns and the reason (no date, or the number of days).
3. **Buying group, held:** name, title, the role in the deal.
4. **Needs data:** what is missing.
5. **Out:** every row, with the reason (do not contact, contacted before, duplicate of which row and by which key, title).
6. **Not this week:** rows for accounts not on Job 02's list.
7. **The count:** every row in the export lands in exactly one list.

## Checks before anything reaches a buyer

- No email on the do-not-contact list, and nobody at a company it holds with no email, is on any list but "out". Nobody else is out only because a colleague asked to stop.
- Nobody who bounced, asked to stop or said a clear no before is on any list but "out"; with no history, the answer says the check could not run.
- No two rows for one person; every removed row names the row kept.
- Every row has a verified date and its age at the send date; nothing older than 42 days, or undated, is send-ready.
- No guessed email; no title heading 3 rules out.
- One first contact per account; the buying group waits.
- The reader puts the list into the sending tool; nothing was uploaded or sent.

## Hands to

- **04:** the send-ready list, with Job 02's cards.
- **The reader's verifier:** the re-verify list, before the send date.

## Try it on the practice company

Practice day: Monday 2 February 2026; planned send Wednesday 4 February. In the GTM Practice project, say `Job 03 on the practice company`. It uses Job 02's act-now accounts; if Job 02 has not run in this chat, it runs Job 02 first.

Sections: Profile; Accounts; Events; Contacts; Do not contact; Replies; Labels already given

## What a good answer looks like

18 rows: 4 send-ready (L061-1, W040-1, F010-1, F012-1), 2 to re-verify (L010-1 with no date, L010-2 at 46 days), 4 in the buying group, 1 with no email, 5 out and 2 not this week. F012's Head of Service asked not to be contacted, so its Operations Manager is the first email; L010-3 at exactly 42 days is still fresh. None of the 18 rows appears in the replies or the labels already given. [The illustrative target output](../examples/03-build-the-send-list.md).
