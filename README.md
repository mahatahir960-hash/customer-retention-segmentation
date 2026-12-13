# customer-retention-segmentation

Group customers by engagement and spending.

## What it demonstrates
A focused, runnable proof of concept aligned with data science, analytics, and model governance. Uses **synthetic data only**; no employer data, private datasets, or claims of production deployment.

## Setup
```bash
python -m venv .venv
# Activate your virtual environment, then:
pip install -r requirements.txt
```

## Run
```bash
python -m src.main
```

## Tests
```bash
python -m pytest -q
```

## Notes
- Reproducible examples use fixed random seeds where applicable.
- This is a portfolio-sized baseline. Adapt the schema, thresholds, validation, and deployment controls before real-world use.
- All examples are illustrative, not clinical or financial advice.


## Expanded portfolio workflow

This repository now includes a 100-row synthetic dataset, project-specific feature engineering, analytical metrics, data validation, tests, a notebook walkthrough, SQL starter query, Dockerfile, and GitHub Actions workflow.

### Run the end-to-end analysis

```bash
pip install -r requirements.txt
python scripts/validate_data.py
python scripts/run_analysis.py
pytest -q
```

Outputs are written to `data/processed.csv` and `reports/summary.json`. All included records are synthetic. Review the model card before adapting the example to any real use case.
