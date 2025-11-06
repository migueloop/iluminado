# Comandos para subir el proyecto a GitHub

## 1. Inicializar Git (si no está inicializado)

```bash
cd /Users/mruiz/dev/pers/vecinos-app
git init
```

## 2. Agregar todos los archivos

```bash
git add .
```

## 3. Hacer el primer commit

```bash
git commit -m "Initial commit: Vecinos App - API REST con FastAPI y PostgreSQL"
```

## 4. Agregar el repositorio remoto

```bash
git remote add origin https://github.com/migueloop/iluminado.git
```

## 5. Verificar el remoto

```bash
git remote -v
```

## 6. Cambiar a la rama main (si es necesario)

```bash
git branch -M main
```

## 7. Subir el código a GitHub

```bash
git push -u origin main
```

## Comandos adicionales útiles

### Ver el estado de los archivos
```bash
git status
```

### Ver qué archivos se van a subir
```bash
git status --short
```

### Si necesitas actualizar después de cambios
```bash
git add .
git commit -m "Descripción de los cambios"
git push
```

### Si el repositorio remoto ya tiene contenido
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

