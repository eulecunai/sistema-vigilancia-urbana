# Comandos Git utilizados

Comandos que se usaron para crear el repositorio, sus ramas y subirlo a GitHub.
(Los mismos comandos están en `crear_repo.sh`.)

## Configuración inicial (una sola vez por computadora)

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"
```

## Crear el repositorio

```bash
git init -b main                 # crea el repositorio con la rama main
git add README.md                # prepara el archivo
git commit -m "Commit inicial: README del proyecto"
```

## Rama desarrollo

```bash
git switch -c desarrollo         # crea la rama y se cambia a ella
git add LICENSE .gitignore
git commit -m "Agregar licencia MIT y .gitignore"
```

## Rama documento-latex

```bash
git switch -c documento-latex
git add documento/sistema_vigilancia.tex
git commit -m "Agregar documento en LaTeX"
git add documento/*.pdf
git commit -m "Agregar PDF del documento"
git switch desarrollo
git merge --no-ff documento-latex -m "Unir rama documento-latex en desarrollo"
```

## Rama prototipo

```bash
git switch -c prototipo
git add prototipo/
git commit -m "Agregar prototipo de detección de movimiento en Python"
git switch desarrollo
git merge --no-ff prototipo -m "Unir rama prototipo en desarrollo"
```

## Rama poster

```bash
git switch -c poster
git add poster/
git commit -m "Agregar póster-infografía"
git switch desarrollo
git merge --no-ff poster -m "Unir rama poster en desarrollo"
```

## Comandos Git y versión final

```bash
git add git/
git commit -m "Agregar comandos Git utilizados"
git switch main
git merge --no-ff desarrollo -m "Versión final del proyecto"
git tag -a v1.0 -m "Versión 1.0 del Sistema de Vigilancia en Zona Urbana"
```

## Subir a GitHub

```bash
git remote add origin https://github.com/USUARIO/sistema-vigilancia-urbana.git
git push -u origin --all         # sube todas las ramas
git push origin --tags           # sube la etiqueta v1.0
```

## Comandos de consulta

```bash
git status                       # ver qué archivos cambiaron
git branch -a                    # ver todas las ramas
git log --oneline --graph --all  # ver el historial de ramas
```

| Comando | Para qué sirve |
|---------|----------------|
| `git init` | Crear un repositorio nuevo |
| `git add` | Preparar archivos para el commit |
| `git commit` | Guardar una versión de los archivos |
| `git switch -c` | Crear una rama y cambiarse a ella |
| `git switch` | Cambiarse a otra rama |
| `git merge --no-ff` | Unir una rama en otra, dejando visible la rama en el historial |
| `git tag` | Marcar una versión (v1.0) |
| `git remote add` | Conectar con el repositorio de GitHub |
| `git push` | Subir los cambios a GitHub |
| `git log --graph` | Ver el historial con sus ramas |
