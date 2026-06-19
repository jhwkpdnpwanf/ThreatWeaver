PYTHON := python
PYTHONPATH := src
CLI := $(PYTHON) -m threatweaver.interfaces.cli.main

.PHONY: init-actors run-simulation show-events reset-runtime clean

init-actors:
	PYTHONPATH=$(PYTHONPATH) $(CLI) init-actors

run-simulation:
	PYTHONPATH=$(PYTHONPATH) $(CLI) run-simulation --max-steps 10

show-events:
	$(PYTHON) -m json.tool data/runtime/actors.json
	@echo ""
	@echo "--- behavior_events.jsonl ---"
	@cat data/logs/behavior_events.jsonl

reset-runtime:
	@rm -rf data/runtime/* data/logs/* data/results/*
	@mkdir -p data/runtime data/logs data/results
	@echo "runtime data cleared"

clean: reset-runtime
	@find . -type d -name __pycache__ -prune -exec rm -rf {} +
	@find . -type f -name "*.pyc" -delete