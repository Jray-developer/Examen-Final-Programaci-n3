from fastapi import FastAPI
from app.database.connection import engine, Base
from app.routers.libro_router import router as libro_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Microservicio de Catálogo de Libros",
    description="API REST integrada con MySQL usando SQLAlchemy",
    version="1.0.0",
    root_path="/rest" 
)

app.include_router(libro_router)