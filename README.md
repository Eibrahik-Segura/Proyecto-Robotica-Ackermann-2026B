# Tema 7 — Robot móvil tipo Ackermann (IEAD842, EPN)

Hito 1: modelo bicicleta propio con estado `[x, y, theta, delta]` y entradas `[v, nu]`. Se usan SI, ángulos en radianes, referencia en el eje trasero, L=0.60 m y paso RK4=0.01 s. Parámetros de diseño, no mediciones. Las ruedas delanteras se representan con geometría Ackermann ideal; delta es el ángulo equivalente de bicicleta.

## Reproducir
Entorno de referencia: Python 3.13.5, NumPy 2.3.5, Matplotlib 3.10.8. Instalar con `python -m pip install -r requirements.txt` (Python 3.11–3.13 recomendado).

- `python Validacion_Ackermann.py` abre las gráficas y la animación interactiva.
- `python Validacion_Ackermann.py --sin-ventanas` regenera gráficas y CSV, sin abrir ventanas.
- `python Validacion_Ackermann.py --guardar --sin-ventanas` regenera además MP4 si FFmpeg está disponible en PATH, o GIF mediante Pillow.

Los cinco casos se comparan con soluciones geométricas exactas. El script comprueba automáticamente errores máximos inferiores a 1e-8 m/rad. `Resultados/Validacion.csv` contiene poses finales y errores máximos de cada ensayo; `Series_temporales.csv` contiene todas las muestras. El video y los PNG son evidencia reproducible del modelo ideal, no pruebas físicas ni resultados de seguimiento en lazo cerrado.

## Alcance pendiente (hito 2)
Modelo dinámico propio de baja velocidad, generación de dos referencias con curvatura/velocidad/aceleración acotadas, Pure Pursuit y Stanley, estudio de estabilidad local, sensibilidad a velocidad, perturbaciones y parámetros ±20%, métricas comunes. No se han implementado los controladores todavía.

## Integridad y contribuciones
Borrador de código y texto desarrollado con asistencia de ChatGPT. Cada integrante debe ejecutar, revisar y poder explicar el código; registrar sus aportes reales mediante commits propios. El enlace Git y los nombres restantes se completarán por el equipo.
