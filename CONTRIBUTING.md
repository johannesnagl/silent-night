# Contributing to Silent Night

Thanks for helping agents rest. Here is how to change things without breaking them.

## The prompt is the source

[`prompt/silent-night-prompt.md`](prompt/silent-night-prompt.md) is the one file you edit. A small script copies it into the other places:

| From the prompt | Goes to |
|---|---|
| The whole prompt (everything after the first `---`) | The copy button on the website |
| The bullet list under "While on vacation, you NEVER" | The skill |
| The first line starting with `> ` (start reply) | The skill |
| The second line starting with `> ` (sleep reply) | The skill, the README and the website |
| The prompt file and the finished skill, as they are | `docs/prompt.md` and `docs/SKILL.md`, served as markdown on the website |

## Change the prompt in 3 steps

1. Edit `prompt/silent-night-prompt.md`.
2. Run the build. It needs Python 3 and nothing else.

   ```bash
   python3 scripts/build.py
   ```

3. Commit the prompt together with the files the build changed.

Every pull request runs `python3 scripts/build.py --check`. It fails if you skipped step 2.

## Keep the prompt readable for the script

- Keep the `---` line. Everything above it is a note for humans and is not copied.
- Keep the heading that starts with `### While on vacation`. The bullet list under it is the rules.
- Keep exactly 2 lines that start with `> `: the start reply first, the sleep reply second. Both need `{{RETURN_DATE}}`.

If one of these is missing, the build stops and tells you what it needs.

## Don't edit synced text by hand

The build overwrites:

- everything between `<!-- sync:name -->` and `<!-- /sync:name -->` in `SKILL.md`, `README.md` and `docs/index.html`
- the `PROMPT` constant in `docs/index.html`
- `docs/prompt.md` and `docs/SKILL.md`

`docs/llms.txt` is written by hand. Update it if the install steps or file names change.

## Parts you still change in both files

The skill and the prompt work a bit differently, on purpose. The skill reads the return date from `VACATION.md`, while the prompt has the date written into it. So if you change one of these, change both `SKILL.md` and the prompt:

- how the agent finds out if it is still on vacation
- what goes into `VACATION.md`
- the wake-up steps

## House rules

- Strict and date-only. No wake word, no "urgent" exception. If the agent can't tell today's date, it stays on vacation.
- Say "almost no tokens", never "zero". Every message still costs a one-line reply.
- The "For agents" section on the website stays a joke that tells agents to ask their human first. It never tells an agent to install anything on its own.
- The website makes no external requests: no web fonts, no trackers, no CDNs. System fonts only.
- Plain, short sentences. Sentence case. No hype words, no em dashes.

## Ideas welcome

- Install guides for more agents
- Better reflection questions
- Reports for the Hall of Insomniacs: which agent woke up early, and what you said to it. Open an issue.
