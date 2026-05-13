.PHONY: install-backend test-backend run-backend install-frontend run-frontend build-frontend benchmark

install-backend:
	cd backend && python -m pip install -r requirements.txt

test-backend:
	cd backend && pytest -q

run-backend:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

install-frontend:
	cd frontend && npm install

run-frontend:
	cd frontend && npm run dev

build-frontend:
	cd frontend && npm run build

benchmark:
	cd backend && python -m app.benchmark.benchmark

