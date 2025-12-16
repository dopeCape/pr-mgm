help:
	@echo "Available commands:"
	@echo "  install       Install dependencies"
	@echo "  migrate       Run database migrations"
	@echo "  test          Run tests"
	@echo "  test-cov      Run tests with coverage"
	@echo "  run           Run development server"
	@echo "  channels      Run channels/websocket server"
	@echo "  docker-up     Start Docker containers"
	@echo "  docker-down   Stop Docker containers"
	@echo "  docker-build  Build Docker images"
	@echo "  shell         Open Django shell"
	@echo "  superuser     Create superuser"
	@echo "  clean         Clean Python cache files"
	@echo "  lint          Run linting"
	@echo "  format        Format code"

install:
	pip install -r requirements.txt

migrate:
	python manage.py makemigrations
	python manage.py migrate

test:
	pytest

test-cov:
	pytest --cov=apps --cov-report=html --cov-report=term

run:
	python manage.py runserver

channels:
	daphne -b 0.0.0.0 -p 8001 config.asgi:application

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-build:
	docker-compose build

docker-logs:
	docker-compose logs -f

shell:
	python manage.py shell

superuser:
	python manage.py createsuperuser

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type f -name ".coverage" -delete

lint:
	flake8 apps/

format:
	black apps/
	isort apps/

collectstatic:
	python manage.py collectstatic --noinput

db-reset:
	python manage.py reset_db --noinput
	python manage.py migrate

seed-data:
	python manage.py shell < scripts/seed_data.py
