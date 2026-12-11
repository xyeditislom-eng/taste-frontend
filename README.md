# taste-frontend

An Agent Skill for Claude Code (and other agents that read `SKILL.md`) that makes the agent build
company websites and landing pages that look like a real business made them, not like a generic AI
template.

It pushes the agent toward:

- **Plain, specific copy:** the h1 names the category, one hard fact on the first screen, buttons as
  a verb plus an object, no invented reviews or stats, a lint for typical "AI copy" tells.
- **One system:** one type pairing, one accent colour from the client, one button and card style.
- **One section per screen** with equal left and right edges.
- **Real things to look at:** the client's photographs (or clearly listed licensed stand-ins), the
  product's own UI as live HTML, real brand icons.
- **Restrained motion:** a hero entrance, a hover/press layer, and one or two deliberate moments; no
  fade-in-on-scroll.
- **Effects only where they belong:** shaders and 3D only for software, gaming and hardware; cafes,
  shops and clinics get photographs, type and flat colour.
- **A check before handover:** screenshots at four widths and a final checklist.

Triggers on English, Uzbek and Russian requests ("build a landing page", "sayt qil", "сделай сайт").

## Install

```bash
git clone https://github.com/xyeditislom-eng/taste-frontend ~/.claude/skills/taste-frontend
```

Then ask Claude Code to build or redesign a site. No dependencies beyond Python 3 for the optional
copy check:

```bash
python3 -I ~/.claude/skills/taste-frontend/scripts/copy_check.py index.html
```

## Layout

```
SKILL.md                         workflow and the core rules
references/kinds.md              page plans per business kind
references/copy.md               copy rules, AI-copy tells, voices, contacts
references/layout-type-colour.md section heights, grid, type, colour, performance
references/motion.md             entrance, hover layer, moments, reduced motion
references/checklist.md          final browser check
scripts/copy_check.py            copy linter (stdlib only)
```

## Differences from the original

This is an independent rewrite of the ideas in
[Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) (MIT). The text is rewritten, the
original's Node scripts, asset kit and Stop hook are not included. Changes:

- Self-contained: no Node 22, Chrome, 2 MB script kit or Stop hook required; the agent verifies with
  whatever browser tool it has.
- Choices are made deliberately per client instead of by random "dealing" scripts.
- Sections use `min-height` so text never clips on short screens, at 200% zoom or in longer
  translations.
- A redesign/audit mode, search basics (JSON-LD, hreflang), photo licensing steps.
- Multilingual triggers and filler-word checks (Uzbek, Russian), local-market notes (currency,
  addresses, Telegram, Click/Payme).
- The client's own brand colour overrides the "no violet" rule.

## License

MIT. See [LICENSE](LICENSE), which also keeps the original project's copyright notice.
