CONEXZAERP
===========

Base mínima del proyecto con un servicio de identidad (FastAPI) y orquestación con Docker Compose.

Requisitos
- Docker y Docker Compose

Configuración
1) Copia el archivo de variables:
   - Windows PowerShell: `Copy-Item .env.example .env`
   - macOS/Linux: `cp .env.example .env`
2) Edita `.env` y define `POSTGRES_PASSWORD` con un valor seguro.

Levantar el entorno
- `docker compose up -d --build`
- Identity API: http://localhost:8000
  - Healthcheck: http://localhost:8000/health

Estructura
- `backend/identity`: Servicio FastAPI
  - `app.py`: aplicación principal (`uvicorn app:app`)
  - `Dockerfile`: imagen con usuario no privilegiado
  - `.dockerignore`: excluye archivos innecesarios
- `docker-compose.yml`: Identity + Postgres
- `.env.example`: variables de entorno (no subir `.env`)

Desarrollo local (opcional)
- Instala dependencias del servicio Identity: `pip install -r backend/identity/requirements.txt`
- Ejecuta: `uvicorn backend.identity.app:app --reload` (o entrar a `backend/identity` y `uvicorn app:app --reload`)

Notas de seguridad
- No publiques contraseñas reales en el repositorio.
- El contenedor de Identity corre como usuario sin privilegios.

