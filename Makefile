SRC?=$(shell pwd)

PYTHON?=python3.10
SUGGESTION_COUNT?=3
PROMPT?=""

.PHONY: help setup-dev-env setup-quality-env quality-check format run

help:
	@cat Makefile

###########################################################################
# Dev targets
###########################################################################
setup-quality-env:
	$(PYTHON) -m pip install ruff coverage[toml] -U

setup-dev-env: setup-quality-env
	ln -nfs $(PWD) ~/.journaling_prompts
	$(PYTHON) -m pip install -r requirements.txt

check_dirs := . journaling_prompts

quality-check: setup-quality-env
	ruff check $(check_dirs)

format: setup-quality-env
	ruff format $(check_dirs)
	ruff check $(check_dirs) --fix

run:
	PYTHONPATH=$(SRC) $(PYTHON) journaling_prompts/main.py --count $(SUGGESTION_COUNT)

run-add-prompt:
	PYTHONPATH=$(SRC) $(PYTHON) journaling_prompts/main.py --add "$(PROMPT)"