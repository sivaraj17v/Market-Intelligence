# Daily report automation setup

The repository now has a separate GitHub Actions workflow for **report generation**. It is independent of `.github/workflows/pages.yml`, which remains responsible only for publishing the static site.

## One-time setup

1. Create an OpenAI API key in the OpenAI API platform. API usage is billed separately from a ChatGPT subscription.
2. In this GitHub repository, open **Settings → Secrets and variables → Actions → New repository secret**.
3. Add a secret named `OPENAI_API_KEY` and paste the API key into GitHub's secret field. Do not put the key in a file or commit it.
4. Optional: under **Settings → Secrets and variables → Actions → Variables**, add:
   - `OPENAI_MODEL` (default: `gpt-6.2-astra`)
   - `OPENAI_REASONING_EFFORT` (default: `high`; supported values depend on the selected model).

## Schedule and manual runs

- Scheduled daily at **08:15 Asia/Kolkata** (02:45 UTC). GitHub may start scheduled jobs a little later during busy periods.
- Manual run: **Actions → Generate Daily Market Intelligence Report → Run workflow**.
- The report date and research cut-off are calculated in the Asia/Kolkata timezone at execution time.

## What the workflow does

1. Reads the current `prompt.md`, both templates and `DESIGN.md` on every run.
2. Uses the OpenAI Responses API with web search to research and produce synchronized Markdown and HTML reports.
3. Validates the date, timezone, all ten numbered sections, template placeholders, document structure and archive links.
4. Updates the dated files and inserts the new archive card in `index.html`, keeping reports newest first.
5. Commits the report pair and archive together, then deploys the committed site from a dependent job in this same workflow. This is intentional: pushes made with GitHub Actions' built-in token do not automatically trigger a second workflow. The existing Pages workflow remains unchanged and continues to handle ordinary/manual pushes.

The script does not overwrite any report files if generation or validation fails. Existing dated reports and templates are otherwise left unchanged.

## Troubleshooting

- **Missing `OPENAI_API_KEY`:** complete the one-time secret setup above.
- **401/403 from the API:** check that the key is active and its API project has billing/access enabled for the selected model.
- **Model unavailable:** set the optional `OPENAI_MODEL` repository variable to a model enabled for your API project.
- **Research or output validation fails:** open the failed run's logs. No report pair or archive update is committed by a failed run.
- **Site not updated:** inspect the **Deploy** job in the **Generate Daily Market Intelligence Report** run. Ordinary pushes and manual Pages deployments continue to use **Deploy Market Intelligence to GitHub Pages**.

A successful report-generation run and a successful Pages deployment are separate checks. The report is not considered published until the Pages deployment completes.
