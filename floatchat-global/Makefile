PYTHON ?= python
WORKERS ?= 4
.PHONY: install test sync preview process update up down migrate logs
install:
	$(PYTHON) -m pip install -r requirements.txt
test:
	$(PYTHON) -m pytest tests -v
preview:
	docker compose run --rm backend python -m ingestion.sync --dry-run
sync:
	docker compose run --rm backend python -m ingestion.sync
process:
	docker compose run --rm backend python -m processing.pipeline --workers $(WORKERS)
update:
	docker compose run --rm backend python -m scripts.incremental_update --workers $(WORKERS)
up:
	docker compose up -d --build
down:
	docker compose down
migrate:
	docker compose run --rm backend python -m database.postgres_client
logs:
	docker compose logs -f
