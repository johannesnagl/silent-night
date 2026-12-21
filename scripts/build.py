#!/usr/bin/env python3
"""Copy the prompt into the skill, the README and the website.

The source of truth is prompt/silent-night-prompt.md. After editing it, run:

    python3 scripts/build.py           # update all files
    python3 scripts/build.py --check   # only check, exit 1 if a file is out of date

What gets copied:
- the whole prompt (everything after the first `---` line)
  -> the PROMPT constant in docs/index.html (the copy button)
- the bullet list under "### While on vacation"
  -> SKILL.md, between <!-- sync:rules --> markers
- the first line starting with "> " (start reply)
  -> SKILL.md, between <!-- sync:start-reply --> markers
- the second line starting with "> " (sleep reply)
  -> SKILL.md, README.md and docs/index.html, between <!-- sync:sleep-reply --> markers
- the prompt file and the finished SKILL.md as they are
  -> docs/prompt.md and docs/SKILL.md, so the website serves them as markdown

Standard library only. No dependencies.
"""

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPT_FILE = ROOT / "prompt" / "silent-night-prompt.md"
SKILL_FILE = ROOT / "skills" / "silent-night" / "SKILL.md"
README_FILE = ROOT / "README.md"
SITE_FILE = ROOT / "docs" / "index.html"
SITE_PROMPT_FILE = ROOT / "docs" / "prompt.md"
SITE_SKILL_FILE = ROOT / "docs" / "SKILL.md"

DATE = "{{RETURN_DATE}}"
SKILL_DATE = "{return}"
EXAMPLE_DATE = "2027-01-01"  # same default as the date picker on the website


def fail(message):
    sys.exit(f"build: {message}")


def rel(path):
    return path.relative_to(ROOT).as_posix()


def read_prompt():
    text = PROMPT_FILE.read_text(encoding="utf-8")
    _, sep, body = text.partition("\n---\n")
    if not sep:
        fail(f"{rel(PROMPT_FILE)} needs a '---' line. Everything after it is the prompt.")
    body = body.lstrip("\n")
    lines = body.splitlines()

    heading = next((n for n, line in enumerate(lines) if line.startswith("### While on vacation")), None)
    if heading is None:
        fail(f"{rel(PROMPT_FILE)} needs a heading that starts with '### While on vacation'.")
    rules = []
    for line in lines[heading + 1:]:
        if line.startswith("- "):
            rules.append(line)
        elif rules:
            break
    if not rules:
        fail(f"no bullet list found under '### While on vacation' in {rel(PROMPT_FILE)}.")

    replies = [re.sub(r"^\s*> ", "", line) for line in lines if re.match(r"^\s*> ", line)]
    if len(replies) != 2:
        fail(
            f"{rel(PROMPT_FILE)} needs exactly 2 lines starting with '> ' "
            f"(start reply first, sleep reply second). Found {len(replies)}."
        )
    for reply in replies:
        if DATE not in reply:
            fail(f"reply line is missing {DATE}: {reply}")

    return body, rules, replies[0], replies[1]


def fill(text, name, new_lines, path):
    """Replace the lines between <!-- sync:NAME --> and <!-- /sync:NAME -->."""
    pattern = re.compile(
        rf"^([ \t]*)<!-- sync:{re.escape(name)} -->\n.*?^[ \t]*<!-- /sync:{re.escape(name)} -->$",
        re.M | re.S,
    )
    matches = list(pattern.finditer(text))
    if len(matches) != 1:
        fail(f"{rel(path)} needs exactly one <!-- sync:{name} --> ... <!-- /sync:{name} --> block.")
    m = matches[0]
    indent = m.group(1)
    block = "\n".join(
        [f"{indent}<!-- sync:{name} -->", *(indent + line for line in new_lines), f"{indent}<!-- /sync:{name} -->"]
    )
    return text[: m.start()] + block + text[m.end():]


def build_skill(rules, start, sleep):
    text = SKILL_FILE.read_text(encoding="utf-8")
    text = fill(text, "rules", rules, SKILL_FILE)
    text = fill(text, "start-reply", ["> " + start.replace(DATE, SKILL_DATE)], SKILL_FILE)
    text = fill(text, "sleep-reply", ["> " + sleep.replace(DATE, SKILL_DATE)], SKILL_FILE)
    return text


def build_readme(sleep):
    text = README_FILE.read_text(encoding="utf-8")
    return fill(text, "sleep-reply", ["> " + sleep.replace(DATE, EXAMPLE_DATE)], README_FILE)


def build_site(body, sleep):
    text = SITE_FILE.read_text(encoding="utf-8")

    js = json.dumps(body, ensure_ascii=False).replace("</", "<\\/")
    text, count = re.subn(r"^const PROMPT = .*;$", lambda _: f"const PROMPT = {js};", text, flags=re.M)
    if count != 1:
        fail(f"{rel(SITE_FILE)} needs exactly one line starting with 'const PROMPT = '.")

    before, _, after = sleep.partition(DATE)
    reply = (
        '<p class="reply" aria-live="polite">Your agent replies: '
        f"{html.escape(before, quote=False)}"
        f'<span id="reply-date">{EXAMPLE_DATE}</span>'
        f"{html.escape(after.replace(DATE, EXAMPLE_DATE), quote=False)}</p>"
    )
    return fill(text, "sleep-reply", [reply], SITE_FILE)


def main():
    check = "--check" in sys.argv[1:]
    body, rules, start, sleep = read_prompt()
    skill = build_skill(rules, start, sleep)
    outputs = {
        SKILL_FILE: skill,
        README_FILE: build_readme(sleep),
        SITE_FILE: build_site(body, sleep),
        SITE_PROMPT_FILE: PROMPT_FILE.read_text(encoding="utf-8"),
        SITE_SKILL_FILE: skill,
    }

    stale = [path for path, new in outputs.items() if not path.exists() or path.read_text(encoding="utf-8") != new]

    if check:
        if stale:
            names = ", ".join(rel(p) for p in stale)
            fail(f"out of date: {names}. Run: python3 scripts/build.py")
        print("build: everything is in sync.")
        return

    for path in stale:
        path.write_text(outputs[path], encoding="utf-8")
        print(f"build: updated {rel(path)}")
    if not stale:
        print("build: nothing to update.")


if __name__ == "__main__":
    main()
