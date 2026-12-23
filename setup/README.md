# Set up Frontal's GTM Week in ChatGPT

Two projects: a practice one to see the jobs work on a made-up company, then your own. No code, no Git, nothing to install. ChatGPT's menus below are quoted from OpenAI's help pages as they read on 23 December 2026.

**What you need:** a ChatGPT plan with Projects (OpenAI: projects come with every qualifying plan at no extra cost, [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)), and the three files in the [`chatgpt`](../chatgpt) folder:

| File | What it is | Where it goes |
|---|---|---|
| [`instructions.txt`](../chatgpt/instructions.txt) | how ChatGPT works in the project | pasted into the project's instructions |
| [`gtm-jobs.md`](../chatgpt/gtm-jobs.md) | the ten jobs, the week, Frontal's rules, the profile set-up | uploaded to both projects |
| [`practice-company.md`](../chatgpt/practice-company.md) | a fictional company's week of data | uploaded to the practice project only |

**Get the files:** on this repo's main page, select the green **Code** button, then **Download ZIP**, and unzip it. Or open each file above and use GitHub's download button.

## Part A: the practice project (do this first)

1. **Make the project.** On the web, hover over **Projects** in the sidebar, select the plus icon (+) for a new project, name it `GTM Practice` and select **Create project**. If you are offered a memory setting, choose **project-only memory**: OpenAI says chats in such a project cannot reference conversations outside it, and chats outside it cannot reference its conversations. You can also change it later in the project's settings.
2. **Paste the instructions.** Open the project, select the more options menu (•••) in the upper-right corner, then **Project settings**. Paste all of `instructions.txt` into the **Instructions** field.
3. **Add two files.** Upload `gtm-jobs.md` and `practice-company.md` to the project.
4. **Run the three core jobs.** Start a chat in the project and say, one at a time:
   - `Job 04 on the practice company` (sort the replies, Monday 2 February 2026)
   - `Job 07 on the practice company` (review the call at Practice Account L044, Tuesday 3 February)
   - `Job 08 on the practice company` (the Monday pipeline review, 2 February)
5. **Compare** each answer with what a good one looks like: [04](../examples/04-sort-replies.md), [07](../examples/07-call-review-and-follow-up.md), [08](../examples/08-monday-pipeline-review.md). Those are written by Frontal as targets, not produced by ChatGPT. Then try any other job the same way.

Every practice answer starts with "Practice:". The practice company lives in its own project. On default memory, OpenAI says a project's chats can reference conversations in other projects unless the other project uses project-only memory: that is why step 1 picks it.

## Part B: your own project

1. **Make a second project**, named `GTM`, and paste the same `instructions.txt` into its instructions.
2. **Upload `gtm-jobs.md`** to it. Not the practice file.
3. **Make your company profile.** In a chat in the project, say `Set up my company profile`. ChatGPT reads your website, asks what it cannot find, and gives you a profile under twelve headings. Add it to the project's files: OpenAI lets you add reference material by uploading files or by pasting text. [What goes in the profile](company-profile.md), with a worked example.
4. **Start the week.** Say `Monday`. ChatGPT lists Monday's jobs and asks for the exports they need.

**On the Free plan:** OpenAI allows 3 file uploads a day and 5 files per project ([File uploads FAQ](https://help.openai.com/en/articles/8555545-file-uploads-faq), [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). The practice project uses 2 uploads, your own project 1 or 2, so you may need to finish Part B the next day. Each export you upload to a chat also counts toward the 3 a day. A Monday reads up to five exports (this week's deals, last week's, accounts, contacts, the do-not-contact list): on Free, upload the three largest and paste the others into the chat as text, or split Monday's jobs over two days.

## Your data in the jobs

Each job page says what it reads. The default is an export: a CSV from your CRM or sending tool, or text you paste. Uploads take CSV, XLSX, PDF, DOCX, Markdown and other common formats; a Google Doc has to be exported as PDF or DOCX first ([File uploads FAQ](https://help.openai.com/en/articles/8555545-file-uploads-faq)).

You can also connect apps such as Gmail or Outlook: OpenAI's path is Settings > Plugins, then the app ([Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775)). Which apps you see depends on the app, your plan, region, workspace, role, model and the ChatGPT interface you use. Leave out anything you would not show a new hire: see [SECURITY.md](../SECURITY.md).

## Share it with your team

Share the project: open it, select **Share**, enter a name, email address or group, then choose chat or edit access ([Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). Every member can view and download the project's files, and a shared project uses project-only memory, which can limit some tools. Free projects take up to 5 collaborators, Plus and Go 10, Pro 100.

## Keep it current

- Your company changed (a new offer, a new segment, a new result you may quote): say `Set up my company profile` again and replace the profile file.
- This kit changed on GitHub: download `gtm-jobs.md` again and replace it in your project.

## When something goes wrong

- **ChatGPT skipped a step or changed the output.** Say `Follow every step of Job 04`. If it still drifts, open [`gtm-jobs.md`](../chatgpt/gtm-jobs.md), copy that job's section and paste it into the chat with your export.
- **It used today's date on the practice company.** Say `Use the practice day, Monday 2 February 2026`.
- **It asks for your profile in every chat.** Check the profile is in the project's files, not only in a chat.
- **A fact has no link.** Ask `What is the source for that?` No source means it does not go to a buyer.
- **An upload is refused.** Check the format and the plan's limits above.

## More

- [Scheduled tasks](scheduled-tasks.md): a morning inbox triage and two reminders.
- [Safety](safety.md): what the instructions ask, what ChatGPT itself does, and what you still check.
- [Computer use](computer-use.md): optional and not yet tested.
