# Security and your data

This kit is text: instructions, job pages and a practice company, plus one Python script for people who change the kit. Nothing in it connects to your accounts. This page says what reaches ChatGPT, what to keep out of it, what your plan's data settings do, and how to report a problem. Everything said here about ChatGPT comes from OpenAI's help pages as they read on 23 December 2026, each one linked.

## What this repository can touch

- **Nothing on its own.** ChatGPT can use the files you add to your project and the text you paste. The kit sends nothing anywhere and holds no key, token or password.
- **`tools/check.py`** reads and writes files inside this repository's folder only. It makes no network call and needs no dependency beyond Python's standard library.
- **Your apps, only if you connect them** in ChatGPT. That is ChatGPT's own feature, under your plan's settings: see [Safety](setup/safety.md) for the app permission settings OpenAI describes.

## Try it with none of your data

The practice project runs every job on a fictional company: every name, number and message in [`practice/`](practice/README.md) is made up and labelled so. Use it to see how the jobs behave before any of your own accounts, contacts or deals go into ChatGPT.

## What to keep out of your uploads

OpenAI's own advice is short: "Please don't share any sensitive information in your conversations." ([What is ChatGPT?](https://help.openai.com/en/articles/6783457-what-is-chatgpt)) For this kit, that means:

- **Leave out what you would not show a new hire:** contract terms, pricing exceptions, board material, anything under a confidentiality agreement.
- **Cut the columns a job does not read** before you upload an export. Each job page lists what it reads; a phone number, home address or private note in a CRM export is not on any list.
- **No passwords, keys or account numbers,** in a file, a chat or a scheduled task. OpenAI asks you not to put health information, financial details, passwords, account numbers or other sensitive personal information in a task's title or instructions ([Scheduled tasks](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)).
- **Check your own obligations** to the people in your exports (your privacy notice, your customers' contracts, the law where you sell). This kit does not settle them for you.

## Your plan's data settings

- **Free, Plus and Pro:** OpenAI says data sharing is on by default for personal workspaces, and that you can turn off **Improve the model for everyone** and keep your chat history, under **Settings > Data controls** ([Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)). OpenAI also says it may use information accessed from projects to train its models when that setting is on ([Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
- **Business, Enterprise and Edu:** OpenAI says that by default it does not use content from these workspaces to train its models ([Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)).
- **Feedback:** if you select thumbs up or thumbs down on an answer, OpenAI says the whole conversation may be used to train its models ([Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)).

Settings change. Check your own plan's page before you upload real data.

## Shared projects

Every member of a shared project can view and download the files added to it ([Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). Put in a shared project only what the whole team may see, and keep personal exports in your own project.

## If you change the kit

A fork of this public repository is public. Keep your company profile and your exports out of it: work on them outside the repository's folder, or in a folder named `private/`, which Git ignores here.

## Report a problem

Report it privately on GitHub: open this repository's **Security** tab and choose **Report a vulnerability**. Only you and the repository's maintainers see the report. Please do not open a public issue for a security problem. For a mistake in a job or a fact about ChatGPT that has changed, a public issue is fine.
