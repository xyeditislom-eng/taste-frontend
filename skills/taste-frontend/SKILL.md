---
name: taste-frontend
description: >-
  Build or redesign company websites and landing pages that look like a real, professional business
  made them, not like a generic AI template: plain specific copy, one design system, one section per
  screen, aligned edges, real photographs and real product UI, restrained motion, and a browser check
  before handing over. Use this whenever the user asks to build, design, redesign, restyle, polish or
  review a landing page or company site (cafe, shop, hotel, clinic, studio, agency, product, SaaS, AI
  tool, developer tool, game, hardware), in plain HTML/CSS or inside React, Next.js, Vue, Svelte,
  Astro or Tailwind, or says a page looks generic, templated, cheap or "AI-made". Also use it for
  Uzbek requests such as "sayt qil", "landing qil", "veb-sayt yasab ber", "sahifa dizayni",
  "saytni chiroyli qil", "redizayn qil", "sayt AI qilganga o'xshab qolgan", "do'kon/kafe uchun
  sayt", and the same requests in Russian ("сделай сайт", "лендинг").
---

# Taste frontend

Goal: the site a good company would actually ship. A stranger understands in five seconds what is
sold, to whom or where; every screen shows the real thing (the product, the place, the UI); and the
page feels made for this client, not assembled from a template and not an art experiment. Think of
the restraint of figma.com or x.ai as the bar, without copying either.

Most "AI-looking" pages fail the same way: vague slogan copy, a purple gradient, the same
eyebrow-heading-three-cards block repeated, invented stats and testimonials, things fading in on
scroll, and nothing real to look at. Every rule below exists to block one of those habits. When a
rule seems not to fit a case, keep its purpose and adapt it rather than following it mechanically.

## Reference files (read when the step needs them)

| File | Read it |
|---|---|
| `references/kinds.md` | Step 1, to plan the page for the business kind |
| `references/copy.md` | Step 2, before writing any words (the most important file) |
| `references/layout-type-colour.md` | Step 4, before writing CSS |
| `references/motion.md` | Step 5, when adding hover, entrance or any animation |
| `references/checklist.md` | Step 6, the final check |
| `scripts/copy_check.py` | Step 6, a quick lint of the page's words |

## The workflow

**Redesigning an existing page?** Start with an audit, not a rewrite: serve and screenshot the
current page at desktop and phone widths, run `scripts/copy_check.py` on it, and list its concrete
problems against `references/checklist.md`. Keep what is real and works (the brand's colours and
logo, true facts, real photos, URLs and anchors other pages link to, form endpoints), then follow the
steps below. Show the user the audit in a few lines before large changes.

### 1. Classify the business

The kind of business decides almost everything else (photos vs UI, whether effects are allowed,
page length). Write it as the first line of your plan:

| Brief | Kind |
|---|---|
| App, SaaS, AI, developer tool, fintech app | software |
| A game or a studio launching one | gaming |
| Hardware or a tech device | tech |
| Any other physical product or brand | product |
| People are hired: clinic, law firm, agency, trade, creative studio | service |
| People come to it: cafe, bakery, restaurant, guesthouse, shop, gym | place |

A maker that also opens its door (a bakery with a web shop) is a **place**. "Tech" below means
software, gaming or tech; everything else is "calm". Then read `references/kinds.md` for that kind.

### 2. Collect facts, then write all the copy first

Write a short fact sheet from the brief: what is sold, who buys it, the one main action (Book a
table, Order a cake, Start a free trial; a place with neither: Get directions), plus the real
material (logo, photos, screenshots, prices, address, hours). Then write every word of the page
before any markup, following `references/copy.md`. Copy written after the layout ends up as filler
poured into boxes; copy written first decides what the sections are.

Nothing is invented except, when missing, a coined brand name and, for a place, plausible hours and
prices (mark each with `data-assumed` and list them in the report). No fake reviews, stats,
customers, awards or quotes.

### 3. Plan the page as screens

Plan one line per section: its id, its one idea, its picture, and its height (1 or 2 screens at
1440x900). The hero is alone on the first screen. Pick the visual variety now so no two sections are
built the same way and no single picture or object carries the whole page. Typical plans per kind
are in `references/kinds.md`.

Make the design choices deliberately and write them on the plan: palette (from the client's trade,
logo or shopfront; one accent), a font pairing, button shape, radius, nav and footer style. Vary them
between projects; if you have built similar pages before, do not reach for the same combination.

### 4. Build

- **Empty folder:** a static `index.html` with one CSS file and one small JS file. **Existing
  project:** build inside its stack and component conventions; do not add a UI library it lacks.
- Structure: `header.nav`, `main > section` (each with one `.wrap` and its `h2` first),
  `footer`. Nothing else fixed on screen except a phone action bar on a place: no popups, chat
  bubbles, cookie walls you invented, back-to-top buttons.
- Use CSS custom properties for the whole system (colours, type scale, spacing, radius) so one
  system governs every section. Rules: `references/layout-type-colour.md`.
- Photos: the client's own first. Without them, use licensed stand-ins of the same kind of thing
  (Unsplash, Pexels, Wikimedia Commons; check each photo's licence, and for Commons keep the
  author and licence for the credits list), download them into the project and resize them rather
  than hotlinking, list every stand-in in the report, and credit sources in one footer line. Never
  present a stand-in as the client's own room, staff or product, and never show another maker's
  logo on it.
- Software: show the product's own UI as real HTML (a code review tool shows a diff with its Accept
  button), not a generic dashboard screenshot. Icons of real tools (Slack, Figma, Stripe...) use their
  real marks in their own colours, from Simple Icons or the brand's press kit, never redrawn.
- Accessibility is part of the build, not a later pass: real labels, alt text, heading order, a
  visible focus ring, a skip link, `lang` on `<html>`, title, description and share tags.
- Search basics: a unique `<title>` and meta description built from the h1's facts, Open Graph
  image, and JSON-LD for the business type (`LocalBusiness`, `Product`, `SoftwareApplication`)
  containing only facts the brief gives. A multilingual site gets a visible language switch and
  `hreflang` links, with every language written natively, not machine-literal.

### 5. Add motion, sparingly

Every page moves in exactly three places: the hero enters once on load; every link, button and
linked card answers the pointer; and one or two "moments" (a section with one deliberate animated
idea) per page. Nothing else moves because the page scrolled. Details and limits:
`references/motion.md`.

### 6. Check it in a real browser, then fix

Do not hand over a page you have not looked at. Serve it over http (e.g. `python3 -m http.server`),
then open it with the browser tool available in the session (or headless Chrome) and screenshot it
at 1440x900, 1024x768, 768x1024 and 390x844. Read each screenshot against
`references/checklist.md`: one section per screen, equal edges, nothing empty or cut, no horizontal
scroll at 320, contrast, tap sizes. Run the copy lint (`<skill>` is the folder this SKILL.md is in):

```bash
python3 -I <skill>/scripts/copy_check.py index.html
```

Fix every FAIL and either fix each WARN or say why it stays. Up to three fix rounds; then report
what is still open rather than looping forever.

### 7. Report

Keep it short and in the user's language:
- the kind and the design choices (palette and why it fits the trade, fonts, hero type, moments);
- what was checked (widths, lint) and what could not be checked;
- every assumed fact (`data-assumed`) and every stand-in photo the client should replace;
- what the client still has to supply (real photos, address, form endpoint, domain).

## Never

- Fade-in-on-scroll for cards or sections, parallax text, scroll-jacking, carousels, auto-rotating
  tabs, tilt-on-hover, blinking. They read as template motion and hide content.
- Violet, purple or lavender that you picked as an accent, gradient or glow. It is the default "AI
  startup" colour and instantly makes a page look generated. (The client's own purple brand colour
  and real third-party logos keep their colours.)
- Invented proof: reviews, ratings, client logos, "10,000+ teams", "3x faster", awards, press.
- Captions under pictures ("Representative image", "Our cozy interior"). A heading names the set;
  credits go in one footer line.
- Placeholders left on the page: `[Company]`, lorem ipsum, TODO, `href="#"`, "Coming soon" without a
  brief that says so.
- Shader effects, 3D scenes, dark neon looks or animated backgrounds on calm kinds (cafe, bakery,
  clinic, shop). They get photographs, flat colour and good type.
- Copying a reference site's code, copy, images or signature effect. Learn the principle, not the
  pixels.
- Real-looking personal data: no invented house numbers, postcodes, phone numbers or company
  registration numbers. Print what the brief gives; otherwise street and district only, email via a
  form or `mailto:` on an `.example` domain.
