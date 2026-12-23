# Job 08: Monday pipeline review

## When to run it

Every Monday morning, first, before the week's outbound. It reads; it changes nothing.

## What it reads

- A deals export from the CRM, one row per deal: name, owner, amount, stage, date it entered the stage, close date, last activity date, next step, contacts on the deal (names or a count), status, closed date.
- Last Monday's export, if the reader kept it, for movement.
- The profile's pipeline settings (heading 10): stage order, usual days in each stage, win probabilities and the quota only if the reader uses them, the owners, the limits.
- The week's CRM update lists from Job 07.

## Steps

1. **Settings.** Use heading 10. Frontal's default limits apply unless the reader set their own: quiet after 14 days, Red at 21 days quiet, parked past twice the usual days in the stage. Never assume a win probability, a quota or a coverage target the reader did not give.
2. **For each open deal, count in days to today:** days quiet (since the last activity), days in its stage, days to the close date. Show the numbers.
3. **Six flags:**
   - **Gone quiet:** quiet 14 days or more.
   - **Close date at risk:** the close date has passed, or it is within 7 days while the deal is quiet.
   - **Parked:** more than twice the usual days in its stage.
   - **One thread:** one contact on the deal. With only a count, say "engagement not verified".
   - **No real plan:** the next step is blank, or vague ("follow up", "check in") with no named action.
   - **Light for its stage:** only if the reader set a limit; otherwise "not available".
4. **Colour:** **Red** at two or more flags, quiet 21 days or more, or a close date passed. **Yellow** at exactly one flag. **Green** otherwise.
5. **The headline figures**, each "not available" with the reason when the data does not give it:
   - open value and count;
   - weighted value: each amount times its stage's probability, only with the reader's probabilities;
   - coverage: open value over the period's quota, only with a quota;
   - value in Red and in Yellow;
   - movement since last week's export: new deals, won, lost, stage moves, amount and close date changes;
   - closed in the last 7 days, won and lost.
6. **One move per Red and Yellow deal:** what, the owner, and a date this week. For one thread, the title to bring in from heading 3: the person who signs when the only contact is the champion, the champion who will run it when the only contact signs.
7. **The three moves that protect the most value:** the Red and Yellow deals with the largest amounts.
8. **What the data could not show.**
9. **CRM changes to consider:** one list (deal, field, new value, why), with the week's Job 07 updates added. Never made: the reader applies it.

## What you get back

1. **The headline figures**, in one table.
2. **Red, then Yellow:** deal, owner, amount, stage, the day counts, the flags, the move with owner and date.
3. **Green**, one line each.
4. **By stage:** count and value.
5. **Closed in the last 7 days** and **movement since last week**.
6. **The three moves.**
7. **What the data could not show.**
8. **CRM changes to consider.**

## Checks before anything reaches a buyer

- The sums hold: open value equals Red plus Yellow plus Green, and the stages add up to the open count.
- Every flag shows the number behind it; every colour follows the rule.
- No probability, quota or target the reader did not give.
- Every move has an owner and a date.
- No CRM change was made. Any note to a buyer that a move needs is a draft the owner sends.

## Hands to

- **The reader and the owners:** the moves.
- **The CRM:** the change list, applied by the reader.
- **09:** deals lost.
- **06:** calls the moves set up.

## Try it on the practice company

Practice day: Monday 2 February 2026. In the GTM Practice project, say `Job 08 on the practice company`. No Job 07 updates yet: the week's first call is on Tuesday.

Sections: Profile; Deals; Deals last week

## What a good answer looks like

Open value 298,000 in 9 deals, weighted 124,150 with the profile's probabilities, coverage not available (no quota). Two Red (L031, quiet 24 days and parked; F011, close date passed with "follow up" as its plan) and four Yellow (F004 and L044 on one thread, F017 with no next step, W006 quiet 17 days): 148,000 at risk. W014 won since last week, L044 new, L012 down from 54,000 to 48,000, F011's close date moved and passed again. [The illustrative target output](../examples/08-monday-pipeline-review.md).
