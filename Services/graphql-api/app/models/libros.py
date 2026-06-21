from sqlalchemy import Column, Integer, String
from app.database.connection import Base
from pydantic import BaseModel

# MODELO DE SQLALCHEMY (Tabla en MySQL)
class LibroDB(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    titulo = Column(String(255), nullable=False)
    autor = Column(String(255), nullable=False)
    anio_publicacion = Column(Integer, nullable=False)



# ESQUEMAS DE PYDANTIC (Validación de API)

class LibroBase(BaseModel):
    titulo: str
    autor: str
    anio_publicacion: int

class LibroCreate(LibroBase):
    pass 

class LibroResponse(LibroBase):
    id: int

    class Config:
        from_attributes = True 