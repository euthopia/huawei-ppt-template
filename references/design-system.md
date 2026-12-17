# Design system

A Huawei-inspired corporate style: white canvas, gray containers, one red accent, dense but orderly content. 16:9, 13.333 × 7.5 in. Everything here is what `assets/template.pptx` and `scripts/hwppt.py` implement.

## Canvas and grid

| Zone | Position (inches) | Notes |
|---|---|---|
| Title | x 0.80, y 0.40, w 11.73; 1 line ≈ 0.47, 2 lines ≈ 0.9 | Top-left, 24 pt, no text-box padding |
| Section tabs (optional) | top-right, y ≈ 0.12, about 0.78 in per tab | Small gray breadcrumb boxes; the active tab is darker |
| Content area | x 0.80 → 12.53 (w 11.73), y 1.45 → 6.70 | Keep every element inside it |
| Source / note line | y ≈ 6.62–6.85, 8 pt gray | Above the footer |
| Footer (master) | page number x 0.80 y 7.00 · classification label x 1.20 y 6.98 · optional logo bottom-right (`set_logo`) | Never redraw them. They come from the master. |

Column grids: 2 columns (5.7 + 0.33 gap), 3 columns (3.71 + 0.3 gap), 4 columns (2.71 + 0.3 gap), and an asymmetric split (7.3 diagram + 4.1 text).

## Color

| Token | Hex | Use |
|---|---|---|
| Accent red | `C7000B` | Key numbers, sub-headings, highlighted words, the active state, divider rules, the key-message strip |
| Bright red (accent4) | `E9002F` | Rare. Brighter accents inside diagrams only |
| Ink | `1D1D1A` | Titles and body text (not pure black) |
| Gray text | `666666` / `6E6E6E` | Captions, labels, secondary text |
| Line gray | `DDDDDD` | Card tints (as transparency gradients), rules, table lines |
| Soft gray | `F2F2F2` | Table headers, inactive pills |
| White | `FFFFFF` | Background, tiles, icon circles |

About 85% of a slide is white and gray. Red covers less than 10% and marks only what the audience must remember. Green, blue and yellow appear only in third-party logos and charts.

## Typography

- Fonts: **Arial** for Latin text by default and **微软雅黑 (Microsoft YaHei)** for Chinese. `Deck(font="Huawei Sans")` swaps the Latin font everywhere (theme, masters, slides) when it is installed on every presenting PC.

| Element | pt | Style |
|---|---|---|
| Cover title | 32 | bold, ink, centered |
| Divider title | 48 | regular, ink, short red rule below |
| Slide title | 24 | regular, ink, max 2 lines, written as a message ("X: Y") |
| Sub-heading / panel title | 12–15 | bold, red, or ink bold on a gray tab |
| Big number (KPI) | 22–28 | bold red |
| Body | 10.5 | ink |
| Small / dense labels | 9 | ink or gray |
| Source | 8 | gray |

Hierarchy comes from red, bold and size contrast, not from big type. Nothing goes below 8 pt except the 6 pt section tabs. 9 pt is the smallest comfortable Chinese size.

## Signature components (all in `hwppt.py`)

1. **Soft gray panel (`card(style="gray")`, `panel`)**: rounded rectangle with a `DDDDDD` gradient, white edge and faint shadow. The main container on almost every content slide.
2. **White tile (`card(style="white")`)**: white rounded rectangle with a soft shadow, for items placed on gray panels.
3. **Icon in a white circle (`icon(circle=True)`)**: a line icon (gray or red) inside a white shadowed circle.
4. **Red heading + big red number + gray caption (`heading`, `stat`, `kpis`)**.
5. **Plinth / band (`band`)**: a faded gray band under rows of items, like a stage.
6. **Gradient chevrons (`arrow`, `process`)**: light to darker gray, the last step red.
7. **Red key-message strip (`key_message`)**: one per slide at most.
8. **Pills (`pill`)**: rounded tags; the active one is red.
9. **Tables (`table`)**: soft gray header, hairline rules, no vertical lines, key values in red.
10. **Charts (`chart`)**: native and editable; gray bars with the focus value in red, data labels on, hidden value axis.
11. **Section tabs (`section_tabs`)**: breadcrumb tabs at the top right showing the current chapter.

## Imagery

- Covers and dividers use calm, bright, mostly gray art with one small red accent (ridgelines and sun, concentric rings, a dotted sphere with red nodes). Use the bundled patterns, or your own art through a private library.
- Product photos sit inside rounded rectangles or on plinths. Customer logos sit in a white strip with gray captions, and only with permission.

## Don't

- Don't use dark or colored backgrounds for content slides. Content is always on white.
- Don't add new fonts, gradients in other hues, emoji, clip art or drop caps.
- Don't redraw the footer, logo or page number, and don't move the title.
- Don't center body paragraphs or table text. Center only headings, numbers and short labels inside cards.
- Don't let red take over a slide.
