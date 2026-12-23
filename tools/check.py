"""Builds the two files ChatGPT reads and checks the whole kit. Python standard library only.

    python tools/check.py           build chatgpt/gtm-jobs.md and chatgpt/practice-company.md, then check
    python tools/check.py --check   check only, and fail if a built file is out of date (what CI runs)

Edit the sources (jobs/, practice/), never the two built files. Exit code 0 means every check passed.
tools/check-names.json holds the names this kit must not carry as hashes, so the kit itself names none of them.
"""
import csv
import hashlib
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INSTRUCTIONS = "chatgpt/instructions.txt"
INSTRUCTIONS_LIMIT = 4000  # OpenAI states no limit; 8,000 is a user-observed ceiling. We stay far under it.
JOB_SECTION_LIMIT = 6000   # each job must stay short enough to paste into a chat on its own
JOBS_OUT = "chatgpt/gtm-jobs.md"
PRACTICE_OUT = "chatgpt/practice-company.md"

JOB_SECTIONS = [  # every job page has these, in this order; the first six go into gtm-jobs.md
    "## When to run it",
    "## What it reads",
    "## Steps",
    "## What you get back",
    "## Checks before anything reaches a buyer",
    "## Hands to",
    "## Try it on the practice company",
    "## What a good answer looks like",
]
FOR_CHATGPT = 6

KIT_PARTS = ["jobs/the-week.md", "jobs/rules.md", "jobs/setup-profile.md"]  # before the jobs, in this order

PROFILE_HEADINGS = [
    "What we sell", "Who we never sell to", "Who buys", "How we score accounts",
    "What happens right before they buy", "Why they buy, and why they say no",
    "Competitors and alternatives", "Facts and results copy may use",
    "What changed lately on our side", "Pipeline settings", "Voice", "Do not contact",
]

# The practice file: (heading, source under practice/, known as of). Nothing in a section may be dated later.
PRACTICE_WEEK = ("2026-02-02", "2026-02-06")
PRACTICE_SECTIONS = [
    ("Profile", "profile.md", "2026-02-02"),
    ("Accounts", "data/accounts.csv", "2026-02-02"),
    ("Events", "data/events.csv", "2026-02-02"),
    ("Contacts", "data/contacts.csv", "2026-02-02"),
    ("Do not contact", "data/do-not-contact.csv", "2026-02-02"),
    ("Replies", "data/replies.csv", "2026-02-02"),
    ("Labels already given", "data/labels-already-given.csv", "2026-02-02"),
    ("Deals", "data/deals.csv", "2026-02-02"),
    ("Deals last week", "data/deals-last-week.csv", "2026-01-26"),
    ("Changes", "data/changes.csv", "2026-02-02"),
    ("Meetings booked", "data/meetings.csv", "2026-02-02"),
    ("Campaign sends", "data/sends.csv", "2026-02-04"),
    ("Reply labels by campaign", "data/reply-labels-by-campaign.csv", "2026-02-04"),
    ("Call: Practice Account L044, 3 February", "calls/2026-02-03_practice-account-l044.md", "2026-02-03"),
    ("Call: Practice Account W031, 4 February", "calls/2026-02-04_practice-account-w031.md", "2026-02-04"),
    ("Call: Practice Account W027, 4 February", "calls/2026-02-04_practice-account-w027.md", "2026-02-04"),
    ("Call: Practice Account F017, 5 February", "calls/2026-02-05_practice-account-f017.md", "2026-02-05"),
]
# Columns that record when something happened (planned dates, such as a close date or a meeting date, may be later).
EVENT_COLUMNS = {
    "occurred_on", "found_on", "received_at", "date", "change_date", "last_activity_date",
    "stage_entered_date", "created_date", "closed_date", "added_on", "last_verified", "booked_on", "labelled_on",
}
FICTIONAL = "Practice company: fictional practice data"
ILLUSTRATIVE = "Illustrative target output, written by Frontal, not produced by ChatGPT"

DASHES = re.compile("[\u2013\u2014]")
FORBIDDEN = [  # (pattern, why), case-insensitive. Names are checked from hashes instead (NAMES_FILE).
    (r"/(users|home)/[^/\s]+/|/private/(tmp|var)\b|~/(desktop|documents|downloads)\b|[a-z]:\\users\\", "a private path"),
    (r"knowledge/(feedback|project)_", "an internal Frontal path"),
    (r"\bsk-[a-z0-9_-]{20,}|\bgh[pousr]_[a-z0-9]{20,}|github_pat_[a-z0-9_]{20,}|\bxox[abpr]-[a-z0-9-]{10,}"
     r"|-----begin [a-z ]*private key", "something that looks like a key or token"),
]
NAMES_FILE = "tools/check-names.json"
WORDS = re.compile(r"[a-z0-9]+")
_HASHES = {}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
NAMED_FILE = re.compile(r"`([A-Za-z0-9_./-]+\.(?:md|txt|csv|py|yml|yaml|svg))`")
TEXT_EXT = {".md", ".txt", ".csv", ".py", ".yml", ".yaml", ".svg", ".json", ".gitignore", ".gitattributes"}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def path(rel):
    return os.path.join(ROOT, *rel.split("/"))


def read(rel):
    with open(path(rel), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def write(rel, text):
    with open(path(rel), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def job_files():
    folder = path("jobs")
    return sorted("jobs/" + n for n in os.listdir(folder) if re.match(r"\d\d-.+\.md$", n))


def split_sections(text):
    """Return {heading line: body} for every '## ' heading, and the headings in order."""
    parts = re.split(r"(?m)^(## .+)$", text)
    order, out = [], {}
    for i in range(1, len(parts), 2):
        head = parts[i].strip()
        order.append(head)
        out[head] = parts[i + 1].strip()
    return out, order


def strip_links(text):
    """Links to repo files mean nothing inside ChatGPT: keep the words, drop the target."""
    return re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]*\)", r"\1", text)


def build_jobs(problems):
    parts = [
        "<!-- Built by tools/check.py from the jobs folder. Edit those files, not this one. -->",
        "# Frontal's GTM Week for ChatGPT: the jobs",
        "Read this file before any job. When the reader names a job by number or name, follow that job here, "
        "every step, in order. Sections: the week, Frontal's rules, set up the company profile, then Jobs 01 to 10.",
    ]
    for rel in KIT_PARTS:
        if not os.path.exists(path(rel)):
            problems.append(f"{rel}: missing")
            continue
        parts.append(strip_links(read(rel).strip()).replace("\n## ", "\n### ").replace("# ", "## ", 1))
    for rel in job_files():
        text = read(rel)
        title = text.strip().splitlines()[0]
        sections, order = split_sections(text)
        missing = [s for s in JOB_SECTIONS if s not in sections]
        if missing:
            problems.append(f"{rel}: missing {', '.join(missing)}")
        ranked = [s for s in order if s in JOB_SECTIONS]
        if ranked != [s for s in JOB_SECTIONS if s in ranked]:
            problems.append(f"{rel}: sections out of order")
        body = [title.replace("# ", "## ", 1)]
        for s in JOB_SECTIONS[:FOR_CHATGPT]:
            if s in sections:
                body.append(s.replace("## ", "### ") + "\n\n" + strip_links(sections[s]))
        block = "\n\n".join(body)
        if len(block) > JOB_SECTION_LIMIT:
            problems.append(f"{rel}: {len(block)} characters in gtm-jobs.md, over {JOB_SECTION_LIMIT}")
        parts.append(block)
    head = "\n\n".join(parts[:3])
    return head + "\n\n---\n\n" + "\n\n---\n\n".join(parts[3:]) + "\n"


def nice_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    months = ["January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December"]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    import datetime
    return f"{days[datetime.date(y, m, d).weekday()]} {d} {months[m - 1]} {y}"


def check_dates(rel, text, as_of, problems):
    if rel.endswith(".csv"):
        rows = list(csv.DictReader(io.StringIO(text)))
        for n, row in enumerate(rows, start=2):
            for col, value in row.items():
                if col in EVENT_COLUMNS and value and value[:10] > as_of:
                    problems.append(f"practice/{rel} line {n}: {col} {value} is later than {as_of}")
    else:
        for n, line in enumerate(text.splitlines(), start=1):
            for found in re.findall(r"\b(20\d\d-\d\d-\d\d)\b", line):
                if found > as_of and not re.search(r"(?i)planned|close date|demo|next step|agreed|due", line):
                    problems.append(f"practice/{rel}:{n}: {found} is later than {as_of}")


def practice_days(problems):
    """Each job's practice day and settings, from the first paragraph of its "Try it" section."""
    rows = ["## Practice days (one per job)", "| Job | Practice day and settings |\n|---|---|"]
    for rel in job_files():
        sections, _ = split_sections(read(rel))
        para = sections.get("## Try it on the practice company", "").split("\n\n")[0].strip()
        if not para.startswith("Practice day: "):
            problems.append(f"{rel}: its practice section does not open with 'Practice day: '")
            continue
        para = re.sub(r"\s*In the GTM Practice project, say `[^`]+`\.", "", para[len("Practice day: "):])
        rows[1] += f"\n| {rel[5:7]} | {strip_links(para).strip()} |"
    return "\n\n".join(rows)


def build_practice(problems):
    start, end = PRACTICE_WEEK
    parts = [
        "<!-- Built by tools/check.py from the practice folder. Edit those files, not this one. -->",
        "# Practice company: fictional practice data",
        f"> {FICTIONAL}. Not a result, not a benchmark. Every name is generic, every address ends in .example, "
        "every number is made up. Use this file only in the GTM Practice project.",
        f"**Practice week:** {nice_date(start)} to {nice_date(end)}. Use the job's practice day below as today, "
        "never the real date, and read only the sections known as of that day or earlier.",
        practice_days(problems),
    ]
    for heading, rel, as_of in PRACTICE_SECTIONS:
        full = "practice/" + rel
        if not os.path.exists(path(full)):
            problems.append(f"{full}: missing")
            continue
        text = read(full).strip()
        check_dates(rel, text, as_of, problems)
        if rel.endswith(".md"):
            if FICTIONAL not in text[:400]:
                problems.append(f"{full}: does not open with '{FICTIONAL}'")
            text = re.sub(r"(?m)^# .*\n+", "", text, count=1)
            text = re.sub(r"(?m)^> " + re.escape(FICTIONAL) + r".*\n+", "", text, count=1)
            text = strip_links(text).replace("\n## ", "\n### ")
            if text.startswith("## "):
                text = "#" + text
        else:
            text = "```csv\n" + text + "\n```"
        parts.append(f"## {heading} (known as of {nice_date(as_of)})\n\n{text}")
    return "\n\n".join(parts) + "\n"


def all_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            full = os.path.join(base, name)
            ext = os.path.splitext(name)[1] or name
            if ext in TEXT_EXT:
                yield os.path.relpath(full, ROOT).replace(os.sep, "/")


def h16(text):
    if text not in _HASHES:
        _HASHES[text] = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
    return _HASHES[text]


def load_names(problems):
    try:
        data = json.loads(read(NAMES_FILE))
        return int(data["maxWords"]), set(data["starts"]), set(data["names"])
    except (OSError, ValueError, KeyError, TypeError):
        problems.append(f"{NAMES_FILE}: missing or not the expected JSON")
        return None


def names_in(line, banned):
    """Yield every run of up to maxWords words in the line whose hash is on the list."""
    max_words, starts, names = banned
    words = WORDS.findall(line.lower())
    for a, first in enumerate(words):
        if h16(first) not in starts:
            continue
        for k in range(1, min(max_words, len(words) - a) + 1):
            phrase = " ".join(words[a:a + k])
            if h16(phrase) in names:
                yield phrase


def check_text(problems):
    names = {rel.rsplit("/", 1)[-1] for rel in all_files()}
    banned = load_names(problems)
    for rel in all_files():
        text = read(rel)
        if banned and rel != NAMES_FILE:  # the names file holds hashes only
            for phrase in names_in(rel, banned):
                problems.append(f"{rel} (its path): a name this kit must not carry ({phrase})")
        for n, line in enumerate(text.splitlines(), start=1):
            if DASHES.search(line):
                problems.append(f"{rel}:{n}: en or em dash")
            for pattern, why in FORBIDDEN:
                if re.search(pattern, line, re.I):
                    problems.append(f"{rel}:{n}: {why}")
            if banned and rel != NAMES_FILE:
                for phrase in names_in(line, banned):
                    problems.append(f"{rel}:{n}: a name this kit must not carry ({phrase})")
        for found in EMAIL.finditer(text):
            if not found.group(0).lower().endswith(".example"):
                problems.append(f"{rel}: an email address outside the practice .example domains ({found.group(0)})")
        if rel.endswith(".md"):
            for name in NAMED_FILE.findall(text):
                if "/" in name:
                    here = os.path.normpath(os.path.join(os.path.dirname(path(rel)), name))
                    if not (os.path.exists(path(name)) or os.path.exists(here)):
                        problems.append(f"{rel}: names {name}, which does not exist")
                elif name not in names:
                    problems.append(f"{rel}: names {name}, which is nowhere in the kit")
            for target in re.findall(r"\]\(([^)\s]+)\)|(?:src|srcset|href)=\"([^\"]+)\"", text):
                link = (target[0] or target[1]).split("#", 1)[0]
                if not link or re.match(r"[a-z]+:", link):
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path(rel)), link))):
                    problems.append(f"{rel}: broken link {link}")


def check_kit(problems, practice_text):
    for rel in job_files():
        sections, _ = split_sections(read(rel))
        good = sections.get("## What a good answer looks like", "")
        examples = re.findall(r"\((\.\./examples/[^)]+\.md)\)", good)
        if not examples:
            problems.append(f"{rel}: 'What a good answer looks like' links no example")
        for ex in examples:
            ex_rel = os.path.normpath(os.path.join("jobs", ex)).replace(os.sep, "/")
            if os.path.exists(path(ex_rel)) and ILLUSTRATIVE not in read(ex_rel)[:400]:
                problems.append(f"{ex_rel}: does not say '{ILLUSTRATIVE}'")
        tried = sections.get("## Try it on the practice company", "")
        named = re.search(r"(?m)^Sections: (.+)$", tried)
        if not named:
            problems.append(f"{rel}: 'Try it' has no 'Sections:' line")
        else:
            for name in [n.strip().strip(".") for n in named.group(1).split(";")]:
                if not re.search(r"(?m)^## " + re.escape(name) + r" \(known as of", practice_text):
                    problems.append(f"{rel}: practice section '{name}' does not exist")
    for rel in ["practice/profile.md", "setup/company-profile.md", "jobs/setup-profile.md"]:
        if os.path.exists(path(rel)):
            text = read(rel)
            for h in PROFILE_HEADINGS:
                if h not in text:
                    problems.append(f"{rel}: profile heading '{h}' missing")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to a narrower code page
    check_only = "--check" in sys.argv[1:]
    problems = []
    instructions = read(INSTRUCTIONS).strip()
    print(f"instructions: {len(instructions):,} characters (our limit {INSTRUCTIONS_LIMIT:,}; "
          "OpenAI states none, 8,000 is a user-observed ceiling)")
    if len(instructions) > INSTRUCTIONS_LIMIT:
        problems.append(f"{INSTRUCTIONS}: {len(instructions)} characters, over {INSTRUCTIONS_LIMIT}")

    built = {JOBS_OUT: build_jobs(problems), PRACTICE_OUT: build_practice(problems)}
    for rel, text in built.items():
        on_disk = read(rel) if os.path.exists(path(rel)) else None
        if check_only:
            if on_disk != text:
                problems.append(f"{rel}: out of date; run python tools/check.py and commit the result")
        elif on_disk != text:
            write(rel, text)
        print(f"{rel}: {len(text):,} characters" + ("" if check_only else " (built)"))

    check_text(problems)
    check_kit(problems, built[PRACTICE_OUT])
    print(f"jobs: {len(job_files())}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        print("\n".join("  " + p for p in problems))
        return 1
    print("every check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
