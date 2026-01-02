COMPOSE_BASE = -f docker-compose.base.yml
COMPOSE_DEV  = -f docker-compose.dev.yml
COMPOSE_PROD = -f docker-compose.prod.yml

.PHONY: dev prod down logs shell build
dev:
	docker-compose $(COMPOSE_BASE) $(COMPOSE_DEV) up --build
prod:
	docker-compose $(COMPOSE_BASE) $(COMPOSE_PROD) up --build -d
down:
	docker-compose $(COMPOSE_BASE) $(COMPOSE_DEV) $(COMPOSE_PROD) down --remove-orphans
logs:
	docker-compose $(COMPOSE_BASE) $(COMPOSE_DEV) logs -f
shell:
	docker-compose $(COMPOSE_BASE) $(COMPOSE_DEV) exec api /bin/bash
build:
	docker-compose $(COMPOSE_BASE) build