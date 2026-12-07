# Sistema de Vigilancia en Zona Urbana — Mérida

**Software de detección de movimiento. Caso de estudio: Mérida, Yucatán**

Universidad Nacional Autónoma de México · ENES Unidad Mérida
Licenciatura en Ingeniería en Computación
Asignatura: **Introducción a la Ingeniería en Computación** (Examen #2, semestre 2027-1)
Profesor: **M.I. César Alberto Liera Grijalva**

## Integrantes

- Emiliano Unai Lopez Esquivel
- Lesly Natalia Olvera Labarrios
- Valeria Hernandez Torres

---

## Resumen

En Mérida ya hay miles de cámaras, pero sus grabaciones casi siempre se revisan
hasta después de un incidente. Este proyecto propone un **software de vigilancia** que
analiza automáticamente el video de cámaras que ya existen. Cuando detecta movimiento,
guarda una fotografía con fecha y hora, registra el evento en un archivo CSV y genera
una alerta. Está hecho en **Python** con la biblioteca **OpenCV**.

## Contenido del repositorio

```
sistema-vigilancia-urbana/
├── README.md                          ← este archivo
├── LICENSE                            ← licencia MIT
├── .gitignore
├── documento/
│   ├── sistema_vigilancia.tex         ← documento en LaTeX
│   └── SISTEMA_DE_VIGILANCIA_URBANO.pdf  ← documento en PDF
├── prototipo/
│   ├── deteccion_movimiento.py        ← programa en Python
│   └── requirements.txt
├── poster/                            ← póster-infografía
└── git/
    ├── comandos_git.md                ← comandos Git utilizados
    └── crear_repo.sh                  ← script que crea el repositorio y sus ramas
```

## Ramas del proyecto

| Rama | Propósito |
|------|-----------|
| `main` | Versión final y estable del proyecto |
| `desarrollo` | Integración de las demás ramas |
| `documento-latex` | Redacción del documento LaTeX y su PDF |
| `prototipo` | Código en Python del software |
| `poster` | Póster-infografía |

Cada parte se hizo en su propia rama y luego se unió (*merge*) en `desarrollo`.
Al final, `desarrollo` se unió en `main` y se marcó la versión **v1.0**.

```mermaid
gitGraph
    commit id: "README inicial"
    branch desarrollo
    commit id: "Estructura y licencia"
    branch documento-latex
    commit id: "Documento LaTeX"
    commit id: "PDF del documento"
    checkout desarrollo
    merge documento-latex
    branch prototipo
    commit id: "Prototipo en Python"
    checkout desarrollo
    merge prototipo
    branch poster
    commit id: "Poster-infografia"
    checkout desarrollo
    merge poster
    commit id: "Comandos Git"
    checkout main
    merge desarrollo tag: "v1.0"
```

El historial real se puede ver en **Insights → Network** y en la lista de **Branches** del repositorio.

## Cómo ejecutar el prototipo

```bash
cd prototipo
pip install -r requirements.txt
python deteccion_movimiento.py              # con la cámara de la laptop
python deteccion_movimiento.py video.mp4    # con un archivo de video
```

Presiona `q` para salir. Las fotos y el registro se guardan en `eventos/`:

| fecha | hora | ubicacion | foto |
|-------|------|-----------|------|
| 2026-12-06 | 22:59:21 | Calle de ejemplo, Mérida | evento_20261206_225921.jpg |

## Propiedad intelectual

- **Patente relacionada:** US 7,868,912 B2, *Video surveillance system employing video
  primitives* (ObjectVideo, Inc.). Vencida desde el 24 de marzo de 2025.
- **Este proyecto:** el código se publica bajo la [licencia MIT](LICENSE). En México, los
  programas de computación están protegidos por derechos de autor (INDAUTOR).

## Privacidad

Las imágenes de personas son datos personales. Por eso el programa guarda solo fotos de los
eventos (no todo el video) y la carpeta `eventos/` **no se sube** al repositorio.
