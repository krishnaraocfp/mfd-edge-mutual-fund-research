# MFD EDGE – Mutual Fund Research Portal

## Eligibility
- Indian open-ended schemes only; Regular Plan – Growth only.
- Include equity, hybrid, gold, silver, REIT/InvIT, index funds, eligible FoFs and other eligible non-debt categories.
- Exclude debt-category schemes, Direct plans, IDCW/dividend/bonus options and closed-ended/interval schemes.
- Hybrid and FoF schemes remain eligible if their own category is eligible, even when they hold debt.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Milestone 1
Live scheme code/name discovery through MFAPI, scheme search, best-effort AMC filter, and conservative candidate screening. Records remain REVIEW until category and open-ended status are verified against authoritative AMFI/AMC metadata. Name-only classification is not treated as approval.
