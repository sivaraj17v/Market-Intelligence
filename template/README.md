# Market Intelligence — reusable report template

This folder is the single source of truth for the daily report structure and presentation. The template is organised into **10 major segments** with consistent sub-sections.

## Files

- `Market_Intelligence.md` — canonical Markdown report scaffold.
- `Market_Intelligence.html` — responsive HTML dashboard with 10-segment navigation, expandable sub-sections, stock-news filters, and a light/dark theme switch.

## Report architecture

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

The HTML dashboard displays all 10 main segments. Detailed sub-sections are grouped in expandable panels so readers can scan the report without losing depth. The Markdown file mirrors the same 10-segment hierarchy.

## Daily use

1. Copy both template files for the report date, using `YYYY-MM-DD.md` and `YYYY-MM-DD.html` at the repository root.
2. Replace every `{{PLACEHOLDER}}` with verified research from the same run.
3. Keep Markdown and HTML synchronized: same timestamps, values, citations, forecasts, ratings, caveats and final verdict.
4. Remove optional rows only when the report explicitly says the data/news was unavailable or immaterial. Never fabricate missing values.
5. Preserve template files during routine daily report generation. Update them only as an intentional template revision.

## Research and data standards

- Report timezone: Asia/Kolkata.
- Label market values with venue, contract, expiry, unit and timestamp where relevant.
- Distinguish verified facts, official claims, consensus/estimates, analyst interpretation and speculation.
- Put citations beside material claims.
- Explicitly mark data as unavailable, unverified, delayed, provisional, end-of-day or stale.
- Keep fundamental business impact separate from likely share-price impact.
- Treat OI, PCR, max pain and strike concentrations as positioning context, not guaranteed levels.
- Never describe a trade as safe or guaranteed. Use conditional setups or `NO TRADE / WAIT`.
- Do not assume account size, leverage or lot quantity. Include costs, slippage and gap risk in risk discussion.
- No email workflow or email notifications are part of this project.

## Images, news links and responsive reading

- Use an image only when it is directly relevant to the reported company, asset, event or source story. Prefer official company, exchange, regulator, government or reputable publisher imagery.
- Never use an unrelated stock photo, fabricated chart, generated logo, or image that implies an event happened when it has not been verified.
- Every editorial image should have meaningful alt text, a visible caption, source/credit and a clickable original/source link where licensing and source terms permit.
- Use responsive 16:9 image cards on desktop and a single-column stack on mobile. Images must scale to the viewport without cropping essential content.
- Link each news headline to the original article or official filing. Show publisher/source and publication date near the headline; avoid vague “click here” links.
- Keep article/source links distinct from image links. Do not hide critical facts or caveats behind images.
- For unavailable or unverified imagery, omit the image rather than inserting a decorative placeholder.
- Tables must scroll horizontally on narrow screens; paragraphs should remain readable without horizontal scrolling. Maintain comfortable line-height, spacing, keyboard focus and tap targets.

## Visual system

The HTML uses a Geist-inspired interface direction: high-contrast neutral surfaces, restrained accent colours, compact readable typography, fine borders, consistent spacing and a dark default theme with a light-mode switch. This is an independent visual implementation inspired by the public [Vercel Geist design system](https://vercel.com/geist/introduction), not an official Vercel-branded interface.
