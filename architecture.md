# Customer Retention Segmentation — Architecture

1. **Synthetic source data:** `data/sample.csv` provides a reproducible, non-sensitive example.
2. **Feature engineering:** `src/features.py` applies the domain-specific transformation.
3. **Evaluation and summaries:** `src/metrics.py` creates descriptive or project-specific metrics.
4. **Execution:** `scripts/run_analysis.py` writes `data/processed.csv` and `reports/summary.json`.
5. **Quality checks:** `tests/` verifies the data contract and core transformations.

The project is intentionally small enough for an individual developer to understand, test, and extend.
