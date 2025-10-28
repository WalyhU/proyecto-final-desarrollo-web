.PHONY: help dev up down build migrate seed test test-api test-web lint format logs clean

help: ## Mostrar este mensaje de ayuda
	@echo "Comandos disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

dev: ## Levantar servicios en modo desarrollo
	docker-compose up -d postgres redis
	@echo "Servicios de base de datos iniciados. Ejecuta API y Web manualmente para desarrollo."

up: ## Iniciar todos los servicios
	docker-compose up -d
	@echo "✅ Servicios iniciados. API: http://localhost:8000 | Web: http://localhost:3000"

down: ## Detener todos los servicios
	docker-compose down

build: ## Construir imágenes de Docker
	docker-compose build

rebuild: ## Reconstruir imágenes sin cache
	docker-compose build --no-cache

migrate: ## Ejecutar migraciones de base de datos
	docker-compose exec api alembic upgrade head

migrate-down: ## Revertir última migración
	docker-compose exec api alembic downgrade -1

migrate-create: ## Crear nueva migración (usar: make migrate-create name=nombre_migracion)
	docker-compose exec api alembic revision -m "$(name)"

seed: ## Cargar datos de ejemplo
	docker-compose exec api python scripts/seed.py

test: test-api test-web ## Ejecutar todos los tests

test-api: ## Tests del API
	docker-compose exec api pytest -v

test-api-cov: ## Tests del API con coverage
	docker-compose exec api pytest --cov=app --cov-report=html --cov-report=term

test-web: ## Tests del frontend
	cd apps/web && npm run test

test-e2e: ## Tests e2e con Playwright
	cd apps/web && npm run test:e2e

lint: ## Linting de código
	docker-compose exec api ruff check app/
	docker-compose exec api black --check app/
	cd apps/web && npm run lint

format: ## Formatear código
	docker-compose exec api black app/
	docker-compose exec api ruff check --fix app/
	cd apps/web && npm run format

logs: ## Ver logs de todos los servicios
	docker-compose logs -f

logs-api: ## Ver logs del API
	docker-compose logs -f api

logs-web: ## Ver logs del frontend
	docker-compose logs -f web

logs-worker: ## Ver logs del worker
	docker-compose logs -f worker

shell-api: ## Abrir shell en el contenedor del API
	docker-compose exec api bash

shell-web: ## Abrir shell en el contenedor web
	docker-compose exec web sh

shell-db: ## Abrir psql en la base de datos
	docker-compose exec postgres psql -U postgres learning_assistant

clean: ## Limpiar contenedores y volúmenes
	docker-compose down -v
	docker system prune -f

clean-all: ## Limpiar TODO (contenedores, volúmenes, imágenes)
	docker-compose down -v --rmi all
	docker system prune -af --volumes

backup-db: ## Backup de la base de datos
	docker-compose exec postgres pg_dump -U postgres learning_assistant > backup_$$(date +%Y%m%d_%H%M%S).sql

restore-db: ## Restaurar base de datos (usar: make restore-db file=backup.sql)
	docker-compose exec -T postgres psql -U postgres learning_assistant < $(file)

ps: ## Ver estado de los servicios
	docker-compose ps

install: ## Instalar dependencias (dev local)
	cd apps/api && pip install -r requirements.txt
	cd apps/web && npm install
	cd apps/worker && pip install -r requirements.txt

setup: ## Setup inicial completo
	cp .env.sample .env
	@echo "⚠️  Edita .env con tus API keys antes de continuar"
	@echo "Después ejecuta: make up && make migrate && make seed"

