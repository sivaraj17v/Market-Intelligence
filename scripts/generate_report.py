#!/usr/bin/env python3
"""Generate synchronized Market Intelligence Markdown/HTML reports.

Uses the repository's master prompt and current templates as the source of truth.
No report or archive file is written until both generated formats pass validation.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
TZ = ZoneInfo("Asia/Kolkata")
API_URL = "https://api.openai.com/v1/responses"
MODEL = os.getenv("OPENAI_MODEL", "gpt-6.2-astra")
REASONING = os.getenv("OPENAI_REASONING_EFFORT", "high")
MAX_OUTPUT_TOKENS = 48000


def read_required(path: str) -> str:
    file_path = ROOT / path
    if not file_path.is_file():
        raise RuntimeError(f"Required repository file is missing: {path}")
    return file_path.read_text(encoding="utf-8")


def request_report(api_key: str, report_date: str, research_time: str,
                   master_prompt: str, md_template: str,
                   html_template: str, design_guide: str) -> dict:
    instructions = f"""
You are the Market Intelligence research desk. Produce today's complete report by
following the supplied master prompt, Markdown template, HTML template and design
guide. Research current information using the enabled web_search tool. The report
date is {report_date} (include this exact ISO date string in both report files); current Asia/Kolkata research cut-off is {research_time}.
Use that exact date and cut-off consistently. Do not pretend unavailable data is
verified. Preserve every one of the ten numbered sections and every required
subsection. Keep all research, figures, dates, units, caveats and sources identical
between Markdown and HTML. Fill the templates; do not leave any {{PLACEHOLDER}}
tokens. Preserve the HTML scaffold's CSS, responsive layout, navigation, controls,
section architecture and scripts. Do not invent prices, events, source URLs, data,
citations, images or image credits. If a required figure cannot be independently
verified, label it unavailable/delayed and explain why. Do not provide personalized
investment advice or trade instructions.

Return ONLY a valid JSON object with exactly these keys:
- "markdown": complete finished Markdown report as a string
- "html": complete finished HTML report as a string
- "summary": concise factual archive summary, max 360 characters
- "market_status": short market status label
- "india_status": short Indian market status label
- "latest_india_session": date or short label for latest completed Indian session
- "data_quality": short data-quality label
- "critical_note": concise material data limitation/risk note
- "next_catalyst": next verified major catalyst, or "No verified near-term catalyst"
- "research_cutoff": exact Asia/Kolkata cutoff label matching the report
The report HTML must use ./index.html for its home control. All report citations
must be direct source links in the report. The JSON strings must be validly escaped.
"""
    user_content = f"""MASTER PROMPT (follow fully):
{master_prompt}

CURRENT DESIGN GUIDE:
{design_guide}

CURRENT MARKDOWN TEMPLATE (fill this structure):
{md_template}

CURRENT HTML TEMPLATE (fill this scaffold, retaining its working interface):
{html_template}

Generate the report now. Verify that the two formats are synchronized before
returning the JSON object."""
    payload = {
        "model": MODEL,
        "reasoning": {"effort": REASONING},
        "tools": [{"type": "web_search", "search_context_size": "high"}],
        "tool_choice": "required",
        "max_output_tokens": MAX_OUTPUT_TOKENS,
        # Do not set JSON mode here: the Responses API does not allow it with web_search.
        "input": [
            {"role": "system", "content": [{"type": "input_text", "text": instructions}]},
            {"role": "user", "content": [{"type": "input_text", "text": user_content}]},
        ],
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=1500) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"OpenAI API returned HTTP {exc.code}: {details[:3000]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Could not reach the OpenAI API: {exc}") from exc

    output_text = result.get("output_text")
    if not output_text:
        pieces = []
        for item in result.get("output", []):
            if item.get("type") == "message":
                for part in item.get("content", []):
                    if part.get("type") == "output_text":
                        pieces.append(part.get("text", ""))
        output_text = "\n".join(pieces)
    if not output_text:
        raise RuntimeError("The API returned no report text. Response status: " +
                           str(result.get("status", "unknown")))
    try:
        report = json.loads(output_text)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"The model did not return valid JSON: {exc}") from exc
    if not isinstance(report, dict):
        raise RuntimeError("The model response must be a JSON object.")
    return report


def validate_report(report: dict, date: str, cutoff: str) -> tuple[str, str]:
    required = [
        "markdown", "html", "summary", "market_status", "india_status",
        "latest_india_session", "data_quality", "critical_note",
        "next_catalyst", "research_cutoff",
    ]
    missing = [key for key in required if not isinstance(report.get(key), str) or not report[key].strip()]
    if missing:
        raise RuntimeError("Model response is missing required fields: " + ", ".join(missing))

    markdown = report["markdown"].strip() + "\n"
    page = report["html"].strip() + "\n"
    if len(markdown) < 12000:
        raise RuntimeError(f"Markdown report is unexpectedly short ({len(markdown)} characters).")
    if len(page) < 18000:
        raise RuntimeError(f"HTML report is unexpectedly short ({len(page)} characters).")
    if "{{" in markdown or "}}" in markdown:
        raise RuntimeError("Markdown still contains unresolved template placeholders.")
    if "{{" in page or "}}" in page:
        raise RuntimeError("HTML still contains unresolved template placeholders.")
    if date not in markdown or date not in page:
        raise RuntimeError("The report date is missing from one or both report formats.")
    if "Asia/Kolkata" not in markdown or "Asia/Kolkata" not in page:
        raise RuntimeError("Timezone disclosure is missing from one or both formats.")
    for section in range(1, 11):
        marker = f"## {section:02d}."
        if marker not in markdown:
            raise RuntimeError(f"Markdown is missing required section {section:02d}.")
        if not re.search(rf"(?<![0-9]){section:02d}[. ]", page):
            raise RuntimeError(f"HTML is missing a visible marker for section {section:02d}.")
    if "./index.html" not in page:
        raise RuntimeError("HTML home control must point to ./index.html.")
    if not re.search(r"(?i)<!doctype html>", page) or "</html>" not in page.lower():
        raise RuntimeError("Generated HTML document is incomplete.")
    return markdown, page


def make_featured_card(date: str, report: dict) -> str:
    day = datetime.strptime(date, "%Y-%m-%d").strftime("%A, %-d %B %Y")
    cutoff = html.escape(report["research_cutoff"])
    summary = html.escape(report["summary"])
    status = html.escape(report["market_status"])
    india_status = html.escape(report["india_status"])
    latest_session = html.escape(report["latest_india_session"])
    quality = html.escape(report["data_quality"])
    critical = html.escape(report["critical_note"])
    catalyst = html.escape(report["next_catalyst"])
    caution = "badge--caution" if any(word in quality.lower() for word in ("mixed", "limited", "delayed", "unavailable", "discrep")) else ""
    return f'''<article class="report-card report-card--featured" aria-labelledby="report-{date}">
  <div class="card-main">
    <div class="card-topline">
      <span class="badge badge--latest">Latest report</span>
      <span class="badge">{status}</span>
      <span class="badge {caution}">{quality}</span>
    </div>
    <h3 id="report-{date}">{html.escape(day)}</h3>
    <time class="report-date" datetime="{date}">{cutoff}</time>
    <p class="card-summary">{summary}</p>
    <ul class="card-facts">
      <li><strong>India status:</strong> {india_status}</li>
      <li><strong>Latest India session:</strong> {latest_session}</li>
      <li><strong>Data quality:</strong> {quality}</li>
    </ul>
    <div class="card-actions">
      <a class="action-link action-link--primary" href="./{date}.html">Open interactive report <span aria-hidden="true">→</span></a>
      <a class="action-link" href="./{date}.md">Read Markdown</a>
    </div>
  </div>
  <aside class="card-aside" aria-label="Important data note">
    <span class="badge badge--caution">Important data note</span>
    <h4>{critical}</h4>
    <p>This note reflects the report's evidence and data-quality checks. Read the linked report for the underlying sources and limitations.</p>
    <hr class="card-divider">
    <p class="card-small-title">Key watch</p>
    <p>{catalyst}</p>
  </aside>
</article>'''


def update_archive(index_html: str, date: str, report: dict) -> str:
    article_pattern = re.compile(r"<article\b.*?</article>", re.IGNORECASE | re.DOTALL)
    matches = list(article_pattern.finditer(index_html))
    if not matches:
        raise RuntimeError("Could not find report cards in index.html; archive was not changed.")

    cards = []
    for match in matches:
        card = match.group(0)
        card_date = re.search(r"report-(\d{4}-\d{2}-\d{2})", card)
        if card_date and card_date.group(1) == date:
            continue
        card = card.replace(" report-card--featured", "")
        card = re.sub(r'<span class="badge badge--latest">Latest report</span>', 
                      '<span class="badge">Daily report</span>', card)
        cards.append((card_date.group(1) if card_date else "0000-00-00", card))

    cards.append((date, make_featured_card(date, report)))
    cards.sort(key=lambda item: item[0], reverse=True)
    first, last = matches[0], matches[-1]
    replacement = "\n\n      ".join(card for _, card in cards)
    updated = index_html[:first.start()] + replacement + index_html[last.end():]

    count = len(cards)
    updated, changed = re.subn(
        r'(<strong id="reportCount">).*?(</strong>)',
        rf'\g<1>{count} REPORT{"S" if count != 1 else ""}\g<2>',
        updated,
        count=1,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if changed != 1:
        raise RuntimeError("Could not update the report count in index.html.")
    if ".report-card:not(.report-card--featured) .card-aside{display:none}" not in updated:
        updated = updated.replace(
            "</style>",
            ".report-card:not(.report-card--featured) .card-aside{display:none}\n  </style>",
            1,
        )
    if f'href="./{date}.html"' not in updated or f'href="./{date}.md"' not in updated:
        raise RuntimeError("Archive links for the new report were not created.")
    return updated


def main() -> None:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not configured. Add it under "
            "Repository Settings > Secrets and variables > Actions."
        )

    now = datetime.now(TZ)
    date = now.strftime("%Y-%m-%d")
    cutoff = now.strftime("%-d %B %Y, %H:%M IST")
    master_prompt = read_required("prompt.md")
    md_template = read_required("template/Market_Intelligence.md")
    html_template = read_required("template/Market_Intelligence.html")
    design_guide = read_required("DESIGN.md")
    index_html = read_required("index.html")

    print(f"Generating Market Intelligence for {date}; cutoff {cutoff}; model {MODEL}")
    report = request_report(
        api_key, date, cutoff, master_prompt, md_template, html_template, design_guide
    )
    markdown, page = validate_report(report, date, cutoff)

    if report["research_cutoff"].strip() != cutoff:
        raise RuntimeError(
            f"Report cutoff mismatch: expected '{cutoff}', got "
            f"'{report['research_cutoff']}'. No files were changed."
        )

    archive = update_archive(index_html, date, report)

    # Write only after all generated content and archive links have passed validation.
    (ROOT / f"{date}.md").write_text(markdown, encoding="utf-8")
    (ROOT / f"{date}.html").write_text(page, encoding="utf-8")
    (ROOT / "index.html").write_text(archive, encoding="utf-8")
    print(f"Validated and wrote {date}.md, {date}.html and index.html")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
