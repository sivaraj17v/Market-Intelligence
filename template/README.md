# Market Intelligence — reusable report template

This folder is the single source of truth for the daily report structure and presentation.

## Files

- `Market_Intelligence.md` — canonical Markdown report scaffold.
- `Market_Intelligence.html` — responsive, self-contained HTML dashboard scaffold.

## Daily use

1. Copy both template files for the report date, using `YYYY-MM-DD.md` and `YYYY-MM-DD.html` at the repository root.
2. Replace every `{{PLACEHOLDER}}` with verified research from the same run.
3. Keep the Markdown and HTML synchronized: same timestamp, values, citations, forecasts, ratings, caveats and final verdict.
4. Remove empty optional rows only when the report explicitly states that the relevant data/news was unavailable or immaterial. Never fabricate missing values.
5. Preserve the template files. Improve them only as an intentional template update, not during routine daily report generation.

## Standards

- Report timezone: Asia/Kolkata.
- Label every value with its unit, venue/contract/expiry and timestamp where relevant.
- Distinguish verified facts, official statements, estimates/consensus, analyst opinions and speculation.
- Put citations beside the claims they support.
- Use “unavailable”, “not verified”, “delayed” or “stale” explicitly where applicable.
- No email workflow or email notifications are part of this project.
- Never describe a trade as safe or guaranteed; use conditional setups or “NO TRADE / WAIT”.
