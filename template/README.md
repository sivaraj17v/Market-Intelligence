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

## Visual system

The HTML uses a Geist-inspired interface direction: high-contrast neutral surfaces, restrained accent colours, compact readable typography, fine borders, consistent spacing and a dark default theme with a light-mode switch. This is an independent visual implementation inspired by the public [Vercel Geist design system](https://vercel.com/geist/introduction), not an official Vercel-branded interface.
