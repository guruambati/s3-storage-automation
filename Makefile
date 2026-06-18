.PHONY: install test smoke localstack-up localstack-down clean

install:
	python -m pip install -r requirements.txt

localstack-up:
	docker compose up -d localstack

localstack-down:
	docker compose down

smoke:
	PYTHONPATH=src pytest -m smoke tests

test:
	PYTHONPATH=src pytest tests

clean:
	rm -rf .pytest_cache reports/*.html reports/*.xml src/*.egg-info
