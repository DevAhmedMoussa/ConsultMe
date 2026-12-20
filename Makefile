# Mizan task runner. Run `make help` for the list.
CORE := services/core
WEB  := apps/web
COMPOSE := docker compose

.PHONY: help dev down logs ps migrate test test-core test-web lint lint-core lint-web format eval

help:  ## Show this help
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-12s %s\n", $$1, $$2}'

dev:  ## Start the whole stack (db, redis, migrations, api, worker, web)
	$(COMPOSE) up --build -d
	@echo "API: http://localhost:8000/health   Web: http://localhost:3000"

down:  ## Stop the stack (keeps the database volume)
	$(COMPOSE) down

logs:  ## Follow logs from all services
	$(COMPOSE) logs -f

ps:  ## Show service status
	$(COMPOSE) ps

migrate:  ## Apply database migrations
	$(COMPOSE) run --rm migrate

test: test-core test-web  ## Run all tests

test-core:
	cd $(CORE) && uv run pytest

test-web:
	cd $(WEB) && pnpm typecheck

lint: lint-core lint-web  ## Lint and type-check everything

lint-core:
	cd $(CORE) && uv run ruff check . && uv run ruff format --check . && uv run mypy mizan tests

lint-web:
	cd $(WEB) && pnpm lint && pnpm typecheck

format:  ## Auto-format Python code
	cd $(CORE) && uv run ruff format . && uv run ruff check --fix .

eval:  ## Run the eval suite (arrives in Phase 2), e.g. make eval SPLIT=dev
	@echo "Eval runner not implemented yet (Phase 2)."
