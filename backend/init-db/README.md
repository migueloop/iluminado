# Scripts de Inicialización de Base de Datos

Este directorio contiene scripts SQL que se ejecutan automáticamente cuando PostgreSQL se inicia por primera vez.

Los archivos en este directoro se ejecutan en orden alfabético cuando el contenedor de PostgreSQL se crea por primera vez.

## Uso

Coloca archivos `.sql` o `.sh` en este directorio y se ejecutarán automáticamente al inicializar la base de datos.

Ejemplo: `01-init-schema.sql`

```sql
-- Este script se ejecutará automáticamente
-- Solo se ejecuta si la base de datos está vacía
```

## Nota

- Los scripts solo se ejecutan si la base de datos está vacía
- Si necesitas ejecutar scripts después de la inicialización, usa `docker-compose exec postgres psql -U vecinos_user -d vecinos_db -f /path/to/script.sql`

