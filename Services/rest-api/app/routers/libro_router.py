from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database.connection import get_db
from app.models.libro import LibroDB, LibroCreate, LibroResponse

router = APIRouter(
    prefix="/libros",
    tags=["Libros"]
)

# 1. CONSULTAR TODOS LOS LIBROS
@router.get("/", response_model=List[LibroResponse], summary="Obtener todos los libros")
def obtener_todos_los_libros(db: Session = Depends(get_db)):
    libros = db.query(LibroDB).all()
    return libros

# 2. OBTENER INFORMACIÓN ESPECÍFICA DE UN LIBRO
@router.get("/{libro_id}", response_model=LibroResponse, summary="Obtener un libro por su ID")
def obtener_libro_por_id(libro_id: int, db: Session = Depends(get_db)):
    libro = db.query(LibroDB).filter(LibroDB.id == libro_id).first()
    if not libro:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return libro

# 3. CREAR UN LIBRO
@router.post("/", response_model=LibroResponse, status_code=201, summary="Agregar un nuevo libro")
def crear_libro(nuevo_libro: LibroCreate, db: Session = Depends(get_db)):
    db_libro = LibroDB(
        titulo=nuevo_libro.titulo,
        autor=nuevo_libro.autor,
        anio_publicacion=nuevo_libro.anio_publicacion
    )
    db.add(db_libro)
    db.commit()
    db.refresh(db_libro)
    return db_libro

# 4. ACTUALIZAR UN LIBRO EXISTENTE
@router.put("/{libro_id}", response_model=LibroResponse, summary="Actualizar los datos de un libro")
def actualizar_libro(libro_id: int, datos_actualizados: LibroCreate, db: Session = Depends(get_db)):

    libro = db.query(LibroDB).filter(LibroDB.id == libro_id).first()
    
    if not libro:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    
    libro.titulo = datos_actualizados.titulo
    libro.autor = datos_actualizados.autor
    libro.anio_publicacion = datos_actualizados.anio_publicacion
    
    db.commit()
    db.refresh(libro)  
    
    return libro

# 5. ELIMINAR UN LIBRO
@router.delete("/{libro_id}", summary="Eliminar un libro del catálogo")
def eliminar_libro(libro_id: int, db: Session = Depends(get_db)):
    libro = db.query(LibroDB).filter(LibroDB.id == libro_id).first()
    if not libro:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    
    db.delete(libro)
    db.commit()
    return {"mensaje": f"El libro con ID {libro_id} fue eliminado correctamente"}