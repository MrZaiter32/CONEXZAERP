CONEXZAERP
===========

Monorepo base con dos servicios FastAPI: `identity` (placeholder) y `api` (ERP básico: productos, clientes, proveedores, almacenes, inventario).

Requisitos
- Docker y Docker Compose

Configuración
1) Copia el archivo de variables:
   - Windows PowerShell: `Copy-Item .env.example .env`
   - macOS/Linux: `cp .env.example .env`
2) Edita `.env` y define `POSTGRES_PASSWORD` con un valor seguro.

Levantar el entorno
- `docker compose up -d --build`
- Identity API: http://localhost:8000 (Health: `/health`)
- ERP API: http://localhost:8001 (Health: `/health`)

Endpoints destacados (ERP API)
- Productos: `GET/POST /products`, `GET/PUT/DELETE /products/{id}`
- Clientes: `GET/POST /customers`, `GET /customers/{id}`
- Proveedores: `GET/POST /suppliers`, `GET /suppliers/{id}`
- Almacenes: `GET/POST /warehouses`, `GET /warehouses/{id}`
- Inventario: `GET /inventory/items`, `POST /inventory/movements (IN/OUT)`

Estructura
- `backend/identity`: Servicio FastAPI (placeholder)
  - `app.py`, `Dockerfile`, `.dockerignore`, `requirements.txt`
- `backend/api`: Servicio FastAPI + SQLAlchemy
  - `app.py`, `models.py`, `schemas.py`, `db.py`, `routers/`
  - `Dockerfile`, `.dockerignore`, `requirements.txt`
- `docker-compose.yml`: Postgres + servicios
- `.env.example`: variables de entorno (no subir `.env`)

Desarrollo local (opcional)
- API: `pip install -r backend/api/requirements.txt` y `uvicorn backend.api.app:app --reload`
- Identity: `pip install -r backend/identity/requirements.txt` y `uvicorn backend.identity.app:app --reload`

Notas
- Las tablas se crean automáticamente al iniciar la API (demo). Para producción, usar migraciones (Alembic).
- Ambas imágenes corren como usuario sin privilegios.
