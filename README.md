# Finance Stability Map

A small Python prototype for calculating and reporting financial stability indicators.

## Features
- Data schemas for institution metrics
- Weighted scoring for a stability index
- Markdown report generation
- Simple CLI for local execution

## Quickstart
```bash
python -m pip install -r requirements.txt
python -m finance_stability_map.cli --name "Demo Bank" --capital-ratio 14 --liquidity-ratio 120 --npl-ratio 2
```

## Tests
```bash
python -m pytest -q
```
