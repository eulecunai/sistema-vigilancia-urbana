#!/usr/bin/env bash
# Crea el repositorio con las 5 ramas del proyecto y lo sube a GitHub.
# Uso (en Git Bash, dentro de la carpeta del proyecto):
#     bash git/crear_repo.sh https://github.com/USUARIO/sistema-vigilancia-urbana.git
set -e

URL="$1"
if [ -z "$URL" ]; then
  read -r -p "Pega la URL de tu repositorio de GitHub: " URL
fi

# 1. Iniciar el repositorio en la rama main
git init -b main

# 2. main: primer commit con el README
git add README.md
git commit -m "Commit inicial: README del proyecto"

# 3. desarrollo: estructura, licencia y .gitignore
git switch -c desarrollo
git add LICENSE .gitignore
git commit -m "Agregar licencia MIT y .gitignore"

# 4. documento-latex: documento en LaTeX y su PDF
git switch -c documento-latex
git add documento/sistema_vigilancia.tex
git commit -m "Agregar documento en LaTeX"
git add documento/*.pdf
git commit -m "Agregar PDF del documento"
git switch desarrollo
git merge --no-ff documento-latex -m "Unir rama documento-latex en desarrollo"

# 5. prototipo: código en Python
git switch -c prototipo
git add prototipo/
git commit -m "Agregar prototipo de detección de movimiento en Python"
git switch desarrollo
git merge --no-ff prototipo -m "Unir rama prototipo en desarrollo"

# 6. poster: póster-infografía
git switch -c poster
git add poster/
git commit -m "Agregar póster-infografía"
git switch desarrollo
git merge --no-ff poster -m "Unir rama poster en desarrollo"

# 7. desarrollo: comandos Git utilizados
git add git/
git commit -m "Agregar comandos Git utilizados"

# 8. main: versión final y etiqueta v1.0
git switch main
git merge --no-ff desarrollo -m "Versión final del proyecto"
git tag -a v1.0 -m "Versión 1.0 del Sistema de Vigilancia en Zona Urbana"

# 9. Ver el historial de ramas
git log --oneline --graph --all

# 10. Subir todas las ramas y la etiqueta a GitHub
git remote add origin "$URL"
git push -u origin --all
git push origin --tags

echo "Listo: repositorio subido con las ramas main, desarrollo, documento-latex, prototipo y poster."
