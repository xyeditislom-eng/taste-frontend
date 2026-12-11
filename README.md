<p align="center">
  <img src="assets/social-preview.png" alt="taste-frontend: websites that look made by a real business, not an AI template" width="100%" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat" alt="MIT License" /></a>
  <a href="https://github.com/xyeditislom-eng/taste-frontend/releases"><img src="https://img.shields.io/github/v/release/xyeditislom-eng/taste-frontend?style=flat&color=24292f" alt="Latest release" /></a>
  <img src="https://img.shields.io/badge/Claude%20Code-skill%20%2B%20plugin-d97757?style=flat" alt="Claude Code skill and plugin" />
  <img src="https://img.shields.io/badge/dependencies-none-2f7d4f?style=flat" alt="No dependencies" />
  <img src="https://img.shields.io/badge/languages-EN%20%C2%B7%20UZ%20%C2%B7%20RU-24292f?style=flat" alt="English, Uzbek, Russian" />
</p>

# taste-frontend

**A Claude Code skill that stops landing pages from looking AI-generated.**

AI-built sites share the same tells: a vague slogan for a headline, a purple gradient, "Unlock the
power of...", invented testimonials and "10,000+ teams", three identical cards in every section, and
everything fading in as you scroll. This skill gives Claude a workflow and a set of rules that
produce the page a real business would ship instead.

## Install

**Claude Code plugin** (recommended, updates with `/plugin update`):

```
/plugin marketplace add xyeditislom-eng/taste-frontend
/plugin install taste-frontend@taste-frontend
```

On Claude Code 2.1.275 or later this also works in one step:

```
/plugin install taste-frontend --marketplace xyeditislom-eng/taste-frontend
```

**Skills CLI** (Claude Code, Codex, Cursor and other agents that read `SKILL.md`):

```bash
npx skills add https://github.com/xyeditislom-eng/taste-frontend --skill taste-frontend
```

**Manual:**

```bash
git clone https://github.com/xyeditislom-eng/taste-frontend.git
cp -r taste-frontend/skills/taste-frontend ~/.claude/skills/
```

Then just ask: *"Build a landing page for my bakery"*, *"Redesign this page, it looks templated"*,
*"Kafe uchun sayt qil"*, *"Сделай лендинг для студии"*. No API keys, no Node toolchain; the optional
copy linter needs only Python 3.

## What it changes

| Generic AI page | With taste-frontend |
|---|---|
| "Where taste meets innovation" | "Bakery on Mill Street, Leith" plus one hard fact (hours, price, date) |
| "Learn more", "Get started" | "Book a table", "Start a free trial": a verb and what you get |
| Invented reviews, ratings, "3x faster" | Only facts from the brief; assumed values marked and reported |
| Purple gradient, Inter, three cards everywhere | One accent from the client's brand, a real type pairing, varied sections |
| Stock "dashboard" image | The product's own UI as live HTML showing what it works on |
| Shaders on a bakery site | Effects only for software, games and hardware; photos and type for everyone else |
| Every section fades in on scroll | Hero entrance, hover/press feedback, one or two deliberate moments |
| Shipped without looking | Screenshots at 1440, 1024, 768 and 390 against a checklist, plus a copy lint |

## How it works

The skill walks Claude through seven steps:

1. **Classify the business:** software, gaming, hardware, product, service or place. This decides
   what leads the page and which effects are allowed.
2. **Write the copy first** from a fact sheet, in a voice chosen for the client.
3. **Plan the page in screens:** the hero alone on screen one, every section one or two screens.
4. **Build** in plain HTML/CSS or inside your React, Next.js, Vue, Svelte, Astro or Tailwind project.
5. **Add motion sparingly.**
6. **Check it in a real browser** and run `copy_check.py`.
7. **Report** the design choices, assumed facts and stand-in photos the client must replace.

There is also a **redesign mode** that audits an existing page before touching it.

### The copy linter

```bash
python3 -I skills/taste-frontend/scripts/copy_check.py index.html
```

```
FAIL [filler-word] 'seamless' x1: replace it with the fact it stands for
FAIL [stock-phrase] 'unlock the power of'
FAIL [weak-button] button 'Learn more': use a verb plus what the visitor gets
FAIL [dead-link] 1 link(s) to '#' or an empty href
WARN [proof-figures] 3 marketing-style figures (['10x', '98%', '10k+']): only use figures from the brief
```

It flags placeholders, filler words (English, Uzbek, Russian), stock phrases, weak buttons, dead
links, invented-looking statistics and other generated-copy patterns. Standard library only.

## What's inside

```
skills/taste-frontend/
  SKILL.md                         the workflow and core rules
  references/kinds.md              page plans per business kind
  references/copy.md               copy rules, AI-copy tells, voices, contacts
  references/layout-type-colour.md section heights, grid, type, colour, performance
  references/motion.md             entrance, hover layer, moments, reduced motion
  references/checklist.md          final browser check
  scripts/copy_check.py            copy linter
.claude-plugin/                    plugin and marketplace manifests
```

## O'zbekcha

Claude Code uchun skill: Claude yasagan saytlar "AI qilgan" shablonga o'xshamasin, haqiqiy biznes
sayti kabi chiqsin. O'zbekcha so'rovlarni tushunadi ("sayt qil", "landing qil", "saytni chiroyli
qil"), narxni so'mda yozadi, manzilni tuman va mo'ljal bilan beradi, Click/Payme/Telegram kabi
mahalliy narsalarni to'g'ri ishlatadi. O'rnatish: Claude Code'da
`/plugin marketplace add xyeditislom-eng/taste-frontend`, keyin
`/plugin install taste-frontend@taste-frontend`.

## Русский

Скилл для Claude Code: сайты и лендинги выглядят как сделанные настоящей компанией, а не как шаблон
от ИИ. Понимает запросы на русском («сделай сайт», «лендинг»). Установка:
`/plugin marketplace add xyeditislom-eng/taste-frontend`, затем
`/plugin install taste-frontend@taste-frontend`.

## Credits

An independent rewrite of the ideas in [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)
(MIT). The text is rewritten; the original's Node scripts, asset kit and Stop hook are not
included. Differences: self-contained (no Node 22 or Chrome toolchain), deliberate design choices
instead of random dealing, `min-height` sections that never clip text, a redesign/audit mode,
search basics (JSON-LD, hreflang), Uzbek and Russian support, and the client's own brand colour
overriding the "no violet" rule.

## Contributing

Found a page where Claude still produced something generic with the skill on? Open an issue with the
prompt and a screenshot; those cases are how the rules get better.

## License

MIT. See [LICENSE](LICENSE), which also keeps the original project's copyright notice.
