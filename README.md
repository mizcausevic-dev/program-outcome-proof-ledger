# program-outcome-proof-ledger

Nonprofit operator surface for program outcome proof, board packets, evaluator narrative, and delivery posture.

## What it shows

- a local-first Python + SQLite ledger for nonprofit outcome proof and board-safe program posture
- modeled programs, partners, outcome packets, and review cycles that surface missing artifacts before narrative drift spreads
- a crawlable static custom-domain surface published from the same evidence-ledger output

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
