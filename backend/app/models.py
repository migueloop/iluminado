from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.database import Base


class Vivienda(Base):
    __tablename__ = "viviendas"

    id = Column(Integer, primary_key=True, index=True)
    direccion = Column(String, nullable=False, index=True)

    # Relación con Vecinos
    vecinos = relationship("Vecino", back_populates="vivienda")


class Vecino(Base):
    __tablename__ = "vecinos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False, index=True)
    telefono = Column(String, nullable=False)
    vivienda_id = Column(Integer, ForeignKey("viviendas.id"), nullable=False)
    administrador = Column(Boolean, default=False)


    # Relación con Vivienda
    vivienda = relationship("Vivienda", back_populates="vecinos")

