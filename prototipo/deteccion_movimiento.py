"""
Sistema de Vigilancia en Zona Urbana - Mérida
Prototipo: detección de movimiento con Python y OpenCV.

Uso:
    python deteccion_movimiento.py                 # usa la cámara de la laptop
    python deteccion_movimiento.py video.mp4       # usa un archivo de video

Al detectar movimiento:
    - guarda una foto en la carpeta "eventos/" con fecha y hora,
    - registra el evento en "eventos/registro_eventos.csv",
    - muestra una alerta en pantalla.

Presiona la tecla "q" para salir.
"""

import csv
import os
import sys
import time
from datetime import datetime

import cv2

# ----------------------------- Configuración -----------------------------
UBICACION = "Calle de ejemplo, Mérida"   # nombre de la cámara / lugar
AREA_MINIMA = 1500         # área mínima (píxeles) para contar como movimiento (RF3)
UMBRAL = 25                # diferencia mínima de brillo entre imagen y fondo
APRENDIZAJE = 0.05         # qué tan rápido se adapta el fondo a la luz
ESPERA_ENTRE_EVENTOS = 3   # segundos mínimos entre dos fotos (evita cientos de fotos)
CARPETA = "eventos"
ARCHIVO_CSV = os.path.join(CARPETA, "registro_eventos.csv")


# ------------------------------ Módulo de captura ------------------------------
def abrir_video(fuente):
    """RF1: abre la cámara (0) o un archivo de video."""
    video = cv2.VideoCapture(fuente)
    if not video.isOpened():
        print(f"No se pudo abrir la fuente de video: {fuente}")
        sys.exit(1)
    return video


def preparar_cuadro(cuadro):
    """Convierte a escala de grises y suaviza para reducir el ruido."""
    gris = cv2.cvtColor(cuadro, cv2.COLOR_BGR2GRAY)
    return cv2.GaussianBlur(gris, (21, 21), 0)


# ------------------------------ Módulo de registro -----------------------------
def iniciar_registro():
    os.makedirs(CARPETA, exist_ok=True)
    if not os.path.exists(ARCHIVO_CSV):
        with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(["fecha", "hora", "ubicacion", "foto"])


def registrar_evento(cuadro):
    """RF4 y RF5: guarda la foto y escribe una fila en el CSV."""
    ahora = datetime.now()
    nombre_foto = f"evento_{ahora:%Y%m%d_%H%M%S}.jpg"
    cv2.imwrite(os.path.join(CARPETA, nombre_foto), cuadro)
    with open(ARCHIVO_CSV, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([f"{ahora:%Y-%m-%d}", f"{ahora:%H:%M:%S}",
                                UBICACION, nombre_foto])
    mostrar_alerta(ahora, nombre_foto)


# ------------------------------ Módulo de alertas ------------------------------
def mostrar_alerta(ahora, nombre_foto):
    """RF6: avisa en la consola."""
    print(f"[ALERTA] Movimiento detectado {ahora:%Y-%m-%d %H:%M:%S} "
          f"en {UBICACION} -> {nombre_foto}")


# ------------------------------ Módulo de detección ----------------------------
def main():
    fuente = sys.argv[1] if len(sys.argv) > 1 else 0
    video = abrir_video(fuente)
    iniciar_registro()

    fondo = None
    ultimo_evento = 0.0
    con_pantalla = True

    while True:
        ok, cuadro = video.read()
        if not ok:
            break

        # 1) Preparar la imagen (escala de grises + suavizado)
        actual = preparar_cuadro(cuadro)
        if fondo is None:
            fondo = actual.astype("float")
            continue

        # 2) El fondo se adapta poco a poco a los cambios de luz
        cv2.accumulateWeighted(actual, fondo, APRENDIZAJE)

        # 3) Diferencia entre la imagen actual y el fondo (RF2)
        diferencia = cv2.absdiff(actual, cv2.convertScaleAbs(fondo))
        _, mascara = cv2.threshold(diferencia, UMBRAL, 255, cv2.THRESH_BINARY)
        mascara = cv2.dilate(mascara, None, iterations=2)
        contornos, _ = cv2.findContours(mascara, cv2.RETR_EXTERNAL,
                                        cv2.CHAIN_APPROX_SIMPLE)

        # 4) Solo las zonas grandes cuentan como movimiento (RF3)
        hay_movimiento = False
        for contorno in contornos:
            if cv2.contourArea(contorno) >= AREA_MINIMA:
                hay_movimiento = True
                x, y, w, h = cv2.boundingRect(contorno)
                cv2.rectangle(cuadro, (x, y), (x + w, y + h), (0, 0, 255), 2)

        # 5) Guardar foto y registrar el evento en el CSV
        if hay_movimiento and time.time() - ultimo_evento >= ESPERA_ENTRE_EVENTOS:
            registrar_evento(cuadro)
            ultimo_evento = time.time()

        # Alerta en pantalla (si hay pantalla disponible)
        if con_pantalla:
            texto = "MOVIMIENTO DETECTADO" if hay_movimiento else "Sin movimiento"
            color = (0, 0, 255) if hay_movimiento else (0, 160, 0)
            cv2.putText(cuadro, texto, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
            try:
                cv2.imshow("Sistema de Vigilancia - Merida", cuadro)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
            except cv2.error:
                con_pantalla = False   # sin entorno gráfico: solo consola

    video.release()
    cv2.destroyAllWindows()
    print(f"Listo. Eventos guardados en: {ARCHIVO_CSV}")


if __name__ == "__main__":
    main()
