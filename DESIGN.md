---
version: "alpha"
name: Market Intelligence Folio
description: An editorial research brief with the precision of a market terminal.
colors:
  primary: "#172C3C"
  secondary: "#485866"
  tertiary: "#0B6F69"
  neutral: "#F4F1E8"
  on-tertiary: "#F4F1E8"
  positive: "#1F754F"
  negative: "#B5423A"
  caution: "#825A16"
  information: "#315F82"
  light:
    page: "#F4F1E8"
    surface: "#FBFAF6"
    surface-subtle: "#EEEAE0"
    surface-raised: "#E5DFD3"
    ink: "#172C3C"
    muted: "#485866"
    quiet: "#5C6D79"
    line: "#D4CCBD"
    accent: "#0B6F69"
    positive: "#1F754F"
    negative: "#B5423A"
    caution: "#825A16"
    information: "#315F82"
  dark:
    page: "#101A23"
    surface: "#172631"
    surface-subtle: "#1D303C"
    surface-raised: "#263B48"
    ink: "#F3F0E7"
    muted: "#BEC8C8"
    quiet: "#92A2A7"
    line: "#354B57"
    accent: "#72C3B4"
    positive: "#78C99C"
    negative: "#F18D83"
    caution: "#E8BF73"
    information: "#9CC7E7"
typography:
  display:
    fontFamily: "Iowan Old Style, Palatino Linotype, Georgia, serif"
    fontSize: 1.8rem
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: "-0.035em"
  heading:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: 1.25rem
    fontWeight: 620
    lineHeight: 1.4
  body:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: 0.9375rem
    fontWeight: 400
    lineHeight: 1.68
  label:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: 0.6875rem
    fontWeight: 600
    letterSpacing: "0.08em"
  data:
    fontFamily: "SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: 0.75rem
    fontWeight: 500
    lineHeight: 1.5
rounded:
  sm: 5px
  md: 8px
  lg: 12px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
motion:
  feedback:
    duration: 120ms
    timingFunction: ease-out
  disclosure:
    duration: 180ms
    timingFunction: ease-out
components:
  button-primary:
    backgroundColor: "{colors.tertiary}"
    textColor: "{colors.on-tertiary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
    height: 42px
  tag-selected:
    backgroundColor: "{colors.tertiary}"
    textColor: "{colors.on-tertiary}"
    rounded: 999px
    padding: "{spacing.xs}"
    height: 34px
  report-card:
    backgroundColor: "{colors.light.surface}"
    textColor: "{colors.light.ink}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  metric-card:
    backgroundColor: "{colors.light.surface-subtle}"
    textColor: "{colors.light.ink}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  data-table:
    backgroundColor: "{colors.light.surface}"
    textColor: "{colors.light.ink}"
    rounded: "{rounded.sm}"
---

## Overview

The report should feel like a **morning financial broadsheet annotated by a careful research desk**: editorial enough to invite reading, but structured enough to use during a fast pre-market scan. The reader moves from a calm executive brief into dense evidence, then back to clear risks and next events.

Do not imitate a trading terminal full of blinking numbers. This is a daily research folio, not an execution screen. Use quiet surfaces, crisp rules, restrained colour and a strong reading hierarchy. Keep the same identity in light and dark modes; the dark theme is a translation of the folio, not a separate neon interface.

## Colors

The light palette is warm paper and deep blue ink. The dark palette uses blue-charcoal surfaces and soft ivory text. Teal is the single interface accent for selection, links and focus. Green and red are reserved for explicitly labelled positive and negative market impact; amber signals caution, and blue marks neutral information. Always include a text label so direction never depends on colour.

Use the muted and quiet tokens for secondary information only when contrast remains readable. Keep fine borders visible in both themes. Avoid pure black, pure white, gradients and decorative colour blocks.

## Typography

Use the restrained serif display face for the report title and major section titles. It gives the report the voice of a research publication rather than a generic SaaS dashboard. Use the system sans-serif stack for body copy, controls and tables so dense analysis stays clear on every device. Use the monospace stack only for prices, percentages, timestamps and compact market identifiers.

Keep headings modest in scale. Body text should remain comfortable at mobile widths; metadata may be smaller but must remain legible. Use bold sparingly to mark the fact, figure or risk a reader needs to find quickly.

## Layout

Treat the executive overview as the front page and the ten numbered sections as a navigable report, not a collection of unrelated widgets. Keep a readable central measure, a persistent desktop index, and a compact mobile navigation drawer. Align cards, charts and tables to one consistent content grid.

Use the spacing scale to separate levels of information: small gaps within a data group, medium gaps between related points, and larger breaks between major sections. Keep tables horizontally scrollable on narrow screens without making the page itself scroll sideways. Tag filters belong directly below the report header; their result count and clear action should remain obvious.

## Elevation & Depth

Prefer flat paper-like panels, thin borders and a single restrained shadow for controls that float above content. Use depth to distinguish the sticky index or a mobile drawer from the report, not to make every card appear clickable. Avoid glass effects, glow, layered shadows and gradients.

## Shapes

Use small corner radii for buttons, chips and table wrappers, and medium radii for report panels. Pills are reserved for topic tags and compact status labels. Keep the section architecture square and editorial; do not turn every subsection into a rounded card.

## Motion & Micro-interaction

Feedback should be quick and quiet. Topic selection, theme changes and disclosure controls may use the feedback duration; the mobile navigation may use the disclosure duration. Do not animate market values or add decorative motion. Respect `prefers-reduced-motion` and keep every control usable without animation.

## Voice & Content Strategy

The interface speaks like a careful market editor: specific, plain-spoken and appropriately cautious. Prefer labels such as “Verified close”, “Data delayed” and “Wait for confirmation” over vague status language. A chart caption should explain what the evidence can and cannot tell the reader.

The visual system must make beginner-friendly explanations and source quality easy to find without reducing the report's analytical depth. Never style a forecast as a fact, a risk as a certainty, or an opportunity as a recommendation.

## Components

- **Executive overview** → warm or charcoal surface with a compact data-quality notice and a small set of readable key metrics.
- **Archive card** → date and cut-off first, market status and data-quality badges, a short evidence-based summary, then clear links to HTML and Markdown. Feature the latest report without making older cards feel secondary.
- **Section accordion** → a clear numbered title, one short summary and topic chips in its summary row; the executive section starts expanded.
- **Topic filter** → compact rounded buttons with a visible selected state, accessible pressed state, live result count and a clear-all action.
- **Market metric** → prominent monospaced value, explicit unit/direction label, and subdued source timestamp; use colour only with a text label.
- **Data table** → understated header band, fine row rules, readable units and timestamps; preserve horizontal scrolling on mobile.
- **Chart card** → one verified visualization, a source/timeframe line, a plain-English takeaway and an equivalent data-table fallback.
- **Risk notice** → amber rule and explicit “Risk” or “Data limitation” label; never use colour alone.
- **Primary button** → teal only for the principal action or selected filter. Secondary controls remain neutral and outlined.

## Do's and Don'ts

- **Do** make the report feel like a financial research folio: quiet, legible and information-dense.
- **Do** use the serif/sans/monospace roles consistently and reserve monospace for numerical data.
- **Do** reserve teal for active controls and navigation; reserve green/red for labelled market direction.
- **Do** keep data provenance and caveats beside the data they qualify.
- **Do** keep charts optional, evidence-led and paired with exact table values.
- **Don't** use a large promotional hero, decorative stock imagery, gradients, neon glows or animated tickers.
- **Don't** turn every data point into a card or every heading into an all-caps label.
- **Don't** use colour or icons as the only way to communicate meaning.
- **Don't** reduce contrast to achieve a muted look or shrink mobile text to fit wide tables.
- **Don't** add visual emphasis that changes the apparent certainty or importance of the underlying research.
