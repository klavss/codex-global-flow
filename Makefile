PYTHON ?= python3

.PHONY: generate check-generated validate

generate:
	$(PYTHON) scripts/generate_instructions.py

check-generated:
	$(PYTHON) scripts/generate_instructions.py --check

validate:
	$(PYTHON) scripts/validate_repo.py
	$(PYTHON) -m unittest discover -s tests -p 'test_*.py'
