# program-outcome-proof-ledger

Nonprofit operator surface for program outcome proof, board packets, evaluator narrative, and delivery posture.

## What it shows

- a local-first Python + SQLite ledger for nonprofit outcome proof and board-safe program posture
- modeled programs, partners, outcome packets, and review cycles that surface missing artifacts before narrative drift spreads
- a crawlable static custom-domain surface published from the same evidence-ledger output

## Product depth

Program Outcome Proof Ledger turns impact claims into a board-readable evidence packet. It gives program, finance, development, evaluation, and executive stakeholders one shared view of outcome proof before missing artifacts, evaluator holds, cohort ambiguity, or delivery risk weaken the story told to boards, funders, and partners.

The surface is designed for both non-technical and technical readers:

- leaders see which programs are exposed, what evidence is missing, and where the next narrative risk sits
- operators see the workflow from program lane to outcome gap to impact posture
- technical reviewers see the data contract behind the ledger: programs, funding partners, outcome packets, review cycles, and derived impact marts
- GTM readers get a clear value story around stronger outcome proof, less deck rework, and cleaner investor or funder reporting

## What these repos have in common

This repo follows the Kinetic Gain control-plane pattern: convert a fragmented operating lane into a board-readable decision surface with risk, owner, proof, and next action in the same artifact.

- The public demo uses representative local data, not live funder, donor, beneficiary, credential, or production records.
- The page connects business impact with implementation proof so it does not read like a generic landing page.
- The generated site, JSON output, screenshots, tests, docs, and custom-domain rail all ship from the same repo.

## Operating workflow

1. Model the programs: load synthetic programs, partners, cohort proof, outcome artifacts, and review cycles into SQLite.
2. Score the posture: compute coverage, missing artifacts, evaluator holds, and delivery risk in local marts.
3. Route the story: publish a static outcome ledger showing what to use, caveat, repair, or escalate.

## Routes

- `/`
- `/program-lane/`
- `/outcome-gaps/`
- `/impact-posture/`
- `/verification/`
- `/docs/`

## Local development

```powershell
python scripts\run_demo.py
python scripts\generate_site.py
```

## Validation

```powershell
python -m pytest
python scripts\smoke_check.py
python scripts\render_readme_assets.py
```

## Screenshots

![Overview proof](./screenshots/01-overview-proof.svg)
![Outcome gaps proof](./screenshots/02-outcome-gaps-proof.svg)
![Impact posture proof](./screenshots/03-impact-posture-proof.svg)

## Why this matters

This repo extends the nonprofit / foundation ops lane with a real operator primitive: outcome proof should not live as fragmented board deck cleanup between program, finance, and development teams. The ledger keeps missing artifacts, evaluator holds, and delivery risk inspectable before stakeholder trust degrades.

Kinetic Gain Embedded tie-back:

This surface shows how Kinetic Gain can package nonprofit impact operations into a buyer-readable evidence workflow, with a direct path to hosted review lanes, paid templates, and embedded reporting modules.

## Embedded tie-back

See [docs/KINETIC_GAIN_EMBEDDED.md](./docs/KINETIC_GAIN_EMBEDDED.md).

---

Part of the [Kinetic Gain Suite](https://suite.kineticgain.com/) operator portfolio · apex: [kineticgain.com](https://kineticgain.com) · live: [outcomes.kineticgain.com](https://outcomes.kineticgain.com/)
