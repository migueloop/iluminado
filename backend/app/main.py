from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import database, models, schemas

# Crear las tablas en la base de datos (se ejecuta al iniciar)
# En producción, considera usar un script de migración separado
try:
    models.Base.metadata.create_all(bind=database.engine)
except Exception as e:
    print(f"Advertencia: No se pudieron crear las tablas automáticamente: {e}")
    print("Asegúrate de que la base de datos esté disponible y las credenciales sean correctas")

app = FastAPI(
    title="Vecinos API",
    description="API REST para gestionar vecinos y viviendas",
    version="1.0.0"
)


# ========== ENDPOINTS PARA VIVIENDAS ==========

@app.post("/viviendas/", response_model=schemas.Vivienda, status_code=201)
def create_vivienda(vivienda: schemas.ViviendaCreate, db: Session = Depends(database.get_db)):
    """Crear una nueva vivienda"""
    db_vivienda = models.Vivienda(direccion=vivienda.direccion)
    db.add(db_vivienda)
    db.commit()
    db.refresh(db_vivienda)
    return db_vivienda


@app.get("/viviendas/", response_model=List[schemas.Vivienda])
def read_viviendas(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """Obtener lista de viviendas"""
    viviendas = db.query(models.Vivienda).offset(skip).limit(limit).all()
    print("HOLA MUNDO")
    return viviendas


@app.get("/viviendas/{vivienda_id}", response_model=schemas.ViviendaWithVecinos)
def read_vivienda(vivienda_id: int, db: Session = Depends(database.get_db)):
    """Obtener una vivienda por ID con sus vecinos"""
    vivienda = db.query(models.Vivienda).filter(models.Vivienda.id == vivienda_id).first()
    if vivienda is None:
        raise HTTPException(status_code=404, detail="Vivienda no encontrada")
    return vivienda


@app.put("/viviendas/{vivienda_id}", response_model=schemas.Vivienda)
def update_vivienda(
    vivienda_id: int,
    vivienda: schemas.ViviendaCreate,
    db: Session = Depends(database.get_db)
):
    """Actualizar una vivienda"""
    db_vivienda = db.query(models.Vivienda).filter(models.Vivienda.id == vivienda_id).first()
    if db_vivienda is None:
        raise HTTPException(status_code=404, detail="Vivienda no encontrada")
    db_vivienda.direccion = vivienda.direccion
    db.commit()
    db.refresh(db_vivienda)
    return db_vivienda


@app.delete("/viviendas/{vivienda_id}", status_code=204)
def delete_vivienda(vivienda_id: int, db: Session = Depends(database.get_db)):
    """Eliminar una vivienda"""
    db_vivienda = db.query(models.Vivienda).filter(models.Vivienda.id == vivienda_id).first()
    if db_vivienda is None:
        raise HTTPException(status_code=404, detail="Vivienda no encontrada")
    db.delete(db_vivienda)
    db.commit()
    return None


# ========== ENDPOINTS PARA VECINOS ==========

@app.post("/vecinos/", response_model=schemas.Vecino, status_code=201)
def create_vecino(vecino: schemas.VecinoCreate, db: Session = Depends(database.get_db)):
    """Crear un nuevo vecino"""
    # Verificar que la vivienda existe
    vivienda = db.query(models.Vivienda).filter(models.Vivienda.id == vecino.vivienda_id).first()
    if vivienda is None:
        raise HTTPException(status_code=404, detail="Vivienda no encontrada")
    
    db_vecino = models.Vecino(
        nombre=vecino.nombre,
        telefono=vecino.telefono,
        vivienda_id=vecino.vivienda_id
    )
    db.add(db_vecino)
    db.commit()
    db.refresh(db_vecino)
    return db_vecino


@app.get("/vecinos/", response_model=List[schemas.Vecino])
def read_vecinos(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """Obtener lista de vecinos"""
    vecinos = db.query(models.Vecino).offset(skip).limit(limit).all()
    return vecinos


@app.get("/vecinos/{vecino_id}", response_model=schemas.VecinoWithVivienda)
def read_vecino(vecino_id: int, db: Session = Depends(database.get_db)):
    """Obtener un vecino por ID con su vivienda"""
    vecino = db.query(models.Vecino).filter(models.Vecino.id == vecino_id).first()
    if vecino is None:
        raise HTTPException(status_code=404, detail="Vecino no encontrado")
    return vecino


@app.put("/vecinos/{vecino_id}", response_model=schemas.Vecino)
def update_vecino(
    vecino_id: int,
    vecino: schemas.VecinoUpdate,
    db: Session = Depends(database.get_db)
):
    """Actualizar un vecino"""
    db_vecino = db.query(models.Vecino).filter(models.Vecino.id == vecino_id).first()
    if db_vecino is None:
        raise HTTPException(status_code=404, detail="Vecino no encontrado")
    
    # Verificar vivienda si se actualiza
    if vecino.vivienda_id is not None:
        vivienda = db.query(models.Vivienda).filter(models.Vivienda.id == vecino.vivienda_id).first()
        if vivienda is None:
            raise HTTPException(status_code=404, detail="Vivienda no encontrada")
        db_vecino.vivienda_id = vecino.vivienda_id
    
    if vecino.nombre is not None:
        db_vecino.nombre = vecino.nombre
    if vecino.telefono is not None:
        db_vecino.telefono = vecino.telefono
    
    db.commit()
    db.refresh(db_vecino)
    return db_vecino


@app.delete("/vecinos/{vecino_id}", status_code=204)
def delete_vecino(vecino_id: int, db: Session = Depends(database.get_db)):
    """Eliminar un vecino"""
    db_vecino = db.query(models.Vecino).filter(models.Vecino.id == vecino_id).first()
    if db_vecino is None:
        raise HTTPException(status_code=404, detail="Vecino no encontrado")
    db.delete(db_vecino)
    db.commit()
    return None


@app.get("/")
def root():
    """Endpoint raíz"""
    return {
        "message": "API Vecinos",
        "docs": "/docs",
        "version": "1.0.0"
    }

