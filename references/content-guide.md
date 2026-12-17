# Content arrangement: how a Huawei-style deck tells a story

## Deck skeleton

1. **Cover** (`cover`): title of up to 2 lines plus a one-line subtitle (event, audience, date).
2. **Agenda** (`contents-3col`, or `blank` + `agenda()`): decks in this style are usually organized in 3 parts. Repeat the agenda at each part change with the matching part active (`contents-3col` for part 1, `contents-3col-alt` for part 3, or `agenda(items, active=n)`).
3. For each part:
   - **Divider** (`divider`, or `divider-tech` for technology parts).
   - Content slides, each with one message.
4. **Closing** (`closing`): the master provides "Thank you.", the mission line, the copyright and the logo.

Typical lengths: 8–12 slides for a briefing, 20–40 for an overview. Each slide takes about 1.5–2 minutes when presented.

**Single slides and short sets** (一页纸, a 专项 page for a review meeting, one slide to drop into someone else's deck): build only the content slides on `blank`, with no cover, contents or closing unless asked. Such a slide carries more than a deck slide (often 150–280 words or 字), so it leans on `solution_overview`, `matrix` and tables, and every region still sits in a container.

## The title is the message

Titles are full statements, often written as **"Topic: what it means"**:

- "Stable Operations with Revenue Meeting Expectations"
- "Cloud Is the Optimal Choice for Enterprise AI Implementation and the Ultimate Platform for Boosting AI Productivity"
- "Retail: Accelerating DeFacto's Global Growth Through Application Modernization"

Rules: Title Case, no final period, at most 2 lines (about 90 characters per line at 24 pt). Lead with the claim, and let the slide body prove it.

**Chinese titles** follow the same idea: `专项名：结论` or `主题：结论`, with the topic as a red bold lead-in (`s.title("沿着三条路径突破…", prefix="智算专项")`). No Title Case, no final `。`, at most 2 lines (about 36 汉字 per line at 24 pt). Examples:

- **迁移上云专项：**依托本地主权云，助力客户平稳、合规、成本可控地迁移上云
- **智算专项：**沿着三条路径突破，探索算力与 Tokens 高价值消耗场景
- **零售：**以应用现代化加速 DeFacto 全球增长

## Matching content to a pattern or recipe

Recipes (on `blank`) take any item count and can't collide. Patterns are the 60 slides of the library (see `assets/library/patterns.md` and the thumbnails); use one when your content has the same shape. A slide of another deck on the same template can be borrowed with `add_external`.

| Your content looks like… | Recipe on `blank` |
|---|---|
| Solution architecture + why it wins | `solution_overview` |
| 2–4 products, scenarios or options compared on the same dimensions (场景 / 目标客户 / 路径 / 竞争力) | `matrix` |
| Projects or customers with several attributes each | `table` |
| 3–5 headline numbers | `kpis` |
| 2–4 parallel points (problems, benefits, options) | `cards` |
| A process or method in steps | `process` |
| Roadmap / dated milestones | `timeline` |
| Maturity levels, evolution toward a goal | `staircase` |
| Before vs after, old vs new | `compare` |
| One platform at the centre of many capabilities | `hub_spoke` |
| One platform serving industries or scenarios | `semicircle` |
| Vision → audiences → domains (portfolio map) | `arc_columns` |
| Strategy: mission, pillars, foundations | `strategy_house` |
| Layered technical stack | `layers` |
| Global footprint by region | `world_map` |
| Feature list with explanations | `features` |
| Problem → solution → value | `cards` (3) or `solution_overview` |
| Metrics / comparison data | `table`, `chart` |
| A customer story | `cards` + `kpis` |
| An agenda or contents | `agenda` (with `active=` at each part change) |
| A status review, delivery log, issue list or evidence comparison | `d.review` (a measured table on its own slides; see `dense-review.md`) |

A pattern with the same shape can replace a recipe. When a pattern has more slots than you have content, delete the surplus with its `unit_N` name; if that leaves a hole, switch to the recipe. Never leave placeholder text.

## Density: compact, organized, never loose

Slides in this style are dense but orderly. The default `compact` density gives:
- **Body text 10.5 pt, small text 9 pt, headings 12–13 pt bold red, column titles 15 pt.** Nothing below 8 pt.
- **Tight spacing:** 0.12–0.18 in gaps, 0.14 in padding, and content-sized cards that are top-aligned and never stretched.
- **Every block in a container:** panels, outlined boxes with titles on the border, capability columns, and a foundation band.
- **A full slide.** Fill the content area by stacking recipes, using each one's returned bottom `y` (`y = s.cards(...); y = s.kpis(..., y=y + 0.2)`). If a slide has a big empty area, add content or a recipe, or merge the slide with the next. Don't enlarge fonts to fill space.
- Switch with `set_density("comfortable")` only for keynote-style decks.

## Composing on `blank` (the default for new content)

Build the slide in rows, inside x 0.80–12.53 and y 1.45–6.70:

- **3 equal cards**: x = 0.80 + i × 4.01, w 3.71, y 1.55, h 4.3–4.6. Inside each card: icon circle (0.9) → red heading → big stat → 2–3 bullets.
- **Diagram + explanation**: left panel w 7.2 (diagram, chart or table), right column x 8.3 w 4.2 with 3 red headings, each followed by 1–3 lines.
- **KPI strip**: 3–5 `stat`s in one row at y ≈ 5.3, optionally on a `band`.
- **Key message**: one `key_message` at y 6.18, only when the slide has a single takeaway.
- **Source**: `source()` whenever numbers are shown. It goes into the speaker notes, not onto the slide (`on_slide=True` only if a source line must be visible).

Density: aim for 60–140 words per content slide in a deck, up to about 280 words or 字 on a single summary slide. Every block is short: headings of 2–5 words (2–8 字), bullets of 6–15 words (8–24 字).

## Fact check (before writing)

Slides get forwarded and quoted, so a claim that was true last year or true only for one segment hurts more than a missing one. Before building:

- **Look up anything about the present**: a product's availability in the customer's country or on a partner cloud, a competitor's local offering (for example a hyperscaler region that opened recently), prices, policies, customer and partner names.
- **Narrow each claim to its source**: if the source says "no egress fees for government agencies", the slide says that, not "no egress fees".
- **Prefer what you can show**: a source in the notes of every slide with figures; vendor performance figures marked as the vendor's own.
- **Mark drafts as drafts**: customer situations, project status and plans you inferred are suggestions. Say so in the notes or a footnote (`项目信息以实际为准` / `Project details to be confirmed`) and in your reply.
- **Watch sensitive topics** for the audience: government, regulators and export-controlled technology need neutral, sourced wording.

## Writing style

- Put numbers first, with the red highlight: "[[**60 ms**]] latency across China".
- Use parallel phrasing across cards (all noun phrases or all verb phrases).
- Use the deck's terms: "full-stack", "end-to-end (E2E)", "all-scenario", "AI-native", "cloud-native", "intelligent", "ecosystem", "partners".
- English slides use American spelling.
- Chinese slides: short noun or verb phrases, not full sentences; parallel structure across columns (所有卡片都用「动词 + 宾语」或都用名词短语); keyword lead-ins `关键词：说明`; full-width punctuation `，：；（）`; no extra spaces between Chinese and Latin words or numbers in running text (the builder tightens `ABC 主权云` to `ABC主权云`); in labels, a space marks where the label may break.
- Avoid filler in both languages: unlock / empower / seamless; 赋能、抓手、打通、闭环 stacked in one line; 颠覆、极致、无缝、重新定义. Say what the thing does.
- Bilingual decks: keep product and customer names as their owners write them; don't mix languages inside one bullet unless it is a name.
- Put speaker detail in notes (`notes`), not on the slide.

## Final QA checklist

1. `build.py` prints no leftover sample text, no "does not fit" and no spacing (`void`, `fill`, `space`) warnings.
2. Render with `render.py` and look at every slide: no overflow past boxes, no text over icons, titles at the same position, red used sparingly.
3. Numbers have sources, and units stay on the same line as their numbers.
4. Agenda column headers match the divider titles exactly.
