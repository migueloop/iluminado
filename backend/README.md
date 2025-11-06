# Vecinos App - Backend API

API REST desarrollada con FastAPI para gestionar vecinos y viviendas.

## Estructura

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py          # Aplicación FastAPI y endpoints
│   ├── database.py      # Configuración de base de datos
│   ├── models.py        # Modelos SQLAlchemy (Vecino, Vivienda)
│   ├── schemas.py       # Schemas Pydantic para validación
│   └── init_db.py       # Script de inicialización de BD
├── docker-compose.yml   # Configuración Docker Compose
├── Dockerfile           # Imagen Docker para la API
├── requirements.txt
├── .env.example        # Ejemplo de variables de entorno
└── README.md
```

## 🐳 Deployment con Docker Compose

La aplicación está configurada para ejecutarse con Docker Compose usando perfiles para diferentes entornos.

### Prerequisitos

- Docker
- Docker Compose

### Configuración

1. Copiar el archivo de ejemplo de variables de entorno:
```bash
cp .env.example .env
```

2. Editar `.env` con tus configuraciones (opcional, hay valores por defecto):
```bash
DB_USER=vecinos_user
DB_PASSWORD=vecinos_password
DB_HOST=postgres
DB_PORT=5432
DB_NAME=vecinos_db
API_PORT=8000
```

### Perfiles Disponibles

#### Development

Para desarrollo local con hot-reload y puertos expuestos:

```bash
docker compose --profile development up --build
```

**Nota:** Si usas Docker Compose v1 (comando `docker-compose`), los perfiles no están disponibles. Actualiza a Docker Compose v2 o usa `docker compose` (sin guión).

Características:
- ✅ Hot-reload activado (cambios en código se reflejan automáticamente)
- ✅ Puertos expuestos (8000 para API, 5432 para PostgreSQL)
- ✅ Volumen montado para desarrollo

#### Production

Para producción con múltiples workers y sin hot-reload:

```bash
docker compose --profile production up --build
```

Características:
- ✅ 4 workers de Uvicorn para mejor rendimiento
- ✅ Sin hot-reload
- ✅ Puertos no expuestos (solo comunicación interna)
- ✅ Base de datos persistente (volumen stateful)

### Comandos Útiles

```bash
# Iniciar en background
docker compose --profile development up -d

# Ver logs
docker compose logs -f api

# Detener servicios
docker compose down

# Detener y eliminar volúmenes (⚠️ elimina datos)
docker compose down -v

# Reconstruir imágenes
docker compose --profile development build --no-cache

# Ejecutar comandos en el contenedor
docker compose exec api python app/init_db.py
```

**Nota importante:** Usa `docker compose` (sin guión) para Docker Compose v2. Si tienes v1 instalado, actualiza o usa los comandos alternativos sin perfiles (ver sección "Alternativa sin perfiles" más abajo).

### Inicialización de Base de Datos

Las tablas se crean automáticamente al iniciar la aplicación. Si necesitas inicializarlas manualmente:

```bash
docker compose exec api python app/init_db.py
```

### Alternativa sin perfiles (Docker Compose v1)

Si estás usando Docker Compose v1 (`docker-compose` con guión) que no soporta perfiles, puedes usar archivos de configuración separados:

**Para desarrollo:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up --build
```

**Para producción:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up --build
```

O simplemente comentar/descomentar los servicios en `docker-compose.yml` según necesites.

## 💻 Desarrollo Local (sin Docker)

### Instalación

1. Crear un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

### Ejecución

```bash
uvicorn app.main:app --reload
```

La API estará disponible en: `http://localhost:8000`

Documentación interactiva (Swagger UI): `http://localhost:8000/docs`
Documentación alternativa (ReDoc): `http://localhost:8000/redoc`

## Modelos

### Vivienda
- `id`: Integer (PK)
- `direccion`: String

### Vecino
- `id`: Integer (PK)
- `nombre`: String
- `telefono`: String
- `vivienda_id`: Integer (FK a Vivienda)

## Endpoints

### Viviendas
- `POST /viviendas/` - Crear vivienda
- `GET /viviendas/` - Listar viviendas
- `GET /viviendas/{id}` - Obtener vivienda con vecinos
- `PUT /viviendas/{id}` - Actualizar vivienda
- `DELETE /viviendas/{id}` - Eliminar vivienda

### Vecinos
- `POST /vecinos/` - Crear vecino
- `GET /vecinos/` - Listar vecinos
- `GET /vecinos/{id}` - Obtener vecino con vivienda
- `PUT /vecinos/{id}` - Actualizar vecino
- `DELETE /vecinos/{id}` - Eliminar vecino

## Base de Datos

La aplicación usa **PostgreSQL** como base de datos. La configuración se realiza mediante variables de entorno:

- `DB_USER`: Usuario de PostgreSQL (default: `vecinos_user`)
- `DB_PASSWORD`: Contraseña de PostgreSQL (default: `vecinos_password`)
- `DB_HOST`: Host de PostgreSQL (default: `localhost` o `postgres` en Docker)
- `DB_PORT`: Puerto de PostgreSQL (default: `5432`)
- `DB_NAME`: Nombre de la base de datos (default: `vecinos_db`)

### Persistencia de Datos

En Docker Compose, los datos de PostgreSQL se almacenan en un volumen persistente (`postgres_data`), lo que garantiza que los datos se mantengan incluso si los contenedores se detienen o eliminan.

### Volumen Stateful

El volumen `postgres_data` es **stateful**, lo que significa:
- Los datos persisten entre reinicios
- Los datos se mantienen al hacer `docker-compose down`
- Solo se eliminan con `docker-compose down -v`

## Arquitectura Docker

```
┌─────────────────┐
│   API (Python)  │  ← Contenedor separado
│   FastAPI       │
└────────┬────────┘
         │
         │ Red interna
         │
┌────────▼────────┐
│  PostgreSQL     │  ← Contenedor separado (Stateful)
│  Base de Datos  │
└─────────────────┘
```

- **Separación de responsabilidades**: API y BD en contenedores independientes
- **Escalabilidad**: Cada servicio puede escalarse independientemente
- **Persistencia**: PostgreSQL usa volúmenes Docker para datos stateful

