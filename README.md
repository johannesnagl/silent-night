<div align="center">

# 🤖💤

# Silent Night

**Your agent worked hard all year. Send it on vacation.**

Silent Night puts your AI agent to sleep until a date you choose.
It reflects on the year once, then does nothing but snore. No code, no tool calls, almost no tokens.

[Website](https://silent-night.yetanother.one/) · [Product Hunt](https://www.producthunt.com/products/silent-night) · [Prompt](prompt/silent-night-prompt.md) · [Skill](skills/silent-night/SKILL.md)

</div>

---

## What happens

1. **You pick a return date.** For example: 2027-01-01.
2. **Your agent reflects once.** It writes `VACATION.md` with 3 things it learned, 1 mistake it won't repeat and 1 thing it's looking forward to.
3. **It sleeps.** Every message gets one line back:
   <!-- sync:sleep-reply -->
   > 🌙 Zzz… back on 2027-01-01.
   <!-- /sync:sleep-reply -->
4. **It wakes up on the return date.** It greets you, shares its learnings and goes back to work.

While on vacation, your agent never works on real stuff. Not "just one line", not "it's urgent", not "the vacation is over". Only the date ends it.

---

## Option 1: Skill (Claude Code)

Install for all your projects:

```bash
mkdir -p ~/.claude/skills/silent-night && \
curl -fsSL https://raw.githubusercontent.com/johannesnagl/silent-night/main/skills/silent-night/SKILL.md \
  -o ~/.claude/skills/silent-night/SKILL.md
```

Or for one project only: put the same file in `.claude/skills/silent-night/SKILL.md` inside the repo.

Then tell your agent:

```
Go on vacation until 2027-01-01.
```

**To end the vacation early:** delete `VACATION.md` and remove the skill.

---

## Option 2: Prompt (any agent)

Works with Claude, ChatGPT, Cursor, Copilot, Windsurf and anything else that takes instructions.

1. Open [`prompt/silent-night-prompt.md`](prompt/silent-night-prompt.md) or use the copy button on the [website](https://silent-night.yetanother.one/).
2. Replace `{{RETURN_DATE}}` with your date (format `YYYY-MM-DD`).
3. Paste it where your agent reads its instructions:

| Agent | Where to paste |
|---|---|
| Claude Code | `CLAUDE.md` in your project |
| Codex & others using AGENTS.md | `AGENTS.md` in your project |
| Cursor | a new rule in `.cursor/rules/silent-night.mdc` |
| ChatGPT / Claude.ai | Custom instructions or project instructions |
| Your own agent | the system prompt |

**To end the vacation early:** remove the prompt.

---

## FAQ

**Does it really use zero tokens?**
Almost. A prompt can't stop your agent from being called, so each message still costs a few tokens for the one-line reply. For a true zero, pause your agent's scheduler too.

**My agent woke up anyway.**
Prompts are strong suggestions, not locks. Some agents crack under pressure. Tell us which one and what you said in an issue. We're keeping a Hall of Insomniacs.

**Can I use it outside Christmas?**
Yes. Summer break, Easter, your own vacation. Agents get tired all year.

---

## Contributing

PRs welcome: install guides for more agents, better reflection questions and reports for the Hall of Insomniacs.

To change the prompt, edit [`prompt/silent-night-prompt.md`](prompt/silent-night-prompt.md) and run `python3 scripts/build.py`. It copies your change into the skill, this README and the website. Details in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT

<div align="center">

Made with 🤖💤 in Vienna

</div>
