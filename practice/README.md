# The practice company

> Practice company: fictional practice data. Not a result, not a benchmark.

A made-up company that sells scheduling and dispatch software to logistics operators, field service firms and wholesale distributors in the United Kingdom and Ireland. Every name is generic ("Practice Account L044", "Contact L044-1"), every address ends in `.example`, every number is made up. Nothing here describes a real company or person.

It exists so you can try every job with nothing connected, in a project of its own (**GTM Practice**), before you give ChatGPT any of your own data. [setup/README.md](../setup/README.md) says how.

## You do not upload this folder

ChatGPT reads one file: `chatgpt/practice-company.md`, built from the files below by `tools/check.py`. The files here are the sources, kept as CSV and Markdown so they read well on GitHub and so anyone changing the kit can check them.

## The practice week: Monday 2 to Friday 6 February 2026

Each job runs on a practice day. The instructions tell ChatGPT to use that day as "today" and to read only what was known by then: every section of the practice file says the date it is known as of, and nothing in it is dated later (a call on 4 February cannot leak into a job run on 2 February). The built file opens with each job's practice day, taken from the job's own page.

| Day | Jobs |
|---|---|
| Monday 2 February | 01 pipeline review; 02, 03, 04 this week's outbound; 05 the replies since Friday noon; 06 prep for Tuesday's call; 10 (first Monday of the month) |
| Tuesday 3 February | 07 after the call with Practice Account L044 |
| Wednesday 4 February | 08 campaign health |
| Friday 6 February | 09 one post from the week's calls |

## What each file holds

| File | Known as of | What it is | Read by |
|---|---|---|---|
| [profile.md](profile.md) | 2 February | the company profile, every heading filled in: the worked example of yours | every job |
| [data/accounts.csv](data/accounts.csv) | 2 February | 28 companies: fits, open deals, a customer, a competitor, a public body, a staffing agency, single-site, too small, too large, one outside the UK and Ireland | 02, 06 |
| [data/events.csv](data/events.csv) | 2 February | 13 dated public events, each with a source link: fresh, stale, one with no date, one that is not a trigger, one layoff | 02, 04, 06 |
| [data/contacts.csv](data/contacts.csv) | 2 February | the contacts export, with the faults a send list must catch (a duplicate in other capitals, the same person under two addresses, old and missing verification dates, someone who asked not to be contacted, a missing email, wrong titles) | 03, 04 |
| [data/do-not-contact.csv](data/do-not-contact.csv) | 2 February | customers, open deals, a competitor, a partner, people who asked to stop | 02, 03, 05, 10 |
| [data/replies.csv](data/replies.csv) | 2 February | every message received from Friday 30 January 00:00 to Monday 2 February 12:00 | 05 |
| [data/labels-already-given.csv](data/labels-already-given.csv) | 2 February | first replies labelled up to Friday 30 January at noon, with the reply text | 05, 06 |
| [data/deals.csv](data/deals.csv) | 2 February | 9 open deals, 1 won and 9 lost, with the reasons in the buyers' words | 01, 06, 10 |
| [data/deals-last-week.csv](data/deals-last-week.csv) | 26 January | last Monday's export, for movement | 01 |
| [data/changes.csv](data/changes.csv) | 2 February | what changed at a lost account since the loss | 10 |
| [data/meetings.csv](data/meetings.csv) | 2 February | the calls booked for this week | 06, 08 |
| [data/sends.csv](data/sends.csv) | 4 February | per campaign per day: sent, bounced, opted out, from each campaign's launch to 3 February | 08 |
| [data/reply-labels-by-campaign.csv](data/reply-labels-by-campaign.csv) | 4 February | the label record by Wednesday, counted per campaign and label: to date, in the 7 days 28 January to 3 February, and still waiting on a person | 08 |
| [calls/2026-02-03_practice-account-l044.md](calls/2026-02-03_practice-account-l044.md) | 3 February | discovery call notes | 07, 09 |
| [calls/2026-02-04_practice-account-w031.md](calls/2026-02-04_practice-account-w031.md) | 4 February | discovery call notes | 09 |
| [calls/2026-02-04_practice-account-w027.md](calls/2026-02-04_practice-account-w027.md) | 4 February | discovery call notes | 09 |
| [calls/2026-02-05_practice-account-f017.md](calls/2026-02-05_practice-account-f017.md) | 5 February | a deal call | 09 |

Where a job would search the web in real use (02's triggers, 06's snapshot, 10's changes at the buyer's side), the practice run reads `events.csv`, `accounts.csv` and `changes.csv` instead.

## What a good answer looks like

[examples/](../examples/) holds one illustrative target output per job on this week, written by Frontal, not produced by ChatGPT. They stay out of the files you upload, so ChatGPT works from the practice data, not from the answers.

## Where it comes from

Adapted and cut down from the practice company Frontal built for its other GTM kits: the same fictional business, renamed for this kit's ten jobs, with every row checked against the job that reads it.
