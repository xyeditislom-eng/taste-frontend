# Page plans by business kind

The kind (SKILL.md step 1) decides what leads the page, how long it is and which kinds of visuals are
allowed. Effects belong to businesses whose subject is technical; everyone else is sold by
photographs, type and clear facts.

## What each kind may use

| Asset | software / gaming | tech (hardware) | product / service | place |
|---|---|---|---|---|
| Photographs | people, customers; a game's key art | lead | lead | lead, 12 to 20 on a full page |
| Real product UI as HTML | lead (not gaming) | its companion app | only an app the client really runs | none |
| Real tool / platform icons | yes | yes | tools really used | none |
| Small diagram cards (hub and branches, input to lanes) | 0 to 2, may pulse | 0 to 2, may pulse | 0 to 1, still | none |
| Textured / gradient grounds | 0 to 2 | 0 to 2 | flat colour only | flat colour only |
| One shader / WebGL effect or 3D scene | at most one | at most one | only a product render the brief asks for | none |
| Dark page or dark hero | allowed | allowed | no | no |
| Moments (see motion.md) | 1 to 2 | 1 to 2 | 1 to 2, photo- or type-led | 1 to 2, photo- or type-led |

## Place (cafe, bakery, guesthouse, shop, gym)

- **Length follows the photographs you really have:** 12 to 20 good photos for a full page (about 6
  screens), 8 to 12 for a compact one (4 to 5), fewer than 8 for a short 3-screen page. Do not pad a
  page to look complete.
- **Order:** hero (a full-bleed photograph of the place whenever one fits) → visit (address, hours,
  how to get there) on screen two → the offer (menu, rooms, products with prices) → the place
  itself → booking or ordering → footer.
- **Variety without effects:** the offer and the place use different compositions (a priced list
  beside a photo vs a grid of photos); never two sections built around one picture. One type moment:
  the name or the district set very large.
- One main action per screen, one button style, list text at least 16px, square-ish photo crops,
  flat grounds. On a phone, a bottom action bar with the main action.
- Words never sit on a photograph on a place; use a solid panel beside it.

## Product (a chair, a bike, coffee sold online)

- The product is shown **big and whole**: most of its frame, never small inside a grey rounded box
  on a grey ground.
- **A different picture in every section**; never the same view twice. Every promise in a heading is
  pictured (a family bike headline shows the child seat).
- The hero object leads the hero and at most two other sections; context (in use, details, the
  materials, people) carries the rest. One object on every screen is monotonous.
- If there is a colour picker, the swatch changes the picture.
- No photographs from the client: licensed stand-ins of the same kind of object, listed in the
  report. A 3D render only when the brief asks for 3D.
- No fact twice on the page.

## Service (clinic, law firm, agency, studio, trade)

- Photographs of the people, the rooms and the work lead. Real icons only for tools the studio uses.
- One still diagram at most (how a case or project moves through stages).
- Proof only from the brief: a named client, a real quote, a real figure with its source.

## Software (SaaS, AI, developer tool, fintech)

- The product's **own UI, as live HTML** in one app frame, showing what it works on: an invoicing app
  shows a real-looking invoice with the client's line items; a code-review tool shows a red/green diff
  with Accept. Never a generic analytics dashboard.
- Feature cards hold small UI fragments on softly lit panels, a pulsing diagram, or real integration
  icons. Each card: a verb-object title and one sentence.
- 60 to 80 words per screen outside the UI mock-ups; the UI says the rest.
- One effect at most (a shader ground in the hero, or one 3D object), at most four live WebGL
  canvases on the page, each with a still fallback.
- Radius: sharp for fintech and dev tools, soft by default, rounder for consumer apps.

## Gaming

- The h1 is the game's name plus its genre; the hard fact is the launch date or platform status.
- Key art full-bleed in the hero and in the world sections. No art supplied: the name set large over
  stand-in photographs of its setting, never an abstract effect in place of the world.
- The world and the cast carry the page; platform badges use the real Steam / PlayStation / Xbox /
  Epic marks.

## Tech hardware (drone, robot arm, keyboard)

- Its photographs lead (stand-ins of the same kind if none); a render only on a 3D ask.
- The device whole in the hero and at most two more sections; then use at the bench, parts close up,
  a spec table, a diagram card.
- Never a hero that is only an order form or a drawn SVG of the device.

## The client's own assets

When the brief mentions a trailer, screenshots, CAD renders or a promo video, give each a finished
slot now: a real `<video>` element with a stand-in poster, a screenshot frame, and an HTML comment
naming the file the client must drop in. A slot never looks empty.
