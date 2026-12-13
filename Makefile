install:
	pip install -r requirements.txt

run:
	python scripts/run_analysis.py

validate:
	python scripts/validate_data.py

test:
	pytest -q
