# Motion

A page should feel alive without anything happening "to" the reader. Motion goes in exactly three
places; everything else stands still.

1. **The hero entrance**, once on load.
2. **The hover and press layer** on every interactive element.
3. **One or two moments**, each inside its own section (two only on long pages of eight or more
   sections).

Nothing moves just because the page scrolled, except a moment inside its own section (and, on tech
pages, the one big scroll scene if you use one).

## 1. Hero entrance

- The h1 rises line by line from below a mask (about 700ms per line, lines 80ms apart).
- Then the sub-line, buttons and facts fade up 12px (about 500ms each, 60ms apart), starting while
  the last h1 line is halfway up.
- The hero picture is never hidden: a photograph settles from scale 1.05 to 1 over ~1.1s inside its
  frame; a UI window or object from 0.98 to 1.
- Total about 1.1s, ease-out (for example `cubic-bezier(.22, 1, .36, 1)`), transform and opacity
  only, once per visit.
- Avoid a flash of unstyled words: add a class on `<html>` in the head that hides only the h1 words
  until the script runs, with a short timeout fallback so text never stays hidden if JS fails.

## 2. Hover and press layer

Hover effects apply only under `@media (hover: hover) and (pointer: fine)`; keyboard focus shows the
same state. Nothing resizes or pushes its neighbours. No rotate, skew, glow, shine sweeps or tilt.

| Element | Behaviour | Timing |
|---|---|---|
| Button | fill darkens ~14% toward the ink and the button lifts 1px; on press it sinks 1px and scales to ~0.985 | ~150ms in, 120ms out |
| Arrow icon in a button | moves 3px right and settles back | 150ms |
| Text link | a 1px underline draws left to right | 150ms |
| Nav word | darkens, underline draws 4px below; dropdown opens after ~150ms of hover intent with a 6px drop and fade | 200ms / 120ms |
| Linked card | lifts 2px, border darkens one step, optional soft shadow only while hovered | 180ms in, 120ms out |
| Photo in a linked card | scales 1.02 to 1.03 inside its frame (`overflow: hidden`); never dims or gets an overlay | 600ms in, 400ms out |
| Unlinked card | nothing | |
| Focus | 2px ring in the accent colour, 2px offset, no transition | none |
| Form field focus | accent border plus a 3px soft ring | 140ms |
| Tabs (software only, click only) | one indicator slides to the clicked tab; panels share a fixed height | 240ms |

## 3. Moments

A moment is one deliberate animated idea in its own section, chosen to fit the content rather than
for show. Choose different ones across projects.

- **Calm kinds (place, product, service): photo-led or type-led.** Examples: a pinned sequence of
  photographs that advances chapter by chapter as you scroll through the section; a large word or
  the district name whose letters fill in as you scroll through; a photo that "develops" from muted
  to full colour once; a menu or price list whose rows set in one after another, once.
- **Tech kinds:** additionally a counter that rolls once, UI fragments that loop a 2.5 to 4 second
  story (a diff being accepted, an invoice being paid) and restart on hover, a pulse moving along a
  diagram's lines, one shader ground or one 3D object.
- **Rules for every moment:** the text is in the HTML in its final place, readable without the
  animation; scroll-driven moments are scrubbed to the scroll position within their section, never
  triggered randomly; no bounce, overshoot or blinking; one pointer-following effect per page at most;
  anything still moving after 5 seconds gets a visible pause button.
- One counting-number animation per page at most.

## 4. Reduced motion, no JavaScript, phones

- Under `prefers-reduced-motion: reduce`: no movement. Colours may still change, menus may fade,
  presses show as a deeper tone. Loops and moments show their final frame; counters show their final
  number; nothing stays hidden.
- Without JavaScript, every word and picture is visible.
- On phones: no hover states; heavy canvases become stills; card loops hold their final picture. The
  hero entrance and lightweight moments still run.

## 5. Never

- Cards, rows or sections fading or sliding in as they enter the viewport.
- Parallax on text, scroll-jacking, scroll-snap, smooth-scroll libraries.
- Carousels, auto-rotating tabs or sliders in the hero, loaders, entry gates.
- Animating height, max-height or padding (accordion style).
- Random blinking, typing effects that hide the headline, marquee of client logos you invented.
