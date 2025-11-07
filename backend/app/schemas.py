from pydantic import BaseModel
from typing import Optional, List


# Schemas para Vivienda
class ViviendaBase(BaseModel):
    direccion: str


class ViviendaCreate(ViviendaBase):
    pass


class Vivienda(ViviendaBase):
    id: int

    class Config:
        from_attributes = True


class ViviendaWithVecinos(Vivienda):
    vecinos: List["Vecino"] = []


# Schemas para Vecino
class VecinoBase(BaseModel):
    nombre: str
    telefono: str
    vivienda_id: int
     administrador: bool = False 



class VecinoCreate(VecinoBase):
    pass


class VecinoUpdate(BaseModel):
    nombre: Optional[str] = None
    telefono: Optional[str] = None
    vivienda_id: Optional[int] = None
    administrador: Optional[bool] = None


class Vecino(VecinoBase):
    id: int

    class Config:
        from_attributes = True


class VecinoWithVivienda(Vecino):
    vivienda: Vivienda


# Actualizar referencias forward
ViviendaWithVecinos.model_rebuild()
VecinoWithVivienda.model_rebuild()

