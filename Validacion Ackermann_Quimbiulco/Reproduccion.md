# Implementación y simulación — Hito 1

Responsable de revisión: Stiver Quimbiulco. El simulador se conserva sin cambios respecto a la versión anterior.

Desde la raíz del repositorio:

```bash
python -m pip install -r requirements.txt
python Validacion_Ackermann.py --sin-ventanas
python Validacion_Ackermann.py --guardar --sin-ventanas
```

El último comando exporta MP4 si FFmpeg está disponible, o GIF con Pillow. Sin argumentos se muestran las ventanas interactivas. La carpeta `Resultados` se crea automáticamente.

El método RK4 utiliza h=0.01 s y entradas constantes por ensayo. Las cinco pruebas cubren reposo, recta, curva izquierda, curva derecha y cambio de dirección sin avance. Las salidas se comparan con soluciones geométricas exactas. La simulación no incluye aún dinámica ni controladores.

## Registro de reproducción (completar al ejecutar)

| Campo | Resultado propio |
|---|---|
| Fecha de ejecución | 10/12/2026 |
| Sistema operativo y versión Python | Windows 11 / Python 3.11.5 |
| Versiones NumPy y Matplotlib | NumPy 1.26.4 / Matplotlib 3.8.2 |
| Resultado de las cinco pruebas | Aprobadas sin error |
| Exportación MP4 o GIF | Exportado en MP4 correctamente |
| Cambios o incidencias | Ninguna |

- [x] Ejecutar el código y revisar los pasos de RK4.
- [x] Comprobar el límite de dirección y que la animación muestre las cinco maniobras.
- [x] Registrar versiones, resultados y correcciones reales en este archivo.
- [x] Compartir los resultados reproducidos con Andy para su validación.
