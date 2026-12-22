# Competition Research First

An agent skill (`SKILL.md`) for hackathons and competitions: **research before you present or build.**

Most entries lose before they are built — the team builds first, then discovers the judging criteria, the bonus categories, and what last year's winners actually showed. This skill flips the order.

## What it does

1. **Research first** — read the official rules and judging criteria (with weights), required deliverables, eligibility, bonus categories, and the exact close time in its timezone. Convert the deadline with a date tool; never trust a summary.
2. **Study previous winners** — open their project pages and demo videos. Write down what winning entries showed, how their demos were made, how long they ran, and which criteria their evidence answered best.
3. **Map work to criteria** — every planned feature, screen, and demo scene must earn a named criterion. Drop or shrink work that earns none; build the heaviest criteria first.
4. **Prove it like a judge** — open/install the entry from a clean state, run the core flow end to end, and audit criterion by criterion with evidence. A deployed link is not proof.
5. **Demo the real product** — record the product in use as the body of the demo. Slides/animation only as a short opening. A slide-only demo reads as a mockup and loses technical and presentation points at once.
6. **Trial, submit, verify** — user trial before submit, buffer for one fix/re-upload, then verify the public page and play the demo from there.

## Install

Copy the skill folder into your agent's skills directory:

```bash
cp -r skills/competition-research-first ~/.claude/skills/
# or your agent's equivalent skills folder
```

Works with any agent that reads `SKILL.md` skills (Claude Code, Codex, Cursor, Gemini CLI, and similar).

## Example prompt

> We're entering this Devpost hackathon. Use competition-research-first: read the rules and judging criteria, study last year's winners and their demos, then present a plan mapped to the criteria before building anything.

## Checklist

A printable version is in [`CHECKLIST.md`](CHECKLIST.md).

## License

MIT — see [`LICENSE`](LICENSE).
