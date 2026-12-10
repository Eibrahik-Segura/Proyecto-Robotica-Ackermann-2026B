# Validación y documentación — Hito 1

Responsable del contraste y revisión: Andy Sanchez.

Se utiliza la solución analítica de recta y arco circular con pose inicial nula y dirección constante, además del caso de dirección variable con velocidad cero. Los CSV contienen la integración RK4 y el resumen de errores.

| Caso | x final (m) | y final (m) | θ final (rad) | δ final (rad) |
|---|---:|---:|---:|---:|
| Reposo | 0 | 0 | 0 | 0 |
| Recta | 1.2000 | 0 | 0 | 0 |
| Curva izquierda | 1.0098 | 0.5516 | 1 | 0.4636 |
| Curva derecha | 1.0098 | -0.5516 | -1 | -0.4636 |
| Dirección en reposo | 0 | 0 | 0 | 0.4000 |

El CSV original reporta error máximo de posición de 1.56e-14 m. El error de orientación y dirección permanece por debajo de 1e-8 rad. Estas cifras describen concordancia numérica del modelo ideal, no precisión física o error de seguimiento de un controlador.

![Validación](../Resultados/01_Validacion.png)

Ejecutar `python Validacion/Comprobar_resultados.py` desde la raíz. El script adicional recalcula las soluciones con la biblioteca estándar y comprueba todas las muestras, sin importar el simulador ni confiar en su columna de errores. Las diferencias de redondeo entre implementaciones son normales.

- [ ] Contrastar los resultados reproducidos por Stiver con las soluciones analíticas.
- [ ] Ejecutar el verificador independiente y añadir aquí la salida propia y la fecha.
- [ ] Revisar consistencia entre la tabla 2 del informe, el CSV y las figuras.
- [ ] Actualizar README con cualquier incidencia y registrar los cambios reales.

Registro propio: pendiente de revisión y ejecución por el integrante.
