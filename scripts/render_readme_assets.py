from __future__ import annotations

import html
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.mart_builder import build_dashboard


WIDTH = 1440
HEIGHT = 860


def wrap(text: str, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(x: int, y: int, text: str, size: int, width: int, fill: str = "#e9f3ff", weight: str = "400") -> str:
    lines = wrap(text, width)
    tspans = []
    for idx, line in enumerate(lines):
        dy = "0" if idx == 0 else f"{size + 8}"
        tspans.append(f'<tspan x="{x}" dy="{dy}">{html.escape(line)}</tspan>')
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="Segoe UI, Arial, sans-serif" '
        f'font-size="{size}" font-weight="{weight}">{"".join(tspans)}</text>'
    )


def frame(title: str, subtitle: str, body: list[str], footer: str) -> str:
    body_markup = []
    y = 270
    for line in body:
        body_markup.append(text_block(80, y, f"• {line}", 30, 64))
        y += 88
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <defs>
    <linearGradient id="bg" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0%" stop-color="#09101d"/>
      <stop offset="100%" stop-color="#0b1628"/>
    </linearGradient>
    <linearGradient id="line" x1="0" x2="1">
      <stop offset="0%" stop-color="#37ff8b"/>
      <stop offset="100%" stop-color="#19c7ff"/>
    </linearGradient>
  </defs>
  <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
  <rect x="26" y="26" width="{WIDTH-52}" height="{HEIGHT-52}" rx="24" fill="none" stroke="url(#line)" stroke-width="2"/>
  <text x="80" y="112" fill="#37ff8b" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">Program Outcome Proof Ledger</text>
  {text_block(80, 188, title, 54, 30, weight="700")}
  {text_block(80, 235, subtitle, 24, 78, fill="#b9c9e6")}
  {''.join(body_markup)}
  <text x="80" y="{HEIGHT-70}" fill="#9eb1d1" font-family="Segoe UI, Arial, sans-serif" font-size="20">{html.escape(footer)}</text>
</svg>"""


def write_asset(path: Path, markup: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(markup, encoding="utf-8")


if __name__ == "__main__":
    data = build_dashboard()
    top_program = data["program_rows"][0]
    top_gap = data["gap_rows"][0]
    screenshots = ROOT / "screenshots"

    write_asset(
        screenshots / "01-overview-proof.svg",
        frame(
            "Program outcomes at a glance.",
            "Tracked programs, missing outcome packets, and board-facing delivery risk stay visible in one control surface.",
            [
                f"{data['program_count']} active programs with average coverage {data['avg_coverage']}.",
                f"{data['missing_artifacts']} missing artifacts still need proof before board-safe closeout.",
                f"{top_program['program_name']} is currently the strongest coverage lane for {top_program['funding_partner']}.",
            ],
            "Synthetic proof render for README packaging.",
        ),
    )

    write_asset(
        screenshots / "02-outcome-gaps-proof.svg",
        frame(
            "Outcome gaps that need follow-up first.",
            "The ledger ties each missing artifact or evaluator hold to the exact program and next board or funder commitment.",
            [
                f"{top_gap['program_name']} still needs: {top_gap['next_gap']}.",
                "Cohort proof, evaluator support, and board-ready narrative are treated as one operator workflow.",
                "Program, finance, and development can review the same outcome posture without deck drift.",
            ],
            "Synthetic proof render for README packaging.",
        ),
    )

    write_asset(
        screenshots / "03-impact-posture-proof.svg",
        frame(
            "Impact posture before trust slips.",
            "Delivery risk, coverage, and owner readiness stay inspectable before the next board or funder packet closes.",
            [
                f"Max delivery risk is {data['max_delivery_risk']} across the current portfolio.",
                "Watch programs surface before weak evidence becomes an executive surprise.",
                "This lane is designed for hosted preview and embedded nonprofit reporting modules.",
            ],
            "Synthetic proof render for README packaging.",
        ),
    )

    print(screenshots)
