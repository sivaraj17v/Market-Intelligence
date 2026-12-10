# Market Intelligence — reusable report templates

This folder is the single source of truth for the daily report structure, research standards and presentation.

## Files

- `Market_Intelligence.md` — full Markdown report scaffold and research prompts.
- `Market_Intelligence.html` — responsive HTML report scaffold with tag filtering, accessible section accordions, chart fallbacks, mobile navigation and light/dark themes.
- [`../prompt.md`](../prompt.md) — single master prompt for researching, writing, validating and synchronizing both report formats.
- `../DESIGN.md` — project visual identity, design tokens and component guidance for the HTML report.

## Report structure

1. Market Snapshot & Executive Intelligence
2. Global Economy, Macro & Geopolitics
3. Global Commodity Intelligence
4. Forex, Bonds & Liquidity
5. Indian Equity Market Intelligence
6. Company News & Equity Opportunities
7. Futures, Options & Open Interest
8. Charts, Trends & Market Structure
9. Quantitative Analysis, Strategy & Forecasts
10. Risk Monitoring, Events & Performance
11. Sources, Methodology & Data Limitations (required closing section; not a numbered market section)

All ten numbered market sections and every subsection must be present. The executive section is expanded by default; the other major sections may start collapsed. The table of contents is navigation only. Tag filtering must show matching content and its parent sections without reloading the page. Printing must expand all content.

## Daily report process

1. Copy both templates to the repository root using `YYYY-MM-DD.md` and `YYYY-MM-DD.html`. In the copied HTML report, change the “Back to home” link from `../index.html` to `./index.html` so it still points to the report archive.
2. Use [`../prompt.md`](../prompt.md) as the generation and quality-control brief. Replace every placeholder with verified research from the same reporting run; remove optional chart placeholders when reliable data is unavailable.
3. Keep Markdown and HTML synchronized: same values, dates, units, citations, caveats, forecasts, confidence levels and final verdict. Keep Markdown fully readable without JavaScript; never add unsupported market data to satisfy a chart or visual requirement.
4. Do not silently remove a section. If information is not available, say **Unavailable**, explain why and state what source or data is needed.
5. Keep the templates unchanged during routine daily report creation. Change them only for an intentional template redesign.

## Research standards

- Use **Asia/Kolkata (IST)** as the report timezone. Show the source timezone too when it helps avoid confusion.
- Prefer primary sources: NSE, BSE, MCX, RBI, SEBI, government departments, central banks, company filings and official statistical agencies. Use reputable news sources for context and independent confirmation.
- Every important news item needs its publication date, event date when different, publisher and a direct working article/source link.
- Never invent a price, volume, open interest, option-chain value, technical level, forecast probability, source, image or link.
- Every market figure must state the exchange/venue, instrument or contract, expiry where relevant, unit, currency and timestamp.
- Distinguish an official close from an indicative quote, delayed quote, previous-session value and live price.
- Explain conflicting sources and show which source is preferred and why.
- Missing data is **not zero**. Do not calculate indicators or trade levels from incomplete or mismatched data.
- Separate facts, official statements, market expectations, analysis and speculation.
- Every forecast needs a time horizon, supporting reasons, confidence, and a clear condition that would invalidate it.
- Never describe a trade as safe or guaranteed. If the evidence is insufficient, use **NO TRADE / WAIT**.

## Plain-English and depth standard

Write in simple, direct English without reducing the depth of the research. Explain what happened, why it matters, which markets/sectors/companies may be affected, how the impact may travel through the economy or business, how long it may take, and what could change the view. Define specialist terms the first time they appear. Use complete explanations rather than unexplained ticker lists or one-line market calls.

For company news, explain the actual business impact (sales, costs, margins, debt, cash flow or risk) separately from the possible share-price impact. For commodities, cover supply, demand, inventories, flows, policy and relevant weather/geopolitical factors. For derivatives, state expiry and contract scope and explain the OI/option-chain method. For technical analysis, state timeframe and data period. For forecasts, include bullish, base and bearish scenarios.

## Images, news links and citations

- Use images only when they add useful context, such as a facility, product, project, location or event. Use an appropriate image, meaningful alt text, caption, image source and credit.
- Never use decorative or unrelated stock imagery to fill space. If a suitable verified image is unavailable, omit it.
- Keep the original news/article link separate from any image link.
- Link the original filing, exchange notice or official release first, then reputable coverage.
- Links must have descriptive labels, publisher names and dates. Do not use vague labels such as “click here”.
- Do not state that a link, image or source has been verified unless it has been checked.

## Responsive design and accessibility

- The desktop view uses a readable content column and a persistent section index.
- On mobile, the section index opens as a slide-in drawer. Tapping a section or the backdrop closes it; Escape also closes it where supported.
- All report sections and subsections remain in the page. Major sections use keyboard-accessible native accordions; the executive section is open by default. Print styles reveal every section and subsection.
- Section headers keep the title and summary above wrapping topic tags, with the number and expand arrow aligned at the top.
- One right-aligned Expand All / Collapse All button beside the topic heading toggles visible major sections, including on mobile. Its label follows manual accordion changes and tag filtering; it is disabled when no sections match.
- Tag filters use OR matching, preserve parent context, announce result counts, and provide clear-filter and no-results states. Add relevant `data-tags` values to sections, subsections and filterable news items.
- Google Charts are optional visualizations of already verified report data. Each chart needs a readable data-table fallback, source, timeframe, units and timestamp. Omit a chart if its data is incomplete.
- Use comfortable spacing, clear heading levels, readable line lengths, large touch targets and visible keyboard focus.
- Header home, theme and print controls use icons with accessible labels and tooltips; the theme icon and label reflect the next action.
- Tables may scroll horizontally on small screens; ordinary paragraphs and cards must not require horizontal scrolling.
- Images scale to the available width and keep their aspect ratio.
- Support both dark and light themes. The theme control must work, remember the reader's choice, and follow the device preference when no choice has been saved.
- Respect reduced-motion preferences and keep the report usable when printed or saved as PDF.

## Visual direction

Use a clean, professional, Geist-inspired design: neutral backgrounds, clear contrast, restrained accent colours, consistent spacing, readable typography and fine borders. This is an independent implementation inspired by the public [Vercel Geist design system](https://vercel.com/geist/introduction), not an official Vercel-branded page.

## Publishing checklist

- [ ] All 10 segments and the sources section are present.
- [ ] Section accordions work by keyboard; executive content starts expanded; print shows all content.
- [ ] Tag cloud supports multiple OR filters, result counts, parent context and a no-results state.
- [ ] Dark and light theme controls both work.
- [ ] Mobile navigation opens and closes correctly.
- [ ] Mobile and desktop spacing and text are readable.
- [ ] Tables scroll without breaking the page.
- [ ] News links, images, captions and credits are relevant and checked.
- [ ] Figures include units, contract details and timestamps.
- [ ] Missing or uncertain data is labelled honestly.
- [ ] Markdown and HTML contain the same report information.
- [ ] Charts use verified values only and retain a table fallback when scripts or the chart service are unavailable.
