# Job 08: Campaign health

## When to run it

Wednesday, once a week, on full 7-day windows. Never on one day's numbers.

## What it reads

- The sending tool's export, per campaign per day: sent, bounced, opted out, for at least the 14 days before today.
- The reply labels per campaign from Job 05: first replies by label to date and in the last 7 days, and what still waits on a person.
- The meetings booked, with the campaign each came from.
- The reader's baseline per campaign, if they set one.

## Steps

1. **The window:** the 7 days before today, today not counted, and the 7 days before that. Only campaigns that sent in the last 7 days.
2. **Bounce rate per campaign:** bounced over sent in the 7 days, every bounce type, with the counts. The same for the 7 days before, and the direction.
3. **The band:** under 2%, no flag. From 2% to 5%, ask the reader whether to pause and re-verify the list. Over 5% (exactly 5.00% is not over), ask the reader to stop the campaign today and re-verify its list before it sends again. Every pause and stop is the reader's, in the sending tool.
4. **Replies to date:** first replies of every label except `ooo` and `bounce`, which are not replies. A campaign at 200 sends or more to date with replies under 1% is flagged, whatever its volume.
5. **Positive reply rate:** interested, soft and referral first replies over all sends to date; print the definition with the rate. Under 500 sends to date, report it and decide nothing. At 500 or more: under 1%, fix or stop (the sending setup first, then the copy, then the list); 1% to under 2%, no call; 2% to 5%, keep and improve; over 5%, scale. Against the reader's baseline if they set one.
6. **Meetings booked** in the 7 days, per campaign. Say up to which date the meetings data runs.
7. **Still waiting on a person:** interested replies (due the same day), referrals (due within 24 hours), hostile and unclear replies to read.
8. **One keep, fix or stop question per campaign,** from the numbers above. The reader decides.

## What you get back

1. **Ask today**, at the top: every stop and pause question.
2. **One table, one row per campaign:** sent in the 7 days, bounced, bounce rate, band, the 7 days before, direction; sends to date, replies to date, reply rate and the 200-sends flag; positive replies and positive rate; meetings booked.
3. **Still waiting on a person.**
4. **The keep, fix or stop question** per campaign.
5. **What the data could not show.**

## Checks before anything reaches a buyer

- Every rate is over 7 days or to date, with its counts beside it; none from one day.
- The bands as stated; exactly 5.00% is not over 5%.
- Out-of-office and bounce messages are not counted as replies.
- A positive rate under 500 sends is reported, not judged.
- Nothing paused, changed or sent: each is a question to the reader.

## Hands to

- **The reader:** the stop and pause questions, today.
- **03 next Monday:** the lists to re-verify.
- **04 next Monday:** the copy to fix.
- **05:** the replies still waiting.

## Try it on the practice company

Practice day: Wednesday 4 February 2026. The window is 28 January to 3 February, against 21 to 27 January. In the GTM Practice project, say `Job 08 on the practice company`.

Sections: Profile; Campaign sends; Reply labels by campaign; Meetings booked

## What a good answer looks like

C1 at 5.49% bounces on 273 sends, up from 4.55%: a stop to ask today, and a positive rate of 0.78% on 511 sends to fix when it restarts. C2 at 3.00%, up from 1.25%: a pause to ask, and 2 replies on 280 sends flagged. C3 and C3B healthy, each under 500 sends, so their positive rates are reported, not judged. Meetings M02 (C1) and M03 (C3); three replies still wait on a person. [The illustrative target output](../examples/08-campaign-health.md).
