# Unslop for Huawei-style slides

Adapted for presentation decks from **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed CC BY 4.0. This adaptation keeps that credit, and so must any copy of it.

AI-made decks fail in predictable ways. Every slide is three equal cards. Every title says "Unlock", "Empower" or "Revolutionize". Red is spread over everything, icons decorate without meaning anything, numbers have no source, and big empty bands sit under thin content. Unslopping keeps the story and the facts, and makes every size, color, word and visual deliberate. A clean deck that could belong to any company is only the next template. The finished deck should read as one that only this product and this audience could have.

**Where the richness goes:** the frame stays quiet (white, gray panels, ink text, one red accent), and the richness goes into one or two **moments** per slide: an architecture drawn with care, a chart whose single red bar is the point, a hub that shows how the product works.

## Trigger

Run this when the user says **/unslop**, asks to "unslop", "de-AI" or "polish" a deck, and as the last step of every build:

```bash
python scripts/unslop_check.py out.pptx            # any .pptx, including decks not made with this skill
python scripts/unslop_check.py out.pptx --json     # machine-readable findings
```

`build.py` runs the same checks after every build, and `Deck.unslop()` returns them in Python.

## 1. Direction (write it before building)

Write five short lines. Derive them from the product and the audience, never from trends.

- **Product:** what it does and for whom, in one plain sentence.
- **Audience:** who sits in the room, and the one decision the deck asks of them.
- **Character:** two or three concrete words, such as `exact, calm, accountable` or `bold, technical, practical`. Don't use *modern, sleek, innovative, cutting-edge* or *premium*, because they describe every deck.
- **Moments:** the one or two slides that carry the visual richness, such as the solution overview, the hub or a decisive chart. Name them.
- **Signature:** one small detail used consistently, such as section tabs at the top right, a `GA` tag on shipped capabilities, or red only on figures that a source backs. Pick one, not five.

## 2. Region plan (write it before building each dense slide)

Plan each dense slide one region at a time, and finish each region's layout before starting the next. Keep the plan in your working notes or the build script's comments, one line per region, for example:

```
# left: pain points | advantages boxes, then 4 migration cards on a foundation band
# right: 2x2 difficulties panel, bullets of 2-3 lines each
# 左侧：痛点与优势两框，下方四列迁移卡片与底座；右侧：难点与应对 2×2
```

Don't narrate the plan to the user region by region; tell them about the result.

For each region, decide in this order: its content, its container, its width and its rows. Then pick the recipe or pattern. Regions share one grid: a left and right split (7.3 in + 4.2 in), or columns from `columns(n)`.

## 3. The nine passes (in order, across the whole deck)

1. **Spacing.** No dead bands: tall panels spread their rows, and column tiles share one bottom baseline. One rhythm: gaps of 0.12, 0.18 or 0.25 in, and padding of 0.14 to 0.22 in. The same thing gets the same size: cards in a row share height and padding, and rows share height. The space inside a group is smaller than the space between groups. Every block aligns to the grid (`columns`, `rows`). Don't nudge things by eye.
2. **Color.** White background, gray panels, ink `1D1D1A` text, gray `666666` secondary text. **Red `C7000B` is the only accent.** Use it for the key figure, the active state, section headings and the takeaway bar, and keep it under about a quarter of the text on a slide. Don't use hue gradients, glows, colored shadows, neon outlines, or blue, purple or green decoration. Semantic color appears only in charts, and only when it means something.
3. **Icons.** Use one icon family (`assets/icons`), at one size per row. Icons take the gray or red of their text and never carry decorative colors. Drop any icon that adds nothing. Never use emoji.
4. **Copy.**
   - Titles state a claim about this product for this audience. If the product name could be swapped for another and the title still works, rewrite it.
   - No hype: unlock, empower, revolutionize, seamless, supercharge, game-changing, next-gen, cutting-edge, world-class, best-in-class, magic, AI-powered on everything; in Chinese, 颠覆, 革命性, 极致, 无缝, 重新定义, 遥遥领先, and 赋能 / 抓手 / 打通 / 闭环 stacked as filler.
   - No exclamation marks (! or ！). No period at the end of titles, headings, labels or captions (. or 。).
   - Chinese uses full-width punctuation ，：；（）. No typed space between Chinese and Latin words or numbers in running text (the builder removes it; the renderer adds its own spacing). No paragraph ends with a lone 1–2 character line.
   - Every comparison says what it compares to: `+14% vs Q3`, `45 → 18 min`.
   - Claims like *No.1*, *first*, *leading*, *10x* or *best* need a source (in the speaker notes, via `source()`) or come out.
   - No placeholder data (`XX`, `000`, `[X]`, `TBD`, `lorem`). Use real figures or remove the element.
5. **Type.** One Latin font (Arial by default, or Huawei Sans if installed) and 微软雅黑 only. Use at most four or five sizes per slide, all from the scale (24 title · 15 column title · 12–13 heading · 10.5 body · 9 small · 8 source). Bold is for headings and key figures only. No italic emphasis, and no ALL-CAPS tracked labels. Numbers use one format across the deck (`1,200`, `30+`, `99.95%`).
6. **Layout.** Vary the rhythm. Don't put three equal cards on three consecutive slides. Use one main visual per slide, sized to dominate, with secondary information smaller and different in kind (a list, a small table or a KPI strip). Fill the content area with organized content and no dead bands, but never inflate fonts to fill space. Left-align paragraphs, and center only short labels and figures.
7. **Details.** Nested corners: the inner radius is smaller than the outer one. Charts sit on a faint grid with one red series or bar and the rest gray. KPI callouts are a label, a figure and a comparison, with no decorative mini charts. Tags like `GA` or a date are small and used sparingly.
8. **Visuals.** No decorative filler: glowing orbs, holographic brains, robots, abstract blobs or random stock photos. Moments come from the subject itself: the architecture, the process, the data, the product, and real customer logos where permission exists. Cover and divider art comes from the template only.
9. **Motion.** None by default. If a presenter asks for builds, use one simple appear per region, in reading order.

## 4. How much to change

- **Heavy slop** (findings across copy, color, layout and data): run all nine passes.
- **Light slop:** fix only the findings, keep the structure, and suggest bigger ideas in the report.
- **No findings:** say so, suggest at most three exact refinements, and change nothing unless asked.

## 5. Report

List the direction, then two or three lines per pass about what changed, then any claims you removed or need the user to confirm with a source.

## Checklist

- [ ] Direction written: product, audience, character, moments, signature
- [ ] Each dense slide planned region by region before building
- [ ] Spacing from one scale; equal things are equal; everything on the grid
- [ ] White, gray and ink, with one red accent under about a quarter of the text on any slide
- [ ] One icon family, one size per row, no emoji
- [ ] No hype words (EN and 中文), no exclamation marks, no periods on titles or labels
- [ ] Facts checked against current sources; each claim narrowed to what its source supports
- [ ] Every number has a comparison or a source; no placeholder data
- [ ] At most five font sizes per slide; no italic; no tracked caps; one number format
- [ ] No three identical card rows in a row; one main visual per slide; no dead bands and no mostly empty boxes
- [ ] `unslop_check.py` reports no errors
- [ ] **Template test:** swap in another product's name. If the slide still fits, push the copy and the moment harder
