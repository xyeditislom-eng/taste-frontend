# Layout, type and colour

The polished look of the best company sites comes mostly from three dull things done consistently:
section heights, aligned edges, and one type and colour system. Get these right before any effect.

## 1. One section per screen

Measure in "screens": the viewport at desktop 1440x900 and phone 390x844. Scroll to y = k x 900 and
each screenshot ("tile") should show exactly one section, starting with its heading.

- **The hero fills exactly the first screen** (`height: 100svh`), with nothing of the next section
  peeking in at any width. Its h1 is at most three lines; its buttons sit above the fold everywhere.
- **Every other section is one or two screens tall:**
  `section { min-height: calc(var(--h, 1) * 100svh); }` with `--h: 1` or `2`, and plan the content
  so that at the target widths it fits and the section ends up exactly that tall. Use `min-height`,
  not a fixed `height`, and never `overflow: hidden` on a section: on a short laptop (1366x768), at
  200% text zoom or with a longer translation, a fixed height would clip or overlap text, which is
  far worse than a section that grows. Never a third screen by design; never a height set by
  JavaScript; avoid `dvh` (it jumps as the URL bar moves).
- **Content height decides the screens.** With about 708px of usable height per desktop screen:
  under ~360px of content, merge the block into the section above or give it its picture; 360 to 708
  is one screen; 708 to ~1300 does not fit either, so cut to one screen or split into two sections;
  1300 to 1600 is two screens; more than that, split.
- A two-screen section is laid out as two groups (a grid with two rows, each at most one screen), so
  the second tile also looks composed.
- **Top-aligned:** the h2 is the first content, at the same distance below the header in every
  section. Never vertically centre content in an empty screen.
- **Fill:** content should cover at least about 55% of its screen. A lone quote, logo row, stat row
  or FAQ that is too short becomes the last element of the section above, without its own heading.
- **Separate sections by a full-width background change or by space,** never by horizontal rules,
  drop shadows or an inset coloured box pretending to be a background.
- **Close and footer are one section:** the final call to action on top, links and the legal row
  below, together one screen.
- **Tablet (768 and 820 wide, portrait)** needs its own plan: stacked content grows, so check that
  each section still fits one or two screens there, and set `--h: 2` at tablet width where needed.
- No scroll-snap, smooth-scroll libraries or scroll-jacking.

## 2. Equal edges and the grid

- One container (`.wrap`) with the same max-width and side padding everywhere (for example 1200 to
  1280px wide; gutters 24px phone, 48px tablet, 64 to 80px desktop).
- Every block starts and ends on the container's edges or on a grid column line. Nothing hangs out on
  one side; full-bleed images bleed on both sides or not at all.
- A 12-column grid at desktop; splits like 6/6, 5/7, 7/5. Splits stack text first on smaller screens.
- Single column at 390px, full-width buttons, a full-screen menu.
- No horizontal scrolling at any width down to 320px.
- At most two boxes deep: a card and its picture panel, never a card inside a card inside a panel.
- Each card layout (2x2, three cards, bento, split card) appears at most twice per page.

## 3. Type

- **One family, or a display face plus a text face** with fixed jobs. Never three. At most four font
  files. Load from Google Fonts (or self-host) with `font-display: swap`; preload the two most used.
- Avoid the faces that make every page look the same: Inter, Roboto, Open Sans, Lato, Montserrat,
  Poppins, Space Grotesk, Plus Jakarta Sans, and the bare system stack. Pick a pairing that fits the
  trade (an editorial serif for a guesthouse, a crisp grotesque for a dev tool) and vary it between
  projects.
- **Weights:** headlines at 400 on calm kinds and 500 on tech, carried by size and tight tracking
  (about -1% to -4% at 40px and above), not by bold. Text 400 and 500. Avoid 700 and 800.
- **Sizes (desktop / phone):** h1 about 72 / 38, h2 48 / 30, h3 28 / 24, lead and card titles 20 /
  18, body 16 / line height 1.5 to 1.7, small 14, labels 13. Each level at least 1.3x the next on
  desktop. Nothing under 13px. Places use a gentler scale (h1 ~48, h2 ~32).
- Lines at most ~62 characters. Sentence case. Italic only for quotes. Curly quotes. Keep numbers
  with their units (`250&nbsp;W`).
- Highlight with size and contrast, never with marker highlights or coloured bars behind words.
- One size per element type across the page (every card title, every price).
- Every word is live HTML text, never baked into an image; text never shrinks to fit.

## 4. Colour

- The interface is 90 to 95% neutral. Colour comes from the photographs, the product and real logos.
- One near-black ink (often slightly warm, never pure `#000`) for text, hairlines (12 to 15% of the
  ink) and outlines.
- **One accent at most,** taken from the client (logo, shopfront paint, packaging): the primary
  button, links, focus ring, small state marks, one brand-coloured band. Under ~3% of any screen
  otherwise.
- Three background tokens: main, alternate, dark. Dark pages and dark heroes only on tech kinds.
- **No violet or lavender** (roughly hue 270 to 330 in OKLCH) as a colour you chose yourself. If a
  palette you picked lands there, shift toward blue or rose. The client's own brand colour always
  wins: if their logo is purple, use it as the one accent.
- Respect `prefers-color-scheme` only if you build both themes properly; otherwise ship one
  well-made theme rather than an automatic dark mode with broken contrast.
- Text contrast: body text 7:1 against its ground, muted text 4.5:1 minimum (only for labels, dates,
  meta), large text 3:1 minimum. On a place, everything 4.5:1 or more.
- Words on a photograph only in the hero or a closing band on tech, product and service pages, and
  only on a calm dark area at every crop; no gradient scrim over photos. Never on a place.

## 5. Buttons, nav, footer, cards

- One primary button style (filled accent) and one secondary (outline, tonal or text link) for the
  whole page. One radius scale. One link style.
- Nav: one fixed, opaque bar aligned to the container; the main action as its button; a menu button
  with `aria-expanded` on phones.
- Cards: one card style per page. Linked cards lift slightly on hover; unlinked cards do not react.
- FAQ: show answers open; no accordion that animates height.

## 6. Photographs

- Visible from the first paint (never start at opacity 0), sized with `srcset` at no more than 2x
  their displayed width, AVIF/WebP, hero under ~400 KB and others under ~250 KB, with width and
  height set to avoid layout shift.
- No filters, duotones, halftones, grain or glitch on photographs. Show them as they are.
- Never the same photograph twice on a page.
- Alt text says what the photo shows; decorative images use `alt=""`.

## 7. Performance

- Layout shift under 0.1: reserve space for images, fonts and anything that loads late.
- Animate only `transform` and `opacity` (and colours); never height, padding or layout.
- Scripts deferred; no scroll listeners doing layout work; no loader screen or entry gate.
- Calm kinds load no animation library and no WebGL.
- Tech: at most four live WebGL canvases, each with a still image first and a still fallback for
  phones and reduced motion.
