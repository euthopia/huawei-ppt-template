# Text slots of every pattern

Fill slots by **name** (`s.set("heading_1", ...)`). `max` is the character limit for that box at its font size; build warns past it. `units` are groups you can delete in one call (`s.delete("unit_2")`) when you have fewer items.


## 01 cover — Cover

Deck title on the mountain-and-clouds photo, Huawei logo top-left.  
Use when: Always slide 1. Title max ~70 chars (2 lines), subtitle one line.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 01)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 92 | 32 | 1.11,1.43,11.11,1.13 | Presentation Title: State the Main Message in One or Two Lin |
| subheading_1 | 47 | 20 | 3.09,2.74,7.14,0.54 | Text Item Label Point |

## 02 divider — Section divider (clouds)

Large section name on soft cloud photo with a short red underline.  
Use when: Start of each major section. 1-4 words.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 02)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 34 | 48 | 0.96,2.97,6.46,0.81 | Section Name |

## 03 divider-tech — Section divider (AI cloud visual)

Section name left, glowing 3D cloud visual right.  
Use when: Alternative divider for AI/technology sections. 1-4 words.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 03)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 38 | 48 | 0.59,2.97,6.93,0.81 | Section Name |

## 04 contents-3col — Contents (3 columns, first active)

Agenda: 3 icon headers over gray grid cards listing sub-topics; the active column has red text.  
Use when: Agenda for a 3-part deck. Each column: header (2 lines) + 4-12 short items.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 04)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Contents |
| heading_1 | 46 | 14 | 1.36,2.97,2.39,0.47 | Value detail example content |
| subheading_1 | 46 | 14 | 5.47,2.97,2.39,0.47 | Text item label point |
| subheading_2 | 58 | 14 | 9.23,2.97,3.11,0.47 | Feature module  / summary sample option |
| label_1 | 110 | 11 | 0.98,3.78,1.52,1.2 | Topic Text |
| label_2 | 110 | 11 | 2.59,3.78,1.52,1.2 | Item label point  / Value (Detail) |
| label_3 | 150 | 11 | 5.1,3.78,3.13,0.77 | Feature module summary sample |
| label_4 | 55 | 11 | 9.23,3.78,1.52,0.57 | Option |
| label_5 | 55 | 11 | 10.84,3.78,1.52,0.57 | Topic |
| label_6 | 73 | 11 | 5.1,4.63,1.52,0.77 | Sample Option Topic |
| label_7 | 73 | 11 | 6.71,4.63,1.52,0.77 | Text Item  / Label |
| label_8 | 55 | 11 | 9.23,4.42,1.52,0.57 | Text |
| label_9 | 55 | 11 | 10.84,4.42,1.52,0.57 | Item |
| label_10 | 110 | 11 | 0.98,5.06,1.52,1.2 | Example content |
| label_11 | 110 | 11 | 2.59,5.06,1.52,1.2 | Feature module summary |
| label_12 | 55 | 11 | 9.23,5.05,1.52,0.57 | Label |
| label_13 | 55 | 11 | 10.84,5.05,1.52,0.57 | Point |
| label_14 | 73 | 11 | 5.1,5.49,1.52,0.77 | Point Value  / Detail Example |
| label_15 | 73 | 11 | 6.71,5.49,1.52,0.77 | Content |
| label_16 | 18 | 11 | 9.22,5.37,1.52,0.36 | Content |
| label_17 | 18 | 11 | 10.83,5.37,1.52,0.36 | Feature |
| label_18 | 18 | 11 | 9.22,5.77,1.52,0.36 | Module & Summary |
| label_19 | 55 | 11 | 9.23,5.69,1.52,0.57 | Value |
| label_20 | 18 | 11 | 10.83,5.77,1.52,0.36 | Sample |
| label_21 | 55 | 11 | 10.84,5.69,1.52,0.57 | Detail XX |
| label_22 | 37 | 11 | 9.22,6.17,3.13,0.36 | Option Topic |

Units: `unit_1` = label_4, label_5, label_8, label_9, label_12, label_13…

## 05 blank — Title only (free canvas)

Clean content slide: standard title, footer, logo, page number. Draw components on it.  
Use when: Any content that no pattern fits. Build with card/stat/icon/bullets/table/chart helpers.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 05)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |

## 06 company-hero-stats — Hero photo + 4 icon KPIs

Wide photo with an overlay statement, then 4 icon circles each with a big red number and caption.  
Use when: Company/org overview, 'at a glance'. Exactly 4 KPIs (number <=8 chars, caption <=40 chars).  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 06)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 18 | 18 | 1.28,1.61,2.49,0.3 | Item label point |
| subheading_2 | 104 | 16 | 1.28,2.18,5.39,0.57 | Item label point value detail, example content feature modul |
| kpi_1 | 13 | 20 | 1.59,5.85,1.01,0.54 | 000,000 / text |
| kpi_2 | 53 | 20 | 4.15,5.85,1.98,0.54 | 00.0% / value detail example content Feature&Module |
| kpi_3 | 47 | 20 | 6.69,5.85,3.0,0.54 | 00.0% / summary sample option Topic text item |
| kpi_4 | 24 | 20 | 10.44,5.85,1.6,0.54 | 000+ / label point value |

## 07 arc-groups-columns — Arc vision + 3 groups + 6 columns

Curved vision line over 3 red-icon customer groups, then 6 product columns with red bottom captions.  
Use when: Portfolio / business map: one vision line, 3 audiences, 6 domains x 3-6 items.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 07)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 463 | 18 | 1.47,1.56,10.39,2.02 | Text item label point value, detail example content feature  |
| subheading_2 | 11 | 18 | 3.04,2.67,1.64,0.4 | Sample |
| subheading_3 | 8 | 18 | 6.33,2.67,1.21,0.4 | Option |
| subheading_4 | 11 | 18 | 8.85,2.66,1.64,0.4 | Topic |
| subheading_5 | 11 | 14 | 4.1,3.33,1.18,0.24 | Module |
| subheading_6 | 7 | 14 | 8.09,3.33,0.82,0.24 | Summary |
| subheading_7 | 9 | 14 | 1.45,4.04,0.98,0.24 | Summary |
| subheading_8 | 38 | 14 | 3.17,4.04,2.06,0.47 | Sample Option Topic |
| subheading_9 | 14 | 14 | 5.45,4.04,1.56,0.24 | Module |
| subheading_10 | 12 | 14 | 7.06,4.04,1.38,0.24 | Topic |
| subheading_11 | 7 | 14 | 8.89,4.04,0.78,0.24 | Item |
| subheading_12 | 15 | 14 | 10.43,4.04,1.65,0.24 | Topic Text |
| body_1 | 173 | 10 | 1.02,4.57,1.85,1.23 | Item / Label / Point value detail / Example / Content featur |
| body_2 | 193 | 10 | 3.17,4.57,2.06,1.23 | Sample option / Topic text item / Label point value detail / |
| body_3 | 92 | 10 | 5.54,4.57,1.39,0.98 | Text item / Label point / Value detail / Example content fea |
| label_1 | 23 | 10 | 7.35,4.57,0.82,0.47 | Summary / Sample option |
| body_4 | 198 | 10 | 8.32,4.44,1.87,1.4 | Text  / Item & XX  / Pointvalue  / Detail / Example Content  |
| body_5 | 156 | 10 | 10.13,4.57,2.34,0.98 | Text XX & Label XX / Value Detail Example / Content / Featur |
| label_2 | 33 | 11 | 1.76,5.97,2.76,0.19 | Item label point value |
| label_3 | 24 | 11 | 5.26,5.92,2.1,0.29 | Detail example |
| label_4 | 66 | 11 | 7.24,5.91,2.75,0.47 | Content feature, module, summary, sample option |
| label_5 | 15 | 11 | 10.61,5.91,1.29,0.29 | Topic text |
| heading_1 | 16 | 14 | 5.77,6.41,1.8,0.31 | + Text |

## 08 chart-icon-rows — Chart + 5 icon highlight rows

Left: bar/line chart with headline numbers. Right: 5 rows of icon + 2 bullets with red numbers.  
Use when: Results or annual performance: one trend + 5 business highlights.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 08)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 69 | 16 | 0.82,1.24,4.16,0.59 | Module summary sample option topic |
| subheading_2 | 159 | 11 | 7.07,1.52,5.67,0.47 | Text item label point 0Value detail example content 00 featu |
| note_1 | 22 | 8 | 0.83,1.94,0.96,0.13 | Example: Content XX$ |
| number_1 | 6 | 14 | 1.29,2.12,0.71,0.34 | 000.0 |
| number_2 | 7 | 11 | 3.88,2.23,0.66,0.29 | 00.0% |
| number_3 | 5 | 16 | 4.43,2.19,0.76,0.37 | 000.0 |
| number_4 | 6 | 11 | 0.71,2.29,0.53,0.29 | 00% |
| subheading_3 | 136 | 11 | 7.07,2.53,5.61,0.5 | Content feature Module 0 summary sample option: 00 topic+ /  |
| number_5 | 4 | 11 | 1.41,2.82,0.44,0.29 | 0% |
| number_6 | 6 | 11 | 2.62,2.77,0.57,0.29 | 0.0% |
| number_7 | 6 | 11 | 3.28,2.62,0.57,0.29 | 0.0% |
| number_8 | 6 | 11 | 4.32,3.12,0.55,0.29 | 0.0% |
| heading_1 | 190 | 12 | 7.07,3.66,5.67,0.65 | 00 Value detail 000 example content (Feature); XX Summary Sa |
| number_9 | 6 | 11 | 2.0,3.97,0.59,0.29 | -00% |
| number_10 | 6 | 9 | 0.7,4.8,0.48,0.25 | 0000 |
| number_11 | 6 | 9 | 1.35,4.8,0.48,0.25 | 0000 |
| number_12 | 6 | 9 | 2.01,4.8,0.48,0.25 | 0000 |
| number_13 | 6 | 9 | 2.67,4.8,0.48,0.25 | 0000 |
| number_14 | 6 | 9 | 3.33,4.8,0.48,0.25 | 0000 |
| number_15 | 6 | 9 | 3.99,4.8,0.48,0.25 | 0000 |
| number_16 | 10 | 9 | 4.51,4.8,0.69,0.25 | 0000 |
| subheading_4 | 272 | 11 | 7.07,4.71,5.61,0.74 | Summary sample option 0 topic+ text item label point (value  |
| note_2 | 9 | 8 | 0.98,5.07,0.56,0.15 | Topic |
| label_1 | 15 | 9 | 2.03,5.07,1.06,0.15 | Text item |
| note_3 | 33 | 8 | 2.84,5.06,1.96,0.15 | Label: Point Value Detail 0000 |
| heading_2 | 16 | 24 | 0.9,5.55,2.15,0.61 | XX$000 feature+ |
| number_17 | 7 | 24 | 3.45,5.55,1.34,0.71 | 000+ |
| heading_3 | 125 | 12 | 7.07,5.74,5.61,0.5 | 0.0 item+ label point value detail XX XX / Feature module 00 |
| label_2 | 42 | 9 | 0.97,6.05,2.06,0.19 | point value detail 0000 (Example +0.0%) |
| label_3 | 30 | 9 | 3.38,6.0,1.44,0.29 | module summary sample option |
| body_1 | 99 | 9 | 0.69,6.54,4.17,0.15 | Text: Item label point value detail example content 0000 fea |

## 09 kpi-chart-sidestats — 3 KPIs + chart + 3 side stats

Three red KPI figures over a column chart; right column of three big-number statements.  
Use when: Investment/financial story: headline numbers + 10-year trend + rankings.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 09)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| kpi_1 | 51 | 19.99 | 1.36,1.19,1.7,0.81 | XX$00.0 point / Value&Detail example / content 0000 |
| kpi_2 | 47 | 19.99 | 3.66,1.19,1.63,0.81 | 00.0% / feature % module summary  / sample 0000 |
| subheading_1 | 77 | 19.99 | 5.9,1.15,1.96,0.88 | XX$000.0 content / feature Module&Summary sample  / option t |
| number_1 | 8 | 23.99 | 10.55,1.88,0.96,0.4 | Module 0 |
| subheading_2 | 58 | 13.99 | 9.68,2.43,2.69,0.47 | Summary&Sample option topic text (item 0 label point) |
| subheading_3 | 121 | 13.99 | 1.3,2.78,6.35,0.47 | Value&Detail example content feature module summary sample   |
| number_2 | 8 | 23.99 | 10.32,3.4,1.41,0.4 | 000,000+ |
| note_1 | 18 | 8 | 1.76,3.48,0.93,0.13 | Option&Topic text |
| note_2 | 19 | 8 | 3.04,3.48,1.16,0.13 | item % label point |
| subheading_4 | 71 | 13.99 | 9.8,3.95,2.46,0.47 | value detail example / (content feature module summary sampl |
| number_3 | 4 | 23.99 | 10.59,4.95,0.88,0.4 | 000+ |
| subheading_5 | 59 | 13.99 | 9.76,5.46,2.54,0.47 | option topic text / (item label point value detail 0000) |
| body_1 | 75 | 9 | 3.75,6.4,4.17,0.15 | Text: 0000 Item Label point Value Detail & Example Content., |

Units: `unit_1` = kpi_1, kpi_2, subheading_1

## 10 staircase-levels — Staircase of levels over time

Rising steps L1-L5 with year callouts on top and a red goal at the peak.  
Use when: Maturity model, capability levels, evolution toward a target. 5 steps.  
Picture: `assets/library/thumbs/patterns-1.jpg` (tile 10)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 136 | 24 | 0.8,0.57,12.17,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 29 | 16 | 0.65,1.2,0.5,2.16 | Text item |
| heading_1 | 17 | 16 | 10.77,1.34,2.09,0.37 | Label point |
| kpi_1 | 110 | 12 | 1.3,1.47,1.64,1.31 | 0000 / Sample option topic text XX / Label / ... |
| kpi_2 | 104 | 12 | 3.21,1.47,1.63,1.31 | 0000 / Point value / Detail / ... |
| kpi_3 | 104 | 12 | 5.12,1.47,1.61,1.31 | 0000-0000- / Example content / Feature module / Summary / .. |
| heading_2 | 3 | 16 | 10.57,1.95,0.49,0.27 | XX |
| subheading_2 | 25 | 14 | 1.44,2.83,1.36,0.47 | Point / Value |
| subheading_3 | 25 | 14 | 5.25,2.83,1.36,0.47 | Example content / Feature |
| subheading_4 | 12 | 14 | 3.35,2.95,1.36,0.24 | Detail |
| kpi_4 | 16 | 14 | 8.85,3.07,1.03,0.44 | Summary0 / Sample |
| heading_3 | 3 | 16 | 10.18,2.91,0.48,0.27 | XX |
| label_1 | 6 | 12 | 10.13,3.2,0.65,0.2 | Sample |
| kpi_5 | 16 | 14 | 6.96,3.53,0.92,0.44 | Feature0 / Module |
| kpi_6 | 17 | 14 | 5.04,4.01,0.52,0.44 | Example0 / Content |
| label_2 | 7 | 12 | 6.33,4.08,0.65,0.2 | Summary |
| body_1 | 61 | 10 | 8.87,4.11,1.89,0.48 | XX item label point value detail example content feature |
| label_3 | 44 | 10 | 6.96,4.53,1.57,0.48 | XX detail example content feature module |
| kpi_7 | 14 | 14 | 3.14,4.69,0.81,0.44 | Value0 / Detail |
| kpi_8 | 14 | 14 | 1.32,5.22,0.69,0.44 | Option0 / Topic |
| label_4 | 42 | 10 | 5.04,5.02,1.58,0.48 | Topic text item label point |
| heading_4 | 218 | 12 | 6.0,5.41,6.54,0.67 | "XX content feature module summary sample option topic text  |
| label_5 | 42 | 10 | 3.14,5.64,1.58,0.48 | Summary sample option |
| heading_5 | 163 | 12 | 3.88,6.1,7.36,0.57 | "Text item label point value detail example content feature  |
| label_6 | 26 | 10 | 1.24,6.21,1.77,0.22 | XX summary sample option |
| subheading_5 | 6 | 16 | 11.92,6.28,0.79,0.37 | Detail |

## 11 two-panel-compare — Two-panel compare (old vs new / stack)

Two gray panels: left compares two eras (human vs agent) with layer cylinders; right lists 6 stacked layers.  
Use when: From/To shifts, before/after architecture, layered tech stack (6 layers).  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 11)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 55 | 16 | 1.27,1.44,4.53,0.36 | Text item label point value detail Example content |
| subheading_2 | 37 | 16 | 7.54,1.44,4.53,0.36 | XX option topic text item label |
| heading_1 | 13 | 14 | 4.33,2.04,1.48,0.28 | Text |
| subheading_3 | 28 | 12 | 8.58,2.17,2.45,0.2 | Point value detail example |
| heading_2 | 15 | 14 | 1.14,2.29,1.68,0.28 | Example |
| note_1 | 553 | 8 | 3.89,2.55,2.36,1.98 | Content feature: Module summary sample option. / Topic: Text |
| body_1 | 125 | 9 | 7.7,2.42,4.21,0.31 | Content feature module summary sample option topic, text ite |
| note_2 | 435 | 8 | 0.8,2.77,2.37,1.49 | Item label: Point value detail Example content. / Feature: M |
| subheading_4 | 28 | 12 | 8.85,2.97,1.91,0.16 | Point value detail example |
| body_2 | 145 | 9 | 7.7,3.19,4.21,0.31 | Content feature module summary 000 sample option topic. Text |
| subheading_5 | 30 | 12 | 8.58,3.72,2.45,0.18 | Option topic text item label |
| body_3 | 125 | 9 | 7.7,3.94,4.21,0.31 | Point 0000, value detail example content feature module summ |
| subheading_6 | 21 | 12 | 8.83,4.49,1.94,0.18 | Content feature |
| subheading_7 | 7 | 12 | 5.07,4.94,0.68,0.2 | Content |
| body_4 | 156 | 9 | 7.91,4.65,3.79,0.43 | Module summary sample option topic text item label point 00% |
| label_1 | 18 | 9 | 3.54,5.21,1.26,0.18 | Detail Example |
| label_2 | 9 | 9 | 1.85,5.26,0.62,0.18 | Summary |
| subheading_8 | 9 | 12 | 5.0,5.52,0.87,0.2 | Value |
| body_5 | 181 | 9 | 7.57,5.5,4.46,0.31 | Detail example content feature module summary sample option  |
| subheading_9 | 12 | 12 | 9.28,5.26,1.05,0.21 | Point value |
| label_3 | 9 | 9 | 1.87,5.82,0.62,0.18 | Module |
| label_4 | 16 | 9 | 3.63,5.62,1.12,0.19 | Label Point |
| subheading_10 | 11 | 12 | 9.28,6.03,1.05,0.21 | Text item |
| label_5 | 9 | 9 | 1.82,6.35,0.62,0.18 | Feature |
| subheading_11 | 9 | 12 | 4.41,6.21,0.87,0.24 | Item |
| body_6 | 125 | 9 | 7.7,6.28,4.21,0.31 | Label point value detail example content feature module summ |

Units: `unit_1` = heading_1, heading_2, note_1, note_2

## 12 generations-evolution — Two eras + generation steps

Left: two era panels with stats row; right: 3 rising generation blocks with red arrow.  
Use when: Generational change (gen 1->2->3) with supporting numbers.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 12)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 60 | 16 | 8.65,1.55,3.64,0.58 | Text  / item label point value |
| subheading_1 | 22 | 14 | 1.45,1.71,2.38,0.24 | Label point value |
| subheading_2 | 17 | 14 | 5.07,1.71,1.85,0.24 | Sample option |
| label_1 | 50 | 10 | 1.77,2.01,1.75,0.17 | Detail example content feature module summary. |
| body_1 | 73 | 10 | 4.23,2.01,3.55,0.17 | Topic text item label point value, detail example, content f |
| note_1 | 3 | 7 | 1.56,2.78,0.2,0.12 | XX |
| note_2 | 18 | 7 | 1.99,2.72,0.52,0.24 | Text / item |
| note_3 | 20 | 7 | 2.56,2.72,0.55,0.24 | Label / point |
| note_4 | 34 | 7 | 3.01,2.63,0.93,0.35 | Value / detail |
| note_5 | 16 | 7 | 4.85,2.72,0.33,0.24 | Example / content |
| note_6 | 16 | 7 | 5.38,2.74,0.47,0.35 | Feature XX |
| note_7 | 23 | 7 | 5.91,2.72,0.58,0.24 | Summary sample / option |
| note_8 | 29 | 7 | 6.41,2.72,0.77,0.24 | Topic / text item |
| label_2 | 35 | 10.5 | 9.93,3.0,1.91,0.18 | 0detail example: content feature |
| subheading_3 | 46 | 11 | 1.7,3.34,1.89,0.41 | 00.0 XX, 00.0%, summary 0000 / Sample option |
| subheading_4 | 88 | 11 | 4.82,3.26,2.43,0.56 | 000 XX, 00.0%, text 0000 / Item label / (point, value, detai |
| label_3 | 82 | 9 | 9.94,3.38,1.9,0.49 | Module summary sample option topic |
| label_4 | 34 | 10.5 | 9.08,4.33,2.76,0.18 | 0text item: label point |
| subheading_5 | 138 | 12 | 1.2,4.45,6.16,0.55 | Content feature module summary sample option topic text item |
| label_5 | 82 | 9 | 9.53,4.72,1.86,0.49 | Value, detail example |
| number_1 | 8 | 12 | 1.62,5.54,0.78,0.21 | 00 topic |
| number_2 | 7 | 12 | 3.2,5.55,0.65,0.2 | 0000 XX |
| number_3 | 7 | 12 | 4.72,5.55,0.65,0.2 | 0000 XX |
| number_4 | 9 | 12 | 6.32,5.55,0.67,0.2 | > 0 point |
| label_6 | 35 | 10.5 | 8.76,5.66,2.63,0.18 | 0content feature: module summary |
| note_9 | 67 | 8 | 1.38,5.98,1.27,0.27 | Detail example Content0+ feature module summary sample Optio |
| note_10 | 63 | 8 | 2.86,5.92,1.3,0.4 | Text item label point value detail example content |
| note_11 | 42 | 8 | 4.5,5.98,1.2,0.27 | Module summary sample option Topic text |
| note_12 | 108 | 8 | 5.9,5.85,1.61,0.54 | Label point value Detail Example content feature module summ |
| label_7 | 74 | 9 | 9.23,6.04,1.68,0.49 | Sample option |

## 13 roadmap-4-phases — Roadmap: 4 phases on a timeline

Four red-titled phases with years on an arrowed timeline, diagrams above, bars/growth multipliers below.  
Use when: Roadmap, phased plan, year-by-year evolution. 4 phases.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 13)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.81,0.36,11.92,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 20 | 13.98 | 0.89,1.39,2.18,0.24 | Point value |
| heading_2 | 30 | 13.98 | 3.51,1.39,3.19,0.24 | Label point value |
| heading_3 | 30 | 13.98 | 6.63,1.39,3.19,0.24 | Option topic text |
| heading_4 | 20 | 13.98 | 10.26,1.39,2.18,0.24 | Detail example |
| number_1 | 10 | 12 | 1.51,1.75,0.94,0.28 | 0000 |
| number_2 | 10 | 12 | 4.63,1.75,0.94,0.28 | 0000 |
| number_3 | 10 | 12 | 7.76,1.75,0.94,0.28 | 0000 |
| number_4 | 10 | 12 | 10.88,1.75,0.94,0.28 | 0000 |
| label_1 | 29 | 12 | 0.76,2.3,2.44,0.2 | Detail example + XX feature |
| label_2 | 42 | 12 | 3.88,2.3,2.44,0.2 | Detail example + content feature module |
| label_3 | 26 | 12 | 7.01,2.3,2.44,0.2 | Item label + point value |
| label_4 | 33 | 12 | 10.13,2.3,2.44,0.2 | Content feature module summary |
| label_5 | 45 | 9 | 7.05,2.81,2.36,0.18 | Detail example (content 0 feature module) |
| note_1 | 5 | 7 | 2.74,3.14,0.31,0.12 | XX |
| label_6 | 27 | 10 | 3.92,2.86,0.39,1.04 | Topic / text |
| label_7 | 7 | 9 | 5.87,2.92,0.52,0.28 | Summary |
| label_8 | 33 | 9 | 10.17,2.91,0.39,0.94 | Sample / option |
| label_9 | 33 | 9 | 12.14,2.91,0.39,0.94 | Topic text |
| note_2 | 3 | 7 | 1.47,3.3,0.08,0.12 | ... |
| label_10 | 7 | 9 | 5.87,3.25,0.52,0.28 | Option |
| number_5 | 12 | 7 | 7.05,3.41,0.67,0.12 | Option0 |
| number_6 | 12 | 7 | 7.77,3.41,0.67,0.12 | Topic0 |
| note_3 | 3 | 7 | 8.49,3.37,0.2,0.12 | ... |
| note_4 | 12 | 7 | 8.74,3.41,0.67,0.12 | Text |
| note_5 | 7 | 7 | 0.91,3.48,0.31,0.12 | Summary |
| note_6 | 8 | 8 | 1.76,3.55,0.51,0.12 | Sample |
| note_7 | 7 | 8 | 4.83,3.52,0.47,0.12 | Item |
| note_8 | 8 | 7 | 4.83,3.74,0.47,0.12 | Label |
| label_11 | 7 | 9 | 5.87,3.59,0.52,0.28 | Sample |
| note_9 | 3 | 8 | 9.14,3.75,0.12,0.13 | ... |
| note_10 | 3 | 8 | 9.14,3.75,0.12,0.13 | ... |
| note_11 | 3 | 8 | 9.14,3.75,0.12,0.13 | ... |
| note_12 | 22 | 7 | 11.0,3.5,0.71,0.12 | Item (0 label point) |
| note_13 | 8 | 5 | 8.82,3.78,0.34,0.13 | Summary |
| note_14 | 8 | 5 | 8.82,3.78,0.34,0.13 | Item |
| note_15 | 8 | 5 | 8.82,3.78,0.34,0.13 | Point |
| note_16 | 8 | 5 | 9.23,3.78,0.34,0.13 | Sample |
| note_17 | 8 | 5 | 9.23,3.78,0.34,0.13 | Label |
| note_18 | 8 | 5 | 9.23,3.78,0.34,0.13 | Value |
| label_12 | 55 | 12 | 10.27,4.28,2.17,0.2 | XX example: content feature = 0 module: 00 summary |
| number_7 | 128 | 8 | 11.08,4.38,0.55,1.89 | 000 point |
| number_8 | 110 | 8 | 11.69,4.61,0.55,1.66 | 0 XX |
| label_13 | 41 | 12 | 7.25,4.67,1.97,0.2 | XX text: item label = 0 point: 0 value |
| number_9 | 8 | 12 | 9.4,4.8,0.79,0.2 | 0–0item |
| label_14 | 51 | 12 | 4.12,5.0,1.97,0.2 | XX feature: module summary = 0 sample: 0 option |
| number_10 | 8 | 12 | 6.28,5.07,0.79,0.2 | 0–0topic |
| kpi_1 | 82 | 8 | 10.47,4.96,0.55,1.31 | 0 item / Label0 |
| label_15 | 47 | 12 | 1.0,5.33,1.97,0.2 | XX label: point value = 0 detail: 0 example |
| number_11 | 8 | 12 | 3.15,5.34,0.79,0.2 | 0–0text |
| number_12 | 46 | 8 | 7.96,5.48,0.55,0.79 | 00 topic |
| number_13 | 64 | 8 | 8.57,5.31,0.55,0.96 | 000 XX |
| kpi_2 | 20 | 8 | 1.07,5.82,0.61,0.27 | 0 module / Summary0 |
| kpi_3 | 19 | 8 | 4.22,5.7,0.55,0.3 | 0 content / Feature0 |
| number_14 | 27 | 8 | 5.44,5.75,0.55,0.53 | 000 XX |
| kpi_4 | 36 | 8 | 7.35,5.72,0.55,0.55 | 0 sample / Option0 |
| number_15 | 9 | 8 | 1.71,5.95,0.55,0.13 | 0 sample |
| number_16 | 9 | 8 | 2.32,5.95,0.55,0.13 | 00 XX |
| number_17 | 27 | 8 | 4.83,5.86,0.55,0.41 | 00 detail |
| label_16 | 33 | 11 | 0.61,6.44,2.76,0.19 | Label Point&Value detail |
| label_17 | 33 | 11 | 3.73,6.44,2.76,0.19 | Text item |
| label_18 | 33 | 11 | 7.09,6.44,2.28,0.19 | Example content feature module |
| label_19 | 37 | 11 | 10.22,6.44,2.28,0.19 | Summary sample option (topic text) |

Units: `unit_1` = heading_1, heading_2, heading_3, heading_4, number_1, number_2…; `unit_2` = label_12, number_7, number_8, label_13, number_9, label_14…

## 14 hub-two-sided-timeline — Central hub + two dated timelines

6 KPI numbers on top; left and right milestone lists by year around a central cloud hub.  
Use when: Company history / milestones on two tracks around one brand.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 14)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| note_1 | 910 | 6 | 0.76,0.9,4.06,1.07 | Point value detail  / Example Content Feature  / module Summ |
| note_2 | 910 | 6 | 5.48,0.9,4.06,1.07 | Example content feature  / Module Summary Sample  / option T |
| note_3 | 910 | 6 | 9.86,0.9,4.06,1.07 | Example content feature  / Module Summary:  / Sample Option  |
| number_1 | 3 | 16 | 1.85,1.52,0.38,0.27 | 00+ |
| number_2 | 4 | 16 | 3.31,1.52,0.5,0.27 | 000+ |
| number_3 | 8 | 16 | 4.95,1.61,0.94,0.27 | 000,000+ |
| number_4 | 6 | 16 | 7.13,1.61,0.69,0.27 | 0,000+ |
| number_5 | 7 | 16 | 9.18,1.52,0.82,0.27 | 00,000+ |
| number_6 | 7 | 16 | 10.9,1.52,0.57,0.27 | 00Item+ |
| label_1 | 7 | 11 | 1.7,1.85,0.67,0.19 | Point |
| label_2 | 13 | 11 | 3.2,1.85,0.72,0.19 | Value detail |
| label_3 | 17 | 11 | 5.09,1.94,0.75,0.37 | Example  / content |
| label_4 | 19 | 11 | 7.1,1.94,0.75,0.37 | XX module /  summary |
| label_5 | 6 | 11 | 9.3,1.84,0.58,0.19 | Text |
| label_6 | 9 | 11 | 10.8,1.85,0.78,0.19 | Label |
| note_4 | 1674 | 3 | 2.12,2.02,1.34,1.44 | XX |
| note_5 | 1674 | 3 | 3.49,2.02,1.34,1.44 | XX |
| note_6 | 1674 | 3 | 6.2,2.02,1.34,1.44 | XX |
| note_7 | 1674 | 3 | 7.57,2.02,1.34,1.44 | XX |
| heading_1 | 25 | 16 | 1.44,3.24,2.02,0.27 | Example content feature |
| heading_2 | 25 | 16 | 9.89,3.24,1.79,0.27 | Summary sample XX topic |
| note_8 | 1674 | 3 | 2.12,3.5,1.34,1.44 | XX XX |
| note_9 | 1674 | 3 | 3.49,3.5,1.34,1.44 | XX |
| heading_3 | 15 | 16 | 5.53,3.57,1.92,0.45 | Sample Option |
| note_10 | 1674 | 3 | 6.2,3.5,1.34,1.44 | XX XX |
| note_11 | 1674 | 3 | 7.57,3.5,1.34,1.44 | XX |
| number_7 | 4 | 11 | 0.45,4.03,0.34,0.19 | 0000 |
| note_12 | 284 | 3 | 0.92,3.8,2.11,0.16 | XX XX XX |
| note_13 | 45 | 8 | 1.05,3.97,0.76,0.31 | Module summary sample option / XX text Item |
| number_8 | 4 | 11 | 2.55,4.03,0.34,0.19 | 0000 |
| note_14 | 51 | 8 | 3.14,3.99,1.4,0.27 | Detail example content feature module (Summary) |
| note_15 | 284 | 3 | 5.01,3.8,2.11,0.16 | XX XX XX |
| number_9 | 4 | 11 | 8.78,4.03,0.34,0.19 | 0000 |
| note_16 | 284 | 3 | 9.22,3.8,2.11,0.16 | Point value detail |
| note_17 | 84 | 8 | 9.39,3.92,1.55,0.4 | Textitem label point Value detail / 0,000example content fea |
| number_10 | 4 | 11 | 11.05,4.03,0.34,0.19 | 0000 |
| note_18 | 77 | 8 | 11.68,3.92,1.54,0.4 | Item XX Point value  / detailexample content feature |
| number_11 | 4 | 11 | 0.45,4.78,0.34,0.19 | 0000 |
| note_19 | 40 | 8 | 1.05,4.72,1.17,0.31 | Label point value detail example (XX) |
| number_12 | 4 | 11 | 2.55,4.78,0.34,0.19 | 0000 |
| note_20 | 47 | 8 | 3.13,4.72,0.9,0.31 | Sample option topic text / item label (Point) |
| number_13 | 4 | 11 | 8.78,4.78,0.34,0.19 | 0000 |
| note_21 | 71 | 8 | 9.39,4.67,1.42,0.4 | XX Option Topic / Text item label point XX detail example |
| number_14 | 4 | 11 | 10.68,4.78,0.34,0.19 | 0000 |
| note_22 | 105 | 8 | 11.3,4.71,1.49,0.54 | Module summary Sample Option topic text item label point val |
| note_23 | 278 | 3 | 2.1,4.99,2.07,0.16 | XX XX XX |
| note_24 | 278 | 3 | 6.19,4.99,2.07,0.16 | XX XX XX |
| note_25 | 278 | 3 | 10.4,4.99,2.07,0.16 | Item label |
| number_15 | 4 | 11 | 0.45,5.52,0.34,0.19 | 0000 |
| note_26 | 39 | 8 | 1.05,5.46,0.9,0.31 | Feature module / summary sample option |
| number_16 | 4 | 11 | 2.55,5.52,0.34,0.19 | 0000 |
| note_27 | 57 | 8 | 3.13,5.42,1.2,0.4 | Value detail example content / (XX Module) |
| number_17 | 4 | 11 | 8.78,5.52,0.34,0.19 | 0000 |
| note_28 | 66 | 8 | 9.39,5.42,1.34,0.4 | Content Feature module summary sample / (Option XX Text) |
| note_29 | 73 | 8 | 11.3,5.32,1.43,0.4 | XX summary sample option topic text item label, point, value |
| note_30 | 1755 | 3 | 0.62,5.57,4.35,0.48 | Summary: Sample Option topic Text Item, Label |
| note_31 | 1755 | 3 | 5.34,5.57,4.35,0.48 | Option: Topic Text item Label Point Value, Detail |
| note_32 | 1755 | 3 | 9.72,5.57,4.35,0.48 | Topic: Text Item: Label Point Value Detail, 0000 |
| number_18 | 4 | 11 | 0.45,6.27,0.34,0.19 | 0000 |
| note_33 | 35 | 8 | 1.05,6.21,0.75,0.31 | Topic text / item label point (XX) |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = number_1, label_1; `unit_3` = number_2, label_2; `unit_4` = number_5, label_5; `unit_5` = number_6, label_6; `unit_6` = number_3, label_3; `unit_7` = number_4, label_4; `unit_8` = note_22, note_29

## 15 layered-strategy-stack — Layered strategy stack

Stacked layers (top zones row, platform, MaaS, infra, data centers) on soft plinths with red layer names.  
Use when: Strategy house / layered architecture: 4-5 layers top to bottom.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 15)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| label_1 | 9 | 9 | 0.04,0.01,0.65,0.2 | Detail |
| label_2 | 9 | 9 | 0.04,0.01,0.65,0.2 | Example |
| title | 130 | 24 | 0.8,0.5,11.73,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 17 | 14 | 6.08,1.41,1.18,0.24 | Value XX Example |
| label_3 | 34 | 9 | 0.76,1.92,2.29,0.15 | Summary sample option |
| label_4 | 25 | 9 | 1.03,1.92,1.74,0.15 | Content feature module |
| label_5 | 24 | 9 | 1.06,1.92,1.68,0.15 | Item label point |
| label_6 | 20 | 9 | 1.22,1.92,1.37,0.15 | Value XX example |
| subheading_1 | 3 | 12 | 3.36,1.9,0.18,0.2 | ... |
| subheading_2 | 3 | 12 | 3.36,1.9,0.18,0.2 | ... |
| label_7 | 27 | 9 | 10.45,1.89,1.86,0.15 | Topic text item |
| label_8 | 24 | 9 | 12.74,1.9,1.71,0.15 | Label point value |
| heading_2 | 16 | 14 | 6.15,2.55,0.98,0.24 | Content feature |
| subheading_3 | 26 | 11 | 1.85,2.95,2.21,0.19 | Summary |
| label_9 | 23 | 11 | 5.81,2.95,1.7,0.19 | sample (option topic) |
| heading_3 | 22 | 14 | 5.51,3.98,2.32,0.24 | Text Item |
| label_10 | 53 | 10 | 4.67,4.25,2.03,0.34 | XX summary (Sample / Option /  / Topic) |
| label_11 | 51 | 10 | 6.84,4.26,1.93,0.34 | Text (item label  / point value detail example) |
| heading_4 | 21 | 14 | 5.55,5.09,2.23,0.24 | Label Point |
| label_12 | 58 | 10 | 2.23,5.29,2.25,0.35 | Content XX Module Summary (XX) |
| label_13 | 58 | 10 | 4.67,5.29,2.25,0.35 | Item label point (XX) |
| note_1 | 75 | 8 | 7.1,5.29,2.25,0.35 | Detail example content feature & XX summary (Sample       ) |
| label_14 | 58 | 10 | 9.53,5.29,2.25,0.35 | Option topic (Text) |
| note_2 | 8 | 4 | 8.4,5.56,0.27,0.07 | Text |
| subheading_4 | 22 | 11 | 6.16,5.99,1.01,0.19 | 0Option XX text item |
| label_15 | 13 | 10 | 2.49,6.25,0.67,0.17 | Label, Point |
| label_16 | 14 | 10 | 6.35,6.35,0.67,0.17 | Value, Detail |
| label_17 | 36 | 10 | 9.73,6.25,1.55,0.17 | Example & Content, Feature Module |

Units: `unit_1` = label_3, label_4, label_5, label_6, subheading_1, subheading_2…; `unit_2` = subheading_3, label_9; `unit_3` = label_12, label_13, note_1, label_14

## 16 world-map-regions — World map + regional cards

Center map with 3 KPI figures; side cards listing countries/regions with details.  
Use when: Global footprint, regions, data centers, market presence.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 16)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.81,0.36,11.92,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 18 | 12 | 1.04,1.27,1.69,0.3 | Detail |
| subheading_2 | 18 | 12 | 10.57,1.27,1.69,0.3 | Text |
| label_1 | 19 | 10 | 1.15,1.56,1.47,0.27 | Feature |
| number_1 | 11 | 16 | 4.25,1.42,0.65,0.27 | 00 example |
| number_2 | 12 | 16 | 6.2,1.42,0.94,0.27 | 000 Content |
| number_3 | 9 | 16 | 8.2,1.42,1.12,0.27 | 0,000+ XX |
| label_2 | 23 | 10 | 10.53,1.56,1.76,0.27 | XX detail example |
| note_1 | 44 | 8 | 0.83,1.77,2.11,0.22 | 0 Module, 00 summary sample option Topic |
| note_2 | 39 | 8 | 10.41,1.77,2.02,0.22 | Content / Feature & Module / Summary |
| label_3 | 12 | 10 | 1.38,2.03,1.0,0.27 | Textüitem |
| label_4 | 14 | 10 | 10.91,2.04,1.02,0.27 | Sample option |
| note_3 | 63 | 8 | 0.95,2.25,1.87,0.22 | Label point 0-XX detail example, 00 content feature module |
| body_1 | 61 | 10.5 | 4.68,2.54,3.95,0.18 | 00 module summary sample Option topic 00 text item label |
| note_4 | 41 | 8 | 10.53,2.25,1.77,0.22 | Topic / Text / Item / Label / Point... |
| label_5 | 18 | 10 | 1.15,2.7,1.4,0.28 | Example |
| label_6 | 18 | 10 | 2.83,2.7,1.4,0.28 | Detail |
| label_7 | 18 | 10 | 4.51,2.7,1.4,0.28 | Value |
| label_8 | 18 | 10 | 6.19,2.7,1.4,0.28 | Content |
| subheading_3 | 18 | 12 | 1.04,2.87,1.69,0.3 | Example Content |
| label_9 | 11 | 10 | 1.47,3.13,0.83,0.27 | Summary |
| subheading_4 | 20 | 12 | 10.48,2.87,1.86,0.3 | Item Label |
| label_10 | 14 | 10 | 10.84,3.12,1.14,0.27 | Value Detail |
| note_5 | 55 | 8 | 0.95,3.35,1.87,0.22 | Sample option 0-XX text item, 00 label point value |
| note_6 | 75 | 8 | 10.37,3.33,2.09,0.22 | Example content 0-XX module summary sample Option, 00 topic  |
| label_11 | 9 | 10 | 1.53,3.68,0.71,0.27 | Detail |
| note_7 | 5 | 6 | 4.12,3.6,0.28,0.11 | Text |
| note_8 | 11 | 6 | 4.49,3.75,0.5,0.11 | Topic |
| note_9 | 73 | 8 | 0.99,3.89,1.78,0.22 | Example content feature module, 00 summary sample option Top |
| note_10 | 8 | 6 | 4.5,3.87,0.38,0.11 | Option |
| note_11 | 11 | 6 | 4.92,4.01,0.3,0.11 | Itemülabel |
| note_12 | 7 | 6 | 5.81,3.76,0.36,0.11 | Sample |
| note_13 | 4 | 6 | 6.26,4.04,0.24,0.11 | Text |
| note_14 | 7 | 6 | 6.28,3.8,0.35,0.11 | Value |
| note_15 | 5 | 6 | 6.39,3.92,0.28,0.11 | Point |
| note_16 | 7 | 6 | 2.25,4.22,0.29,0.11 | Summary |
| note_17 | 5 | 6 | 4.63,4.29,0.24,0.11 | Point |
| note_18 | 13 | 6 | 5.13,4.27,0.53,0.11 | Value Detail |
| note_19 | 6 | 6 | 5.67,4.1,0.27,0.11 | Detail |
| note_20 | 8 | 6 | 6.49,4.21,0.39,0.11 | Item |
| note_21 | 17 | 6 | 6.55,4.35,0.76,0.11 | Text Item, Label |
| note_22 | 7 | 6 | 6.67,4.06,0.35,0.11 | Label |
| subheading_5 | 18 | 12 | 10.57,4.07,1.69,0.3 | Point |
| label_12 | 18 | 10 | 10.72,4.22,1.38,0.27 | Label Point |
| label_13 | 9 | 10 | 1.53,4.44,0.71,0.27 | Item |
| note_23 | 7 | 6 | 4.46,4.6,0.3,0.11 | Example |
| note_24 | 7 | 6 | 5.57,4.51,0.36,0.11 | Sample |
| note_25 | 18 | 6 | 5.59,4.45,0.83,0.11 | Topic |
| note_26 | 9 | 6 | 6.51,4.55,0.45,0.11 | Option |
| note_27 | 103 | 8 | 10.27,4.43,2.29,0.22 | 0 Value, detail example content feature module summary sampl |
| note_28 | 33 | 8 | 0.93,4.66,1.92,0.22 | 0 Label, 00 point value detail |
| note_29 | 8 | 6 | 5.48,4.69,0.37,0.11 | Point |
| note_30 | 8 | 6 | 6.14,4.91,0.4,0.11 | Module |
| note_31 | 9 | 6 | 6.22,4.77,0.43,0.11 | Summary |
| label_14 | 9 | 10 | 11.06,4.88,0.71,0.27 | Point |
| note_32 | 26 | 8 | 1.12,5.22,1.52,0.22 | 0 content feature module |
| label_15 | 8 | 10 | 1.56,5.0,0.64,0.27 | Example |
| note_33 | 6 | 6 | 2.85,5.05,0.2,0.11 | Module |
| note_34 | 7 | 6 | 3.42,5.18,0.24,0.11 | Example |
| note_35 | 68 | 8 | 10.52,5.1,1.78,0.22 | Value Detail example content feature, 00 module summary samp |
| note_36 | 11 | 7 | 1.25,5.39,0.58,0.13 | Feature |
| note_37 | 7 | 6 | 2.96,5.53,0.22,0.11 | Feature |
| note_38 | 8 | 6 | 3.23,5.39,0.4,0.11 | Content |
| note_39 | 16 | 6 | 4.42,5.39,0.5,0.11 | Content Feature |
| label_16 | 10 | 10 | 11.03,5.47,0.76,0.27 | Option |
| note_40 | 26 | 8 | 1.07,5.78,1.63,0.22 | 00 sample option topic |
| note_41 | 8 | 7 | 1.25,5.57,0.46,0.13 | Module |
| note_42 | 27 | 7 | 1.25,5.75,1.12,0.1 | XX sampleoption topictext |
| label_17 | 14 | 10 | 1.33,5.56,1.1,0.27 | Summary |
| subheading_6 | 20 | 12 | 5.77,5.68,1.86,0.3 | Point Value |
| note_43 | 42 | 8 | 10.6,5.68,1.63,0.22 | Topic text XX 0.0, 00 label point value |
| note_44 | 28 | 7 | 1.25,5.93,1.4,0.16 | XX label pointvalue detail |
| label_18 | 12 | 10 | 3.66,6.04,1.01,0.27 | Detail |
| label_19 | 12 | 10 | 5.04,6.04,1.01,0.27 | Text |
| label_20 | 16 | 10 | 6.06,6.04,1.28,0.27 | Content Feature |
| label_21 | 12 | 10 | 7.35,6.04,1.01,0.27 | Topic |
| label_22 | 12 | 10 | 8.73,6.04,1.01,0.27 | Value |
| note_45 | 63 | 7 | 3.39,6.32,1.55,0.34 | Example content 0-XX module summary / 00 sample option topic |
| kpi_1 | 46 | 7 | 4.99,6.32,1.11,0.34 | 0 Item / 00 label point value Detail Example |
| kpi_2 | 42 | 7 | 6.13,6.32,1.14,0.34 | 0 Module / 0 summary sample option |
| kpi_3 | 51 | 7 | 7.18,6.32,1.34,0.34 | 0 Text / 00 item label point |
| note_46 | 64 | 7 | 8.46,6.32,1.55,0.34 | Detail example 0-XX feature module / 00 summary sample optio |

Units: `unit_1` = label_1, note_1; `unit_2` = label_2, note_2; `unit_3` = label_3, note_3; `unit_4` = label_4, note_4; `unit_5` = label_5, label_6, label_7, label_8; `unit_6` = label_9, note_5; `unit_7` = label_10, note_6; `unit_8` = note_7, note_8, note_10, note_11, note_12, note_13…; `unit_9` = label_11, note_9; `unit_10` = label_12, note_27; `unit_11` = label_13, note_28; `unit_12` = label_14, note_35; `unit_13` = note_32, label_15; `unit_14` = note_36, note_41, note_42, note_44; `unit_15` = note_40, label_17; `unit_16` = label_16, note_43; `unit_17` = label_18, label_19, label_20, label_21, label_22, note_45…

## 17 hub-bubbles — Central hub + item bubbles

Central name in a large circle surrounded by bubbles (logos/items) in two groups; 4 feature pills below.  
Use when: Ecosystem / aggregation of many items around one platform.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 17)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 141 | 23.99 | 0.41,0.49,12.77,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 57 | 19.97 | 2.45,1.43,8.53,0.34 | Label, point value detail |
| subheading_1 | 42 | 15.98 | 0.54,2.06,5.07,0.27 | Example Content |
| subheading_2 | 42 | 15.98 | 7.65,2.06,5.07,0.27 | Feature modulesummary |
| label_1 | 28 | 11 | 1.79,2.95,2.34,0.19 | Option topic |
| label_2 | 34 | 11 | 5.21,2.95,2.92,0.19 | Label point |
| label_3 | 31 | 11 | 5.38,2.95,2.58,0.19 | Text item |
| label_4 | 20 | 11 | 5.81,2.95,1.71,0.19 | Value detail |
| subheading_3 | 23 | 19.98 | 4.78,3.87,3.62,0.37 | Text Item |
| subheading_4 | 6 | 11 | 10.74,4.53,0.4,0.18 | Sample |

Units: `unit_1` = label_1, label_2, label_3, label_4

## 18 two-products-hub — Two products + shared center

Top row of icon tags; two product logos left/right joined by a 'same experience' bridge; side lists.  
Use when: Two offerings sharing one foundation (commercial + open source, cloud + on-prem).  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 18)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 136 | 24 | 0.8,0.47,12.23,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_1 | 11 | 7 | 2.61,1.87,0.65,0.13 | Example |
| note_2 | 8 | 7 | 3.72,1.82,0.44,0.13 | Value |
| note_3 | 12 | 7 | 4.51,1.78,0.71,0.13 | Label |
| note_4 | 12 | 7 | 5.5,1.73,0.71,0.13 | Topic |
| note_5 | 8 | 7 | 6.64,1.71,0.45,0.13 | Option |
| note_6 | 10 | 7 | 7.56,1.73,0.54,0.13 | Text |
| note_7 | 7 | 7 | 8.23,1.83,0.4,0.13 | Item |
| note_8 | 10 | 7 | 9.09,1.83,0.54,0.13 | Point |
| note_9 | 11 | 7 | 9.99,1.83,0.59,0.13 | Detail |
| note_10 | 5 | 8 | 10.86,1.95,0.33,0.13 | ... |
| heading_1 | 72 | 15.98 | 4.64,2.98,4.06,0.27 | Text item label point value; detail example content feature  |
| heading_2 | 90 | 13.98 | 10.22,3.32,4.72,0.54 | Summary |
| heading_3 | 90 | 13.98 | 18.07,3.28,4.72,0.54 | Detail example |
| heading_4 | 11 | 13.98 | 1.01,3.49,1.18,0.24 | Sample |
| heading_5 | 11 | 13.98 | 11.15,3.49,1.18,0.24 | Value |
| note_11 | 119 | 8 | 10.81,3.97,3.55,0.31 | Sample option topic (XX item label) point value |
| note_12 | 119 | 8 | 18.66,3.93,3.55,0.31 | Content feature, module summary, sample option topic |
| subheading_1 | 55 | 13.98 | 5.69,4.45,1.95,0.72 | Text item / Label point |
| label_1 | 58 | 9 | 3.25,4.85,1.97,0.35 | Label Point |
| label_2 | 68 | 9 | 28.09,4.85,2.29,0.31 | Summary sample |
| label_3 | 38 | 9 | 1.21,4.99,1.29,0.35 | ... |
| label_4 | 38 | 9 | 10.83,4.99,1.29,0.35 | ... |
| label_5 | 58 | 9 | 3.4,5.81,1.97,0.35 | Option topic |
| subheading_2 | 46 | 20.15 | 9.36,5.83,3.56,0.78 | Value |
| subheading_3 | 53 | 20.15 | 20.46,5.83,4.13,0.78 | detail |
| label_6 | 35 | 9 | 27.71,5.81,2.44,0.25 | Detail example |
| heading_6 | 43 | 15.98 | 4.05,5.88,5.24,0.27 | Example content feature module summary |
| label_7 | 46 | 9 | 3.99,6.71,1.54,0.35 | Text item |
| label_8 | 82 | 9 | 27.55,6.71,2.77,0.38 | Content feature module |

Units: `unit_1` = heading_2, heading_3, note_11, note_12; `unit_2` = heading_4, heading_5, label_1, label_2, label_3, label_4…

## 19 hub-spoke-architecture — Center architecture + side capability panels

Central multi-layer architecture with red headings; three capability panels on each side.  
Use when: Full-stack architecture with 6 surrounding capabilities.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 19)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.65,0.0,0.79,0.34 | Text Item |
| note_2 | 29 | 7 | 9.47,0.0,0.79,0.34 | Label |
| note_3 | 29 | 7 | 10.29,0.0,0.79,0.34 | Point Value |
| note_4 | 29 | 7 | 11.12,0.0,0.79,0.34 | Detail Example Content |
| title | 130 | 24 | 0.8,0.44,11.73,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 44 | 16 | 4.01,1.45,5.31,0.27 | Feature module & XX sample option |
| subheading_1 | 36 | 11 | 10.68,1.6,1.51,0.37 | XX  / XX Item Label |
| subheading_2 | 23 | 11 | 1.01,1.81,2.01,0.17 | Text item label point |
| subheading_3 | 47 | 12 | 4.62,1.8,1.84,0.35 | XX Item  / Label point value + detail example |
| subheading_4 | 40 | 12 | 6.75,1.81,1.92,0.35 | Module  / Summary sample + option topic |
| label_1 | 40 | 9 | 9.3,1.77,0.25,1.75 | XX feature module summary |
| label_2 | 49 | 9 | 0.83,2.11,1.14,0.45 | Value detail example / 000+ content/feature |
| label_3 | 41 | 9 | 2.14,2.1,0.79,0.45 | Module summary sample option / 00topic ↓ |
| body_1 | 88 | 9 | 10.11,2.03,2.65,0.3 | Point value detail / Example content, feature module, summar |
| heading_2 | 14 | 12 | 5.99,2.7,1.36,0.35 | XX Label |
| label_4 | 7 | 9 | 7.26,2.77,0.52,0.21 | Sample |
| subheading_5 | 40 | 11 | 10.64,2.8,1.7,0.37 | XX / Item label point |
| subheading_6 | 16 | 11 | 4.56,2.99,1.39,0.35 | XX |
| subheading_7 | 16 | 11 | 5.9,3.04,1.39,0.35 | XX |
| subheading_8 | 14 | 11 | 7.46,2.99,1.23,0.35 | Point |
| subheading_9 | 47 | 11 | 0.85,3.29,1.96,0.37 | Item label / Point XX + detail example |
| label_5 | 75 | 9 | 10.27,3.29,2.55,0.3 | Value detail / Example content, feature, module summary |
| heading_3 | 42 | 12 | 5.53,3.6,2.28,0.27 | Sample option topic XX item label point |
| label_6 | 46 | 9 | 0.59,3.93,1.08,0.45 | Content feature module / >00% |
| label_7 | 69 | 9 | 1.73,3.87,1.2,0.61 | Summary sample option / Topic text item label point |
| subheading_10 | 51 | 11 | 10.43,4.02,2.14,0.37 | Text / Item label point |
| label_8 | 33 | 10 | 4.22,4.06,1.28,0.34 | Value detail (XX) |
| label_9 | 25 | 10 | 5.95,4.06,0.97,0.34 | XX module (XX) |
| label_10 | 13 | 10 | 7.52,4.12,1.0,0.17 | Content (XX) |
| label_11 | 33 | 9 | 9.41,4.24,0.28,1.48 | sample option |
| subheading_11 | 39 | 11 | 5.07,4.42,3.25,0.32 | Topic Text (XX) label |
| body_2 | 75 | 9 | 10.26,4.49,2.57,0.3 | Value detail / Example, content, feature, module summary sam |
| subheading_12 | 46 | 11 | 0.91,5.07,2.14,0.17 | Text item label XX value detail Example XX |
| heading_4 | 93 | 12 | 4.94,5.05,3.46,0.42 | 0Point value detail / Example content feature, module summar |
| subheading_13 | 42 | 11 | 10.31,5.21,1.76,0.37 | XX Topic / Text item & XX point value |
| label_12 | 7 | 9 | 11.74,5.08,0.52,0.21 | Option |
| label_13 | 55 | 9 | 0.71,5.46,1.23,0.45 | Feature module summary sample / Option topic text |
| label_14 | 55 | 9 | 2.07,5.46,1.23,0.45 | Value detail example / 000,000 → 0 content |
| label_15 | 5 | 10 | 4.22,5.74,0.42,0.17 | ... |
| note_5 | 6 | 8 | 5.0,5.74,0.35,0.13 | Detail |
| note_6 | 5 | 8 | 6.49,5.83,0.31,0.13 | Topic |
| note_7 | 22 | 8 | 7.8,5.66,0.66,0.27 | Example / Content |
| label_16 | 5 | 10 | 8.62,5.74,0.42,0.17 | ... |
| body_3 | 75 | 9 | 9.95,5.77,2.56,0.3 | Detail example & XX feature / Module summary sample option t |
| subheading_14 | 137 | 14 | 2.84,6.37,7.12,0.47 | Module Summary Sample option = Topic text item + Label point |

Units: `unit_1` = note_1, note_2, note_3, note_4; `unit_2` = subheading_3, subheading_4; `unit_3` = label_15, label_16

## 20 three-cards-product-line — 3 top cards + product timeline

Three panels with metrics above; bottom line of product generations with a hero product image.  
Use when: Product capabilities + generation roadmap.  
Picture: `assets/library/thumbs/patterns-2.jpg` (tile 20)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.72,0.0,0.79,0.34 | Text Item |
| note_2 | 20 | 5 | 9.54,0.01,0.76,0.15 | XX |
| note_3 | 20 | 5 | 10.33,0.01,0.76,0.15 | XX |
| note_4 | 20 | 5 | 11.1,0.01,0.76,0.16 | Value |
| note_5 | 19 | 5 | 11.87,0.01,0.73,0.16 | XX Example |
| note_6 | 17 | 5 | 12.64,-0.0,0.67,0.16 | Content |
| note_7 | 20 | 5 | 9.54,0.18,0.76,0.16 | XX Module |
| note_8 | 20 | 5 | 10.32,0.18,0.76,0.16 | Summary |
| note_9 | 28 | 5 | 11.1,0.18,0.76,0.16 | Sample, Option, topic Text |
| note_10 | 19 | 5 | 11.87,0.18,0.73,0.16 | Item Label |
| note_11 | 17 | 5 | 12.64,0.18,0.67,0.16 | Point Value |
| title | 130 | 24 | 0.8,0.5,11.73,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 93 | 14 | 4.56,1.56,3.94,0.61 | XX / Example content feature module > 00.00% / Summary sampl |
| heading_2 | 60 | 16 | 1.14,1.7,3.04,0.56 | Item label / Point value detail example (XX) < 00 feature |
| heading_3 | 77 | 20 | 9.15,1.69,3.2,1.24 | Label point / 0 value detail/example, 0content ↑ / 0,000-XX  |
| note_12 | 51 | 6 | 5.3,2.06,0.59,0.41 | XX (XX) |
| note_13 | 3 | 7 | 5.88,2.05,0.1,0.31 | ... |
| note_14 | 51 | 6 | 5.99,2.06,0.59,0.41 | XX (XX) |
| note_15 | 3 | 7 | 6.63,2.05,0.1,0.31 | ... |
| note_16 | 51 | 6 | 6.8,2.06,0.59,0.41 | XX (XX) |
| note_17 | 3 | 7 | 7.4,2.05,0.1,0.31 | ... |
| note_18 | 51 | 6 | 7.5,2.06,0.59,0.41 | XX (XX) |
| heading_4 | 33 | 12 | 1.18,2.26,2.97,0.24 | Sample option topic text |
| heading_5 | 58 | 12 | 5.34,2.32,2.51,0.4 | Item label point value detail Example0Content feature |
| note_19 | 108 | 7 | 5.28,2.83,2.83,0.32 | Module, summary XX |
| note_20 | 20 | 8 | 5.23,2.86,0.13,1.49 | Sample option topic |
| note_21 | 4 | 8 | 7.42,3.11,0.32,0.25 | Text |
| note_22 | 51 | 6 | 5.98,3.41,0.59,0.41 | XX (XX) |
| note_23 | 51 | 6 | 6.76,3.41,0.59,0.41 | XX (XX) |
| note_24 | 3 | 7 | 7.4,3.44,0.1,0.31 | ... |
| note_25 | 6 | 8 | 5.5,3.63,0.4,0.25 | Value |
| note_26 | 5 | 8 | 6.61,3.7,0.32,0.25 | Label |
| note_27 | 5 | 8 | 7.04,3.45,0.35,0.25 | Item |
| note_28 | 5 | 8 | 6.13,3.9,0.21,0.25 | Point |
| note_29 | 15 | 8 | 7.2,4.13,0.53,0.25 | Module summary |
| label_1 | 37 | 10.5 | 1.95,4.62,2.92,0.28 | XX option / Topic text, item label |
| label_2 | 30 | 10.5 | 5.3,4.59,2.39,0.28 | XX value / XX example XX |
| label_3 | 53 | 10.5 | 8.06,4.6,2.68,0.28 | Feature module summary sample / Option topic text |
| label_4 | 18 | 9 | 0.84,5.53,0.88,0.16 | Detail 000Example |
| number_1 | 16 | 9 | 1.85,5.53,1.14,0.16 | Module 000XX |
| subheading_1 | 33 | 20 | 4.12,5.28,4.96,0.47 | XX XX |
| number_2 | 12 | 9 | 10.0,5.53,0.89,0.16 | Content 000 |
| number_3 | 12 | 9 | 11.28,5.52,0.84,0.16 | Feature 000 |
| number_4 | 9 | 7 | 1.03,5.79,0.5,0.15 | 0000 |
| number_5 | 8 | 7 | 2.14,5.79,0.47,0.15 | 0000 |
| number_6 | 9 | 7 | 10.2,5.79,0.49,0.15 | 0000 |
| number_7 | 9 | 7 | 11.48,5.79,0.49,0.15 | 0000 |

Units: `unit_1` = note_12, note_13, note_14, note_15, note_16, note_17…; `unit_2` = note_20, note_21, note_25, note_26, note_27, note_28…

## 21 diagram-three-feature-cards — Diagram + 3 feature cards

Large technical diagram on top, three feature cards with image and caption below.  
Use when: Explaining a product: architecture plus three key features.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 21)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.72,0.0,0.79,0.34 | Example Content |
| note_2 | 20 | 5 | 9.54,0.01,0.76,0.15 | XX |
| note_3 | 20 | 5 | 10.33,0.01,0.76,0.15 | XX |
| note_4 | 20 | 5 | 11.1,0.01,0.76,0.16 | Summary |
| note_5 | 19 | 5 | 11.87,0.01,0.73,0.16 | XX Option |
| note_6 | 17 | 5 | 12.64,-0.0,0.67,0.16 | Topic |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_7 | 20 | 5 | 9.54,0.18,0.76,0.16 | XX Item |
| note_8 | 20 | 5 | 10.32,0.18,0.76,0.16 | Label |
| note_9 | 30 | 5 | 11.1,0.18,0.76,0.16 | Point, Value, detail Example |
| note_10 | 19 | 5 | 11.87,0.18,0.73,0.16 | Content Feature |
| note_11 | 17 | 5 | 12.64,0.18,0.67,0.16 | Module Summary |
| heading_1 | 132 | 12 | 2.17,1.44,3.03,0.96 | Point value |
| heading_2 | 132 | 12 | 8.14,1.44,3.03,0.96 | Text item |
| note_12 | 18 | 8 | 2.42,1.75,1.14,0.22 | XX |
| note_13 | 18 | 8 | 3.76,1.75,1.14,0.22 | XX |
| note_14 | 18 | 8 | 8.41,1.75,1.14,0.22 | XX |
| note_15 | 18 | 8 | 9.76,1.75,1.14,0.22 | XX |
| note_16 | 18 | 8 | 3.17,2.08,1.14,0.22 | XX |
| heading_3 | 24 | 13.95 | 5.35,2.06,2.64,0.23 | XX |
| note_17 | 18 | 8 | 9.03,2.08,1.14,0.22 | XX |
| number_1 | 3 | 13.95 | 1.25,2.51,0.27,0.27 | 0 |
| heading_4 | 31 | 11.95 | 1.51,2.48,1.45,0.46 | Example content XX module |
| number_2 | 3 | 13.95 | 5.4,2.48,0.27,0.27 | 0 |
| heading_5 | 23 | 11.95 | 5.63,2.54,2.07,0.2 | Summary Sample option |
| heading_6 | 305 | 13.95 | 2.68,2.89,7.99,1.01 | XX |
| heading_7 | 40 | 11.95 | 5.84,3.4,1.86,0.46 | Feature XX summary |
| number_3 | 3 | 13.95 | 5.55,3.45,0.27,0.27 | 0 |
| heading_8 | 34 | 14 | 0.6,4.44,3.71,0.43 | Point value XX example |
| heading_9 | 34 | 14 | 4.68,4.44,3.71,0.43 | Text XX label |
| heading_10 | 34 | 14 | 8.82,4.44,3.71,0.43 | Content Feature module |
| label_1 | 39 | 9 | 6.02,5.2,1.0,0.3 | 00 text XX label, 00 XX value detail |
| note_18 | 38 | 8 | 9.28,5.17,1.18,0.27 | Summary sample option |
| note_19 | 38 | 8 | 10.95,5.17,1.18,0.27 | Label point value |
| kpi_1 | 30 | 11.95 | 2.36,5.38,1.19,0.4 | 0-point0 value / XX/XX/Content |
| note_20 | 31 | 8 | 9.51,5.43,0.93,0.27 | Sample option topic |
| subheading_1 | 27 | 11 | 5.41,5.63,2.31,0.2 | Topic Text Item (XX) |
| note_21 | 38 | 8 | 9.28,5.62,1.18,0.27 | XXText item |
| note_22 | 38 | 8 | 10.95,5.62,1.18,0.27 | XX example |
| heading_11 | 129 | 11.95 | 0.52,6.28,3.93,0.61 | Summary sample, option topic, text item label / Point value  |
| heading_12 | 106 | 11.95 | 4.7,6.35,3.65,0.42 | Summary sample, option topic, text item label point / Value  |
| heading_13 | 118 | 11.95 | 9.0,6.17,3.57,0.74 | Content feature module, summary sample, option topic text /  |
| note_23 | 132 | 8 | 6.89,7.42,2.0,0.55 | XX |
| note_24 | 132 | 8 | 9.33,7.41,2.0,0.55 | XX |
| note_25 | 132 | 8 | 16.0,7.43,2.0,0.55 | XX |
| note_26 | 132 | 8 | 18.42,7.42,2.0,0.55 | XX |

Units: `unit_1` = note_18, note_19, note_21, note_22; `unit_2` = note_23, note_24, note_25, note_26

## 22 challenges-hub-benefits — Challenges -> hub -> benefits

Left: 4 challenge blocks; center: circular solution diagram with layers; right: benefit list with bold heads.  
Use when: Problem-solution-value on one slide; governance or transformation frameworks.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 22)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.72,0.0,0.79,0.34 | Point Value |
| note_2 | 20 | 5 | 9.54,0.01,0.76,0.15 | XX |
| note_3 | 20 | 5 | 10.33,0.01,0.76,0.15 | XX |
| note_4 | 20 | 5 | 11.1,0.01,0.76,0.16 | Content |
| note_5 | 19 | 5 | 11.87,0.01,0.73,0.16 | XX Module |
| note_6 | 17 | 5 | 12.64,-0.0,0.67,0.16 | Summary |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_7 | 20 | 5 | 9.54,0.18,0.76,0.16 | XX Option |
| note_8 | 20 | 5 | 10.32,0.18,0.76,0.16 | Topic |
| note_9 | 25 | 5 | 11.1,0.18,0.76,0.16 | Text, Item, label Point |
| note_10 | 19 | 5 | 11.87,0.18,0.73,0.16 | Value Detail |
| note_11 | 17 | 5 | 12.64,0.18,0.67,0.16 | Example Content |
| subheading_1 | 36 | 13.99 | 1.16,1.2,1.94,0.47 | Label point |
| heading_1 | 38 | 12 | 3.85,1.34,1.96,0.2 | Sample option topic text item label |
| heading_2 | 15 | 12 | 6.14,1.34,1.28,0.2 | Detail example |
| heading_3 | 26 | 12 | 7.87,1.34,1.28,0.2 | XX summary sample option |
| subheading_2 | 16 | 13.99 | 10.65,1.17,1.72,0.24 | Text item |
| note_12 | 6 | 8 | 3.44,1.59,0.22,0.13 | Option |
| subheading_3 | 207 | 12 | 10.1,1.48,2.68,1.04 | Text item / Label point value, detail example content featur |
| subheading_4 | 90 | 12 | 0.89,1.8,2.14,0.72 | Example / Content feature module summary sample option, topi |
| note_13 | 46 | 8 | 4.26,1.65,1.39,0.27 | Content, feature, module summary |
| note_14 | 46 | 8 | 6.07,1.65,1.39,0.27 | Text item label point value |
| note_15 | 51 | 8 | 7.78,1.65,1.54,0.27 | Point XX detail example content feature |
| note_16 | 5 | 8 | 3.76,2.04,0.22,0.13 | Topic |
| label_1 | 6 | 9 | 4.82,2.04,0.25,0.15 | Module |
| label_2 | 6 | 9 | 5.97,2.04,0.38,0.15 | Sample |
| label_3 | 7 | 9 | 7.33,2.04,0.25,0.15 | Summary |
| label_4 | 16 | 9 | 8.6,2.03,0.38,0.15 | Content feature |
| note_17 | 33 | 8 | 5.52,2.51,0.99,0.31 | Text Item Label (XX) |
| note_18 | 33 | 8 | 6.82,2.51,0.99,0.31 | Value Detail (XX) |
| subheading_5 | 3 | 12 | 6.49,2.56,0.36,0.21 | + |
| subheading_6 | 194 | 12 | 10.1,2.61,2.68,0.9 | Topic text / Item label point value, detail, example, conten |
| subheading_7 | 90 | 12 | 0.89,2.88,2.14,0.56 | Value / Detail example content feature module summary sample |
| note_19 | 44 | 6 | 6.34,2.98,0.66,0.3 | Topic text |
| note_20 | 63 | 8 | 3.73,3.47,1.29,0.4 | Feature module, summary sample, option topic text |
| note_21 | 57 | 6 | 5.01,3.55,0.88,0.3 | Item label point value detail |
| label_5 | 31 | 12 | 5.96,3.47,1.45,0.4 | Summary Sample |
| note_22 | 44 | 6 | 7.57,3.55,0.66,0.3 | Module summary sample option topic |
| note_23 | 81 | 8 | 8.27,3.52,1.57,0.31 | Option topic text, item label point, value Detail&Example, c |
| subheading_8 | 171 | 12 | 10.1,3.62,2.68,1.04 | Sample option / Topic Text item label point value detail / E |
| subheading_9 | 47 | 12 | 0.89,3.86,2.14,0.56 | Label / Point value detail example content |
| note_24 | 44 | 6 | 6.36,4.1,0.66,0.3 | Example content feature module |
| note_25 | 184 | 8 | 4.03,4.49,5.26,0.27 | Item label point value detail example content feature XX sum |
| label_6 | 11 | 9 | 4.12,4.61,0.75,0.22 | Item |
| label_7 | 18 | 9 | 4.93,4.61,0.75,0.22 | Option topic text |
| label_8 | 11 | 9 | 5.75,4.61,0.75,0.22 | Label |
| label_9 | 12 | 9 | 6.56,4.61,0.75,0.22 | Point&Value |
| label_10 | 11 | 9 | 7.38,4.61,0.75,0.22 | Detail |
| label_11 | 11 | 9 | 8.19,4.61,0.75,0.22 | Example |
| subheading_10 | 58 | 12 | 0.89,4.84,2.14,0.56 | Feature / Module XX sample option topic text Item&Label |
| label_12 | 61 | 10.5 | 4.12,4.88,4.82,0.22 | Content Feature |
| note_26 | 32 | 8 | 9.37,4.76,0.31,0.94 | Option topic |
| subheading_11 | 206 | 12 | 10.1,4.75,2.68,1.04 | Content feature / Module summary sample option topic 000+ te |
| note_27 | 93 | 8 | 3.7,5.52,5.6,0.19 | Module summary sample |
| body_1 | 160 | 10.5 | 0.89,5.96,2.53,0.81 | Text item: label point value detail Example / Content featur |
| note_28 | 216 | 8 | 3.82,6.04,2.57,0.72 | Value detail / Example content Feature (Module) summary samp |
| note_29 | 147 | 8 | 6.99,6.11,2.2,0.59 | Option topic / Text item (000+ label) point value detail exa |
| note_30 | 207 | 8 | 9.77,6.13,2.46,0.67 | Module summary / Sample Option topic text item label point v |

Units: `unit_1` = label_6, label_7, label_8, label_9, label_10, label_11…

## 23 pills-table-kpis — Category pills + table + 3 KPI circles

Top row of 4 icon pills, a table of models/features, right: 3 circle KPIs in a soft card.  
Use when: Service catalog with specs and headline performance.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 23)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.65,0.0,0.79,0.34 | Text Item |
| note_2 | 29 | 7 | 9.47,0.0,0.79,0.34 | Label |
| note_3 | 29 | 7 | 10.29,0.0,0.79,0.34 | Point Value |
| note_4 | 29 | 7 | 11.12,0.0,0.79,0.34 | Detail Example Content |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 8 | 14 | 1.41,1.56,0.93,0.25 | XX |
| subheading_2 | 8 | 14 | 3.13,1.56,0.93,0.25 | Text |
| subheading_3 | 8 | 14 | 4.85,1.56,0.93,0.25 | ​​Item |
| subheading_4 | 8 | 14 | 6.57,1.56,0.93,0.25 | XX |
| subheading_5 | 110 | 16 | 8.67,1.89,3.72,0.61 | Point value detail example content feature module / XX sampl |
| body_1 | 132 | 12 | 1.33,2.19,5.89,0.34 | Feature / Module Summary&Sample / Option topic text / Item l |
| kpi_1 | 22 | 12 | 8.91,2.54,1.03,0.4 | 00 value / XX |
| heading_1 | 75 | 12 | 0.8,2.92,2.34,0.44 | Summary sample / Option XX text item Label 0 point value det |
| heading_2 | 72 | 12 | 3.35,2.92,1.94,0.44 | Content feature module / Summary sample option topic text it |
| heading_3 | 80 | 12 | 5.51,2.91,2.8,0.46 | Point value detail example content / Feature, module, summar |
| label_1 | 9 | 11 | 1.38,3.84,0.79,0.19 | XX |
| label_2 | 9 | 11 | 2.26,3.85,0.79,0.17 | Topic |
| label_3 | 9 | 11 | 3.15,3.84,0.79,0.19 | Text |
| label_4 | 9 | 11 | 4.05,3.85,0.79,0.17 | item |
| label_5 | 22 | 9 | 4.93,3.77,0.79,0.32 | Label / point value |
| label_6 | 11 | 9 | 5.81,3.86,0.79,0.15 | Detail |
| label_7 | 11 | 9 | 6.64,3.86,0.79,0.15 | Example |
| label_8 | 9 | 11 | 7.23,3.81,0.79,0.17 | ... |
| kpi_2 | 22 | 12 | 8.98,4.62,1.03,0.4 | < 000 example / XX |
| heading_4 | 37 | 12 | 10.66,4.74,1.69,0.4 | 00Feature Module  / summary 0 sample |
| subheading_6 | 126 | 12 | 8.6,5.19,1.89,1.21 | Content feature module summary sample, / option topic text i |
| subheading_7 | 141 | 12 | 10.58,5.19,1.84,1.41 | Content feature module 00+ summary sample, / option topic te |

Units: `unit_1` = note_1, note_2, note_3, note_4; `unit_2` = label_1, label_2, label_3, label_4, label_5, label_6…

## 24 radial-semicircle — Radial semicircle around a platform

Semicircle of industries around a central platform with icon nodes and side callouts.  
Use when: Platform serving many industries or scenarios (6-8 nodes).  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 24)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.65,0.0,0.79,0.34 | Detail Example |
| note_2 | 29 | 7 | 9.47,0.0,0.79,0.34 | Content |
| note_3 | 29 | 7 | 10.29,0.0,0.79,0.34 | Feature Modulesummary |
| note_4 | 36 | 7 | 11.12,0.0,0.79,0.34 | XXOptiontopic Textitem Labelpoint |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 22 | 11 | 5.73,1.94,1.86,0.19 | Label XX value |
| note_5 | 46 | 8 | 2.21,2.45,1.4,0.27 | Item Label Point / Value detail example |
| label_1 | 13 | 10.5 | 4.35,2.44,1.11,0.29 | Content |
| subheading_2 | 3 | 14 | 6.47,2.28,0.4,0.27 | ... |
| label_2 | 15 | 10.5 | 7.94,2.44,1.22,0.28 | Topic |
| note_6 | 53 | 8 | 9.79,2.45,1.6,0.27 | Content feature module / Summary sample option |
| subheading_3 | 34 | 11 | 5.95,3.1,1.43,0.37 | Text item |
| note_7 | 46 | 8 | 1.11,3.52,1.37,0.27 | Feature module summary / Sample option topic |
| label_3 | 12 | 10.5 | 3.26,3.52,1.05,0.29 | Text |
| subheading_4 | 3 | 14 | 6.47,3.49,0.4,0.27 | ... |
| label_4 | 17 | 10.5 | 8.79,3.53,1.43,0.29 | Example |
| note_8 | 88 | 8 | 10.9,3.46,1.76,0.4 | Sample option topic text / Item label point value detail |
| label_5 | 25 | 10 | 5.0,3.76,1.0,0.34 | Module / Summary sample |
| label_6 | 27 | 10 | 7.92,3.76,1.06,0.34 | Text / Item label |
| note_9 | 57 | 7 | 4.48,4.19,1.04,0.37 | Option topic |
| note_10 | 38 | 7 | 7.76,4.19,1.01,0.35 | Point value |
| note_11 | 69 | 8 | 0.66,4.53,1.37,0.4 | Text item label / Point value detail example |
| label_7 | 10 | 10.5 | 2.77,4.59,0.79,0.29 | Content |
| subheading_5 | 17 | 11 | 5.93,4.53,1.48,0.19 | Sample option |
| label_8 | 15 | 10.5 | 9.47,4.59,1.24,0.28 | Summary |
| note_12 | 47 | 8 | 11.39,4.6,1.37,0.27 | Value detail example / Content feature module |
| label_9 | 27 | 10 | 4.04,5.01,1.07,0.34 | Feature  / Module summary |
| label_10 | 13 | 10 | 8.61,5.24,1.08,0.17 | Topic text |
| note_13 | 38 | 7 | 3.39,5.51,1.01,0.35 | Detail example |
| subheading_6 | 28 | 11 | 5.59,5.44,2.38,0.19 | Detail Example Content |
| note_14 | 38 | 7 | 8.83,5.51,1.01,0.34 | Content feature |
| label_11 | 13 | 9 | 4.86,5.96,0.96,0.15 | Point |
| label_12 | 7 | 9 | 5.93,5.96,0.55,0.15 | Item |
| label_13 | 11 | 9 | 6.7,5.96,0.75,0.15 | Value |
| label_14 | 13 | 9 | 7.5,5.96,0.93,0.15 | Label |

Units: `unit_1` = note_1, note_2, note_3, note_4

## 25 platform-features-kpis — Platform + feature list + KPIs

Left: platform blocks with layers; right: 4 red-headed feature paragraphs; bottom KPI strip.  
Use when: Product platform with key features and proof numbers.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 25)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.65,0.0,0.79,0.34 | Point Value |
| note_2 | 29 | 7 | 9.47,0.0,0.79,0.34 | Detail |
| note_3 | 29 | 7 | 10.29,0.0,0.79,0.34 | Example Content |
| note_4 | 29 | 7 | 11.12,0.0,0.79,0.34 | Feature Module Summary |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 23 | 12 | 1.6,1.38,2.1,0.26 | Feature module |
| heading_1 | 38 | 17.99 | 2.76,1.61,5.19,0.4 | Text: Item label point |
| subheading_2 | 25 | 12 | 5.02,1.35,2.35,0.22 | Example content |
| label_1 | 27 | 9 | 1.12,1.74,0.95,0.36 | Value / Detail example |
| label_2 | 18 | 9 | 2.35,1.81,0.93,0.27 | Option / Topic text |
| label_3 | 15 | 9 | 3.56,1.77,0.66,0.28 | Summary Sample |
| label_4 | 11 | 9 | 5.43,1.72,0.82,0.12 | Item |
| label_5 | 7 | 9 | 6.2,1.71,0.55,0.15 | Point |
| label_6 | 10 | 9 | 7.1,1.71,0.69,0.15 | Label |
| heading_2 | 37 | 13.99 | 8.25,1.87,4.0,0.35 | Label point value |
| subheading_3 | 19 | 13.99 | 14.15,1.91,1.53,0.24 | Point value detail |
| body_1 | 152 | 10.5 | 7.71,2.26,5.19,0.45 | 00,000 value detail example content / Feature module 000 sum |
| heading_3 | 39 | 13.99 | 8.36,2.76,3.85,0.41 | Feature module summary Sample option |
| heading_4 | 31 | 12 | 2.97,3.02,2.86,0.14 | Value Detail |
| label_7 | 45 | 10 | 1.23,3.27,1.88,0.23 | Content feature module, summary sample XX |
| label_8 | 23 | 10 | 3.52,3.27,1.77,0.24 | Label point |
| label_9 | 24 | 10 | 5.69,3.27,1.86,0.23 | Topic text item |
| body_2 | 160 | 11 | 8.11,3.17,4.4,0.66 | Topic text item label point value detail XX/XX / Feature mod |
| heading_5 | 223 | 12 | 1.07,3.69,6.65,0.69 | Content: feature module summary sample |
| label_10 | 17 | 10 | 1.34,4.04,1.3,0.24 | Example |
| label_11 | 17 | 10 | 2.95,4.04,1.3,0.24 | Feature |
| label_12 | 17 | 10 | 4.55,4.04,1.3,0.24 | Module |
| label_13 | 17 | 10 | 6.15,4.04,1.3,0.24 | Content |
| heading_6 | 49 | 13.99 | 7.82,3.94,5.04,0.37 | Module summary sample option, topic text item |
| body_3 | 235 | 11 | 7.96,4.3,4.85,0.84 | Detail example content feature module summary / Sample optio |
| heading_7 | 745 | 12 | 1.07,4.45,6.65,2.07 | Option topic text |
| label_14 | 87 | 10 | 1.37,4.87,1.3,0.87 | Item |
| label_15 | 87 | 10 | 2.96,4.87,1.3,0.87 | Label |
| label_16 | 87 | 10 | 4.56,4.87,1.3,0.87 | Point |
| label_17 | 87 | 10 | 6.15,4.87,1.3,0.87 | Value |
| label_18 | 15 | 9 | 1.49,5.11,1.07,0.25 | Summary sample |
| label_19 | 15 | 9 | 3.06,5.12,1.06,0.2 | Value |
| label_20 | 17 | 9 | 4.63,5.12,1.08,0.25 | Item label point |
| label_21 | 16 | 9 | 6.23,5.12,1.14,0.24 | Example content |
| label_22 | 18 | 9 | 1.51,5.43,1.02,0.24 | Option/Topic text |
| label_23 | 15 | 9 | 3.11,5.44,1.0,0.21 | Detail example |
| label_24 | 15 | 9 | 4.64,5.44,1.05,0.28 | Value detail |
| label_25 | 16 | 9 | 6.23,5.44,1.14,0.21 | Feature |
| number_1 | 3 | 23.99 | 9.6,5.33,0.54,0.38 | 00% |
| number_2 | 4 | 23.99 | 10.72,5.36,0.65,0.37 | 00%+ |
| number_3 | 3 | 23.99 | 11.8,5.33,0.54,0.38 | 00% |
| label_26 | 36 | 11 | 9.15,5.82,1.53,0.47 | Value detailexample content |
| label_27 | 33 | 11 | 10.44,5.83,1.16,0.47 | XX module summarysample option |
| label_28 | 36 | 11 | 11.41,5.82,1.53,0.47 | Topic text itemlabel |
| body_4 | 248 | 10 | 1.34,5.87,6.21,0.54 | Detail: Example content feature module & XX sample + option  |

Units: `unit_1` = note_1, note_2, note_3, note_4

## 26 cycle-three-drivers — Cycle of three drivers

Circular cycle with center statement, three driver words (Data/AI/Cloud) and side stats; red key message bar.  
Use when: Framework of 3 interdependent elements with supporting stats.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 26)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| subtitle_1 | 66 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| label_1 | 147 | 9 | 5.39,1.42,2.51,0.64 | Topic text item |
| label_2 | 209 | 9 | 5.48,1.94,2.34,1.03 | Content feature module |
| kpi_1 | 45 | 20 | 0.69,2.8,2.05,1.18 | 00% / summary sample option topic text item |
| heading_1 | 7 | 31.99 | 4.23,2.82,1.21,0.61 | Example |
| subheading_1 | 69 | 15.01 | 5.64,2.62,2.04,1.09 | Text item label point value detail |
| heading_2 | 3 | 31.99 | 8.13,2.82,1.06,0.61 | XX |
| kpi_2 | 83 | 20 | 10.25,2.7,2.52,1.18 | 00% / example content feature module summary sample option t |
| subheading_2 | 27 | 13.99 | 3.03,2.96,1.44,0.6 | Topic text item |
| subheading_3 | 25 | 13.99 | 8.7,2.9,1.4,0.6 | Summary sample option |
| label_3 | 77 | 9 | 4.7,3.63,1.34,0.66 | Summary sample option |
| label_4 | 106 | 9 | 6.78,3.58,1.8,0.72 | Module summary sample |
| label_5 | 85 | 9 | 3.93,3.97,1.95,0.59 | Example content feature |
| label_6 | 117 | 9 | 7.1,3.82,1.97,0.74 | Label point value detail |
| label_7 | 64 | 10 | 10.27,4.02,2.45,0.34 | — Point Value Detail example content Feature Module |
| label_8 | 11 | 13 | 1.71,4.07,1.07,0.34 | ——XX |
| heading_3 | 18 | 15.01 | 5.5,4.64,2.14,0.48 | Feature module |
| subheading_4 | 44 | 13.99 | 4.33,5.14,4.59,0.32 | Label, point, value detail example |
| heading_4 | 45 | 14 | 4.74,5.71,3.83,0.34 | 00% option topic text item label XX value |
| label_9 | 23 | 10 | 6.66,6.02,1.81,0.32 | — XX |
| heading_5 | 83 | 14 | 3.94,6.67,5.44,0.35 | Point value detail example content. Feature module summary.  |

Units: `unit_1` = kpi_1, kpi_2, label_7, label_8; `unit_2` = subheading_2, subheading_3

## 27 diagram-three-statements — Diagram + 3 statement boxes

Left: circular dual-engine diagram; right: three framed statement boxes with red emphasis.  
Use when: Strategy explanation: one model + 3 supporting statements.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 27)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| subtitle_1 | 66 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 58 | 14 | 1.33,1.15,6.12,0.34 | Text item label point value detail |
| heading_2 | 44 | 14 | 8.75,1.61,3.46,0.34 | "Example content + Feature + XX" summary |
| label_1 | 126 | 10 | 4.4,1.93,1.62,1.07 | XX sample option |
| label_2 | 11 | 10 | 5.28,1.71,0.92,0.25 | Detail |
| label_3 | 23 | 10 | 6.26,1.71,1.72,0.25 | example content |
| label_4 | 126 | 10 | 2.12,1.96,1.62,1.07 | Topic text |
| label_5 | 66 | 10 | 1.74,2.51,1.25,0.67 | Content feature module |
| label_6 | 73 | 9 | 5.34,2.51,1.25,0.67 | Label point |
| subheading_1 | 248 | 11 | 8.47,2.41,3.96,0.93 | Value detail example content feature module summary Sample o |
| heading_3 | 8 | 20 | 2.22,2.7,1.35,0.34 | +Summary |
| number_1 | 9 | 12 | 3.73,2.69,0.89,0.3 | Item0XX |
| heading_4 | 8 | 20 | 4.61,2.73,1.34,0.34 | +XX |
| label_7 | 84 | 10 | 2.17,2.93,1.62,0.83 | Value detail example |
| number_2 | 9 | 12 | 3.73,2.93,0.89,0.3 | XX0Value |
| note_1 | 160 | 8 | 4.33,2.94,1.62,0.83 | XX topic & text item |
| subheading_2 | 95 | 11 | 8.47,4.13,3.96,0.37 | +Point: Value XX example content feature module summary Samp |
| subheading_3 | 14 | 11.53 | 1.69,4.5,1.3,0.3 | Topic text |
| subheading_4 | 15 | 11.53 | 5.69,4.53,1.3,0.3 | Feature module |
| heading_5 | 14 | 11.53 | 0.85,4.9,1.22,0.3 | Sample option |
| label_8 | 34 | 11 | 3.07,4.83,2.31,0.35 | Topic text XX label point value |
| heading_6 | 17 | 11.53 | 6.54,4.9,1.55,0.3 | Summary sample |
| label_9 | 13 | 8.84 | 1.0,5.19,0.94,0.21 | Item, label. |
| label_10 | 39 | 12 | 2.86,5.12,3.01,0.36 | Point value detail + example content |
| label_11 | 20 | 8.84 | 6.73,5.17,1.17,0.21 | Option topic, text. |
| subheading_5 | 143 | 11 | 8.47,5.49,3.96,0.56 | + XX: Item label point, value, detail example XX feature mod |
| subheading_6 | 23 | 11.53 | 4.42,5.68,2.09,0.3 | Item label |
| heading_7 | 23 | 12 | 1.27,6.13,1.09,0.5 | XX content |
| label_12 | 7 | 12 | 2.61,6.18,0.67,0.2 | Detail |
| label_13 | 7 | 12 | 3.55,6.18,0.56,0.2 | Feature |
| label_14 | 29 | 12 | 4.45,6.18,1.34,0.4 | Module Summary/Sample |
| label_15 | 9 | 12 | 6.04,6.18,0.89,0.2 | Option |
| label_16 | 6 | 9.67 | 7.04,6.18,0.49,0.2 | ... |

Units: `unit_1` = label_2, label_3; `unit_2` = subheading_1, subheading_2, subheading_5; `unit_3` = number_1, number_2

## 28 cloud-architecture-values — Architecture box + 3 value statements

Center red-framed architecture grid with north/south captions; right: 3 red-titled value paragraphs.  
Use when: Product foundation with 3 value propositions.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 28)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| subtitle_1 | 66 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| label_1 | 12 | 10 | 9.2,0.18,1.02,0.18 | Sample |
| label_2 | 6 | 10 | 10.12,0.18,0.52,0.18 | XX |
| label_3 | 6 | 10 | 10.62,0.18,0.53,0.18 | XX |
| label_4 | 8 | 10 | 11.14,0.18,0.62,0.18 | XX |
| label_5 | 10 | 10 | 11.75,0.18,0.78,0.18 | Feature |
| heading_1 | 36 | 16 | 1.26,1.4,4.38,0.37 | 000+ topic text item |
| heading_2 | 39 | 14 | 7.84,1.47,4.2,0.4 | Module summary sample option topic |
| heading_3 | 21 | 14 | 2.34,1.77,2.21,0.34 | Sample option |
| body_1 | 220 | 10.5 | 7.77,1.8,4.34,0.71 | Text item: label point value detail example content feature  |
| subheading_1 | 34 | 13.99 | 1.65,2.45,3.62,0.34 | Label Point Value |
| subheading_2 | 69 | 12 | 0.79,3.02,1.63,0.8 | Point / XX / XX / XX |
| subheading_3 | 69 | 12 | 2.53,3.02,1.63,0.8 | Summary & XX / XX / XX / / XX / XX / XX |
| subheading_4 | 69 | 12 | 4.27,3.02,1.63,0.8 | Point value / XX / XX / XX / Feature |
| heading_4 | 52 | 14 | 8.0,2.9,3.88,0.4 | Label point value detail example content feature |
| body_2 | 176 | 10.5 | 7.77,3.37,4.65,0.53 | Option topic text item 00% label point value detail example  |
| subheading_5 | 69 | 12 | 0.79,3.91,1.63,0.8 | Detail example / XX / XX / XX |
| subheading_6 | 69 | 12 | 2.53,3.91,1.63,0.8 | XX summary / XX / Option |
| subheading_7 | 69 | 12 | 4.27,3.91,1.63,0.8 | Topic / XX / XX / XX |
| heading_5 | 39 | 14 | 7.84,4.37,4.2,0.4 | Summary XX option topic |
| body_3 | 220 | 10.5 | 7.77,4.7,4.34,0.71 | Topic XX Item label point value XX example content feature m |
| heading_6 | 151 | 14 | 0.8,5.33,5.3,0.74 | Text itemlabel |
| note_1 | 401 | 7 | 8.77,5.66,3.5,0.68 | Text item Label Point Value detail example content feature,  |
| heading_7 | 70 | 16 | 1.16,5.93,4.56,0.37 | Point value detail 000+ example, content, feature module sum |
| note_2 | 119 | 6.34 | 8.75,6.27,2.82,0.28 | (Sample option topic text item label) |

Units: `unit_1` = label_1, label_2, label_3, label_4, label_5; `unit_2` = heading_1, heading_3, subheading_1, subheading_2, subheading_3, subheading_4…; `unit_3` = heading_2, body_1, heading_4, body_2, heading_5, body_3; `unit_4` = note_1, note_2

## 29 legacy-to-modern-migration — Legacy -> modern migration

Left legacy stack, center modern architecture list with icons, right 3 red-headed paragraphs, KPI row.  
Use when: Migration / modernization stories.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 29)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| subtitle_1 | 66 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| label_1 | 13 | 10 | 9.2,0.21,1.05,0.11 | Feature |
| label_2 | 7 | 10 | 10.09,0.21,0.57,0.11 | XX |
| label_3 | 6 | 10 | 10.62,0.21,0.53,0.11 | XX |
| label_4 | 8 | 10 | 11.11,0.21,0.68,0.11 | XX |
| label_5 | 11 | 10 | 11.75,0.18,0.84,0.18 | Detail |
| subheading_1 | 25 | 14 | 3.52,1.2,2.75,0.35 | Label point value |
| heading_1 | 34 | 16 | 8.22,1.2,4.13,0.4 | Example content feature |
| body_1 | 144 | 10.5 | 8.25,1.58,4.08,0.5 | Module summary, sample, option topic text item / Label point |
| subheading_2 | 24 | 14 | 0.85,1.79,1.43,0.35 | Content feature module |
| body_2 | 88 | 10.5 | 3.92,1.79,2.44,0.41 | Sample option topic text item / Label point, value, detail e |
| subheading_3 | 92 | 11 | 6.53,1.8,0.34,4.68 | Module summary sample |
| subheading_4 | 92 | 11 | 7.04,1.8,0.34,4.68 | Option Topic&Text item |
| label_6 | 31 | 10.5 | 0.93,2.44,1.26,0.46 | Text item label |
| label_7 | 62 | 10.5 | 3.92,2.51,2.44,0.41 | Detail example content / Feature 0 module Summary 0 |
| heading_2 | 34 | 16 | 8.22,2.54,4.13,0.4 | Item label point value detail |
| subheading_5 | 44 | 12 | 3.1,2.63,0.27,3.2 | Detail example content |
| label_8 | 31 | 10.5 | 0.93,3.02,1.26,0.46 | Point |
| body_3 | 155 | 10.5 | 8.25,2.94,4.08,0.5 | Feature module summary sample option topic text item label p |
| label_9 | 62 | 10.5 | 3.92,3.25,2.44,0.41 | Option topic / Text, item, label, point value |
| label_10 | 31 | 10.5 | 0.93,3.61,1.26,0.46 | Value detail |
| body_4 | 116 | 10.5 | 3.92,3.97,2.44,0.41 | Sample option / Topic text, item, label, point, value detail |
| heading_3 | 25 | 16 | 8.73,3.89,3.11,0.4 | Module Summary&Sample |
| label_11 | 31 | 10.5 | 0.93,4.2,1.26,0.46 | Example |
| body_5 | 173 | 10.5 | 8.25,4.29,4.08,0.5 | Text, item label point, value detail example content feature |
| body_6 | 71 | 10.5 | 3.92,4.71,2.44,0.41 | Label point value detail / Example content, feature, module  |
| body_7 | 82 | 10.5 | 3.92,5.44,2.39,0.41 | Detail example content feature / Module summary, Sample opti |
| kpi_1 | 23 | 14 | 10.0,5.48,1.06,0.4 | 000 option / Topic text |
| kpi_2 | 23 | 14 | 11.22,5.48,1.06,0.4 | 00,000 XX / Label point |
| body_8 | 62 | 10.5 | 3.92,6.14,2.44,0.41 | Summary sample option / Topic Text, Item, label point value |

Units: `unit_1` = label_1, label_2, label_3, label_4, label_5; `unit_2` = heading_1, body_1, heading_2, body_3, heading_3, body_5

## 30 architecture-three-points — Architecture + 3 red-headed points

Left: grid architecture (source -> target), right: three red headings with bullet lists, logo + KPI strip.  
Use when: Technical solution with three explained benefits.  
Picture: `assets/library/thumbs/patterns-3.jpg` (tile 30)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| subtitle_1 | 66 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| label_1 | 13 | 10 | 9.2,0.21,1.05,0.11 | Sample |
| label_2 | 7 | 10 | 10.09,0.21,0.57,0.11 | XX |
| label_3 | 6 | 10 | 10.62,0.21,0.53,0.11 | XX |
| label_4 | 8 | 10 | 11.11,0.21,0.68,0.11 | XX |
| label_5 | 11 | 10 | 11.75,0.18,0.84,0.18 | Feature |
| heading_1 | 41 | 16 | 8.41,1.19,3.76,0.3 | Feature XX summary sample option topic |
| body_1 | 215 | 10.5 | 8.25,1.51,4.24,0.5 | Text item label: Point value detail example content feature  |
| heading_2 | 92 | 15.99 | 0.8,2.04,1.15,2.91 | Text item |
| heading_3 | 386 | 15.99 | 2.6,2.05,4.68,2.91 | XX / XX |
| subheading_1 | 59 | 11 | 0.86,2.39,1.02,1.02 | Example/Content / Feature |
| subheading_2 | 162 | 11 | 2.72,2.44,4.44,0.59 | Item label point |
| heading_4 | 44 | 16 | 8.58,2.49,3.42,0.4 | Label point value detail example content |
| note_1 | 88 | 7 | 2.0,2.61,0.61,0.94 | Text item |
| label_6 | 36 | 9 | 2.85,2.68,1.28,0.31 | Value detail |
| label_7 | 47 | 9 | 4.24,2.68,1.41,0.31 | Feature module summary sample XX topic text |
| label_8 | 36 | 9 | 5.76,2.68,1.28,0.31 | Example content |
| subheading_3 | 60 | 11 | 2.72,3.1,2.55,0.52 | Option topic |
| label_9 | 80 | 9 | 5.33,3.1,0.53,1.77 | XX feature modulesummary |
| note_2 | 131 | 8 | 5.92,3.1,0.65,1.77 | Example content feature |
| label_10 | 80 | 9 | 6.63,3.1,0.53,1.77 | Topic&Text |
| body_2 | 278 | 10.5 | 8.25,2.94,4.08,0.5 | Content feature module: Summary sample option topic text ite |
| subheading_4 | 71 | 11 | 0.86,3.56,1.02,1.26 | Value detail |
| note_3 | 88 | 7 | 2.0,3.72,0.61,0.94 | XX point |
| subheading_5 | 31 | 11 | 2.72,3.73,1.29,0.52 | Label point |
| subheading_6 | 27 | 11 | 4.11,3.73,1.17,0.52 | Value detail |
| note_4 | 19 | 8 | 5.38,3.59,0.43,0.47 | Sample XX |
| note_5 | 19 | 8 | 6.03,3.59,0.43,0.47 | XX (XX) |
| note_6 | 19 | 8 | 6.68,3.59,0.43,0.47 | Item Label&Point |
| heading_5 | 25 | 16 | 8.73,4.02,3.11,0.3 | Item label |
| subheading_7 | 62 | 11 | 2.72,4.35,2.56,0.52 | Text item |
| note_7 | 32 | 8 | 5.38,4.1,0.43,0.71 | Topic text |
| note_8 | 32 | 8 | 6.03,4.1,0.43,0.71 | Sample option |
| note_9 | 32 | 8 | 6.68,4.1,0.43,0.71 | Value Detail&Example |
| body_3 | 212 | 10.5 | 8.25,4.33,4.08,0.5 | Item label: Point, value detail, example content feature mod |
| heading_6 | 25 | 12 | 0.79,5.05,1.16,0.57 | Summary |
| note_10 | 44 | 7 | 2.0,5.1,0.61,0.48 | Module |
| heading_7 | 104 | 12 | 2.6,5.04,4.68,0.57 | Label |
| note_11 | 16 | 5.5 | 0.83,5.32,0.35,0.24 | Sample |
| note_12 | 12 | 5.5 | 1.2,5.32,0.28,0.24 | Option |
| note_13 | 20 | 5.5 | 1.49,5.32,0.43,0.24 | Topic |
| label_11 | 15 | 9 | 2.68,5.29,1.08,0.24 | Detail example |
| label_12 | 11 | 9 | 3.8,5.29,0.82,0.24 | XX feature |
| label_13 | 11 | 9 | 4.67,5.29,0.82,0.24 | Module |
| label_14 | 11 | 9 | 5.53,5.29,0.82,0.24 | Summary |
| label_15 | 11 | 9 | 6.39,5.29,0.82,0.24 | Sample |
| kpi_1 | 16 | 18 | 9.92,5.69,1.06,0.51 | 00% / Point value |
| kpi_2 | 19 | 18 | 11.05,5.69,1.06,0.51 | 00% / Detail example |
| note_14 | 77 | 8 | 10.39,6.41,2.31,0.28 | (Item label point value detail example) |

Units: `unit_1` = label_1, label_2, label_3, label_4, label_5; `unit_2` = heading_1, body_1, heading_4, body_2, heading_5, body_3

## 31 contents-3col-alt — Contents (3 columns, third active)

Same agenda layout with the third column active.  
Use when: Agenda repeat when entering section 3.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 31)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 46 | 14 | 1.36,2.97,2.39,0.47 | Value detail example content |
| subheading_2 | 46 | 14 | 5.47,2.97,2.39,0.47 | Text item label point |
| heading_1 | 58 | 14 | 9.23,2.97,3.11,0.47 | Feature module  / summary sample option |
| label_1 | 110 | 11 | 0.98,3.78,1.52,1.2 | Topic Text |
| label_2 | 110 | 11 | 2.59,3.78,1.52,1.2 | Item label point  / Value (Detail) |
| label_3 | 150 | 11 | 5.1,3.78,3.13,0.77 | Feature module summary sample |
| label_4 | 55 | 11 | 9.23,3.78,1.52,0.57 | Option |
| label_5 | 55 | 11 | 10.84,3.78,1.52,0.57 | Topic |
| label_6 | 73 | 11 | 5.1,4.63,1.52,0.77 | Sample Option Topic |
| label_7 | 73 | 11 | 6.71,4.63,1.52,0.77 | Text Item  / Label |
| label_8 | 55 | 11 | 9.23,4.42,1.52,0.57 | Text |
| label_9 | 55 | 11 | 10.84,4.42,1.52,0.57 | Item |
| label_10 | 110 | 11 | 0.98,5.06,1.52,1.2 | Example content |
| label_11 | 110 | 11 | 2.59,5.06,1.52,1.2 | Feature module summary |
| label_12 | 55 | 11 | 9.23,5.05,1.52,0.57 | Label |
| label_13 | 55 | 11 | 10.84,5.05,1.52,0.57 | Point |
| label_14 | 73 | 11 | 5.1,5.49,1.52,0.77 | Point Value  / Detail Example |
| label_15 | 73 | 11 | 6.71,5.49,1.52,0.77 | Content |
| label_16 | 18 | 11 | 9.22,5.37,1.52,0.36 | Content |
| label_17 | 18 | 11 | 10.83,5.37,1.52,0.36 | Feature |
| label_18 | 18 | 11 | 9.22,5.77,1.52,0.36 | Module & Summary |
| label_19 | 55 | 11 | 9.23,5.69,1.52,0.57 | Value |
| label_20 | 18 | 11 | 10.83,5.77,1.52,0.36 | Sample |
| label_21 | 55 | 11 | 10.84,5.69,1.52,0.57 | Detail XX |
| label_22 | 37 | 11 | 9.22,6.17,3.13,0.36 | Option Topic |

Units: `unit_1` = label_4, label_5, label_8, label_9, label_12, label_13…

## 32 phases-staircase-images — Three phases staircase with images

Three ascending phase panels with photos and labels; a highlighted final phase.  
Use when: Industry evolution in 3 phases.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 32)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 11 | 7 | 8.83,0.0,0.63,0.16 | Value |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Detail |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Example |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Sample |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Option |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Topic |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Value Detail |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Content |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Feature XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Summary |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Text |
| note_12 | 13 | 6 | 11.41,0.18,0.63,0.16 | Item & Label |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Point |
| subheading_1 | 118 | 16 | 0.68,3.98,7.37,0.45 | XX topic text item label point value XX example content.  /  |
| note_14 | 44 | 7 | 1.46,4.25,0.78,0.39 | XX |
| note_15 | 44 | 7 | 2.3,4.25,0.78,0.39 | Label point |
| note_16 | 44 | 7 | 3.14,4.25,0.78,0.39 | Value detail |
| number_1 | 4 | 18 | 9.23,4.06,0.66,0.3 | 0.0% |
| number_2 | 14 | 16 | 10.18,4.07,1.76,0.27 | XX000.0 point |
| kpi_1 | 66 | 16 | 7.98,4.77,4.02,0.56 | Text 0 / Item label point |
| kpi_2 | 34 | 16 | 4.27,5.43,2.91,0.52 | Feature 0 / Module summary sample |
| note_17 | 74 | 8 | 10.55,5.52,1.5,0.4 | Topic → / Text item/Label point |
| kpi_3 | 33 | 16 | 1.33,6.08,2.28,0.52 | Value 0 / Detail example content |
| note_18 | 16 | 8 | 4.37,6.11,0.79,0.13 | Example content |
| note_19 | 15 | 8 | 5.33,6.11,0.79,0.13 | Feature module |
| note_20 | 25 | 8 | 6.3,6.04,0.79,0.27 | Summary sample |
| note_21 | 33 | 8 | 9.65,6.1,0.68,0.42 | Text: / Item label → / Point value |
| label_1 | 6 | 12 | 0.57,6.73,0.2,0.52 | Detail |
| heading_1 | 24 | 16 | 9.42,6.91,1.12,0.71 | XX item / Label point / XX |
| label_2 | 55 | 9 | 4.76,7.32,1.86,0.4 | Example / (content feature module) |
| label_3 | 68 | 9 | 1.32,7.39,2.29,0.34 | XX sample option topic text |
| note_22 | 57 | 8 | 8.38,7.64,1.17,0.45 | Module: / Summary sample → / XX topic |
| note_23 | 57 | 8 | 10.42,7.64,1.17,0.45 | Detail: / Example → / Content feature |
| label_4 | 5 | 12 | 0.57,8.12,0.2,0.68 | Value |
| label_5 | 13 | 9 | 6.92,8.18,0.3,0.38 | Option / topic |
| note_24 | 49 | 8 | 9.0,8.67,1.01,0.4 | Module → / Summary sample option |
| note_25 | 41 | 8 | 10.11,8.67,0.86,0.4 | Detail → / Example content feature |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = subheading_1, note_14, note_15, note_16, number_1, number_2…

## 33 image-cards-platform — Image cards + platform base

Left logo wall and stats; three image columns with labels; platform layers underneath.  
Use when: Industry scenario slide: scenarios on top of a common platform.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 33)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 11 | 7 | 8.83,0.0,0.63,0.16 | Option |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Topic |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Text |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Detail |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Example |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Content |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Option Topic |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Item |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Label XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Value |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Feature |
| note_12 | 17 | 6 | 11.41,0.18,0.63,0.16 | Module & Summary |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Sample |
| heading_1 | 35 | 20 | 2.11,1.55,2.71,0.55 | 00% Value detail example content |
| subheading_1 | 14 | 16 | 5.53,1.42,1.77,0.27 | Text item |
| subheading_2 | 12 | 16 | 8.17,1.42,1.44,0.27 | Label point |
| subheading_3 | 22 | 16 | 10.33,1.42,2.07,0.27 | Value detail example |
| heading_2 | 7 | 12 | 2.08,2.03,0.67,0.27 | Sample |
| heading_3 | 29 | 20 | 2.11,2.17,2.71,0.55 | 000+ feature module summary |
| label_1 | 29 | 9 | 5.38,3.34,1.01,0.37 | Value detail |
| label_2 | 29 | 9 | 6.45,3.34,1.01,0.37 | Example content |
| label_3 | 29 | 9 | 7.85,3.34,1.01,0.37 | Topic text |
| label_4 | 29 | 9 | 8.92,3.34,1.01,0.37 | Item label |
| note_14 | 33 | 8 | 10.32,3.34,1.01,0.37 | Example content feature |
| label_5 | 29 | 9 | 11.39,3.34,1.01,0.37 | Module summary |
| label_6 | 29 | 9 | 5.38,3.76,1.01,0.37 | Feature module |
| label_7 | 29 | 9 | 6.45,3.76,1.01,0.37 | Summary sample option |
| label_8 | 29 | 9 | 7.85,3.76,1.01,0.37 | Point value |
| label_9 | 29 | 9 | 8.92,3.76,1.01,0.37 | Detail |
| label_10 | 29 | 9 | 10.32,3.76,1.01,0.37 | Sample option |
| label_11 | 29 | 9 | 11.39,3.76,1.01,0.37 | Topic text |
| heading_4 | 23 | 16 | 7.46,4.31,2.73,0.27 | Text item XX point |
| subheading_4 | 11 | 14 | 6.4,4.86,1.29,0.24 | Feature |
| subheading_5 | 10 | 14 | 10.2,4.86,1.08,0.24 | XX |
| label_12 | 23 | 9 | 5.22,5.14,0.83,0.37 | Topic |
| label_13 | 23 | 9 | 6.1,5.14,0.83,0.37 | XX |
| label_14 | 23 | 9 | 6.98,5.14,0.83,0.37 | XX |
| label_15 | 23 | 9 | 7.87,5.14,0.83,0.37 | Sample option |
| label_16 | 23 | 9 | 5.83,5.71,0.83,0.37 | Label |
| label_17 | 23 | 9 | 6.7,5.71,0.83,0.37 | Item |
| label_18 | 23 | 9 | 7.57,5.71,0.83,0.37 | Point |
| subheading_6 | 16 | 16 | 7.96,5.89,1.86,0.27 | Content feature |
| label_19 | 9 | 11 | 4.03,6.32,0.76,0.33 | ... |
| label_20 | 26 | 11 | 6.11,6.26,1.5,0.19 | XX/Summary sample option |
| label_21 | 13 | 11 | 7.97,6.32,0.94,0.19 | XX text item |
| label_22 | 31 | 11 | 9.31,6.22,1.31,0.37 | Label point |
| label_23 | 18 | 11 | 10.81,6.27,1.06,0.19 | XX detail example |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = heading_1, heading_3; `unit_3` = label_12, label_13, label_14, label_15; `unit_4` = label_16, label_17, label_18

## 34 scatter-chart-maturity — Scatter chart with zones

Full-width scatter/curve chart with country flags, three zone labels and callouts.  
Use when: Benchmark / maturity positioning of many entities.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 34)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Module |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Summary |
| note_3 | 11 | 7 | 10.12,0.0,0.63,0.16 | Sample |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Label |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Point |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Value |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Module Summary |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Option |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Topic XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Item |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Detail |
| note_12 | 18 | 6 | 11.41,0.18,0.63,0.16 | Example & Content |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Feature |
| subheading_1 | 55 | 12 | 0.75,1.38,0.27,4.11 | Value detail/Example |
| note_14 | 35 | 8 | 1.04,1.4,0.13,1.01 | (Content feature module summary) |
| note_15 | 11 | 6 | 7.52,1.78,0.16,0.38 | Topic Text |
| note_16 | 8 | 6 | 8.05,1.66,0.14,0.32 | Module |
| note_17 | 6 | 6 | 7.06,2.18,0.1,0.17 | Module |
| note_18 | 15 | 6 | 6.84,2.28,0.1,0.17 | Summary Sample |
| note_19 | 5 | 6 | 8.37,2.39,0.1,0.25 | Point |
| note_20 | 7 | 6 | 5.59,2.72,0.1,0.34 | Summary |
| note_21 | 5 | 6 | 6.26,2.8,0.1,0.17 | Value |
| note_22 | 11 | 6 | 8.77,2.74,0.1,0.17 | Item Label |
| label_1 | 84 | 9 | 10.06,2.7,1.42,0.61 | Label point value / Detail XX content feature module |
| label_2 | 44 | 10.5 | 11.74,2.69,0.73,0.63 | Example content / Feature → Module summary |
| note_23 | 7 | 6 | 5.04,3.13,0.1,0.25 | Summary |
| note_24 | 24 | 6 | 6.72,3.02,0.1,0.25 | Detail Example Content |
| note_25 | 5 | 6 | 6.95,3.06,0.1,0.17 | Point |
| note_26 | 6 | 6 | 7.24,2.97,0.1,0.17 | Option |
| note_27 | 5 | 6 | 7.42,2.86,0.1,0.17 | Label |
| note_28 | 5 | 6 | 7.73,3.08,0.1,0.25 | Value |
| note_29 | 4 | 6 | 7.98,3.11,0.1,0.25 | Item |
| note_30 | 5 | 6 | 8.19,2.87,0.1,0.17 | Value |
| note_31 | 7 | 6 | 4.57,3.29,0.1,0.36 | Feature |
| note_32 | 9 | 6 | 4.21,3.57,0.1,0.25 | Textüitem |
| note_33 | 7 | 6 | 6.49,3.48,0.1,0.25 | Feature |
| note_34 | 5 | 6 | 2.73,3.93,0.1,0.39 | Point |
| note_35 | 7 | 6 | 3.58,3.87,0.1,0.42 | Detail |
| note_36 | 7 | 6 | 3.87,3.8,0.1,0.42 | Label |
| note_37 | 6 | 6 | 5.24,3.83,0.1,0.17 | Module |
| note_38 | 16 | 6 | 5.46,3.91,0.1,0.17 | Example Content |
| note_39 | 6 | 6 | 5.81,3.85,0.1,0.17 | Detail |
| body_1 | 96 | 9 | 9.49,4.0,1.32,0.76 | Summary sample option XX text / Item Label point value detai |
| note_40 | 6 | 6 | 1.89,4.23,0.09,0.38 | Sample |
| note_41 | 4 | 6 | 2.26,4.25,0.08,0.34 | Text |
| note_42 | 7 | 6 | 2.98,4.28,0.1,0.34 | Content |
| note_43 | 5 | 6 | 3.28,4.18,0.1,0.34 | Topic |
| note_44 | 7 | 6 | 5.09,4.06,0.1,0.42 | Sample |
| label_3 | 34 | 10.5 | 11.14,4.13,0.84,0.45 | Sample option / Topic → Text item |
| note_45 | 6 | 6 | 2.52,4.43,0.1,0.25 | Option |
| note_46 | 6 | 6 | 4.59,4.48,0.1,0.34 | Option |
| note_47 | 5 | 6 | 4.22,4.95,0.1,0.17 | Topic |
| note_48 | 6 | 6 | 4.8,4.68,0.1,0.25 | Sample |
| note_49 | 20 | 7 | 7.53,4.8,1.07,0.18 | Topic text item |
| note_50 | 7 | 6 | 2.18,5.23,0.1,0.25 | Summary |
| note_51 | 6 | 6 | 2.48,5.22,0.1,0.34 | Module |
| note_52 | 7 | 6 | 3.43,5.06,0.1,0.35 | Example |
| note_53 | 9 | 7 | 7.53,5.1,0.45,0.13 | XX option |
| note_54 | 7 | 6 | 2.77,5.25,0.1,0.34 | Feature |
| note_55 | 6 | 6 | 3.08,5.28,0.1,0.25 | Option |
| note_56 | 12 | 7 | 7.53,5.37,0.22,0.13 | Label/Point |
| label_4 | 33 | 10.5 | 2.01,5.77,1.72,0.24 | Content feature module/summary |
| label_5 | 28 | 10.5 | 4.59,5.76,1.72,0.24 | Point value detail/example |
| label_6 | 23 | 10.5 | 7.04,5.77,1.72,0.24 | Topic text item/label |
| body_2 | 61 | 10.5 | 6.73,6.34,2.46,0.18 | Sample option topic text item (label point value detail) |
| note_57 | 268 | 8 | 0.86,6.64,7.98,0.27 | * Text: XX 0000, Label Point value Detail Example; XX Featur |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = note_49, note_53, note_56

## 35 three-column-curve — Three columns + curve + three bottoms

Three headed columns with stats, a progression curve in the middle and three icon captions below.  
Use when: Macro trend with three stages and three drivers.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 35)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 77 | 7 | -0.13,0.06,2.01,0.24 | Value detail example content  / Feature module |
| note_2 | 13 | 6 | 8.83,0.0,0.63,0.16 | Summary |
| note_3 | 13 | 6 | 9.47,0.0,0.63,0.16 | Sample |
| note_4 | 11 | 7 | 10.12,0.0,0.63,0.16 | Option |
| note_5 | 13 | 6 | 10.77,0.0,0.63,0.16 | Point |
| note_6 | 13 | 6 | 11.41,0.0,0.63,0.16 | Value |
| note_7 | 13 | 6 | 12.06,0.0,0.63,0.16 | Detail |
| note_8 | 41 | 6 | 12.71,0.0,0.63,0.34 | Summary Sample |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_9 | 13 | 6 | 8.83,0.18,0.63,0.16 | Topic |
| note_10 | 13 | 6 | 9.47,0.18,0.63,0.16 | Text XX |
| note_11 | 13 | 6 | 10.12,0.18,0.63,0.16 | Label |
| note_12 | 13 | 6 | 10.77,0.18,0.63,0.16 | Example |
| note_13 | 18 | 6 | 11.41,0.18,0.63,0.16 | Content & Feature |
| note_14 | 13 | 6 | 12.06,0.18,0.63,0.16 | Module |
| heading_1 | 51 | 16 | 5.54,1.41,2.24,0.27 | Value detail 00% example content feature module |
| heading_2 | 36 | 13 | 0.8,1.77,3.63,0.33 | Text item |
| heading_3 | 36 | 13 | 4.85,1.77,3.63,0.33 | Text item |
| heading_4 | 36 | 13 | 8.9,1.76,3.63,0.33 | Option topic |
| label_1 | 80 | 10 | 1.1,2.23,3.03,0.38 | Label point value: 0%↑ / Detail example content: 0%↑ |
| label_2 | 40 | 10 | 5.15,2.23,3.03,0.17 | Label point: 0.0%↑ |
| body_1 | 86 | 10 | 9.2,2.23,3.03,0.38 | Value detail example content feature XX: 00%+ / Summary samp |
| note_15 | 72 | 8 | 9.83,2.84,2.69,0.13 | Feature: Module Summary; Sample option Topic text Item Label |
| note_16 | 34 | 8 | 1.2,3.53,2.11,0.13 | Value detail example content |
| note_17 | 18 | 8 | 1.2,3.7,0.45,0.13 | XX module summary |
| subheading_1 | 15 | 12 | 6.16,3.53,1.45,0.2 | Option topic |
| subheading_2 | 44 | 12 | 8.22,3.53,3.94,0.2 | Text item label point |
| subheading_3 | 18 | 12 | 1.58,3.9,1.7,0.2 | Summary sample |
| note_18 | 7 | 7 | 4.56,3.98,0.28,0.11 | Content |
| note_19 | 24 | 7 | 8.56,3.97,0.68,0.09 | Feature Module Summary |
| note_20 | 5 | 7 | 3.52,4.29,0.28,0.11 | Topic |
| note_21 | 5 | 7 | 6.31,4.15,0.28,0.11 | Point |
| note_22 | 13 | 7 | 6.88,4.26,0.19,0.11 | Option Topic |
| note_23 | 5 | 7 | 7.28,4.15,0.28,0.11 | Point |
| note_24 | 7 | 7 | 8.0,4.14,0.19,0.11 | Content |
| note_25 | 5 | 7 | 8.55,4.34,0.19,0.11 | Label |
| note_26 | 11 | 7 | 9.44,4.25,0.19,0.11 | Item Label |
| note_27 | 7 | 7 | 10.06,4.11,0.19,0.11 | Example |
| note_28 | 4 | 7 | 11.44,4.06,0.28,0.11 | Text |
| note_29 | 7 | 8 | 1.5,4.57,0.19,0.11 | Feature |
| note_30 | 7 | 7 | 2.08,4.43,0.28,0.11 | Summary |
| note_31 | 6 | 7 | 2.43,4.51,0.19,0.11 | Sample |
| note_32 | 4 | 7 | 3.02,4.54,0.19,0.11 | Item |
| note_33 | 4 | 7 | 3.48,4.52,0.19,0.11 | Text |
| note_34 | 7 | 7 | 4.19,4.46,0.19,0.11 | Example |
| note_35 | 6 | 7 | 6.86,4.64,0.37,0.11 | Option |
| note_36 | 6 | 7 | 8.1,4.55,0.37,0.11 | Detail |
| note_37 | 13 | 7 | 9.36,4.4,0.19,0.11 | Value Detail |
| note_38 | 6 | 7 | 1.91,4.72,0.19,0.11 | Module |
| note_39 | 5 | 7 | 4.35,4.66,0.28,0.11 | Value |
| note_40 | 6 | 7 | 6.08,4.65,0.19,0.11 | Sample |
| subheading_4 | 13 | 11 | 1.86,5.01,0.81,0.19 | Option topic |
| subheading_5 | 9 | 12 | 5.19,5.01,0.85,0.2 | Text item |
| heading_5 | 12 | 14 | 9.53,4.99,0.96,0.24 | Label point |
| heading_6 | 21 | 12 | 1.41,5.84,1.93,0.2 | Sample option topic |
| heading_7 | 57 | 12 | 4.69,5.84,3.04,0.21 | Detail example content feature module summary sample |
| heading_8 | 31 | 12 | 9.1,5.84,2.79,0.15 | Text item, label point value |
| label_3 | 48 | 11 | 1.06,6.35,2.05,0.19 | Text item, label point, value detail example |
| body_2 | 62 | 11 | 4.07,6.35,3.08,0.19 | Content feature module, summary sample, option topic text |
| body_3 | 81 | 11 | 8.39,6.35,3.61,0.19 | 0Item, Label, point, XX/XX, example content feature, module  |

Units: `unit_1` = note_2, note_3, note_4, note_5, note_6, note_7…

## 36 customer-case-kpi — Customer case with KPIs

Customer intro bar, timeline of steps, center diagram and KPI circles.  
Use when: Customer success story (who, what, results).  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 36)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 77 | 7 | -0.13,0.06,2.01,0.24 | Option topic text item label point |
| note_2 | 13 | 6 | 8.83,0.0,0.63,0.16 | Module |
| note_3 | 13 | 6 | 9.47,0.0,0.63,0.16 | Summary |
| note_4 | 11 | 7 | 10.12,0.0,0.63,0.16 | Sample |
| note_5 | 13 | 6 | 10.77,0.0,0.63,0.16 | Label |
| note_6 | 13 | 6 | 11.41,0.0,0.63,0.16 | Point |
| note_7 | 13 | 6 | 12.06,0.0,0.63,0.16 | Value |
| note_8 | 41 | 6 | 12.71,0.0,0.63,0.34 | Module Summarysample |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_9 | 13 | 6 | 8.83,0.18,0.63,0.16 | Option |
| note_10 | 13 | 6 | 9.47,0.18,0.63,0.16 | Topic XX |
| note_11 | 13 | 6 | 10.12,0.18,0.63,0.16 | Item |
| note_12 | 13 | 6 | 10.77,0.18,0.63,0.16 | Detail |
| note_13 | 18 | 6 | 11.41,0.18,0.63,0.16 | Example & Content |
| note_14 | 13 | 6 | 12.06,0.18,0.63,0.16 | Feature |
| body_1 | 694 | 11 | 2.68,1.63,9.65,0.54 | Feature module summary sample option topic text item label p |
| subheading_1 | 22 | 14 | 0.89,1.78,1.56,0.24 | Value detail Example |
| heading_1 | 38 | 14 | 0.89,2.89,4.06,0.24 | 0000–0000: feature module |
| number_1 | 4 | 14 | 8.19,2.92,0.56,0.24 | 00%+ |
| label_1 | 14 | 10 | 8.96,2.95,0.99,0.17 | topic XX item |
| number_2 | 3 | 14 | 10.62,2.92,0.36,0.24 | 00+ |
| label_2 | 33 | 10 | 11.25,2.86,1.23,0.34 | label point / Value detail |
| heading_2 | 41 | 12 | 1.04,3.2,3.74,0.2 | Text item label point value |
| heading_3 | 75 | 12 | 5.23,3.41,2.02,0.61 | Feature Module. 0000 summary sample option Topic text Item l |
| label_3 | 11 | 12 | 1.49,3.7,1.1,0.24 | Detail |
| label_4 | 11 | 12 | 2.66,3.7,1.1,0.24 | Example |
| label_5 | 11 | 12 | 3.83,3.7,1.1,0.24 | XX |
| label_6 | 3 | 11 | 2.84,3.89,0.15,0.19 | ... |
| note_15 | 33 | 7 | 7.87,3.84,0.7,0.24 | Detail Example content Feature |
| note_16 | 18 | 7 | 8.92,3.84,0.52,0.24 | Item label Point |
| note_17 | 18 | 7 | 9.89,3.84,0.52,0.24 | Point Value |
| note_18 | 38 | 7 | 10.69,3.84,0.86,0.24 | Sample Option topic Text item Label |
| note_19 | 56 | 7 | 11.72,3.84,0.75,0.24 | Value Detail example Content feature Module Summary |
| body_2 | 89 | 10 | 1.21,4.27,3.41,0.17 | Summary sample option topic text item label point value 00 d |
| body_3 | 215 | 9 | 5.36,4.31,1.76,1.07 | Point value detail example content feature module summary. S |
| note_20 | 18 | 8 | 8.66,4.2,1.14,0.19 | Feature Module |
| note_21 | 10 | 8 | 9.74,4.21,0.65,0.18 | Summary |
| subheading_2 | 30 | 11 | 1.72,4.88,2.55,0.17 | Module summary sample option |
| note_22 | 52 | 6 | 7.83,4.65,0.79,0.31 | Example content feature |
| note_23 | 52 | 6 | 8.67,4.65,0.79,0.31 | Option topic text |
| note_24 | 52 | 6 | 9.52,4.65,0.79,0.31 | Item label point value |
| note_25 | 66 | 6 | 10.36,4.65,0.99,0.31 | Module 0.0 summary sample |
| note_26 | 52 | 6 | 11.4,4.65,0.79,0.31 | Detail XX content |
| note_27 | 66 | 7 | 8.32,5.36,3.45,0.2 | Point Value / XX / XX / XX... |
| label_7 | 3 | 11 | 1.18,5.69,0.31,0.19 | ... |
| label_8 | 3 | 11 | 4.18,5.69,0.31,0.19 | ... |
| note_28 | 72 | 7 | 8.32,5.82,3.45,0.2 | Feature module summary Sample (Option) Topic / Text / Item / |
| note_29 | 66 | 7 | 8.32,5.59,3.45,0.2 | Sample Option topic / Text item... |
| subheading_3 | 115 | 11 | 0.69,6.15,4.45,0.37 | Content feature module summary sample option topic text item |
| subheading_4 | 60 | 11 | 8.82,6.29,2.55,0.37 | Label point / Value detail example content feature |

Units: `unit_1` = note_2, note_3, note_4, note_5, note_6, note_7…; `unit_2` = heading_1, heading_2, label_3, label_4, label_5, label_6…; `unit_3` = number_1, label_1, number_2, label_2; `unit_4` = heading_3, body_3; `unit_5` = note_15, note_16, note_17, note_18, note_19; `unit_6` = note_20, note_21; `unit_7` = note_22, note_23, note_24, note_25, note_26; `unit_8` = label_7, label_8

## 37 three-big-number-columns — Three big-number columns

Three red headings with big red numbers and growth, descriptions and logos underneath.  
Use when: Three market forces or impact areas with headline metrics.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 37)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Text |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Item |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Label |
| note_4 | 11 | 7 | 10.77,0.0,0.63,0.16 | Content |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Feature |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Module |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Text / Item |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Point |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Value XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Example |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Summary |
| note_12 | 16 | 6 | 11.41,0.18,0.63,0.16 | Sample & Option |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Topic |
| subtitle_1 | 66 | 24 | 0.8,0.5,11.74,0.69 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 27 | 24 | 1.42,1.53,2.5,0.81 | Point value |
| heading_2 | 27 | 24 | 5.44,1.53,2.5,0.81 | Detail example |
| number_1 | 14 | 11 | 5.94,1.6,0.63,0.19 | Label00-Point |
| number_2 | 13 | 14 | 6.86,1.55,0.83,0.24 | Value0Detail |
| heading_3 | 27 | 24 | 9.48,1.53,2.5,0.81 | Content feature |
| subheading_1 | 69 | 11 | 1.21,2.25,2.86,0.47 | Example content / Feature module / Summary sample |
| subheading_2 | 34 | 11 | 5.23,2.34,2.86,0.29 | Topic text |
| subheading_3 | 34 | 11 | 9.27,2.34,2.86,0.29 | Item label |
| subheading_4 | 27 | 11 | 5.51,2.65,1.15,0.39 | 0.00 topic text |
| heading_4 | 22 | 14 | 6.65,2.6,1.21,0.49 | 00 content feature |
| number_3 | 14 | 11 | 10.07,2.8,1.2,0.34 | 00%       00% |
| number_4 | 4 | 9 | 1.98,3.13,0.34,0.15 | 0000 |
| number_5 | 8 | 9 | 2.78,3.13,0.59,0.15 | 0000 |
| number_6 | 4 | 9 | 5.92,3.13,0.34,0.15 | 0000 |
| number_7 | 12 | 9 | 6.73,3.13,0.88,0.24 | 0000 (item) |
| number_8 | 4 | 9 | 10.11,3.13,0.28,0.15 | 0000 |
| number_9 | 13 | 9 | 10.64,3.13,0.85,0.15 | 0000 (value) |
| label_1 | 46 | 10 | 1.76,3.52,1.76,0.34 | Feature module summary sample option |
| label_2 | 46 | 10 | 5.78,3.52,1.76,0.34 | Module summary sample option |
| label_3 | 46 | 10 | 9.82,3.52,1.76,0.34 | Option topic text item label point |
| body_1 | 285 | 9 | 0.76,4.05,3.83,0.76 | Detail example content feature module summary sample option  |
| body_2 | 298 | 9 | 5.01,4.05,3.32,0.91 | XX point value detail example content feature module summary |
| body_3 | 298 | 9 | 9.01,4.05,3.35,0.91 | XX item label point value detail example content feature mod |
| body_4 | 150 | 10.5 | 1.17,5.84,2.94,0.8 | 00Label XX value detail / Example 00 content feature module  |
| body_5 | 150 | 10.5 | 5.19,5.84,2.94,0.8 | Value detail example content / Feature module 000+ summary / |
| body_6 | 161 | 10.5 | 9.09,5.84,3.22,0.8 | 00 value detail example content / Feature module summary sam |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = number_1, number_2

## 38 eras-map-chart — Eras map + regional bar chart

Upper area: three eras with app icons; lower area: bar chart by region; red takeaway sentence.  
Use when: Market evolution plus regional comparison.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 38)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Value |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Detail |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Example |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Sample |
| note_5 | 11 | 7 | 11.41,0.0,0.63,0.16 | Option |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Topic |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Value / Detail |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Content |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Feature XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Summary |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Text |
| note_12 | 13 | 6 | 11.41,0.18,0.63,0.16 | Item & Label |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Point |
| heading_1 | 80 | 16 | 3.02,1.32,7.55,0.37 | Detail example content feature XX summary, sample option top |
| subheading_1 | 11 | 16 | 0.89,1.47,0.23,1.63 | Text item |
| label_1 | 11 | 10.5 | 9.0,1.87,0.84,0.18 | XX module: |
| label_2 | 11 | 10.5 | 10.03,1.87,0.84,0.18 | XX sample: |
| label_3 | 14 | 10.5 | 11.04,1.87,0.84,0.18 | Option topic: |
| label_4 | 12 | 10.5 | 5.27,2.06,1.02,0.18 | Text item: |
| label_5 | 19 | 10.5 | 6.27,2.06,1.02,0.18 | Label0Point value: |
| label_6 | 18 | 10.5 | 7.3,2.06,1.02,0.18 | Detail & Example: |
| label_7 | 12 | 10.5 | 1.74,2.31,1.01,0.22 | Topic: |
| label_8 | 10 | 10.5 | 3.26,2.3,0.84,0.27 | Option: |
| label_9 | 12 | 10.5 | 1.65,2.72,1.01,0.24 | Content: |
| label_10 | 10 | 10.5 | 3.54,2.73,0.84,0.27 | Example: |
| label_11 | 20 | 10.5 | 9.07,2.93,1.64,0.18 | Label point: |
| label_12 | 13 | 10.5 | 10.7,2.93,1.12,0.18 | XX item: |
| label_13 | 10 | 10.5 | 5.53,3.18,0.84,0.18 | Content: |
| subheading_2 | 19 | 12 | 2.78,3.45,1.02,0.2 | Feature 0.0 module |
| subheading_3 | 19 | 12 | 6.23,3.65,1.03,0.2 | Summary 0.0 sample |
| subheading_4 | 11 | 12 | 10.13,3.74,0.52,0.2 | XX content |
| heading_2 | 111 | 16 | 1.12,4.05,11.5,0.37 | Value Detail example content feature module summary, sample  |
| subheading_5 | 12 | 16 | 0.89,4.79,0.22,1.63 | Label point |
| note_14 | 12 | 8 | 2.57,4.66,0.71,0.24 | Label point |
| note_15 | 13 | 8 | 2.57,4.99,0.71,0.24 | Value detail |
| note_16 | 16 | 8 | 2.57,5.32,0.71,0.24 | Example content |
| note_17 | 15 | 8 | 2.57,5.65,0.71,0.24 | Feature module |
| note_18 | 15 | 8 | 2.57,5.98,0.71,0.24 | Summary sample |
| subheading_6 | 11 | 13 | 1.94,6.39,1.15,0.21 | Option |
| subheading_7 | 12 | 13 | 4.17,6.38,1.26,0.23 | Topic |
| subheading_8 | 12 | 13 | 6.02,6.38,1.26,0.23 | Text |
| subheading_9 | 12 | 13 | 7.71,6.38,1.26,0.23 | Item |
| subheading_10 | 12 | 13 | 9.3,6.38,1.26,0.23 | Label Point |
| subheading_11 | 13 | 13 | 10.88,6.38,1.26,0.23 | Value Detail |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…

## 39 icon-row-two-cards — Icon row + two value cards

Top row of 6 icon labels, a center partnership bridge, and two cards with stats and 5 pillars.  
Use when: Partner/customer value proposition, GTM model.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 39)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Module |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Summary |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Sample |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Label |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Point |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Value |
| note_7 | 23 | 7 | 12.71,0.0,0.63,0.34 | Module Summary |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Option |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Topic XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Item |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Detail |
| note_12 | 18 | 6 | 11.41,0.18,0.63,0.16 | Example & Content |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Feature |
| label_1 | 8 | 10 | 2.1,1.79,0.68,0.17 | Feature |
| label_2 | 9 | 10 | 3.78,1.91,0.74,0.17 | Module |
| label_3 | 15 | 10 | 5.35,1.95,1.02,0.17 | Summary Sample |
| label_4 | 4 | 10 | 9.07,1.92,0.39,0.17 | Text |
| label_5 | 6 | 10 | 10.66,1.78,0.51,0.17 | Topic |
| label_6 | 12 | 10 | 7.12,1.96,0.97,0.17 | Option |
| subheading_1 | 48 | 16 | 3.75,2.67,5.83,0.27 | Sample option topic text item label point |
| heading_1 | 38 | 14 | 3.49,3.36,2.02,0.69 | Example |
| subheading_2 | 78 | 12 | 5.94,3.43,1.46,1.01 | Item label / Point value / Detail example / Content feature |
| heading_2 | 38 | 14 | 7.83,3.36,2.02,0.69 | Content |
| heading_3 | 20 | 16 | 2.36,4.47,2.49,0.27 | Text item label |
| heading_4 | 13 | 16 | 9.05,4.46,1.4,0.27 | Value detail |
| subheading_3 | 90 | 12 | 1.14,4.92,4.92,0.2 | Point value detail example content feature module summary sa |
| subheading_4 | 95 | 12 | 7.59,4.92,4.32,0.4 | Example content feature module summary sample option topic |
| heading_5 | 11 | 12 | 7.14,5.53,1.06,0.2 | Summary |
| heading_6 | 6 | 12 | 8.29,5.53,0.64,0.2 | Module |
| heading_7 | 7 | 12 | 10.91,5.53,0.5,0.2 | Feature |
| heading_8 | 7 | 12 | 11.74,5.53,0.68,0.2 | Content |
| kpi_1 | 27 | 18 | 1.37,5.62,1.96,0.61 | 000+ / Item label |
| kpi_2 | 27 | 18 | 3.89,5.72,1.92,0.61 | 00+ / Point value detail |
| label_7 | 33 | 9 | 7.25,5.78,0.75,0.45 | Label point value |
| label_8 | 55 | 9 | 8.13,5.78,0.96,0.61 | Detail example content feature module summary |
| subheading_5 | 11 | 12 | 9.51,5.73,0.76,0.35 | Text / -item |
| label_9 | 51 | 9 | 10.71,5.78,0.89,0.61 | Sample option topic text item label |
| label_10 | 44 | 9 | 11.7,5.78,0.77,0.61 | Point value detail example |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = label_1, label_2, label_3, label_4, label_5, label_6; `unit_3` = heading_5, heading_6, heading_7, heading_8, label_7, label_8…

## 40 closing — Closing (Thank you)

Thank-you page with mission line, copyright and logo (all from the master).  
Use when: Always the last slide. No editable text needed.  
Picture: `assets/library/thumbs/patterns-4.jpg` (tile 40)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|

## 41 stages-roadmap-rows — Stages + dated rows

Left: three stacked stages linked by red arrows; right: three red-tagged rows with year columns; bottom: three circle callouts.  
Use when: Bridging two worlds (digital → physical) with a dated outlook per track.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 41)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 130 | 24 | 0.8,0.57,11.66,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 147 | 12 | 0.85,1.52,4.81,0.43 | Point XX detail example content feature module summary sampl |
| label_1 | 38 | 10 | 6.89,1.52,1.49,0.34 | Item XX |
| body_1 | 111 | 10 | 8.43,1.52,3.77,0.34 | Module summary sample option XXText000,000, item label point |
| number_1 | 4 | 9 | 7.83,1.89,0.36,0.15 | 0000 |
| number_2 | 4 | 9 | 9.53,1.89,0.36,0.15 | 0000 |
| number_3 | 4 | 9 | 11.07,1.89,0.36,0.15 | 0000 |
| subheading_2 | 7 | 12 | 2.08,2.07,0.67,0.17 | Detail |
| subheading_3 | 7 | 12 | 2.08,2.07,0.67,0.17 | Example |
| subheading_4 | 7 | 12 | 2.08,2.07,0.67,0.17 | Content |
| note_1 | 71 | 6 | 7.22,2.2,1.6,0.2 | Option topic text item label point value, detail example |
| note_2 | 23 | 7 | 7.48,2.05,1.07,0.12 | Module Summary sample |
| note_3 | 48 | 7 | 8.91,2.05,1.6,0.12 | Content Feature module summary Sample option |
| note_4 | 71 | 6 | 8.91,2.2,1.6,0.2 | Module summary sample option topic text |
| note_5 | 29 | 7 | 10.6,2.05,1.41,0.12 | Topic Text item Label point |
| note_6 | 57 | 6 | 10.6,2.2,1.3,0.2 | Value detail, example content, feature. |
| subheading_5 | 71 | 14 | 1.02,2.31,2.57,0.82 | Summary XX / Option Topic Text |
| note_7 | 12 | 7 | 3.59,2.52,0.68,0.12 | Text Item |
| note_8 | 24 | 7 | 3.66,2.28,0.58,0.24 | Content feature module |
| label_2 | 16 | 9 | 4.29,2.51,0.6,0.41 | XX / + / Topic |
| note_9 | 16 | 7 | 4.98,2.41,0.45,0.24 | Summary sample |
| label_3 | 19 | 10 | 6.89,2.64,1.49,0.31 | Content feature |
| label_4 | 101 | 10 | 8.43,2.58,3.76,0.34 | Topic0 text item label point value detail example 0000 |
| note_10 | 17 | 7 | 4.13,3.1,0.95,0.12 | Module summary |
| number_4 | 8 | 9 | 7.97,2.88,0.6,0.15 | 0000 |
| kpi_1 | 22 | 7 | 7.97,3.03,0.6,0.35 | Sample0 / Option topic |
| kpi_2 | 30 | 7 | 8.96,3.04,0.71,0.35 | Text Item0 / Label point value |
| number_5 | 8 | 9 | 9.01,2.88,0.6,0.15 | 0000 |
| note_11 | 34 | 7 | 10.06,3.03,0.6,0.24 | Detail example / Content0 feature |
| number_6 | 8 | 9 | 10.06,2.88,0.6,0.15 | 0000 |
| kpi_3 | 31 | 7 | 11.07,3.03,0.71,0.35 | Module0 / Summary sample option |
| number_7 | 8 | 9 | 11.1,2.88,0.6,0.15 | 0000 |
| heading_1 | 33 | 14 | 1.14,3.41,2.25,0.24 | Detail example content feature |
| label_5 | 19 | 10 | 6.89,3.73,1.49,0.3 | Point value |
| label_6 | 99 | 10 | 8.46,3.69,3.7,0.34 | Module summary sample option topic text item label |
| subheading_6 | 71 | 14 | 1.02,3.98,2.57,0.82 | Detail XX / Content Feature Module |
| note_12 | 22 | 7 | 3.61,4.12,0.58,0.24 | Option topic text |
| label_7 | 16 | 9 | 4.29,4.19,0.6,0.41 | XX / + / XX |
| note_13 | 16 | 7 | 4.97,4.12,0.47,0.24 | Item label |
| note_14 | 55 | 7 | 7.47,4.23,1.37,0.24 | Point value / Detail example, content feature module |
| number_8 | 5 | 9 | 7.96,4.07,0.39,0.15 | 0000 |
| note_15 | 46 | 7 | 9.15,4.23,1.13,0.24 | Point value detail / Example content feature |
| number_9 | 5 | 9 | 9.52,4.07,0.39,0.15 | 0000 |
| note_16 | 53 | 7 | 10.58,4.23,1.39,0.35 | Summary sample option / Topic text, item label |
| number_10 | 5 | 9 | 11.08,4.07,0.39,0.15 | 0000 |
| note_17 | 20 | 7 | 4.3,4.81,0.55,0.24 | Detail example |
| heading_2 | 24 | 14 | 1.16,5.11,2.13,0.24 | Item label point value |
| subheading_7 | 71 | 14 | 1.02,5.66,2.57,0.82 | Text XX / Label Point Value |
| note_18 | 6 | 8 | 3.77,5.84,0.36,0.13 | Module |
| note_19 | 7 | 8 | 5.03,5.84,0.36,0.13 | Summary |
| label_8 | 21 | 10 | 7.14,5.7,1.58,0.17 | Value detail |
| body_2 | 89 | 10 | 8.66,5.62,2.29,0.34 | Example content feature module summary, sample option topic  |
| label_9 | 34 | 10 | 10.91,5.62,1.33,0.34 | Value detail |
| label_10 | 4 | 9 | 4.4,6.0,0.36,0.14 | XX |
| note_20 | 59 | 8 | 7.04,6.34,1.78,0.27 | Sample option topic text item label point value detail |
| label_11 | 13 | 9 | 7.46,6.15,0.94,0.15 | Label point |
| note_21 | 58 | 8 | 8.92,6.34,1.78,0.27 | Example content feature module summary sample option |
| label_12 | 25 | 9 | 9.09,6.15,1.44,0.15 | Example content feature |
| note_22 | 29 | 8 | 10.67,6.34,1.78,0.13 | Topic XX item XX |
| label_13 | 15 | 9 | 11.03,6.15,1.09,0.15 | Module summary |

Units: `unit_1` = number_4, kpi_1, kpi_2, number_5, note_11, number_6…

## 42 two-trend-panels — Two trend panels + three trends

Two side-by-side panels each with a headline and trend diagram, then three framed trend statements underneath.  
Use when: Two market or technology trends with three consequences.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 42)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 138 | 24 | 0.56,0.4,12.34,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 77 | 15.99 | 1.1,1.79,5.14,0.27 | Summary Sample option topic text item label point value deta |
| subheading_2 | 99 | 15.99 | 6.56,1.79,6.22,0.27 | Option topic text item label, point value detail example con |
| label_1 | 31 | 9 | 4.45,2.54,0.83,0.15 | Topic text item label 00Point |
| label_2 | 44 | 9 | 5.49,2.46,0.83,0.32 | Value detail example / 00Content–00Feature |
| label_3 | 52 | 9 | 8.44,2.31,1.26,0.32 | XX module summary sample option / Topic text Item0 |
| label_4 | 27 | 9 | 3.42,2.69,0.83,0.15 | Summary Sample0 0.0Option |
| label_5 | 47 | 9 | 7.0,2.71,1.04,0.32 | Label (Point) / Value Detail0 example content |
| label_6 | 56 | 9 | 9.79,2.8,0.94,0.63 | XX summary / Sample XX / Topic Text/Item / XX/Point Value |
| label_7 | 55 | 9 | 10.98,2.7,0.94,0.63 | Detail example / Content feature / Module / XX |
| label_8 | 28 | 9 | 2.39,2.99,1.18,0.15 | Content Feature0 0.0Module |
| label_9 | 45 | 9 | 8.55,3.07,1.04,0.48 | Point value / Detail XX 0.0 / Content Feature |
| label_10 | 28 | 9 | 1.35,3.49,1.18,0.15 | Module Summary0 0.00Sample |
| label_11 | 49 | 9 | 7.38,3.48,1.14,0.48 | Sample / Option Topic / XX Item |
| note_1 | 49 | 8 | 10.63,3.69,1.5,0.29 | Option topic / /Text item label |
| number_1 | 7 | 8 | 9.75,3.92,0.47,0.13 | 0000 |
| number_2 | 7 | 8 | 8.24,4.15,0.47,0.13 | 0000 |
| number_3 | 7 | 8 | 11.22,4.15,0.47,0.13 | 0000 |
| subheading_3 | 95 | 15.99 | 0.96,4.49,11.41,0.27 | Text item label point value detail example XX feature module |
| heading_1 | 93 | 12 | 1.47,5.1,2.86,0.79 | Sample option topic text item, label point value detail exam |
| heading_2 | 104 | 12 | 5.09,5.1,3.15,0.79 | Content feature module summary sample option topic text item |
| heading_3 | 122 | 12 | 8.86,5.1,3.15,0.79 | Example XX feature module summary sample option topic text X |
| body_1 | 139 | 10 | 1.6,5.89,2.6,0.67 | Label point: / Value000: 0.0 detail -> Example000: 0.0 conte |
| body_2 | 200 | 10 | 5.09,5.89,3.15,0.67 | Module summary sample option topic text item label point val |
| body_3 | 169 | 10 | 8.86,5.89,3.15,0.67 | Point value detail Example0 content feature module summary s |

Units: `unit_1` = label_1, label_2, label_4, label_8, label_10; `unit_2` = heading_1, heading_2, heading_3, body_1, body_2, body_3

## 43 dual-chart-flows — Two charts + value chains

Left: growth chart with three circle explainers; right: comparison chart, a red value-chain flow and a two-row comparison table.  
Use when: Explaining a new unit of value with evidence and a comparison.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 43)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 110 | 12 | 7.22,1.58,4.98,0.43 | XX item label point value  / Detail example content XX modul |
| subheading_2 | 51 | 14 | 1.08,1.71,5.09,0.24 | Feature module summary sample option topic Text |
| heading_1 | 11 | 12 | 1.91,2.1,0.99,0.15 | Content |
| heading_2 | 11 | 12 | 1.92,2.1,0.99,0.15 | Text |
| heading_3 | 11 | 12 | 1.93,2.1,0.99,0.15 | text |
| note_1 | 60 | 6 | 1.47,2.3,0.94,0.38 | Text item label / Point: value |
| note_2 | 47 | 8 | 4.82,2.35,0.76,0.66 | Point |
| body_1 | 148 | 9 | 9.23,2.44,2.73,0.55 | Value detail example Content feature module XX  / sample XX  |
| label_1 | 184 | 9 | 5.43,2.81,1.57,1.27 | 0,000-feature module summary 00 sample |
| note_3 | 13 | 7 | 5.02,3.07,0.76,0.18 | Optiontopic |
| note_4 | 78 | 8 | 4.01,3.31,0.95,0.7 | Item |
| label_2 | 42 | 9 | 9.16,3.27,2.84,0.2 | — 0000 XX Topic Text item Label Point |
| subheading_3 | 135 | 12 | 1.23,4.15,4.74,0.39 | Option: topic text item label point value / Detail example c |
| subheading_4 | 119 | 12 | 7.1,4.15,5.35,0.43 | Summary sample option topic, text, item label point value de |
| label_3 | 20 | 10 | 5.88,4.42,0.78,0.43 | Label |
| label_4 | 19 | 10.5 | 1.01,4.74,1.53,0.3 | Module summary |
| label_5 | 19 | 10.5 | 2.86,4.74,1.53,0.3 | Sample option |
| label_6 | 19 | 10.5 | 4.7,4.74,1.53,0.3 | Topic text |
| note_5 | 95 | 7 | 5.24,5.19,1.26,0.51 | Value Detailexample |
| label_7 | 10 | 10 | 7.95,4.99,0.81,0.22 | Text |
| label_8 | 10 | 10 | 9.31,4.99,0.81,0.22 | Topic |
| subheading_5 | 23 | 11 | 7.15,5.26,1.03,0.43 | Feature module |
| note_6 | 66 | 7 | 7.57,5.49,1.12,0.38 | Value detail example content feature / XXSummary0.0–0.0/samp |
| subheading_6 | 23 | 11 | 8.51,5.26,1.03,0.43 | Option |
| note_7 | 63 | 7 | 8.76,5.49,1.12,0.38 | Option topic XX 0.0 |
| subheading_7 | 23 | 11 | 9.88,5.26,1.03,0.43 | Summary |
| note_8 | 148 | 7 | 9.96,5.49,1.12,0.82 | Item label  / point value / 0/00 detail Example. |
| note_9 | 63 | 7 | 11.16,5.49,1.12,0.38 | Label Point0-Value detail:  / $0.00/0Example content |
| subheading_8 | 23 | 11 | 11.24,5.26,1.03,0.43 | Sample |
| note_10 | 33 | 7 | 4.38,5.61,0.88,0.28 | Content |
| subheading_9 | 6 | 12 | 6.93,5.61,0.61,0.14 | Item |
| note_11 | 18 | 6 | 0.69,6.05,0.44,0.2 | Label point |
| note_12 | 9 | 6 | 0.76,6.09,0.43,0.1 | Label |
| note_13 | 8 | 6 | 0.79,6.09,0.39,0.1 | Module |
| note_14 | 10 | 6 | 1.43,6.09,0.49,0.1 | Point |
| note_15 | 11 | 6 | 1.43,6.09,0.53,0.1 | Summary |
| note_16 | 22 | 6 | 1.48,6.05,0.5,0.2 | Value detail |
| subheading_10 | 13 | 12 | 6.93,6.05,0.61,0.14 | Label.Point. |
| note_17 | 63 | 7 | 7.57,5.93,1.12,0.38 | Content feature module summary / XXOption0.0–0/topic |
| number_1 | 63 | 7 | 8.76,5.93,1.12,0.38 | Text XX 0.00 |
| note_18 | 63 | 7 | 11.16,5.93,1.12,0.38 | XX‌-0.0 module: $00/0Summary sample |
| number_2 | 8 | 9 | 0.62,6.32,0.56,0.29 | 0000 |
| label_9 | 34 | 10.5 | 1.08,6.26,1.39,0.35 | Point value |
| heading_4 | 7 | 13.05 | 1.09,6.29,0.39,0.54 | item |
| heading_5 | 7 | 13.05 | 1.09,6.29,0.39,0.54 | item |
| heading_6 | 7 | 13.05 | 1.09,6.29,0.39,0.54 | feature |
| note_19 | 16 | 6 | 1.69,6.34,0.33,0.2 | Example content |
| label_10 | 42 | 10.5 | 2.87,6.26,1.66,0.35 | Detail example & content |
| number_3 | 8 | 9 | 3.01,6.32,0.56,0.29 | 0000 |
| label_11 | 34 | 10.5 | 4.77,6.26,1.39,0.35 | Feature module XX sample |
| note_20 | 18 | 6 | 1.59,6.74,0.44,0.2 | Feature module |
| note_21 | 11 | 6 | 1.68,6.59,0.52,0.1 | Sample |
| note_22 | 7 | 6 | 1.72,6.51,0.33,0.1 | Value |
| label_12 | 57 | 10 | 8.0,6.73,4.24,0.17 | *Item label point value detail example Content 0000 |
| note_23 | 22 | 6 | 0.69,6.98,0.5,0.2 | Option topic |
| note_24 | 9 | 6 | 0.83,6.96,0.45,0.1 | Example |
| note_25 | 7 | 6 | 0.95,6.96,0.33,0.1 | Topic |
| note_26 | 15 | 6 | 1.28,6.98,0.33,0.2 | Summary sample |
| note_27 | 10 | 6 | 1.42,6.93,0.48,0.1 | Detail |
| note_28 | 11 | 6 | 1.42,6.93,0.57,0.1 | Option |

Units: `unit_1` = heading_1, note_12, note_14, heading_5, note_22, note_24…; `unit_2` = heading_2, note_13, note_15, heading_6, note_21, note_25…; `unit_3` = heading_3, note_11, note_16, heading_4, note_19, note_20…; `unit_4` = note_2, label_1, note_4, label_3, note_5, note_10…; `unit_5` = label_7, label_8, subheading_5, subheading_6, subheading_7, subheading_8; `unit_6` = note_6, note_7, note_8, note_9, subheading_9, subheading_10…

## 44 banner-three-columns — Banner + three evidence columns

A framed banner statement over three columns: a product timeline, a chart and a two-column comparison, each with a red takeaway.  
Use when: One claim proven three ways (hardware, models, resources).  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 44)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 132 | 24 | 0.8,0.57,11.86,0.47 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 67 | 18 | 3.28,1.53,6.77,0.3 | Detail example, content, feature module summary sample optio |
| label_1 | 17 | 10 | 9.3,2.82,1.32,0.27 | Topic |
| label_2 | 17 | 10 | 10.91,2.82,1.32,0.27 | Text |
| note_1 | 31 | 5 | 6.4,3.35,0.59,0.21 | Option topic text |
| number_1 | 60 | 7 | 9.43,3.31,1.06,0.4 | Item: 00% |
| number_2 | 60 | 7 | 11.03,3.31,1.06,0.4 | Point: 00% |
| number_3 | 9 | 9 | 1.11,3.52,0.62,0.24 | 0000 |
| note_2 | 31 | 7 | 1.98,3.48,0.82,0.31 | Option |
| note_3 | 31 | 7 | 3.11,3.48,0.82,0.31 | ---- |
| note_4 | 38 | 5 | 5.36,3.71,0.73,0.21 | 000-module summary sample |
| note_5 | 52 | 3 | 6.33,3.71,0.42,0.13 | Content feature module 0.0 summary sample option |
| number_4 | 13 | 4 | 6.39,3.65,0.33,0.06 | XX0/0Example |
| number_5 | 18 | 4 | 6.91,3.61,0.57,0.06 | Topic Text 0.0 |
| note_6 | 20 | 3 | 6.91,3.68,0.46,0.08 | Item label point |
| number_6 | 11 | 4 | 7.6,3.57,0.33,0.06 | XX0 |
| note_7 | 52 | 3 | 7.6,3.64,0.39,0.13 | Content feature module 0.0 summary sample option |
| number_7 | 9 | 9 | 1.11,3.94,0.62,0.24 | 0000 |
| note_8 | 31 | 7 | 1.98,3.9,0.82,0.31 | Topic Text |
| note_9 | 31 | 7 | 3.11,3.9,0.82,0.31 | Summary 000Sample |
| number_8 | 15 | 4 | 6.37,3.87,0.49,0.11 | text Item 0.0 |
| note_10 | 34 | 3 | 6.43,3.94,0.4,0.13 | 000-label point value |
| number_9 | 14 | 4 | 7.03,3.82,0.33,0.11 | XX Detail 0.0 |
| note_11 | 29 | 3 | 7.05,3.88,0.33,0.13 | Example content feature |
| note_12 | 29 | 3 | 7.36,3.89,0.33,0.13 | Text item label |
| number_10 | 11 | 4 | 7.41,3.83,0.33,0.06 | Topic 0 |
| number_11 | 15 | 4 | 7.83,3.9,0.47,0.06 | Item 0.0 Label |
| note_13 | 19 | 3 | 7.83,3.97,0.41,0.08 | Point value detail |
| note_14 | 60 | 7 | 9.43,3.8,1.06,0.4 | Label point value |
| note_15 | 71 | 7 | 11.03,3.8,1.06,0.4 | Value detail example content feature module summary sample o |
| number_12 | 9 | 9 | 1.11,4.35,0.62,0.24 | 0000 |
| note_16 | 31 | 7 | 1.98,4.31,0.82,0.31 | Item Label |
| kpi_1 | 55 | 6 | 3.11,4.31,0.82,0.31 | Point 000XX / Detail 000XX |
| note_17 | 33 | 3 | 5.8,4.35,0.38,0.13 | 000-point value detail |
| note_18 | 11 | 4 | 5.86,4.29,0.33,0.06 | XX |
| note_19 | 29 | 3 | 6.25,4.22,0.33,0.13 | 000-sample option topic |
| note_20 | 11 | 4 | 6.26,4.16,0.33,0.06 | Summary |
| number_13 | 12 | 4 | 6.67,4.07,0.33,0.06 | Summary 0.0 |
| note_21 | 15 | 3 | 6.68,4.13,0.35,0.08 | Sample option |
| note_22 | 22 | 3 | 7.16,4.11,0.49,0.08 | Value detail example |
| number_14 | 15 | 4 | 7.17,4.05,0.49,0.06 | Point 0.0 |
| note_23 | 11 | 4 | 7.34,4.26,0.33,0.06 | Topic |
| note_24 | 15 | 3 | 7.34,4.33,0.35,0.04 | Text |
| note_25 | 20 | 5 | 7.5,4.35,0.76,0.14 | Item label |
| note_26 | 60 | 7 | 9.43,4.29,1.06,0.4 | Detail example 00,000 content / feature module |
| note_27 | 60 | 7 | 11.03,4.29,1.06,0.4 | Topic text item label point |
| number_15 | 11 | 4 | 5.2,4.57,0.33,0.06 | XX0 |
| note_28 | 11 | 4 | 5.5,4.46,0.33,0.06 | Item |
| note_29 | 11 | 4 | 5.91,4.61,0.33,0.06 | Example |
| note_30 | 33 | 3 | 6.17,4.56,0.38,0.13 | 000-sample option topic |
| number_16 | 11 | 4 | 6.24,4.48,0.33,0.06 | Summary0 |
| note_31 | 34 | 3 | 6.7,4.55,0.4,0.13 | 000-content feature module |
| note_32 | 11 | 4 | 6.76,4.47,0.33,0.06 | Example |
| note_33 | 12 | 5 | 7.07,4.59,0.5,0.07 | Text |
| kpi_2 | 56 | 3 | 7.58,4.51,0.6,0.13 | 0 point value / Detail example content feature module |
| number_17 | 9 | 9 | 1.11,4.76,0.62,0.24 | 0000 |
| note_34 | 31 | 7 | 1.98,4.72,0.82,0.31 | Content Feature |
| number_18 | 31 | 7 | 3.11,4.72,0.82,0.31 | Sample 000 |
| number_19 | 7 | 6 | 5.12,4.94,0.33,0.08 | 0000 |
| number_20 | 7 | 6 | 5.7,4.94,0.33,0.08 | 0000 |
| note_35 | 34 | 3 | 5.8,4.68,0.39,0.13 | 000-content feature module |
| number_21 | 7 | 6 | 6.75,4.94,0.33,0.08 | 0000 |
| note_36 | 35 | 3 | 7.05,4.67,0.53,0.08 | 00-item label point value detail |
| number_22 | 7 | 6 | 7.61,4.94,0.33,0.08 | 0000 |
| note_37 | 101 | 7 | 9.43,4.78,1.06,0.67 | Summary sample option topic text item label |
| note_38 | 101 | 7 | 11.03,4.78,1.06,0.67 | Value detail example / Content feature module summary sample |
| number_23 | 9 | 9 | 1.11,5.17,0.62,0.24 | 0000 |
| note_39 | 31 | 7 | 1.98,5.13,0.82,0.31 | Module |
| number_24 | 31 | 7 | 3.11,5.13,0.82,0.31 | Summary 000 |
| heading_1 | 110 | 12 | 5.04,5.82,3.26,0.61 | Value detail example content feature: / Module summary sampl |
| heading_2 | 79 | 12 | 1.12,5.93,2.9,0.4 | Text item label point value: / Detail example content 00 fea |
| heading_3 | 46 | 12 | 9.73,5.93,2.09,0.4 | Option topic: / Text item label point |

Units: `unit_1` = number_1, note_14, note_26, note_37; `unit_2` = note_1, note_4, note_5, number_4, number_5, note_6…; `unit_3` = number_2, note_15, note_27, note_38

## 45 cloud-center-callouts — Cloud hub with side evidence

Central cloud with product name and tiles; left curve chart with callout; right three stacked capability items; bottom launch notes.  
Use when: A platform launch with performance proof on both sides.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 45)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| label_1 | 9 | 9 | 0.04,0.01,0.65,0.2 | XX |
| title | 132 | 24 | 0.81,0.36,11.92,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 72 | 14 | 0.95,1.61,2.57,0.54 | Text item label: / 00-point value, detail example content 00 |
| heading_2 | 62 | 14 | 9.18,1.61,3.33,0.54 | Module summary sample: / 00% option topic text |
| label_2 | 57 | 11 | 0.93,2.48,2.53,0.19 | Detail example content feature module summary sample |
| label_3 | 58 | 11 | 9.22,2.48,3.27,0.19 | Item label point value detail example content feature |
| heading_3 | 45 | 18 | 5.05,2.58,3.06,0.33 | Detail Example 000 XX Feature Module (XX) |
| label_4 | 6 | 9 | 3.82,3.08,0.45,0.15 | Label |
| label_5 | 60 | 12 | 9.43,3.0,2.78,0.54 | Module summary |
| heading_4 | 26 | 14 | 5.56,3.24,2.03,0.24 | Sample option topic text |
| label_6 | 60 | 12 | 9.43,3.59,2.78,0.54 | Sample option |
| label_7 | 28 | 11 | -0.4,3.98,2.39,0.26 | Detail example content |
| label_8 | 6 | 9 | 2.98,3.87,0.45,0.15 | Item |
| label_9 | 60 | 12 | 9.43,4.18,2.78,0.54 | Topic text |
| label_10 | 13 | 9 | 1.41,4.63,0.97,0.15 | Topic |
| label_11 | 13 | 9 | 1.97,4.37,0.97,0.15 | Text |
| subheading_1 | 26 | 11 | 5.59,4.57,2.03,0.16 | Item label + Point value |
| label_12 | 11 | 9 | 1.04,4.86,0.8,0.15 | Option |
| label_13 | 28 | 11 | 1.39,5.64,2.39,0.22 | Point value |
| subheading_2 | 36 | 14 | 3.58,5.91,2.94,0.25 | Item label point Value: Detail 00 |
| subheading_3 | 46 | 14 | 6.35,5.91,3.23,0.25 | Example content feature Module: Summary 00 |
| label_14 | 77 | 9 | 16.27,7.36,2.58,0.3 | XX  / item |
| label_15 | 77 | 9 | 19.57,7.42,2.58,0.3 | Option topic |
| label_16 | 112 | 9 | 22.35,7.36,3.78,0.3 | Label point value |

Units: `unit_1` = heading_2, label_3, label_5, label_6, label_9; `unit_2` = label_4, label_7, label_8, label_10, label_11, label_12…; `unit_3` = subheading_2, subheading_3; `unit_4` = label_14, label_15, label_16

## 46 platform-scenario-rows — Platform stack + scenario rows

Left: stacked platform layers in a frame; right: three scenario rows each with partner and customer logo slots.  
Use when: A platform and the partners/customers per scenario.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 46)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 130 | 24 | 0.8,0.47,11.73,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 17 | 15.98 | 2.99,1.28,2.11,0.27 | Sample Option |
| subheading_1 | 16 | 13.98 | 3.18,1.75,1.77,0.19 | Item label |
| heading_2 | 18 | 15.99 | 7.89,1.77,1.14,0.54 | Item / label |
| note_1 | 20 | 8 | 9.07,1.71,0.61,0.28 | Sample |
| subheading_2 | 9 | 13.98 | 9.93,1.68,1.05,0.34 | Text |
| subheading_3 | 11 | 13.98 | 11.84,1.68,1.27,0.34 | Point |
| label_1 | 16 | 9 | 0.97,2.22,0.86,0.16 | Text item label |
| label_2 | 16 | 10 | 1.14,2.07,1.26,0.19 | Topic |
| label_3 | 12 | 9 | 1.78,2.22,0.71,0.16 | Point value |
| label_4 | 15 | 9 | 2.54,2.22,0.78,0.16 | Feature module |
| label_5 | 16 | 10 | 2.67,2.07,1.26,0.19 | Detail |
| label_6 | 16 | 9 | 3.28,2.22,0.78,0.16 | Example content |
| label_7 | 15 | 9 | 4.07,2.22,0.78,0.16 | Feature module |
| label_8 | 16 | 10 | 4.21,2.07,1.26,0.19 | Content |
| label_9 | 23 | 9 | 4.69,2.22,1.04,0.15 | Summary sample option |
| label_10 | 20 | 9 | 5.53,2.22,0.94,0.15 | Sample option topic |
| label_11 | 16 | 10 | 5.74,2.07,1.26,0.19 | Summary |
| label_12 | 16 | 9 | 6.31,2.22,0.86,0.15 | Text item label |
| note_2 | 27 | 8 | 8.97,2.1,0.82,0.28 | Option |
| label_13 | 11 | 11 | 9.98,2.14,0.98,0.19 | XX Detail |
| label_14 | 49 | 11 | 11.19,2.11,2.07,0.28 | Example Content Feature Module Summary Sample |
| subheading_4 | 24 | 13.98 | 2.77,2.87,2.59,0.19 | Topic text |
| label_15 | 34 | 10 | 1.02,3.16,1.32,0.42 | Point value |
| label_16 | 37 | 10 | 2.71,3.23,2.72,0.18 | Point value detail example content |
| label_17 | 19 | 10 | 5.77,3.24,1.46,0.23 | Content feature |
| label_18 | 9 | 10 | 2.06,3.48,0.37,0.42 | ... |
| label_19 | 31 | 10 | 2.86,3.48,1.19,0.36 | Feature XX summary |
| label_20 | 31 | 10 | 4.11,3.48,1.19,0.36 | Value detail example |
| heading_3 | 18 | 15.99 | 7.89,3.67,1.14,0.54 | Value / detail |
| note_3 | 20 | 8 | 9.07,3.59,0.61,0.28 | Topic |
| subheading_5 | 9 | 13.98 | 10.46,3.58,1.05,0.34 | Example |
| label_21 | 11 | 10 | 0.84,3.96,0.87,0.19 | Example |
| label_22 | 11 | 10 | 1.51,3.96,0.87,0.19 | Detail |
| label_23 | 93 | 9 | 2.5,3.87,3.14,0.42 | Sample option topic Text Item label point |
| label_24 | 13 | 10 | 3.56,3.76,1.03,0.26 | ... |
| label_25 | 22 | 10 | 5.57,3.8,0.84,0.42 | Module |
| label_26 | 22 | 10 | 6.09,3.8,0.84,0.42 | Summary |
| label_27 | 22 | 10 | 6.6,3.8,0.84,0.42 | Sample |
| note_4 | 27 | 8 | 8.97,3.99,0.82,0.28 | Text |
| label_28 | 18 | 11 | 10.3,4.02,1.24,0.19 | XX Feature Module |
| label_29 | 8 | 11 | 11.77,4.01,0.74,0.19 | XX |
| heading_4 | 43 | 15.98 | 1.49,4.51,5.17,0.27 | Content: Feature module summary |
| subheading_6 | 21 | 12 | 3.13,5.24,1.89,0.2 | Detail Example |
| note_5 | 20 | 8 | 9.07,5.51,0.61,0.28 | Item |
| subheading_7 | 15 | 13.98 | 10.46,5.51,1.66,0.34 | Option Topic |
| heading_5 | 18 | 15.99 | 7.89,5.6,1.14,0.54 | Text |
| subheading_8 | 22 | 12 | 3.08,6.03,2.0,0.2 | Point Value |
| note_6 | 27 | 8 | 8.97,5.9,0.82,0.28 | Label |
| label_30 | 11 | 11 | 9.91,5.96,1.05,0.17 | Item Label |
| label_31 | 8 | 11 | 11.37,5.96,0.74,0.19 | XX |

## 47 three-boxes-to-panel — Three pillars into one panel

Left: three stacked pillar boxes; arrow into a large right panel with an icon row, a red toolchain box and three bottom outcomes.  
Use when: Prerequisites feeding one industry platform.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 47)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| title | 130 | 24 | 0.8,0.5,11.73,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_1 | 16 | 8 | 9.79,1.04,0.82,0.22 | Content feature |
| subheading_1 | 52 | 13 | 5.66,1.16,5.09,0.32 | Text item / Label point |
| body_1 | 169 | 9 | 5.48,1.45,5.68,0.4 | Example content feature module summary sample option topic t |
| subheading_2 | 80 | 11 | 0.78,2.07,2.18,0.69 | Value detail example content / Feature module summary sample |
| note_2 | 7 | 6 | 10.34,2.11,0.36,0.14 | Module |
| note_3 | 7 | 6 | 11.63,2.12,0.36,0.14 | Example |
| note_4 | 15 | 8 | 4.6,2.6,0.86,0.18 | Summary sample |
| note_5 | 13 | 8 | 5.89,2.6,0.82,0.22 | Option topic |
| note_6 | 17 | 8 | 7.08,2.6,1.07,0.22 | Text item |
| note_7 | 13 | 8 | 8.47,2.6,0.82,0.22 | Label XX |
| note_8 | 16 | 8 | 11.0,2.63,1.0,0.19 | Value detail |
| body_2 | 217 | 9 | 4.6,3.1,7.28,0.3 | 000,000+ feature module summary sample / 000+ option topic / |
| subheading_3 | 106 | 11 | 0.8,3.41,2.18,0.75 | Text item label point value detail example / Content feature |
| subheading_4 | 86 | 11 | 6.42,3.74,3.6,0.39 | Text XX label point value |
| body_3 | 201 | 9 | 5.24,4.11,6.7,0.4 | Detail example content XX module summary sample option topic |
| note_9 | 27 | 6 | 4.32,4.64,1.24,0.19 | Label XX value detail |
| note_10 | 27 | 6 | 5.96,4.64,1.24,0.19 | Sample XX topic |
| note_11 | 27 | 6 | 7.6,4.64,1.24,0.19 | Value XX Example |
| note_12 | 27 | 6 | 9.23,4.64,1.24,0.19 | Text XX label |
| note_13 | 27 | 6 | 10.87,4.64,1.24,0.19 | Option topic text |
| note_14 | 27 | 6 | 4.32,4.89,1.24,0.19 | XX module summary |
| note_15 | 27 | 6 | 5.96,4.89,1.24,0.19 | Label point |
| note_16 | 27 | 6 | 7.6,4.89,1.24,0.19 | Sample option topic |
| note_17 | 27 | 6 | 9.23,4.89,1.24,0.19 | Module summary sample |
| note_18 | 27 | 6 | 10.87,4.89,1.24,0.19 | XX labelpoint |
| subheading_5 | 80 | 11 | 0.8,5.0,2.18,0.7 | Summary sample option topic text / Item label point value de |
| note_19 | 27 | 6 | 4.32,5.13,1.24,0.19 | Example content |
| note_20 | 27 | 6 | 5.96,5.13,1.24,0.19 | Text & Item |
| note_21 | 33 | 6 | 7.6,5.13,1.24,0.19 | Content feature module summary |
| note_22 | 47 | 6 | 9.23,5.13,1.24,0.19 | Point value detail  / example content feature |
| note_23 | 27 | 6 | 10.87,5.13,1.24,0.19 | Value detail example |
| body_4 | 268 | 9 | 5.98,5.43,4.52,0.69 | Example content Feature module summary sample option topic t |
| subheading_6 | 15 | 11 | 5.44,6.2,1.27,0.35 | Summary sample |
| subheading_7 | 14 | 11 | 7.6,6.2,1.27,0.35 | Option topic |
| subheading_8 | 14 | 11 | 9.75,6.2,1.27,0.35 | Text item |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = subheading_2, subheading_3, subheading_5; `unit_3` = subheading_4, body_3; `unit_4` = note_9, note_10, note_11, note_12, note_13, note_14…

## 48 architecture-feature-grid — Architecture + feature grid

Left: framed architecture with nested components; right: 2×3 grid of icon features; bottom: customer strip with three metrics.  
Use when: Product architecture with its six capabilities and a proof strip.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 48)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.72,0.0,0.79,0.34 | Summary Sample |
| note_2 | 20 | 5 | 9.54,0.01,0.76,0.15 | XX |
| note_3 | 20 | 5 | 10.33,0.01,0.76,0.15 | XX |
| note_4 | 20 | 5 | 11.1,0.01,0.76,0.16 | Text |
| note_5 | 19 | 5 | 11.87,0.01,0.73,0.16 | XX Label |
| note_6 | 17 | 5 | 12.64,-0.0,0.67,0.16 | Point |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_7 | 20 | 5 | 9.54,0.18,0.76,0.16 | XX Detail |
| note_8 | 20 | 5 | 10.32,0.18,0.76,0.16 | Example |
| note_9 | 35 | 5 | 11.1,0.18,0.76,0.16 | Content, Feature, module Summary |
| note_10 | 19 | 5 | 11.87,0.18,0.73,0.16 | Sample Option |
| note_11 | 17 | 5 | 12.64,0.18,0.67,0.16 | Topic Text |
| subheading_1 | 121 | 12 | 1.35,1.62,1.84,1.36 | Point Value detail /  / Example content / Feature module sum |
| subheading_2 | 143 | 12 | 3.94,1.61,2.19,1.36 | Point value /  / Detail example content feature / Module sum |
| label_1 | 28 | 10 | 8.96,1.47,1.67,0.28 | Value detail < 000 example |
| label_2 | 57 | 10 | 10.59,1.41,2.16,0.45 | Content feature module 000,000 summary sample option |
| heading_1 | 37 | 18 | 1.14,2.44,5.05,0.42 | Content |
| subheading_3 | 25 | 14 | 7.61,2.38,1.38,0.59 | Text item |
| label_3 | 42 | 10 | 8.99,2.35,1.6,0.45 | Topic text 0item label point |
| label_4 | 53 | 10 | 10.55,2.36,2.04,0.45 | Topic text item label |
| label_5 | 32 | 10 | 1.17,2.96,2.39,0.33 | Item Label |
| label_6 | 32 | 10 | 3.78,2.95,2.39,0.33 | Detail Example |
| label_7 | 22 | 10 | 3.05,3.81,1.14,0.28 | Contentfeaturemodule |
| note_12 | 31 | 8 | 5.48,3.76,0.93,0.27 | Content feature/XX |
| label_8 | 9 | 9 | 5.62,3.93,0.64,0.27 | Option |
| label_9 | 40 | 10 | 8.99,3.81,1.51,0.45 | Value detail example |
| label_10 | 53 | 10 | 10.67,3.83,2.01,0.45 | Content feature module summary |
| label_11 | 7 | 11 | 0.94,4.14,0.66,0.3 | Summary |
| label_12 | 22 | 10 | 1.82,4.05,0.82,0.38 | Value  / Detail |
| label_13 | 26 | 10 | 2.96,4.05,0.82,0.38 | Point / ValueDetailexample |
| label_14 | 22 | 10 | 4.39,4.05,0.82,0.38 | Example  / Content |
| label_15 | 9 | 9 | 5.62,4.29,0.64,0.27 | Sample |
| label_16 | 74 | 9 | 1.33,4.43,1.7,0.54 | Feature / Module/Summary/Sample / Option > Topic |
| label_17 | 80 | 9 | 4.11,4.39,1.37,0.68 | Text / Item/Label point/Value / Detail > Example |
| label_18 | 9 | 9 | 5.62,4.66,0.64,0.27 | Text |
| subheading_4 | 23 | 14 | 7.66,4.74,1.33,0.59 | Label point |
| label_19 | 40 | 10 | 9.0,4.71,1.51,0.45 | Sample option topic |
| label_20 | 42 | 10 | 10.88,4.73,1.62,0.45 | Text item label |
| label_21 | 52 | 10 | 1.27,5.09,3.92,0.19 | Point Value |
| label_22 | 9 | 9 | 5.62,5.03,0.64,0.27 | Topic |
| subheading_5 | 77 | 12 | 2.53,5.82,3.52,0.49 | Feature Module / Summary sample option topic |
| heading_2 | 15 | 14 | 5.92,6.14,1.36,0.24 | Feature module |
| heading_3 | 11 | 14 | 7.78,6.14,1.2,0.24 | Summary |
| heading_4 | 14 | 14 | 9.45,6.14,1.42,0.24 | Sample option |
| label_23 | 16 | 11 | 5.97,6.43,1.27,0.2 | Example content |
| label_24 | 16 | 11 | 7.82,6.44,1.23,0.21 | Text item label |
| label_25 | 42 | 11 | 9.27,6.36,1.78,0.38 | Point, value detail |

Units: `unit_1` = subheading_1, subheading_2, label_1, label_2, heading_1, subheading_3…

## 49 three-zone-scenarios — Icon list · diagram · scenario list

Left: three icon statements; centre: device-and-cloud diagram; right: four scenario blocks with icons; bottom: two customer strips.  
Use when: Edge or hybrid solution explained by benefits, architecture and scenarios.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 49)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.72,0.0,0.79,0.34 | Module Summary |
| note_2 | 20 | 5 | 9.54,0.01,0.76,0.15 | XX |
| note_3 | 20 | 5 | 10.33,0.01,0.76,0.15 | XX |
| note_4 | 20 | 5 | 11.1,0.01,0.76,0.16 | Topic |
| note_5 | 19 | 5 | 11.87,0.01,0.73,0.16 | XX Item |
| note_6 | 17 | 5 | 12.64,-0.0,0.67,0.16 | Label |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_7 | 20 | 5 | 9.54,0.18,0.76,0.16 | XX Value |
| note_8 | 20 | 5 | 10.32,0.18,0.76,0.16 | Detail |
| note_9 | 35 | 5 | 11.1,0.18,0.76,0.16 | Example, Content, feature Module |
| note_10 | 19 | 5 | 11.87,0.18,0.73,0.16 | Summary Sample |
| note_11 | 17 | 5 | 12.64,0.18,0.67,0.16 | Option Topic |
| subheading_1 | 26 | 16 | 9.03,1.45,2.81,0.27 | 0 detail example content |
| note_12 | 150 | 7 | 8.42,1.75,1.96,0.52 | Item label point / Value, XX, XX, content XX module |
| note_13 | 136 | 7 | 10.78,1.75,1.81,0.52 | Sample XX topic / Text item label point value detail example |
| body_1 | 70 | 10.5 | 0.4,2.03,1.85,0.34 | Topic text item / Label point value detail example content f |
| subheading_2 | 23 | 11 | 4.93,2.06,1.02,0.37 | Option Topic |
| note_14 | 158 | 7 | 8.41,2.38,2.06,0.52 | Summary / Sample option topic text Item label point, value d |
| note_15 | 128 | 7 | 10.78,2.38,1.69,0.52 | Sample option topic / Text item label point value |
| label_1 | 17 | 10 | 5.54,2.71,1.34,0.17 | Value detail |
| label_2 | 23 | 10.5 | 0.9,3.36,0.86,0.34 | Module summary / Sample |
| subheading_3 | 11 | 11 | 4.96,3.36,0.99,0.19 | XX option |
| note_16 | 88 | 7 | 6.7,3.27,0.4,1.47 | Example / content / feature |
| note_17 | 26 | 7 | 8.39,3.22,1.41,0.22 | Feature module summary |
| note_18 | 150 | 6 | 8.39,3.38,1.72,0.48 | Sample option topic text item label Point / Value detail exa |
| note_19 | 28 | 7 | 10.78,3.22,1.51,0.22 | Module summary sample |
| note_20 | 96 | 6 | 10.78,3.38,1.46,0.35 | Option topic text / Item label point value |
| note_21 | 110 | 6 | 4.49,3.6,0.99,0.54 | Detail example content / Feature module summary |
| note_22 | 115 | 6 | 5.53,3.6,1.04,0.54 | Sample option / (Topic Text item label) / Point value detail |
| note_23 | 64 | 7 | 8.38,3.88,1.72,0.34 | Detail example content |
| note_24 | 58 | 7 | 10.76,3.88,1.53,0.34 | Detail example content feature module |
| note_25 | 20 | 8 | 5.77,4.19,0.64,0.28 | Content feature |
| note_26 | 20 | 8 | 6.45,4.19,0.64,0.28 | Module summary |
| note_27 | 231 | 6 | 8.38,4.15,1.76,0.61 | Feature module summary sample / Option topic text item label |
| note_28 | 136 | 6 | 10.76,4.15,1.53,0.48 | Summary sample / Option topic text item, label, point value |
| note_29 | 18 | 8 | 6.0,4.37,0.58,0.28 | Text |
| label_3 | 45 | 10.5 | 0.52,4.74,1.62,0.34 | Sample option / Topic text item Label&Point |
| note_30 | 31 | 7 | 8.38,4.7,1.63,0.22 | Detail example content |
| note_31 | 154 | 6 | 8.38,4.88,1.74,0.48 | Feature module summary sample option topic text item label / |
| note_32 | 24 | 7 | 10.77,4.7,0.96,0.22 | Content Feature&Module |
| note_33 | 102 | 6 | 10.77,4.87,1.55,0.35 | Summary0Sample option topic text / Item label point value |
| heading_1 | 9 | 14 | 4.63,5.01,1.04,0.24 | Example |
| note_34 | 248 | 8 | 2.89,5.77,2.95,0.7 | Text XX label point Value / Detail XX content feature module |
| note_35 | 149 | 8 | 9.26,5.86,2.95,0.53 | Value detail example content feature Module / Summary sample |
| note_36 | 47 | 8 | 1.03,6.23,1.47,0.27 | Sample Option Topic  / Text item label point |
| note_37 | 30 | 8 | 7.35,6.27,1.57,0.13 | 0.00 feature+ module summary |

Units: `unit_1` = note_25, note_26

## 50 four-products-customers — Four product columns + customer proof

Header row of scenario tiles, four product columns with specs, then three customer cards with logos and metrics.  
Use when: A product family by domain (compute, storage, network…) with references.  
Picture: `assets/library/thumbs/patterns-5.jpg` (tile 50)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.72,0.0,0.79,0.34 | Text Item |
| note_2 | 20 | 5 | 9.54,0.01,0.76,0.15 | XX |
| note_3 | 20 | 5 | 10.33,0.01,0.76,0.15 | XX |
| note_4 | 20 | 5 | 11.1,0.01,0.76,0.16 | Value |
| note_5 | 19 | 5 | 11.87,0.01,0.73,0.16 | XX Example |
| note_6 | 17 | 5 | 12.64,-0.0,0.67,0.16 | Content |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_7 | 20 | 5 | 9.54,0.18,0.76,0.16 | XX Module |
| note_8 | 20 | 5 | 10.32,0.18,0.76,0.16 | Summary |
| note_9 | 28 | 5 | 11.1,0.18,0.76,0.16 | Sample, Option, topic Text |
| note_10 | 19 | 5 | 11.87,0.18,0.73,0.16 | Item Label |
| note_11 | 17 | 5 | 12.64,0.18,0.67,0.16 | Point Value |
| heading_1 | 23 | 16 | 5.08,1.43,2.92,0.27 | Option topic |
| subheading_1 | 15 | 11 | 1.68,2.13,1.18,0.19 | Feature module |
| subheading_2 | 16 | 11 | 4.38,2.13,1.2,0.19 | Text item label |
| subheading_3 | 24 | 11 | 7.17,2.13,1.21,0.19 | Content feature module |
| subheading_4 | 9 | 11 | 10.4,2.13,0.81,0.19 | Text |
| note_12 | 73 | 8 | 1.17,2.39,2.2,0.28 | Summary sample & option topic |
| note_13 | 73 | 8 | 3.89,2.39,2.2,0.28 | Point & XX detail example |
| note_14 | 77 | 8 | 6.61,2.39,2.32,0.28 | Summary sample option topic |
| note_15 | 90 | 8 | 9.45,2.39,2.71,0.28 | Item label point value detail example content |
| label_1 | 51 | 10 | 1.77,3.09,1.97,0.34 | Item label:  / point + value detail |
| label_2 | 40 | 10 | 5.88,3.09,1.56,0.34 | Example:  / content + feature module |
| label_3 | 51 | 10 | 9.62,3.09,1.92,0.34 | Option:  / topic + text item |
| body_1 | 72 | 9 | 1.31,3.73,1.3,0.5 | XX / Content feature 0000 module/summary / Sample 000,000 op |
| body_2 | 96 | 9 | 2.91,3.73,1.28,0.74 | Text + XX / Label + point value, detail example / 00%+ conte |
| body_3 | 117 | 9 | 5.23,3.73,1.28,0.77 | XX Sample option XX text / 00% item label point value detail |
| body_4 | 105 | 9 | 6.82,3.73,1.28,0.62 | XX option topic / Text item label point value detail example |
| body_5 | 125 | 9 | 9.15,3.73,1.28,0.77 | Label Point (Value detail) / 00% example content feature mod |
| body_6 | 136 | 9 | 10.7,3.73,1.35,0.62 | Point Value / Detail example content feature module summary  |
| label_4 | 37 | 9 | 1.66,5.68,1.95,0.15 | Module summary sample option topic |
| label_5 | 53 | 9 | 5.44,5.68,2.46,0.15 | 00+ example content feature module summary sample |
| body_7 | 66 | 9 | 9.08,5.68,3.23,0.15 | Content feature module summary sample 000+ option topic text |
| label_6 | 45 | 9 | 1.06,6.25,1.57,0.29 | 000% value detail / Example content feature |
| label_7 | 26 | 9 | 3.02,6.25,1.08,0.29 | Text -> Item / Label point |
| kpi_1 | 25 | 9 | 5.16,6.25,1.3,0.29 | 00%↑ / Point value detail |
| kpi_2 | 20 | 9 | 7.05,6.25,0.95,0.29 | 00↓ / Text item label |
| kpi_3 | 38 | 9 | 9.19,6.19,1.31,0.42 | 00%↓ / Point value detail example |
| kpi_4 | 33 | 9 | 10.97,6.19,1.16,0.42 | 0XX / Topic text item label |

Units: `unit_1` = label_1, label_2, label_3, body_1, body_2, body_3…

## 51 flow-diagram-side-points — Flow diagram + three side points

Left: numbered flow across regions/systems with red notes; right: three icon statements with red highlights.  
Use when: A data flow and the controls applied to it (security, privacy, compliance).  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 51)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 29 | 7 | 8.65,0.0,0.79,0.34 | Text Item |
| note_2 | 29 | 7 | 9.47,0.0,0.79,0.34 | Label |
| note_3 | 29 | 7 | 10.29,0.0,0.79,0.34 | Point Value |
| note_4 | 29 | 7 | 11.12,0.0,0.79,0.34 | Detail Example Content |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 65 | 16 | 2.7,1.39,7.81,0.27 | Summary sample option topic text: 00Item+ XX point 0 value |
| subheading_1 | 126 | 12 | 0.81,2.18,5.67,0.55 | Feature module, summary sample option topic Text |
| subheading_2 | 126 | 12 | 6.86,2.18,5.67,0.55 | Item label point Value detail Example: content feature modul |
| number_1 | 15 | 10 | 1.67,2.95,1.18,0.17 | Detail 0 |
| label_1 | 28 | 10 | 4.39,2.95,1.18,0.17 | Summary 0... Sample Option |
| label_2 | 544 | 10 | 7.16,3.01,5.08,1.41 | Feature module |
| note_5 | 11 | 8 | 1.89,3.38,0.75,0.24 | Label |
| note_6 | 11 | 8 | 4.6,3.38,0.75,0.24 | Content |
| note_7 | 237 | 8 | 7.28,3.39,2.38,0.91 | Text item label |
| note_8 | 237 | 8 | 9.74,3.39,2.38,0.91 | Point value detail |
| note_9 | 50 | 7 | 1.28,3.88,0.55,0.67 | XX / -0 |
| note_10 | 50 | 7 | 1.88,3.88,0.55,0.67 | XX / -0 |
| note_11 | 50 | 7 | 2.7,3.88,0.55,0.67 | XX / -item |
| note_12 | 50 | 7 | 3.99,3.88,0.55,0.67 | XX / -0 |
| note_13 | 50 | 7 | 4.59,3.88,0.55,0.67 | XX / -0 |
| note_14 | 50 | 7 | 5.41,3.88,0.55,0.67 | XX / -example |
| note_15 | 44 | 6 | 7.53,3.81,1.02,0.25 | Example content |
| note_16 | 44 | 6 | 8.58,3.81,1.02,0.25 | XX module summary  / sample |
| note_17 | 44 | 6 | 9.8,3.81,1.02,0.25 | Content feature  / module summary |
| note_18 | 44 | 6 | 10.86,3.81,1.02,0.25 | XX option topic text |
| note_19 | 3 | 7 | 2.48,4.13,0.18,0.12 | ... |
| note_20 | 3 | 7 | 5.19,4.13,0.18,0.12 | ... |
| note_21 | 45 | 6 | 7.53,4.1,1.02,0.25 | Option topic text  / item/label point value |
| note_22 | 44 | 6 | 8.58,4.1,1.02,0.25 | Detail example |
| note_23 | 44 | 6 | 9.8,4.1,1.02,0.25 | XX label point |
| note_24 | 44 | 6 | 10.86,4.1,1.02,0.25 | ... |
| note_25 | 14 | 7 | 1.28,4.91,0.75,0.22 | Sample option |
| note_26 | 47 | 8 | 2.89,4.83,1.46,0.27 | Topic text / Item label point 00value |
| number_2 | 15 | 10 | 7.34,4.87,1.22,0.17 | Value 0 |
| number_3 | 15 | 10 | 9.09,4.87,1.22,0.17 | Summary 0 |
| label_3 | 15 | 10 | 10.84,4.87,1.22,0.17 | Feature module |
| note_27 | 66 | 8 | 1.28,5.2,1.97,0.28 | Detail |
| label_4 | 16 | 9 | 7.37,5.24,1.13,0.23 | Example |
| label_5 | 16 | 9 | 9.21,5.23,1.13,0.22 | Label |
| note_28 | 33 | 7 | 1.28,5.49,0.75,0.35 | Content feature module summary |
| label_6 | 16 | 9 | 7.4,5.27,1.13,0.23 | Content |
| label_7 | 16 | 9 | 9.25,5.26,1.13,0.22 | Point |
| label_8 | 16 | 9 | 9.25,5.26,1.13,0.22 | Feature |
| label_9 | 16 | 9 | 9.28,5.29,1.13,0.22 | Value |
| label_10 | 16 | 9 | 9.28,5.29,1.13,0.22 | Module |
| label_11 | 16 | 9 | 9.32,5.32,1.13,0.22 | Detail |
| label_12 | 16 | 9 | 9.32,5.32,1.13,0.22 | Summary |
| label_13 | 136 | 10 | 1.11,6.12,5.08,0.47 | Example content/XX Module |
| label_14 | 16 | 9 | 9.08,5.97,1.13,0.22 | Summary |
| label_15 | 16 | 9 | 9.12,6.0,1.13,0.22 | Sample |
| label_16 | 16 | 9 | 9.15,6.03,1.13,0.22 | Option |
| label_17 | 16 | 9 | 9.15,6.03,1.13,0.22 | Text |
| label_18 | 16 | 9 | 9.18,6.07,1.13,0.22 | Topic |
| label_19 | 16 | 9 | 9.18,6.07,1.13,0.22 | Item |
| note_29 | 46 | 7 | 7.34,6.37,1.22,0.24 | (Detail example content) |
| note_30 | 46 | 7 | 9.09,6.37,1.22,0.24 | (Sample option topic) |

Units: `unit_1` = note_1, note_2, note_3, note_4; `unit_2` = number_1, label_1, note_5, note_6, note_9, note_10…; `unit_3` = note_15, note_16, note_21, note_22; `unit_4` = note_17, note_18, note_23, note_24; `unit_5` = label_5, label_7, label_9, label_11; `unit_6` = label_8, label_10, label_12; `unit_7` = label_14, label_15, label_16, label_18; `unit_8` = label_17, label_19

## 52 arc-three-product-columns — Arc hub + three product columns

Icons on an arc around a central offer name, then three framed product columns with diagrams and red captions.  
Use when: An offering line with three deployment forms.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 52)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| subtitle_1 | 66 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| label_1 | 12 | 10 | 9.16,0.2,0.96,0.13 | Sample |
| label_2 | 6 | 10 | 10.12,0.18,0.52,0.18 | XX |
| label_3 | 6 | 10 | 10.62,0.18,0.53,0.18 | XX |
| label_4 | 8 | 10 | 11.14,0.18,0.62,0.18 | XX |
| label_5 | 10 | 10 | 11.75,0.18,0.78,0.18 | Feature |
| label_6 | 74 | 11 | 3.39,1.88,2.07,0.66 | Example content feature XX summary sample |
| label_7 | 25 | 11 | 5.38,1.77,1.07,0.47 | Sample option topic |
| label_8 | 34 | 11 | 6.67,1.77,1.48,0.47 | XX topic text item |
| label_9 | 34 | 11 | 8.17,1.88,1.48,0.47 | Text item label |
| note_1 | 469 | 7 | 8.66,1.76,4.07,0.74 | Point value detail example Content Feature module summary sa |
| label_10 | 34 | 11 | 2.19,2.14,1.48,0.47 | Label point |
| label_11 | 34 | 11 | 9.67,2.14,1.48,0.47 | Value |
| label_12 | 34 | 11 | 0.69,2.54,1.48,0.47 | XX value detail |
| note_2 | 77 | 7 | 7.32,2.52,1.34,0.38 | Option |
| note_3 | 91 | 6.36 | 8.98,2.52,1.48,0.38 | Text item |
| note_4 | 77 | 7 | 10.75,2.52,1.34,0.38 | Point |
| label_13 | 34 | 11 | 11.16,2.54,1.48,0.47 | Detail example |
| note_5 | 106 | 5 | 11.24,2.49,1.0,0.35 | XX Item&Label |
| subheading_1 | 18 | 14 | 3.81,2.8,0.99,0.34 | Label point value |
| heading_1 | 20 | 23.99 | 4.83,2.56,3.68,0.5 | Text item |
| subheading_2 | 33 | 14 | 8.53,2.78,1.03,0.34 | Detail example content feature |
| note_6 | 132 | 6 | 9.46,2.69,1.48,0.49 | Option, XX |
| note_7 | 77 | 7 | 7.32,3.0,1.34,0.38 | XX / XX |
| note_8 | 237 | 6 | 8.88,3.1,3.55,0.33 | Content, XX |
| note_9 | 82 | 7 | 8.98,3.0,1.48,0.38 | Topic |
| note_10 | 77 | 7 | 10.75,3.0,1.34,0.38 | Label |
| subheading_3 | 15 | 14 | 5.25,3.21,1.04,0.34 | Module summary |
| note_11 | 695 | 6 | 7.11,3.3,5.19,0.65 | example & XX Feature module |
| note_12 | 237 | 6 | 8.88,3.49,3.55,0.31 | Module |
| note_13 | 270 | 6 | -0.1,3.9,2.02,0.67 | Topic text item |
| note_14 | 237 | 6 | 8.88,3.85,3.55,0.3 | Summary sample |
| note_15 | 66 | 7 | -2.99,4.18,2.09,0.17 | Value detail example content – feature module summary sample |
| heading_2 | 27 | 12 | 2.37,4.19,1.28,0.47 | Option Topic Text |
| label_14 | 10 | 9 | 4.0,4.22,0.69,0.22 | Example |
| heading_3 | 49 | 12 | 5.56,4.19,2.23,0.49 | Feature Module Summary |
| note_16 | 264 | 6.36 | 7.21,4.1,3.17,0.43 | Label point |
| label_15 | 10 | 9 | 7.66,4.22,0.69,0.22 | Detail |
| note_17 | 104 | 6.36 | 9.43,4.23,2.51,0.24 | Point Value Detail Example |
| heading_4 | 34 | 12 | 9.54,4.19,1.6,0.41 | Module Summary Sample Option |
| note_18 | 143 | 6.36 | 10.48,4.1,1.72,0.43 | Value detail |
| label_16 | 10 | 9 | 11.33,4.22,0.69,0.22 | Content |
| note_19 | 198 | 6.36 | -0.27,4.64,2.36,0.46 | Label |
| subheading_4 | 33 | 11 | 1.65,4.59,2.71,0.27 | Value detail XX content |
| subheading_5 | 68 | 11 | 5.29,4.59,2.78,0.44 | XX content feature / Module summary / Sample option topic te |
| note_20 | 607 | 6 | 7.01,4.48,5.41,0.5 | Sample |
| note_21 | 34 | 6 | 8.42,4.61,0.79,0.25 | Text item |
| subheading_6 | 75 | 11 | 8.78,4.59,3.13,0.44 | Item: label point, value detail example, content feature mod |
| note_22 | 14 | 6 | 10.23,4.61,0.35,0.25 | Option |
| note_23 | 20 | 6 | 11.55,4.61,0.48,0.25 | Topic |
| note_24 | 56 | 7 | -3.14,5.7,2.24,0.17 | Summary sample option topic – text item label point |
| note_25 | 45 | 8 | 1.67,5.72,2.68,0.11 | Option, topic, text, item, XX point value |
| heading_5 | 22 | 12 | 2.02,6.44,1.97,0.28 | Item / Label / Point |
| heading_6 | 57 | 12 | 5.39,6.44,2.56,0.47 | Value detail example / Content feature |
| heading_7 | 64 | 12 | 8.91,6.44,2.87,0.47 | Option topic, text item label Point value detail |

Units: `unit_1` = label_1, label_2, label_3, label_4, label_5; `unit_2` = note_1, note_2, note_3, note_4, note_5, note_6…

## 53 three-columns-with-explanations — Three diagram columns + explanations

Left: three red-dashed columns of stacked items over a shared foundation; right: three red headings with paragraphs; bottom: logos and KPIs.  
Use when: Three industry use cases on one platform with results.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 53)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| label_1 | 11 | 10 | 9.19,0.18,0.93,0.18 | Sample |
| label_2 | 6 | 10 | 10.12,0.18,0.52,0.18 | XX |
| label_3 | 6 | 10 | 10.62,0.18,0.53,0.18 | XX |
| label_4 | 8 | 10 | 11.14,0.18,0.62,0.18 | XX |
| label_5 | 10 | 10 | 11.75,0.18,0.78,0.18 | Feature |
| subtitle_1 | 68 | 24 | 0.8,0.5,12.13,0.56 | Slide Title: State the Key Message of This Slide in One Line |
| heading_1 | 71 | 16 | 8.12,1.2,4.34,0.54 | Point value detail example content feature |
| subheading_1 | 85 | 11 | 0.89,1.53,2.39,0.58 | Example content / Feature module summary sample |
| subheading_2 | 85 | 11 | 3.4,1.53,2.39,0.58 | Text item / Label point value / Detail example content |
| subheading_3 | 86 | 11 | 5.91,1.53,2.39,0.58 | Feature module summary sample / Option topic text / Item lab |
| note_1 | 247 | 8 | 8.25,1.68,4.08,0.5 | Module summary sample option topic, text 00+ item label poin |
| heading_2 | 79 | 16 | 7.94,2.45,4.7,0.64 | Feature module summary, sample, option, topic text item labe |
| note_2 | 284 | 8 | 8.18,3.04,4.34,0.5 | Option topic text item label point value, detail example con |
| label_6 | 35 | 10 | 2.16,3.52,1.9,0.29 | Label point value detail example |
| body_1 | 66 | 10 | 4.17,3.52,1.9,0.44 | Value detail example content, feature, module summary sample |
| label_7 | 52 | 10 | 6.26,3.51,1.9,0.44 | Topic text item label point value detail example |
| label_8 | 22 | 9 | 2.36,3.85,1.5,0.25 | XX |
| label_9 | 22 | 9 | 4.41,3.97,1.5,0.17 | XX |
| label_10 | 22 | 9 | 6.46,3.84,1.5,0.25 | XX |
| heading_3 | 57 | 16 | 8.73,3.92,3.11,0.54 | Example content feature module summary sample option |
| label_11 | 22 | 9 | 2.36,4.14,1.5,0.25 | Topic text item |
| label_12 | 22 | 9 | 4.41,4.18,1.5,0.25 | Item label point |
| label_13 | 23 | 9 | 6.46,4.12,1.5,0.25 | Summary sample option |
| label_14 | 30 | 9 | 2.36,4.42,1.5,0.25 | Value detail example content |
| label_15 | 24 | 9 | 4.41,4.47,1.5,0.18 | Content feature module |
| label_16 | 37 | 9 | 6.46,4.41,1.5,0.25 | Option topic text item label point |
| note_3 | 251 | 8 | 8.25,4.4,4.08,0.5 | Topic text item label point value detail example, content fe |
| label_17 | 31 | 9 | 2.36,4.7,1.5,0.25 | Feature module summary sample |
| label_18 | 29 | 9 | 4.41,4.7,1.5,0.25 | Summary sample option topic |
| label_19 | 39 | 9 | 6.46,4.7,1.5,0.25 | Value detail example content feature |
| body_2 | 126 | 10 | 2.22,5.21,4.72,0.43 | Label point / XX detail / Example content / Feature module / |
| label_20 | 62 | 10 | 2.2,5.72,2.34,0.39 | XX label point |
| label_21 | 62 | 10 | 4.6,5.72,2.34,0.39 | XX text |
| kpi_1 | 56 | 12 | 8.11,6.01,1.64,0.4 | ↑00%+ / example content feature module summary sample |
| heading_4 | 22 | 12 | 9.96,6.01,1.06,0.4 | Topic / text item |
| kpi_2 | 33 | 12 | 11.18,6.01,1.25,0.4 | ↑00%+ / label point value detail |
| label_22 | 21 | 10.5 | 2.43,6.49,1.65,0.29 | Option topic |
| label_23 | 13 | 10.5 | 4.97,6.49,1.11,0.29 | Text item |

Units: `unit_1` = label_1, label_2, label_3, label_4, label_5; `unit_2` = heading_1, note_1, heading_2, note_2, heading_3, note_3; `unit_3` = subheading_1, subheading_2, subheading_3; `unit_4` = label_6, body_1, label_7, label_8, label_9, label_10…; `unit_5` = body_2, label_20, label_21; `unit_6` = label_22, label_23

## 54 rankings-no1 — No.1 rankings

Three columns with No.1 badges and sources, a central trophy circle and rankings listed on both sides.  
Use when: Market leadership claims (each needs a source in the notes).  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 54)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| subtitle_1 | 66 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| subheading_1 | 6 | 15.98 | 2.1,1.13,0.65,0.37 | Detail |
| subheading_2 | 4 | 15.98 | 6.19,1.13,0.65,0.37 | Item |
| subheading_3 | 13 | 15.98 | 9.69,1.13,0.87,0.37 | Option topic |
| number_1 | 6 | 16 | 2.39,1.47,0.73,0.37 | Text.0 |
| number_2 | 8 | 16 | 6.3,1.47,0.73,0.37 | Sample.0 |
| number_3 | 9 | 16 | 10.21,1.47,0.73,0.37 | Feature.0 |
| body_1 | 132 | 10 | 1.11,1.95,3.29,0.57 | Module. 0 summary Sample option topic text item label point  |
| body_2 | 184 | 10 | 4.85,1.84,3.46,0.78 | Item label point value detail example / Content feature modu |
| label_1 | 48 | 10 | 8.79,2.07,3.46,0.32 | Text item label Point + Value detail example |
| label_2 | 34 | 10 | 0.84,2.53,1.36,0.44 | 000+ example content |
| label_3 | 40 | 10 | 1.88,2.53,1.56,0.44 | 00+ feature module summary |
| label_4 | 36 | 10 | 3.14,2.53,1.38,0.44 | 00+ sample option topic |
| label_5 | 33 | 10 | 5.21,2.67,1.24,0.44 | 000+ module summary |
| label_6 | 60 | 10 | 6.48,2.67,1.96,0.42 | 0 label point value + 00 detail example content Feature |
| body_3 | 119 | 9 | 8.83,2.61,3.56,0.36 | 00+ content Feature, 0 module summary sample option, XX, Tex |
| body_4 | 112 | 10 | 0.52,4.21,4.19,0.34 | Module. 0 summary Sample option topic (XX) item label point  |
| label_7 | 46 | 10 | 8.6,4.29,3.47,0.17 | Content XX module summary |
| body_5 | 103 | 10 | 0.71,4.77,3.83,0.34 | Example. 0 content Feature module summary sample (XX) topic  |
| heading_1 | 107 | 12 | 5.28,4.9,3.26,0.67 | Text item label point value detail example content / Feature |
| body_6 | 92 | 10 | 8.81,4.77,3.47,0.34 | Value detail Example Content feature module summary sample |
| body_7 | 95 | 10 | 0.95,5.33,3.58,0.34 | Sample. 0 option Topic text item label (XX) value detail exa |
| label_8 | 84 | 10 | 8.8,5.33,3.17,0.34 | Module summary Sample option topic text item |
| heading_2 | 107 | 12 | 5.28,5.67,3.26,0.67 | Module Summary sample Option topic text item / Label.0 |
| body_8 | 112 | 10 | 0.49,5.88,4.19,0.34 | Label. 0 point Value detail example content feature module s |
| label_9 | 46 | 10 | 8.66,5.97,3.47,0.17 | Label point value Detail |
| label_10 | 49 | 9 | 9.85,6.45,2.8,0.25 | Point: XX, Detail, Example, Content, feature. |

Units: `unit_1` = subheading_1, subheading_2, subheading_3, number_1, number_2, number_3…; `unit_2` = heading_1, heading_2

## 55 cloud-steps-paired-groups — Cloud diagram + three paired groups

Left: cloud with process chips and two framed outcomes over a three-step image flow; right: three headed groups of two tiles.  
Use when: A solution flow on the left and three benefit groups on the right.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 55)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 58 | 7 | -0.13,0.06,1.55,0.24 | Content feature Module summary |
| note_2 | 13 | 6 | 8.83,0.0,0.63,0.16 | 要要 |
| note_3 | 13 | 6 | 9.47,0.0,0.63,0.16 | 示容要 |
| note_4 | 13 | 6 | 10.12,0.0,0.63,0.16 | 点内 |
| note_5 | 13 | 6 | 10.77,0.0,0.63,0.16 | 容要 |
| note_6 | 13 | 6 | 11.41,0.0,0.63,0.16 | 文内例 |
| note_7 | 13 | 6 | 12.06,0.0,0.63,0.16 | 例容 |
| note_8 | 41 | 6 | 12.71,0.0,0.63,0.34 | 要文 / 文文 |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_9 | 11 | 7 | 8.83,0.18,0.63,0.16 | 本点 |
| note_10 | 13 | 6 | 9.47,0.18,0.63,0.16 | 点本 |
| note_11 | 13 | 6 | 10.12,0.18,0.63,0.16 | 要示 |
| note_12 | 13 | 6 | 10.77,0.18,0.63,0.16 | 内文 |
| note_13 | 13 | 6 | 11.41,0.18,0.63,0.16 | 例内 |
| note_14 | 13 | 6 | 12.06,0.18,0.63,0.16 | 点文 |
| heading_1 | 104 | 14 | 7.08,1.36,5.47,0.47 | 点例点内， 示要要要示示 |
| subheading_1 | 17 | 16 | 2.24,2.08,2.09,0.27 | 要文例-文点本点本文 |
| label_1 | 142 | 11 | 7.34,1.97,2.36,1.0 | 点点点例本 / 示例点XX点示文 |
| label_2 | 142 | 11 | 9.92,1.97,2.36,1.0 | 例文示要要要示 / 要要>00% |
| label_3 | 31 | 10.5 | 1.29,2.72,1.26,0.42 | 例本示要容例 |
| label_4 | 31 | 10.5 | 2.78,2.72,1.26,0.42 | 例本要容容例 |
| label_5 | 31 | 10.5 | 4.27,2.72,1.26,0.42 | 本点内文XX内点 |
| number_1 | 104 | 14 | 7.08,3.09,5.47,0.47 | “0”示本容本，例本文示文容 |
| subheading_2 | 18 | 12 | 1.4,3.47,1.68,0.2 | 要文例本点XX点容本示 |
| subheading_3 | 14 | 12 | 4.04,3.47,1.35,0.2 | 要文例本点XX要文 |
| label_6 | 142 | 11 | 7.34,3.7,2.36,1.0 | XX示要内要容点 / 容要00%示要本要示内 |
| label_7 | 142 | 11 | 9.92,3.7,2.36,1.0 | 例本示例容点要 / 本点点文本要容 |
| label_8 | 11 | 10.5 | 3.51,4.33,0.88,0.18 | 例示示要示本 |
| heading_2 | 104 | 14 | 7.08,4.83,5.47,0.47 | 例文要示内文要，例示示点 |
| label_9 | 142 | 11 | 7.34,5.47,2.36,1.0 | 点示要容文要 / 容点本文，示例本示 |
| label_10 | 142 | 11 | 9.92,5.47,2.36,1.0 | 例点例容例点 / 内示要点例点，示本示要 |
| label_11 | 14 | 10.5 | 0.8,6.27,1.19,0.18 | 容要点点本点文 |
| label_12 | 12 | 10.5 | 2.91,6.27,1.02,0.18 | XX文容容文点示 |
| label_13 | 29 | 10.5 | 4.85,6.18,1.19,0.35 | 容要例点例要本点（XX） |

Units: `unit_1` = note_2, note_3, note_4, note_5, note_6, note_7…

## 56 pain-solution-benefits — Pain points → solution → benefits

Left: three red pain points; centre: solution diagram with scenarios and achievements; right: benefits with red figures.  
Use when: Problem → solution → result for one customer or segment.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 56)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 11 | 7 | 8.83,0.0,0.63,0.16 | Label |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Point |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Value |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Module |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Summary |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Sample |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Label Point |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Detail |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Example XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Feature |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Option |
| note_12 | 13 | 6 | 11.41,0.18,0.63,0.16 | Topic & Text |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Item |
| subheading_1 | 11 | 14 | 1.56,1.8,1.05,0.24 | Item label |
| subheading_2 | 42 | 14 | 4.42,1.81,4.49,0.24 | Label point value detail |
| subheading_3 | 8 | 14 | 11.03,1.8,0.92,0.24 | Text |
| subheading_4 | 143 | 11 | 0.85,2.43,2.21,0.75 | Point value detail / 0example+ content feature module summar |
| subheading_5 | 133 | 11 | 0.91,2.42,2.09,0.75 | Feature module summary / Sample option topic, text item > 0  |
| subheading_6 | 108 | 11 | 0.97,2.42,1.97,0.75 | Feature module summary / Sample option topic text: 00 item / |
| subheading_7 | 102 | 11 | 0.97,2.33,1.97,0.75 | Sample option topic text / Item, label point value detail ex |
| subheading_8 | 95 | 11 | 0.97,2.42,1.97,0.75 | Content feature, module summary / Sample option topic text / |
| subheading_9 | 86 | 11 | 1.17,2.42,1.57,0.75 | Summary sample option / Topic text: 0.0 item / Label point v |
| heading_1 | 9 | 12 | 6.26,2.49,0.82,0.2 | Label |
| note_14 | 16 | 7 | 5.09,2.62,0.39,0.1 | Content feature |
| note_15 | 15 | 7 | 5.64,2.73,0.39,0.1 | Module summary |
| note_16 | 15 | 7 | 7.27,2.73,0.39,0.1 | Detail example |
| note_17 | 18 | 7 | 7.75,2.62,0.49,0.1 | Label point value |
| note_18 | 42 | 7 | 4.47,3.41,1.13,0.24 | Sample option topic text |
| label_1 | 55 | 10.5 | 4.48,3.18,4.37,0.18 | Content feature module summary sample option |
| note_19 | 29 | 7 | 7.88,3.41,0.8,0.24 | Sample option topic |
| note_20 | 41 | 7 | 5.63,3.52,1.0,0.24 | Example content feature module summary |
| note_21 | 38 | 7 | 6.69,3.52,1.02,0.24 | Point value detail |
| label_2 | 14 | 10.5 | 6.07,3.96,1.2,0.18 | Text item |
| label_3 | 24 | 10.5 | 5.66,4.71,2.0,0.18 | Topic text item |
| note_22 | 15 | 8 | 4.86,5.05,0.82,0.15 | XX label Point |
| note_23 | 13 | 8 | 4.86,5.06,0.82,0.15 | Value |
| note_24 | 13 | 8 | 4.86,5.05,0.82,0.15 | XX |
| note_25 | 15 | 8 | 4.86,5.05,0.82,0.15 | Summary Sample |
| note_26 | 409 | 8 | 4.58,5.58,4.89,0.67 | Content feature: module summary sample 0 option → 0 topic, t |
| label_4 | 11 | 10.5 | 3.46,5.91,1.0,0.18 | Example |
| note_27 | 38 | 8 | 4.86,5.9,2.33,0.13 | Option, topic text item |
| note_28 | 26 | 8 | 7.48,5.9,1.62,0.13 | XX + XX Feature → XX |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = note_22, note_23, note_24; `unit_3` = note_25, note_27, note_28

## 57 challenges-current-target — Challenges · current · target · advantages

Four columns: challenges, the current state diagram, the target architecture, and advantages with red figures.  
Use when: Modernization from as-is to to-be.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 57)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Item |
| note_2 | 11 | 7 | 9.47,0.0,0.63,0.16 | Label |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Point |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Feature |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Module |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Summary |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Item Label |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Value |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Detail XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Content |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Sample |
| note_12 | 15 | 6 | 11.41,0.18,0.63,0.16 | Option & Topic |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Text |
| heading_1 | 53 | 16 | 1.75,1.51,3.8,0.27 | Text XX label point, value detail example content |
| heading_2 | 52 | 16 | 7.92,1.51,3.53,0.27 | Feature module, summary sample option topic text |
| number_1 | 31 | 12 | 7.38,2.19,1.44,0.59 | 0,000+ XX |
| heading_3 | 31 | 12 | 8.96,2.19,1.44,0.59 | 0 content feature |
| heading_4 | 31 | 12 | 10.55,2.19,1.44,0.59 | XX0 summary sample 0000 |
| body_1 | 66 | 9 | 1.19,2.8,1.27,0.24 | Point value detail XX content, feature module summary sample |
| label_1 | 22 | 10.5 | 1.23,2.6,1.18,0.15 | XX000.0 label, 00.0% |
| label_2 | 14 | 9 | 1.45,2.8,0.7,0.09 | XX topic text |
| number_2 | 5 | 10.5 | 1.65,2.6,0.36,0.15 | 00.0% |
| note_14 | 21 | 7 | 5.08,2.92,1.11,0.12 | Item: XX & Point |
| note_15 | 56 | 8 | 9.9,3.02,2.21,0.13 | XX + Topic: text item, label point, value detail... |
| body_2 | 80 | 10 | 1.56,3.16,1.85,0.31 | Value detail example / Content feature, module summary, samp |
| label_3 | 53 | 10 | 3.9,3.16,1.39,0.31 | XX item label / Point, value detail example content |
| label_4 | 24 | 9 | 10.24,3.34,1.57,0.15 | Summary: sample option |
| label_5 | 11 | 9 | 8.96,3.68,0.74,0.15 | Detail |
| label_6 | 31 | 9 | 10.34,3.73,1.77,0.15 | Module: summary sample option |
| label_7 | 17 | 10 | 2.06,3.96,1.35,0.15 | Feature XX |
| label_8 | 11 | 10 | 3.9,3.96,0.89,0.15 | Summary |
| label_9 | 8 | 9 | 7.85,4.12,0.6,0.15 | Example |
| label_10 | 11 | 9 | 9.25,4.21,0.74,0.15 | Example |
| label_11 | 27 | 9 | 10.44,4.11,1.89,0.15 | Topic: text item |
| label_12 | 8 | 9 | 7.33,4.41,0.61,0.15 | Content |
| label_13 | 7 | 9 | 8.39,4.41,0.54,0.15 | Feature |
| label_14 | 31 | 9 | 10.51,4.5,1.53,0.15 | Module: summary sample option |
| label_15 | 53 | 10 | 2.13,4.67,1.28,0.31 | Sample option topic / Text item, label, point value |
| body_3 | 67 | 10 | 3.9,4.67,1.44,0.31 | Detail example content / Feature module, summary, sample opt |
| label_16 | 15 | 9 | 7.18,4.8,0.54,0.15 | Summary sample |
| label_17 | 6 | 9 | 8.63,4.8,0.41,0.15 | Module |
| label_18 | 7 | 9 | 9.58,4.73,0.38,0.15 | Content |
| label_19 | 16 | 9 | 10.62,4.88,1.15,0.15 | Topic: text |
| label_20 | 5 | 9 | 7.45,5.22,0.41,0.15 | Topic |
| label_21 | 12 | 9 | 8.13,5.22,0.87,0.15 | Text |
| label_22 | 44 | 10 | 1.88,5.31,1.53,0.31 | Topic text / Item label point XX detail XX |
| label_23 | 48 | 10 | 3.9,5.31,1.18,0.31 | Content XX / Module summary sample XX topic XX |
| label_24 | 13 | 9 | 7.67,5.52,0.96,0.15 | Option |
| label_25 | 11 | 9 | 9.25,5.26,0.74,0.15 | Feature |
| label_26 | 34 | 9 | 10.51,5.26,1.85,0.15 | Detail: example content feature |
| label_27 | 19 | 9 | 2.06,5.82,1.35,0.15 | Item/Label point |
| label_28 | 13 | 9 | 3.9,5.82,0.89,0.15 | Value detail |
| label_29 | 11 | 9 | 8.96,5.78,0.74,0.15 | Module |
| label_30 | 25 | 9 | 10.44,5.65,1.77,0.15 | Label: point value |
| label_31 | 26 | 10 | 7.55,5.97,1.2,0.17 | 0 item label point value |
| label_32 | 47 | 9 | 10.34,6.03,1.48,0.15 | Point: value detail example content feature |
| label_33 | 29 | 9 | 10.18,6.42,1.99,0.15 | Topic: text item label |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = body_1, label_1; `unit_3` = label_2, number_2; `unit_4` = label_5, label_10, label_18, label_25, label_29

## 58 map-platform-blocks — Map + platform blocks

Left: region map with KPIs; right: scenario images over a layered platform with red labels.  
Use when: National or sector platform with its coverage and components.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 58)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Option |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Topic |
| note_3 | 11 | 7 | 10.12,0.0,0.63,0.16 | Text |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Detail |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Example |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Content |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Option Topic |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Item |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Label XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Value |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Feature |
| note_12 | 17 | 6 | 11.41,0.18,0.63,0.16 | Module & Summary |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Sample |
| note_14 | 5 | 8 | 6.43,1.58,0.25,0.15 | Label |
| note_15 | 5 | 8 | 7.31,1.58,0.25,0.15 | Point |
| note_16 | 5 | 8 | 7.99,1.58,0.25,0.15 | Value |
| note_17 | 4 | 8 | 8.92,1.58,0.25,0.15 | Item |
| label_1 | 6 | 9 | 9.72,1.58,0.25,0.15 | Detail |
| note_18 | 7 | 8 | 10.53,1.5,0.25,0.3 | Example |
| note_19 | 7 | 8 | 11.33,1.5,0.25,0.3 | Content |
| subheading_1 | 4 | 20 | 2.68,1.93,0.56,0.34 | Text |
| label_2 | 13 | 9 | 6.93,2.16,0.56,0.17 | Value detail |
| label_3 | 9 | 9 | 8.95,2.16,0.57,0.17 | Text item |
| label_4 | 12 | 9 | 10.98,2.16,0.56,0.17 | Label point |
| number_1 | 4 | 18 | 1.42,2.89,0.57,0.3 | 000+ |
| number_2 | 4 | 18 | 2.66,2.89,0.57,0.3 | 000+ |
| number_3 | 7 | 18 | 3.91,2.89,0.55,0.3 | Text. 0 |
| label_5 | 17 | 9 | 1.2,3.27,1.02,0.15 | Item label point |
| label_6 | 30 | 9 | 2.36,3.27,1.18,0.15 | Value detail example content |
| label_7 | 31 | 9 | 3.68,3.27,1.01,0.15 | Feature module summary Sample |
| label_8 | 24 | 10 | 8.41,3.53,1.64,0.24 | Detail example content |
| note_20 | 11 | 7 | 4.26,3.76,0.53,0.12 | Option: XX |
| note_21 | 17 | 8 | 7.62,3.96,1.06,0.24 | Feature module |
| note_22 | 17 | 8 | 8.83,3.96,1.06,0.24 | Summary sample |
| note_23 | 17 | 8 | 10.04,3.96,1.06,0.24 | Option XX |
| note_24 | 15 | 8 | 5.85,4.62,0.45,0.13 | Summary sample |
| subheading_2 | 13 | 11 | 8.89,4.46,0.69,0.19 | Example & XX |
| note_25 | 23 | 8 | 11.49,4.62,0.67,0.13 | Summary&Sample option |
| note_26 | 7 | 4 | 2.84,4.92,0.22,0.07 | Content |
| note_27 | 6 | 4 | 2.97,4.74,0.21,0.07 | Text |
| note_28 | 5 | 4 | 3.61,4.94,0.14,0.07 | Label |
| note_29 | 9 | 4 | 3.8,4.72,0.29,0.07 | Item |
| note_30 | 9 | 4 | 3.86,4.82,0.28,0.07 | Text |
| note_31 | 7 | 4 | 3.87,4.95,0.22,0.07 | Label |
| note_32 | 5 | 4 | 4.15,4.94,0.15,0.07 | Topic |
| note_33 | 16 | 7 | 7.09,4.82,0.87,0.22 | Summary |
| note_34 | 16 | 7 | 9.86,4.82,0.87,0.22 | Sample |
| note_35 | 47 | 7 | 11.03,4.87,1.26,0.29 | Value detail |
| note_36 | 6 | 4 | 2.94,5.03,0.18,0.07 | Module |
| note_37 | 7 | 4 | 2.97,5.2,0.18,0.07 | Feature |
| note_38 | 14 | 4 | 3.25,5.08,0.32,0.07 | Sample Option |
| note_39 | 7 | 4 | 3.35,4.99,0.14,0.07 | Summary |
| note_40 | 6 | 4 | 3.63,5.17,0.2,0.07 | Sample |
| note_41 | 5 | 4 | 3.75,5.04,0.19,0.07 | Point |
| note_42 | 3 | 4 | 3.76,4.99,0.11,0.07 | XX |
| note_43 | 5 | 4 | 3.76,5.11,0.15,0.07 | Point |
| note_44 | 9 | 4 | 3.94,5.15,0.3,0.07 | Example |
| note_45 | 7 | 4 | 3.97,5.23,0.22,0.07 | Detail |
| note_46 | 5 | 4 | 4.3,5.2,0.12,0.07 | Value |
| note_47 | 17 | 7 | 5.43,4.96,0.94,0.19 | Value detail |
| note_48 | 17 | 7 | 5.43,5.19,0.94,0.19 | Example content |
| note_49 | 16 | 7 | 7.94,5.08,0.87,0.22 | Feature |
| note_50 | 16 | 7 | 8.92,5.08,0.87,0.22 | Module |
| note_51 | 23 | 7 | 11.03,5.21,1.26,0.16 | Topic text item |
| note_52 | 5 | 4 | 1.97,5.28,0.18,0.07 | Topic |
| note_53 | 6 | 4 | 1.99,5.38,0.21,0.07 | Option |
| note_54 | 4 | 4 | 2.11,5.52,0.12,0.07 | Text |
| note_55 | 4 | 4 | 2.57,5.44,0.14,0.07 | Item |
| note_56 | 7 | 4 | 3.09,5.43,0.21,0.07 | Example |
| note_57 | 6 | 4 | 3.59,5.29,0.16,0.07 | Detail |
| note_58 | 7 | 4 | 3.82,5.33,0.22,0.07 | Option |
| note_59 | 8 | 4 | 4.0,5.38,0.26,0.07 | Content |
| note_60 | 7 | 4 | 4.16,5.45,0.22,0.07 | Summary |
| note_61 | 8 | 4 | 4.45,5.39,0.25,0.07 | Module |
| note_62 | 8 | 4 | 4.52,5.28,0.27,0.07 | Feature |
| note_63 | 17 | 7 | 5.43,5.43,0.94,0.19 | Feature module |
| heading_1 | 15 | 12 | 8.73,5.34,1.01,0.2 | Feature module |
| note_64 | 23 | 7 | 11.03,5.42,1.26,0.19 | Label point |
| note_65 | 5 | 4 | 2.11,5.7,0.13,0.07 | Label |
| note_66 | 12 | 4 | 3.27,5.64,0.31,0.07 | Point Value |
| note_67 | 6 | 4 | 3.59,5.63,0.21,0.07 | Item |
| note_68 | 16 | 8 | 7.73,5.64,0.51,0.16 | Example content |
| note_69 | 15 | 8 | 8.93,5.64,0.64,0.12 | Feature module |
| note_70 | 23 | 8 | 10.23,5.67,0.7,0.12 | Summary sample option |
| label_9 | 11 | 9 | 6.98,6.53,0.38,0.15 | Topic text |
| label_10 | 11 | 9 | 8.75,6.53,0.38,0.15 | Item label |
| label_11 | 12 | 9 | 10.48,6.53,0.38,0.15 | Point value |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…; `unit_2` = note_21, note_22, note_23; `unit_3` = note_24, note_47, note_48, note_63; `unit_4` = note_25, note_35, note_51, note_64; `unit_5` = note_26, note_27, note_28, note_29, note_30, note_31…; `unit_6` = note_33, note_34, note_49, note_50

## 59 three-image-columns-proof — Three image columns + proof

Three headed columns each with an image, a list and metrics; bottom strip of customer logo slots and figures.  
Use when: Three growth drivers with visuals and references.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 59)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Example |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Content |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Feature |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Topic |
| note_5 | 11 | 7 | 11.41,0.0,0.63,0.16 | Text |
| note_6 | 13 | 6 | 12.06,0.0,0.63,0.16 | Item |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Example / Content |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Module |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Summary XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Option |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Label |
| note_12 | 14 | 6 | 11.41,0.18,0.63,0.16 | Point & Value |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Detail |
| subheading_1 | 111 | 14 | 0.56,1.07,3.35,0.83 | Feature / Module summary / Sample option / Topic text item l |
| subheading_2 | 92 | 14 | 4.26,1.07,2.62,0.58 | Summary / Sample option topic text / Item label point / Valu |
| subheading_3 | 77 | 14 | 7.27,1.07,2.72,0.58 | Feature / Module summary sample / Option topic / Text item / |
| subheading_4 | 60 | 14 | 10.54,1.07,1.87,0.58 | Value / Detail example / Content feature / Module summary |
| heading_1 | 35 | 16 | 0.65,2.45,3.94,0.3 | Summary sample option topic text |
| heading_2 | 47 | 16 | 4.89,2.45,3.5,0.3 | XX label point value detail example content |
| heading_3 | 39 | 16 | 9.38,2.45,2.69,0.3 | Feature module summary sample option |
| label_1 | 46 | 9 | 1.05,2.99,3.16,0.15 | Topic text item / XX / Point / XX / Detail |
| body_1 | 62 | 9 | 4.86,2.99,3.61,0.15 | XX content feature / XX / XX Sample / Option / Topic / XX |
| label_2 | 47 | 9 | 9.32,2.99,2.78,0.15 | Item / Label point / Value / Detail example |
| note_14 | 6 | 7 | 5.3,3.42,0.37,0.12 | Option |
| note_15 | 5 | 7 | 7.67,3.43,0.3,0.12 | Label |
| note_16 | 9 | 7 | 5.81,3.5,0.51,0.12 | Text |
| note_17 | 8 | 7 | 6.46,3.54,0.47,0.12 | XX |
| note_18 | 8 | 7 | 7.12,3.49,0.47,0.12 | Item |
| note_19 | 9 | 6 | 5.39,3.93,0.41,0.1 | Content |
| note_20 | 7 | 6 | 6.17,3.97,0.3,0.1 | Feature |
| note_21 | 6 | 6 | 6.9,3.97,0.28,0.1 | Module |
| note_22 | 15 | 6 | 7.67,3.94,0.19,0.1 | Summary&Sample |
| label_3 | 21 | 9 | 5.97,4.41,1.46,0.15 | XX Module |
| body_2 | 126 | 10 | 1.06,4.92,3.15,0.58 | Point value detail: 0,000 example/content / XX0 module: +00% |
| body_3 | 129 | 10 | 5.03,4.92,3.24,0.58 | Option topic text XX: 0,000 label/point / 0 value 0 detail e |
| body_4 | 174 | 10 | 8.72,4.92,3.95,0.58 | Option topic text item label, point 0,000+ value Detail exam |
| heading_4 | 34 | 14 | 0.93,5.73,1.93,0.34 | 00% text Item label Point value |
| heading_5 | 46 | 14 | 0.93,6.2,2.15,0.34 | 000+ Detail Example content feature module |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…

## 60 staircase-photo-cards — Staircase stages + photo + cards

Rising stages (1.0 → 4.0) with bullets, a photo of the goal, and four bottom cards with before/after figures.  
Use when: Industry evolution in four stages with outcome metrics.  
Picture: `assets/library/thumbs/patterns-6.jpg` (tile 60)

| name | max | pt | box x,y,w,h | placeholder |
|---|---|---|---|---|
| note_1 | 13 | 6 | 8.83,0.0,0.63,0.16 | Content |
| note_2 | 13 | 6 | 9.47,0.0,0.63,0.16 | Feature |
| note_3 | 13 | 6 | 10.12,0.0,0.63,0.16 | Module |
| note_4 | 13 | 6 | 10.77,0.0,0.63,0.16 | Text |
| note_5 | 13 | 6 | 11.41,0.0,0.63,0.16 | Item |
| note_6 | 11 | 7 | 12.06,0.0,0.63,0.16 | Label |
| note_7 | 41 | 6 | 12.71,0.0,0.63,0.34 | Content Feature |
| title | 126 | 24 | 0.87,0.4,11.41,0.5 | Slide Title: State the Key Message of This Slide in One Line |
| note_8 | 13 | 6 | 8.83,0.18,0.63,0.16 | Summary |
| note_9 | 13 | 6 | 9.47,0.18,0.63,0.16 | Sample XX |
| note_10 | 13 | 6 | 10.12,0.18,0.63,0.16 | Topic |
| note_11 | 13 | 6 | 10.77,0.18,0.63,0.16 | Point |
| note_12 | 15 | 6 | 11.41,0.18,0.63,0.16 | Value & Detail |
| note_13 | 13 | 6 | 12.06,0.18,0.63,0.16 | Example |
| heading_1 | 54 | 18 | 3.01,1.43,7.31,0.3 | Text → Item → Label + point |
| label_1 | 6 | 12 | 0.91,2.1,0.63,0.25 | Text |
| subheading_1 | 16 | 14 | 10.15,2.14,1.74,0.24 | Option XX |
| kpi_1 | 25 | 16 | 8.08,2.44,1.14,0.35 | Label 0.0 / (Point value) |
| subheading_2 | 15 | 14 | 1.41,3.05,1.34,0.33 | Detail example |
| subheading_3 | 15 | 14 | 1.41,3.05,1.34,0.33 | Summary sample |
| kpi_2 | 28 | 16 | 5.99,3.03,1.26,0.38 | Value 0.0 / (Detail example) |
| body_1 | 88 | 10.5 | 7.79,2.86,1.73,0.71 | Example content / Feature / Module summary / Sample + Option |
| kpi_3 | 29 | 16 | 3.89,3.47,1.38,0.41 | Summary 0.0 / (Sample option) |
| label_2 | 58 | 10.5 | 6.01,3.5,1.21,0.87 | Point value / Detail example content / ... |
| kpi_4 | 30 | 16 | 1.32,3.94,1.68,0.38 | Content 0.0 / (Feature module) |
| label_3 | 44 | 10.5 | 3.98,3.94,1.2,0.69 | Item label / Point value detail / ... |
| heading_2 | 34 | 14 | 9.89,4.22,2.25,0.24 | Feature & module summary sample |
| label_4 | 60 | 10.5 | 1.36,4.41,1.6,0.53 | Topic text / Item label / ... |
| label_5 | 10 | 12 | 11.49,4.73,0.91,0.19 | Topic |
| label_6 | 9 | 10 | 1.12,5.13,0.75,0.17 | Label |
| label_7 | 9 | 10 | 2.33,5.13,0.7,0.17 | Point |
| label_8 | 18 | 10 | 3.18,5.13,1.38,0.17 | Value detail |
| label_9 | 11 | 10 | 4.64,5.13,0.87,0.17 | Topic text |
| label_10 | 19 | 10 | 5.87,5.13,1.47,0.17 | Text item |
| label_11 | 49 | 10 | 7.69,5.07,2.27,0.29 | Example XX, feature module, XX, sample option |
| label_12 | 12 | 10 | 10.51,5.13,0.98,0.17 | Item |
| subheading_4 | 25 | 14 | 3.79,5.6,2.77,0.36 | Topic text item |
| subheading_5 | 25 | 14 | 9.76,5.6,2.77,0.36 | Point value |
| label_13 | 62 | 10.5 | 0.96,6.05,2.46,0.52 | Content feature / Module summary → Sampleoption |
| body_2 | 62 | 10.5 | 3.98,6.05,2.39,0.52 | Label point value / Detail example → Content feature module |
| label_14 | 51 | 10.5 | 7.15,6.05,2.02,0.52 | XX: 00 topic → 0 / XX: 0 item → 0 label |
| label_15 | 49 | 10.5 | 10.17,6.05,1.95,0.52 | Detail example / 000+ → 0,000+ |

Units: `unit_1` = note_1, note_2, note_3, note_4, note_5, note_6…
