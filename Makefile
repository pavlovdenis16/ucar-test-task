THIS_FILE := $(lastword $(MAKEFILE_LIST))

COMPOSE_FILES := -f docker-compose.yml -f docker-compose.override.yml

up:
	docker compose $(COMPOSE_FILES) up

alembic-init:
	docker compose $(COMPOSE_FILES) exec backend poetry run alembic init app/migrations

makemigrations:
	docker compose $(COMPOSE_FILES) exec backend poetry run alembic revision --autogenerate -m "$(c)"

migrate:
	docker compose $(COMPOSE_FILES) exec backend poetry run alembic upgrade head

downgrate:
	docker compose $(COMPOSE_FILES) exec backend poetry run alembic downgrade "$(c)"

tests:
	docker compose $(COMPOSE_FILES) exec backend poetry run pytest $(c)

lock:
	docker-compose $(COMPOSE_FILES) exec backend poetry lock
