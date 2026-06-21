import strawberry
from typing import List
from app.database.connection import SessionLocal
from app.models.libros import LibroDB

# 1. DEFINICIÓN DEL TIPO DE DATO 
@strawberry.type
class LibroType:
    id: int
    titulo: str
    autor: str
    anio_publicacion: int

# 2. DEFINICIÓN DE LAS CONSULTAS 
@strawberry.type
class Query:
    @strawberry.field(description="Obtiene la lista de todos los libros registrados")
    def obtener_todos_los_libros(self) -> List[LibroType]:
        db = SessionLocal()
        try:
            libros = db.query(LibroDB).all()
            return [
                LibroType(
                    id=libro.id,
                    titulo=libro.titulo,
                    autor=libro.autor,
                    anio_publicacion=libro.anio_publicacion
                ) for libro in libros
            ]
        finally:
            db.close()

# 3. DEFINICIÓN DE LAS MUTACIONES
@strawberry.type
class Mutation:
    @strawberry.field(description="Registra un nuevo libro en el catálogo")
    def crear_libro(self, titulo: str, autor: str, anio_publicacion: int) -> LibroType:
        db = SessionLocal()
        try:
            nuevo_libro = LibroDB(
                titulo=titulo,
                autor=autor,
                anio_publicacion=anio_publicacion
            )
            db.add(nuevo_libro)
            db.commit()
            db.refresh(nuevo_libro) 
        
            return LibroType(
                id=nuevo_libro.id,
                titulo=nuevo_libro.titulo,
                autor=nuevo_libro.autor,
                anio_publicacion=nuevo_libro.anio_publicacion
            )
        finally:
            db.close()

schema = strawberry.Schema(query=Query, mutation=Mutation)