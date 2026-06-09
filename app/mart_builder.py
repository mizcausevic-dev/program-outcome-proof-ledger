# SPDX-License-Identifier: AGPL-3.0-or-later

from __future__ import annotations

import json
import sqlite3
from datetime import date
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
WAREHOUSE = ROOT / "warehouse"


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    for script in [
        WAREHOUSE / "schema.sql",
        WAREHOUSE / "seed.sql",
        WAREHOUSE / "marts" / "mart_program_outcomes.sql",
        WAREHOUSE / "marts" / "mart_outcome_gaps.sql",
    ]:
        conn.executescript(script.read_text(encoding="utf-8"))
    return conn


def rows(conn: sqlite3.Connection, sql: str) -> list[dict[str, Any]]:
    return [dict(row) for row in conn.execute(sql).fetchall()]


def build_dashboard() -> dict[str, Any]:
    conn = connect()
    program_rows = rows(
        conn,
        """
        SELECT *
        FROM mart_program_outcomes
        ORDER BY impact_coverage_score DESC, delivery_risk DESC, missing_artifacts DESC
        """,
    )
    gap_rows = rows(conn, "SELECT * FROM mart_outcome_gaps")
    avg_coverage = round(sum(row["impact_coverage_score"] for row in program_rows) / len(program_rows), 1)

    return {
        "generated_on": str(date.today()),
        "program_count": len(program_rows),
        "watch_programs": sum(1 for row in program_rows if row["delivery_risk"] >= 60),
        "missing_artifacts": sum(row["missing_artifacts"] for row in program_rows),
        "avg_coverage": avg_coverage,
        "max_delivery_risk": max(row["delivery_risk"] for row in program_rows),
        "program_rows": program_rows,
        "gap_rows": gap_rows,
    }


def status_badge(status: str) -> str:
    palette = {"green": "green", "yellow": "warn", "red": "bad"}
    tone = palette.get(status, "cyan")
    return f'<span class="status {tone}">{status.upper()}</span>'


def base_css() -> str:
    return """
    :root{
      --bg:#070a0f; --panel:#0b1220; --panel2:#0a1426;
      --line:rgba(120,255,170,.18); --line2:rgba(120,255,170,.10);
      --text:#e9f3ff; --muted:rgba(233,243,255,.72); --muted2:rgba(233,243,255,.55);
      --bert:#37ff8b; --bert2:#19c7ff; --warn:#ffcc66; --bad:#ff5c7a; --plum:#b88cff;
      --shadow:0 18px 60px rgba(0,0,0,.55);
      --mono:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,"Courier New",monospace;
      --sans:ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;
    }
    *{box-sizing:border-box} html,body{height:100%}
    body{margin:0;font-family:var(--sans);color:var(--text);background:
      radial-gradient(1200px 600px at 20% -10%, rgba(55,255,139,.18), transparent 60%),
      radial-gradient(900px 520px at 90% 0%, rgba(25,199,255,.16), transparent 55%),
      radial-gradient(1000px 600px at 50% 110%, rgba(55,255,139,.10), transparent 60%),
      linear-gradient(180deg,#05070c 0%,#070a0f 35%,#05070c 100%);}
    .grid-bg{position:fixed;inset:0;pointer-events:none;opacity:.12;z-index:-1;background-image:
      linear-gradient(to right, rgba(55,255,139,.14) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(55,255,139,.10) 1px, transparent 1px);
      background-size:46px 46px;mask-image: radial-gradient(900px 600px at 40% 10%, #000 60%, transparent 100%);}
    .wrap{max-width:1280px;margin:0 auto;padding:24px 22px 80px}
    .topbar{display:flex;justify-content:space-between;align-items:flex-start;gap:14px;border-bottom:1px solid var(--line2);padding-bottom:14px;margin-bottom:22px;font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--muted);text-transform:uppercase}
    .topbar .left{color:var(--bert)}
    .hero,.panel,.tablewrap{background:linear-gradient(180deg, rgba(11,18,32,.95), rgba(8,14,26,.92));border:1px solid var(--line);border-radius:22px;box-shadow:var(--shadow)}
    .herorow{display:grid;grid-template-columns:1.45fr .85fr;gap:18px} @media (max-width:1000px){.herorow{grid-template-columns:1fr}}
    .hero{padding:28px 28px 24px;border-top:2px solid var(--bert2)}
    .hero h1{font-size:64px;line-height:.95;margin:0 0 18px;font-weight:800;letter-spacing:-.5px}
    @media (max-width:700px){.hero h1{font-size:42px}}
    .hero p,.panel p{color:var(--muted);font-size:15px;line-height:1.55}
    .chiprow{display:flex;flex-wrap:wrap;gap:8px}
    .chip,.status,.notepill{font-family:var(--mono);font-size:11px;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:rgba(6,10,18,.4);color:var(--muted)}
    .side{display:flex;flex-direction:column;gap:14px}
    .panel{padding:18px}
    .panel .lbl,.section-note{font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:var(--bert2)}
    .panel h3{margin:8px 0 6px;font-size:28px;line-height:1.02}
    .kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px} @media (max-width:900px){.kpis{grid-template-columns:repeat(2,1fr)}} @media (max-width:640px){.kpis{grid-template-columns:1fr}}
    .kpi,.card{border:1px solid var(--line);border-radius:16px;padding:16px;background:linear-gradient(180deg, rgba(11,18,32,.85), rgba(8,14,26,.65))}
    .kpi .v{font-family:var(--mono);font-size:28px;font-weight:700}
    .kpi .lbl{font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);margin-top:6px}
    .kpi .h{font-size:12px;color:var(--muted);line-height:1.45;margin-top:8px}
    .green{color:var(--bert)} .cyan{color:var(--bert2)} .warn{color:var(--warn)} .plum{color:var(--plum)} .bad{color:var(--bad)}
    .section{margin-top:34px}
    .sh{display:flex;justify-content:space-between;align-items:baseline;gap:14px;padding-bottom:10px;border-bottom:1px solid var(--line2);margin-bottom:14px}
    .sh h2{margin:0;font-size:24px;font-weight:600}
    .sh .note{font-family:var(--mono);font-size:11px;color:var(--muted2);letter-spacing:.16em;text-transform:uppercase}
    .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px} @media (max-width:1000px){.cards{grid-template-columns:1fr}}
    .card h3{margin:8px 0 8px;font-size:22px}
    .card .eyebrow{font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:var(--bert)}
    .depth-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:14px}
    @media (max-width:900px){.depth-grid{grid-template-columns:1fr}}
    .depth-card{border:1px solid rgba(25,199,255,.2);border-radius:18px;padding:18px;background:linear-gradient(135deg, rgba(11,18,32,.90), rgba(12,24,42,.68))}
    .depth-card h3{margin:8px 0 8px;font-size:24px}
    .depth-card ul{margin:12px 0 0;padding-left:18px;color:var(--muted);line-height:1.75}
    .depth-card li::marker{color:var(--bert)}
    .workflow{display:grid;gap:10px;margin-top:12px}
    .step{border:1px solid var(--line2);border-radius:14px;padding:12px;background:rgba(6,10,18,.35)}
    .step b{color:var(--text)}
    table{width:100%;border-collapse:collapse} th,td{padding:13px 14px;text-align:left;font-size:13.5px;vertical-align:top}
    thead th{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted2);border-bottom:1px solid var(--line);background:rgba(11,18,32,.5)}
    tbody td{color:var(--muted);border-bottom:1px solid var(--line2)} tbody tr:hover{background:rgba(55,255,139,.03)}
    .tablewrap{padding:0;overflow:hidden}
    .status{display:inline-block;padding:4px 9px;border-radius:6px;border:1px solid currentColor}
    .quote{margin-top:34px;border:1px solid rgba(55,255,139,.22);background:radial-gradient(700px 200px at 0% 0%, rgba(55,255,139,.10), transparent 60%),linear-gradient(180deg, rgba(11,18,32,.92), rgba(8,14,26,.88));border-radius:18px;padding:24px 26px}
    .quote .lbl{font-family:var(--mono);font-size:11px;color:var(--bert);letter-spacing:.22em;text-transform:uppercase}
    .quote .q{margin-top:12px;font-size:32px;line-height:1.25;font-weight:600;max-width:1000px}
    footer{margin-top:30px;padding-top:14px;border-top:1px dashed var(--line2);display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;font-family:var(--mono);font-size:11px;color:var(--muted2);letter-spacing:.08em}
    a{color:var(--bert2);text-decoration:none}
    """


def page(title: str, description: str, content: str, canonical: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index,follow">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <link rel="canonical" href="{canonical}">
  <style>{base_css()}</style>
</head>
<body>
  <div class="grid-bg"></div>
  <div class="wrap">{content}</div>
</body>
</html>"""


def overview_html(data: dict[str, Any]) -> str:
    program_rows = "".join(
        f"""
        <tr>
          <td><b>{row['program_name']}</b><br><span class="section-note">{row['program_id']} · {row['funding_partner']}</span></td>
          <td>{row['impact_coverage_score']}</td>
          <td>{row['missing_artifacts']}</td>
          <td>{row['delivery_risk']}</td>
          <td>{status_badge(row['risk_status'])}</td>
        </tr>
        """
        for row in data["program_rows"]
    )

    gap_cards = "".join(
        f"""
        <div class="card">
          <div class="eyebrow">{row['program_id']}</div>
          <h3>{row['program_name']}</h3>
          <p>{row['next_gap']} is still missing before the next board-safe outcome packet can close.</p>
          <p>{status_badge(row['risk_status'])}</p>
        </div>
        """
        for row in data["gap_rows"]
    )

    return f"""
    <div class="topbar">
      <div class="left">program outcome proof ledger · nonprofit operator surface</div>
      <div class="right">
        <div>outcomes.kineticgain.com</div>
        <div>generated {data['generated_on']} · impact and reporting posture</div>
      </div>
    </div>
    <div class="herorow">
      <section class="hero">
        <div class="chiprow">
          <span class="chip">Outcome proof</span>
          <span class="chip">board reporting</span>
          <span class="chip">program delivery</span>
          <span class="chip">nonprofit ops</span>
        </div>
        <h1>Keep program outcomes, board packets, and delivery risk in the same proof lane before narrative drift takes over.</h1>
        <p>A nonprofit operator surface for program leaders, operations managers, and impact analysts who need cohort proof, metric coverage, board narrative readiness, and delivery risk in one review-safe ledger.</p>
        <div class="chiprow">
          <span class="notepill">/program-lane/</span>
          <span class="notepill">/outcome-gaps/</span>
          <span class="notepill">/impact-posture/</span>
        </div>
      </section>
      <aside class="side">
        <div class="panel">
          <div class="lbl">tracked programs</div>
          <h3 class="green">{data['program_count']}</h3>
          <p>Program lanes represented in the outcome proof and reporting ledger.</p>
        </div>
        <div class="panel">
          <div class="lbl">avg coverage</div>
          <h3 class="cyan">{data['avg_coverage']}</h3>
          <p>Average outcome evidence coverage across the current nonprofit program portfolio.</p>
        </div>
        <div class="panel">
          <div class="lbl">missing artifacts</div>
          <h3 class="warn">{data['missing_artifacts']}</h3>
          <p>Board packets, evaluator notes, and cohort evidence items still incomplete or drifting.</p>
        </div>
      </aside>
    </div>
    <section class="section">
      <div class="sh"><h2>Product depth</h2><div class="note">what this actually does</div></div>
      <div class="depth-grid">
        <div class="depth-card">
          <div class="eyebrow">executive intelligence surface</div>
          <h3>Program Outcome Proof Ledger turns impact claims into a board-readable evidence packet.</h3>
          <p>It gives program, finance, development, evaluation, and executive stakeholders one shared view of outcome proof before missing artifacts, evaluator holds, cohort ambiguity, or delivery risk weaken the story told to boards, funders, and partners.</p>
          <ul>
            <li>Non-technical leaders see which programs are exposed, what evidence is missing, and where the next narrative risk sits.</li>
            <li>Technical and operations teams see the data contract: programs, funding partners, outcome packets, review cycles, and derived impact marts.</li>
            <li>go-to-market teams can explain a clear product story: stronger outcome proof, less deck rework, and cleaner investor or funder reporting.</li>
          </ul>
        </div>
        <div class="depth-card">
          <div class="eyebrow">operating workflow</div>
          <h3>From scattered impact updates to one proof lane.</h3>
          <div class="workflow">
            <div class="step"><b>1. Model the programs.</b><br>Load synthetic programs, partners, review cycles, cohort proof, and outcome artifacts into SQLite.</div>
            <div class="step"><b>2. Score the posture.</b><br>Compute coverage, missing artifacts, evaluator holds, and delivery risk in local marts.</div>
            <div class="step"><b>3. Route the story.</b><br>Publish a static outcome ledger that shows what to use, caveat, repair, or escalate.</div>
          </div>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="sh"><h2>What these repos have in common</h2><div class="note">control plane pattern</div></div>
      <div class="cards">
        <div class="card"><div class="eyebrow">same product spine</div><h3>Risk, owner, proof, and next action.</h3><p>Each Kinetic Gain surface turns a messy operating lane into a simple decision model leaders can inspect without needing the source system open.</p></div>
        <div class="card"><div class="eyebrow">safe evidence packaging</div><h3>Representative data, no live secrets.</h3><p>The repo proves the workflow with local-first sample data and static outputs, so the public surface is useful without exposing funder, donor, beneficiary, credential, or production records.</p></div>
        <div class="card"><div class="eyebrow">buyer-readable GTM</div><h3>Business value and technical proof stay together.</h3><p>The page is not only a demo. It frames the operational pain, the evidence model, the decision workflow, and the commercial story in one scannable product artifact.</p></div>
      </div>
    </section>
    <section class="section">
      <div class="sh"><h2>Ledger KPIs</h2><div class="note">program outcome snapshot</div></div>
      <div class="kpis">
        <div class="kpi"><div class="v green">{data['program_count']}</div><div class="lbl">tracked programs</div><div class="h">Active nonprofit programs mapped into one outcome and reporting ledger.</div></div>
        <div class="kpi"><div class="v bad">{data['watch_programs']}</div><div class="lbl">watch programs</div><div class="h">Programs most likely to slip on evaluator proof, board narrative, or delivery posture.</div></div>
        <div class="kpi"><div class="v plum">{data['missing_artifacts']}</div><div class="lbl">missing artifacts</div><div class="h">Evidence packets still missing cohort logs, evaluator notes, or finance-safe narrative support.</div></div>
        <div class="kpi"><div class="v warn">{data['max_delivery_risk']}</div><div class="lbl">max delivery risk</div><div class="h">Highest outcome-delivery exposure across the current program portfolio.</div></div>
      </div>
    </section>
    <section class="section">
      <div class="sh"><h2>Outcome gaps</h2><div class="note">what needs intervention</div></div>
      <div class="cards">{gap_cards}</div>
    </section>
    <section class="section">
      <div class="sh"><h2>Program outcome posture</h2><div class="note">ledger output</div></div>
      <div class="tablewrap">
        <table>
          <thead><tr><th>Program</th><th>Coverage</th><th>Missing artifacts</th><th>Delivery risk</th><th>Status</th></tr></thead>
          <tbody>{program_rows}</tbody>
        </table>
      </div>
    </section>
    <section class="section">
      <div class="sh"><h2>Board questions this answers</h2><div class="note">exposure · spend · story</div></div>
      <div class="cards">
        <div class="card"><div class="eyebrow">exposure</div><h3>Which programs cannot support their stated outcomes yet?</h3><p>Coverage scores, missing artifacts, and delivery risk show where the organization is exposed to thin board narrative, weak evaluator proof, or funder follow-up risk.</p></div>
        <div class="card"><div class="eyebrow">savings</div><h3>Where is reporting effort being rebuilt every cycle?</h3><p>The ledger keeps cohort evidence, evaluator notes, board packets, and finance-safe narrative in one lane so program teams stop recreating the same proof in deck comments.</p></div>
        <div class="card"><div class="eyebrow">investment</div><h3>Which outcome system deserves the next operating investment?</h3><p>High-risk programs show whether data collection, evaluation support, program instrumentation, or board-packet production should get the next automation pass.</p></div>
      </div>
    </section>
    <section class="section">
      <div class="sh"><h2>Evidence model</h2><div class="note">signal · proof · decision</div></div>
      <div class="tablewrap">
        <table>
          <thead><tr><th>Signal</th><th>Owner</th><th>Required proof</th><th>Decision supported</th></tr></thead>
          <tbody>
            <tr><td><b>Cohort coverage</b></td><td>Program Operations</td><td>Participant cohort, measurement window, inclusion rule, evidence owner</td><td>Advance board packet or require data repair</td></tr>
            <tr><td><b>Outcome artifact completeness</b></td><td>Impact Analytics</td><td>Metric definition, evaluator note, source artifact, variance explanation</td><td>Use, caveat, or block outcome claim</td></tr>
            <tr><td><b>Delivery risk</b></td><td>Program Lead</td><td>Milestone status, intervention owner, next review date, funder narrative</td><td>Invest, contain, or reframe the program story</td></tr>
          </tbody>
        </table>
      </div>
    </section>
    <section class="quote">
      <div class="lbl">why this matters</div>
      <div class="q">Kinetic Gain Embedded tie-back: this repo proves the portfolio can ship nonprofit outcome-proof surfaces where cohort evidence, board packets, evaluator narrative, and delivery risk stay inspectable in one lane instead of fragmenting across programs, operations, and finance.</div>
    </section>
    <footer>
      <span>program-outcome-proof-ledger · Python evidence mart + static operator surface</span>
      <span><a href="/docs/">Docs</a> · <a href="/verification/">Verification</a> · <a href="https://github.com/mizcausevic-dev/program-outcome-proof-ledger">Repo</a> · <a href="https://portfolio.kineticgain.com/">Portfolio</a> · <a href="https://suite.kineticgain.com/">Suite</a> · <a href="https://www.linkedin.com/in/miz-causevic/">LinkedIn</a> · <a href="https://kineticgain.com/">Kinetic Gain</a></span>
    </footer>
    """


def generic_html(title: str, note: str, bullets: list[str]) -> str:
    items = "".join(f"<li>{bullet}</li>" for bullet in bullets)
    return f"""
    <div class="topbar">
      <div class="left">program outcome proof ledger · nonprofit workflow</div>
      <div class="right"><div>{title}</div></div>
    </div>
    <section class="hero">
      <div class="section-note">{note}</div>
      <h1>{title}</h1>
      <p>{" ".join(bullets)}</p>
      <ul style="color:var(--muted);line-height:1.8">{items}</ul>
      <p><a href="/">Return to overview</a></p>
    </section>
    """


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_site(out_dir: str | Path | None = None, domain: str = "outcomes.kineticgain.com") -> Path:
    data = build_dashboard()
    out = ROOT / "site" if out_dir is None else ROOT / Path(out_dir)
    out.mkdir(exist_ok=True)
    write(out / "index.html", page("Program Outcome Proof Ledger", "Nonprofit operator surface for program outcome proof, board packets, and delivery posture.", overview_html(data), f"https://{domain}/"))
    write(out / "program-lane" / "index.html", page("Program Lane", "Lane view for nonprofit program outcome readiness and owner posture.", generic_html("Program lane", "lane view", ["Each program lane keeps owner, partner, cohort coverage, and board-packet posture visible.", "The ledger makes program, analytics, and finance dependencies readable at a glance.", "This route keeps impact readiness tied to real evidence packets instead of status-only narrative."]), f"https://{domain}/program-lane/"))
    write(out / "outcome-gaps" / "index.html", page("Outcome Gaps", "Outcome gap view for the program outcome proof ledger.", generic_html("Outcome gaps", "what is still missing", ["Missing evaluator notes, cohort packets, board-ready narrative, and finance-safe outcomes surface first.", "The ledger ties each gap back to the exact program and next board or funder commitment.", "This keeps outcome follow-up operational instead of living in deck comments and inbox residue."]), f"https://{domain}/outcome-gaps/"))
    write(out / "impact-posture" / "index.html", page("Impact Posture", "Impact and delivery posture view for nonprofit program operations.", generic_html("Impact posture", "board-facing readiness", ["Delivery risk and coverage stay visible before a board packet goes thin or late.", "Program metrics, evaluator support, and finance notes are treated as one operating layer.", "The route proves the ledger can explain outcome posture to executives and funders without overclaiming compliance."]), f"https://{domain}/impact-posture/"))
    write(out / "verification" / "index.html", page("Verification", "Verification notes for the program outcome proof ledger.", generic_html("Verification", "release gate", ["SQLite executes the schema, seed, and mart SQL scripts locally.", "Python tests verify the dashboard summary, gap counts, and site output invariants.", "A static Pages bundle publishes the resulting ledger with robots, sitemap, and custom-domain support."]), f"https://{domain}/verification/"))
    write(out / "docs" / "index.html", page("Docs", "Documentation for the program outcome proof ledger reference implementation.", generic_html("Docs", "reference implementation", ["This repo extends the nonprofit and evidence-ledger lanes in the Kinetic Gain portfolio.", "The ledger is local-first, audit-readable, and designed to show how program outcomes can be treated as operator workflows.", "It proves the portfolio can ship nonprofit impact surfaces as evidence systems, not only dashboards."]), f"https://{domain}/docs/"))
    write(out / "api" / "dashboard.json", json.dumps(data, indent=2))
    write(out / "CNAME", domain + "\n")
    write(out / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: https://{domain}/sitemap.xml\n")
    today = date.today().isoformat()
    write(out / "sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://{domain}/</loc><lastmod>{today}</lastmod></url>
  <url><loc>https://{domain}/program-lane/</loc><lastmod>{today}</lastmod></url>
  <url><loc>https://{domain}/outcome-gaps/</loc><lastmod>{today}</lastmod></url>
  <url><loc>https://{domain}/impact-posture/</loc><lastmod>{today}</lastmod></url>
  <url><loc>https://{domain}/verification/</loc><lastmod>{today}</lastmod></url>
  <url><loc>https://{domain}/docs/</loc><lastmod>{today}</lastmod></url>
</urlset>
""")
    write(out / "404.html", (out / "index.html").read_text(encoding="utf-8"))
    return out
