# MFD EDGE – Mutual Fund Research Portal

A separate Streamlit application for internal mutual fund research.

## Eligibility rules
- Indian open-ended mutual fund schemes only.
- Regular Plan – Growth only.
- Include equity, hybrid, gold, silver, REIT/InvIT, index funds, eligible FoFs and other eligible non-debt categories.
- Exclude debt-category schemes, direct plans, IDCW options and closed-ended schemes.
- Hybrid and FoF schemes remain eligible when they have debt exposure, provided the scheme's own category is eligible.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Development status
This is the application foundation. Live scheme master, data-source integrations, performance/risk calculations and research workflows are not yet connected. Do not use placeholder screens for investment decisions.
