# Vecinos App

Aplicación para gestionar vecinos y viviendas con API REST desarrollada en Python.

## 🏗️ Estructura del Proyecto

```
vecinos-app/
└── backend/
    ├── app/              # Código de la aplicación
    ├── docker-compose.yml # Configuración Docker
    └── README.md         # Documentación del backend
```

## 🚀 Inicio Rápido

### Prerequisitos

- Docker y Docker Compose
- Python 3.11+ (para desarrollo local)

### Con Docker (Recomendado)

1. Navega al directorio backend:
```bash
cd backend
```

2. Copia el archivo de variables de entorno:
```bash
cp .env.example .env
```

3. Inicia los servicios:
```bash
docker compose -f docker-compose.dev.yml up --build
```

4. Accede a la API:
- API: http://localhost:8000
- Documentación: http://localhost:8000/docs

Para más detalles, consulta el [README del backend](backend/README.md).

## 📚 Documentación

- [Backend API Documentation](backend/README.md)

## 🛠️ Tecnologías

- **Backend**: FastAPI (Python)
- **Base de Datos**: PostgreSQL
- **Containerización**: Docker & Docker Compose

## 📝 Licencia

Este proyecto es privado.

