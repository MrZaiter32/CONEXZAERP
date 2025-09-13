from fastapi import FastAPI

from .db import Base, engine
from .routers import products, customers, suppliers, warehouses, inventory


def create_app() -> FastAPI:
    app = FastAPI(title="CONEXZAERP API")

    # Crea tablas si no existen (para demo). Para prod, usar migraciones.
    Base.metadata.create_all(bind=engine)

    @app.get("/", tags=["meta"])
    def root():
        return {"service": "api", "status": "ok"}

    @app.get("/health", tags=["health"])
    def health():
        return {"status": "ok"}

    app.include_router(products.router)
    app.include_router(customers.router)
    app.include_router(suppliers.router)
    app.include_router(warehouses.router)
    app.include_router(inventory.router)

    return app


app = create_app()

