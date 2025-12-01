from fastapi import FastAPI
from config.conn_bdd import Base, engine
from backend.apis.router import api_router

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Inicializar la aplicación FastAPI
app = FastAPI(
    title="Hansoku Inventario API",
    description="API para gestión de inventarios, empresas y operaciones",
    version="1.0.0"
)

# Registrar routers
app.include_router(api_router)

# Endpoint raíz
@app.get("/")
def root():
    return {
        "status": "success",
        "message": "API Hansoku Inventario funcionando correctamente"
    }
