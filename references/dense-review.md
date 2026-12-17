# Dense business reviews

Start with the decision. Preserve names, dates, units and uncertainty. Separate actuals, forecasts and targets. Put exceptions first. Compare like periods and keep the same order across regions and languages.

| Material | Arrangement | Detail to retain |
|---|---|---|
| Delivery, pipeline or issue log | Deck.review | Workstream, evidence against plan, consequence, next action, owner and date |
| Financial comparison | Review table or native chart plus commentary | Period, currency, actual, plan, variance, explanation |
| Architecture | solution_overview or layers | Scenario, workload, capability, dependency and constraint |
| Options or strategy | matrix or compare | Common criteria, evidence, trade-offs, recommendation |
| Roadmap | timeline or process plus dependencies | Milestone, acceptance criterion, blocker, owner |

Use the fewest pages that stay readable. Aim for 6–10 concise records when the source supports them. Combine short lists with a related comparison. Keep covers and dividers quiet. Avoid stretching cards to fill space. Never add invented metrics or generic filler.

## Build

Run from the skill directory with Python 3.9+, python-pptx, Pillow and lxml.

    python scripts/build.py examples/review.json review.pptx
    python scripts/audit.py review.pptx --strict
    python scripts/audit.py review.pptx --json
    python scripts/test_review.py

Replace the fictional facts in examples/review.json. Set top-level `"qa_strict": true` to save a draft but fail the build on leftover template text, layout findings, errors or warnings. The separate strict option controls slot limits.

In Python call `d.review(title, headers, rows, summary="", decision="", source="", widths=None, notes="")`. It returns the created slides. Pass plain strings, 2–7 columns and one record per row. Positive relative weights such as [1.5, 4, 3, 2] override automatic sizing. Use the Huawei widescreen master.

Keep the headline to one line. Write a verdict in the summary, evidence and actions in the table, and a specific ask at the bottom. The summary and decision repeat on every page. Omit fields without support. For excessive wrapping, reallocate width from short columns, remove redundant words, then split long records with clear labels. Preserve qualifications. For a single-page request, check the returned page count and restructure if needed. Never silently discard continuation slides.

## Review the saved deck

1. Reconcile row counts, totals, percentages versus percentage points, dates, currencies, units, names and sources with the input. Flag unresolved facts explicitly. A source label alone does not verify accuracy.
2. Review findings by slide, shape and cell. Move or reflow collisions. Align related rows and columns. Protect the footer. Keep full sentences in narrative cells and parallel phrases in headers. Replace hype with evidence. For example, replace “significantly improved performance” with the measured change and period when available. In Chinese, replace “持续赋能业务发展” with the specific action and result.
3. On Windows with desktop PowerPoint and pywin32, run `python scripts/powerpoint_qa.py review.pptx preview` on a trusted local deck. It opens read-only, exports PNGs and compares top-level text and cell bounds. Use a fresh directory. Else run `python scripts/render.py review.pptx` with LibreOffice and Poppler.
4. Inspect every page for clipping, awkward wraps, Chinese punctuation, spacing, contrast, layering, diagram and chart labels, and logo clearance. Fix the source, rebuild and rerun. Disclose any remaining findings or missing render checks.

The audit estimates fit from available fonts and geometry. Rotated or mirrored groups, inherited formatting, chart internals, intentional layers and substituted fonts require visual judgment. Notes are advisory. Strict mode returns nonzero for warnings or errors. Document intentional exceptions.
