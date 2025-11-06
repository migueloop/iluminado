"""
Script para inicializar la base de datos.
Útil para ejecutar antes de iniciar la aplicación en producción.
"""
import time
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from app.database import SQLALCHEMY_DATABASE_URL, Base
from app import models


def wait_for_db(max_retries=30, retry_interval=2):
    """Esperar a que la base de datos esté disponible"""
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    
    for i in range(max_retries):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("✓ Base de datos disponible")
            return True
        except OperationalError:
            if i < max_retries - 1:
                print(f"Esperando base de datos... ({i+1}/{max_retries})")
                time.sleep(retry_interval)
            else:
                print("✗ No se pudo conectar a la base de datos")
                return False
    
    return False


def init_db():
    """Crear todas las tablas en la base de datos"""
    if not wait_for_db():
        sys.exit(1)
    
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    print("Creando tablas...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tablas creadas exitosamente")


if __name__ == "__main__":
    init_db()

