# Final checklist

Check the served page (over http, not `file://`) in a real browser at 1440x900, 1024x768, 768x1024,
390x844, and scan 320 wide for overflow. Screenshot each width; for the one-section-per-screen check,
take viewport screenshots at scroll positions 0, 1x, 2x... the viewport height.

Useful browser-console checks:

```js
// sections that are not exactly 1 or 2 screens tall
[...document.querySelectorAll('main > section, footer')].map(s => [s.id || s.className, (s.offsetHeight / innerHeight).toFixed(2)])
// horizontal overflow
document.documentElement.scrollWidth > innerWidth
// elements sticking out past the viewport
[...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 || r.left < -1 }).slice(0, 10)
// tap targets under 44px (outside running text)
[...document.querySelectorAll('a, button, input, select')].filter(e => { const r = e.getBoundingClientRect(); return r.height && r.height < 44 && !e.closest('p') }).map(e => e.outerHTML.slice(0, 80))
```

## First screen
- [ ] Says what is sold and for whom or where, with one hard fact (number, place, price, date).
- [ ] The hero alone fills the screen at every width; its main button is visible without scrolling.
- [ ] The hero picture is the real thing (product, place, UI), not a colour field or mood.

## Sections
- [ ] Every section is 1 or 2 screens tall; its h2 is first and top-aligned.
- [ ] No tile shows the heading or picture of the neighbouring section.
- [ ] Nothing sparse: no section half empty, no lonely strip sections.
- [ ] No two sections built the same way around the same picture; card layouts used at most twice.

## Edges and responsiveness
- [ ] All blocks align to the container edges or grid columns; equal left and right margins.
- [ ] No horizontal scroll down to 320px; nothing overlaps anything else or hides under fixed bars.
- [ ] Splits stack text first; one column at 390; full-width buttons on phones; a full-screen menu.
- [ ] Every tap target outside running text is at least 44px tall.

## Visuals
- [ ] Every image, UI mock and visual actually renders at every width (no empty frames).
- [ ] No captions under pictures; photo credits in one footer line.
- [ ] No photo appears twice; stand-in photos are listed for the report.
- [ ] Real icons in their real colours; no drawn imitation of a real logo.
- [ ] Calm kinds: no shader, 3D, dark theme, grain or gradient grounds.

## Motion
- [ ] Hero enters once on load; every link, button and linked card answers hover and press.
- [ ] One or two moments, each inside its own section; nothing else moves on scroll.
- [ ] Anything moving longer than 5s has a pause button.
- [ ] With reduced motion, everything is still and nothing is hidden.

## Copy and content
- [ ] `scripts/copy_check.py` shows no FAIL; each WARN fixed or justified.
- [ ] Headings name things; buttons are verb + object; at most two hero buttons.
- [ ] Main action worded identically everywhere; one wording per fact.
- [ ] No invented proof, no placeholders, no `href="#"`, no lorem ipsum.
- [ ] Assumed facts carry `data-assumed`; contacts follow the copy rules (no invented house numbers,
      phones or company IDs).
- [ ] Rival test passed: a competitor's name in the h1 would make the page false.

## System
- [ ] One primary and one secondary button style; one card style; one radius scale; one link style.
- [ ] One type scale with at most two families, fonts actually loaded.
- [ ] Contrast: body 7:1, muted 4.5:1, large text 3:1.
- [ ] No violet/lavender accent.

## Accessibility and head
- [ ] `lang` on `<html>`; title, meta description, Open Graph tags, favicon, theme-color.
- [ ] Skip link is the first Tab stop; focus ring visible and never hidden under the header.
- [ ] Every control has an accessible name; every field a visible label; headings in order.
- [ ] Menu button reports its state with `aria-expanded`; no `tabindex` above 0.
- [ ] Forms show errors under their fields and success only after a real send.

## Speed
- [ ] Hero image under ~400 KB, others under ~250 KB, modern formats, `srcset`.
- [ ] At most four font files; layout shift under 0.1; no loader.

## Your eyes
- [ ] Next to a top company site, it reads as a professional business page: nothing tilted,
      staggered, cut off or overlapping, and it clearly belongs to this client.
