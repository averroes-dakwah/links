# Unslop + antislop audit: Averroes linktree

Run 2026-12-04, antislop mode DURING (user's choice this session). Page judged from screenshots at
390 px and 1440 px (tools/shot-*.png, version with the Córdoba background and "3D" effects).
Method from unslop by Damir Sokolovsky (@heydamir), CC BY 4.0, and antislop core + antislop-ui.

## Verdict: HEAVY SLOP, full redesign

The Córdoba drawing is the one real idea here. Everything around it shouts: every surface is
lifted, every icon is glossy, the logo floats, the background moves.

## Findings (sign, where, rule)

### Surfaces and color
1. Every card, coin and button carries a 6-step slab shadow plus a drop shadow, so the whole
   page floats (`--slab` on .link, .coin, .share). R-12, unslop "everything elevated".
2. Glossy app-icon tiles: inset highlight, gradient sheen, coloured bottom edge (.ico::after). R-13.
3. Title "AVERROES." with a 3-step red extrusion text-shadow (h1). R-01, unslop "gradient/3D text".
4. Radial paper-coloured glow behind the header (header::before). unslop "radial wash behind content".
5. Noise texture overlaid on every card (.link::before). unslop "do not swap in grain/noise".
6. Palette: cream, sepia, rubric red, terracotta, WhatsApp green card, gold, plus six brand-logo
   colours at once. R-29 (2-3 cores + 1 accent).

### Type
7. Section labels are uppercase Anton with 1.8 px tracking on rotated "masking tape" (h2 span). R-06.
8. Badge "GRATIS": red uppercase pill with a coloured bottom edge. R-09.
9. Inter chosen by default, no reason written. R-06.

### Icons
10. Brand logos each in their own colour (WA green, IG gradient, YT red, TikTok cyan/red offset),
    plus a second copy of the same five logos as coloured coins under the title. unslop "icons
    take the text role colour". The coin row duplicates the list below. C-3.

### Copy
11. Tagline lines end with periods. unslop "short strings without trailing period".
12. "30 klip pendek" for Averroes Tube is wrong: the live site has 37. R-17, R-36.
13. Footer credit "Latar: Cordoba, kota Ibnu Rusyd" sits as a pill at the end, far from the
    picture it explains.

### Layout
14. Every link is an identical heavy card with the same 76 px slab, only the WA card is green.
    Nothing says which action matters most. R-14, Liveliness "one focal point".
15. Fixed full-viewport background with three layers behind the cards: the drawing is mostly
    hidden behind the cards and only shows as noise in the gaps. unslop "one visual where it helps".

### Motion
16. Logo tile floats and rotates in a 7 s infinite loop (@keyframes float). unslop pass 9, R-19.
17. Scroll and pointer parallax on three background layers, plus device-tilt parallax. unslop pass 9.
18. Cards tilt up to 9 degrees toward the pointer and lift 3 px. unslop "moves more than a few px".

### Details
19. Radii: 26, 16, 13, 99 (coins, pills, share) with no nesting logic. R-11.
20. Dashed "pencil" rules after every section label. R-07 (pattern without purpose).

## Direction

- **Product.** One page that gathers every door into Averroes, the WhatsApp group, the social
  accounts, the Ngulik AI Agent videos and the free Belajar Claude class, for Indonesian Muslims
  learning AI with ustadz alongside.
- **Character.** Teduh, cermat, akrab (calm, careful, close).
- **World.** The library of Córdoba: a manuscript page, cream paper, brown-black ink, headings
  rubricated in red, under the red and white arches of the Mezquita.
- **Moment.** The pencil drawing of the Mezquita arches, once, as the head of the page, edge to
  edge, blending into the paper. Nothing else carries colour or texture.
- **Signature.** Rubrication: section names written in red ink, the same red as the dot in the
  "A." mark. Used for the section names and the dot, nowhere else.

Design Read: link-in-bio page for Indonesian Muslim AI learners, manuscript-page language
(paper, ink, red rubrics), dial ENERGY 1 / RHYTHM 1 / MOTION 1.
