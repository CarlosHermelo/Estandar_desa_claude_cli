# Sistema de Clientes — Prueba Conceptual

API REST + frontend simple para gestión de clientes.

## Stack

- **Backend:** Python 3.12 + FastAPI + SQLAlchemy + SQLite
- **Frontend:** HTML + JS vanilla
- **Entorno:** desarrollo local o Docker Compose

## Ejecución local

```bash
cd backend
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Frontend: http://localhost:8000

## Ejecución con Docker

```bash
docker compose up --build
```

## Tests

```bash
cd backend
pytest tests/ -v
```

## Endpoints principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /api/clientes/ | Listar clientes |
| GET | /api/clientes/{id} | Obtener cliente |
| GET | /api/clientes/buscar?q= | Buscar clientes |
| POST | /api/clientes/ | Crear cliente |
| PUT | /api/clientes/{id} | Actualizar cliente |
| DELETE | /api/clientes/{id} | Eliminar cliente |
