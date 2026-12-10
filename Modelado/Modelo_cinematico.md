# Modelo cinemático y sistemas de referencia — Hito 1

Tema 7 · IEAD842 · Vehículo Ackermann para transporte interno de materiales.
Responsable de revisión y ampliación: Elian Puco. La revisión individual y sus aportes se registrarán en el repositorio.

## Geometría y parámetros

Se adopta un vehículo rígido de cuatro ruedas, en suelo horizontal, a baja velocidad y sin deslizamiento. El modelo bicicleta sustituye cada eje por una rueda virtual. Los valores son de diseño, no mediciones físicas.

| Parámetro | Valor | Criterio |
|---|---:|---|
| Distancia entre ejes L | 0.60 m | Vehículo compacto |
| Ancho de vía b | 0.42 m | Geometría de diseño |
| Radio de rueda r | 0.10 m | Diámetro de 200 mm |
| Dirección equivalente máxima | ±30° | Límite de diseño |
| Velocidad de dirección máxima | ±0.60 rad/s | Límite de diseño |
| Velocidad nominal / máxima | 0.30 / 0.50 m/s | Operación lenta |

![Marcos del vehículo](../Resultados/00_Marcos.png)

## Marcos de referencia

W: fijo al suelo. B: centro del eje trasero, x hacia delante, y hacia la izquierda, z hacia arriba. F: centro del eje delantero, a L de B, sin giro respecto al chasis. S: sensor virtual a 0.30 m hacia delante y 0.20 m hacia arriba, sin rotación respecto a B.

$$
{}^WT_B=\begin{bmatrix}\cos\theta&-\sin\theta&0&x\\\sin\theta&\cos\theta&0&y\\0&0&1&0\\0&0&0&1\end{bmatrix}
$$

$$
{}^BT_F=\begin{bmatrix}1&0&0&L\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{bmatrix},\qquad
{}^BT_S=\begin{bmatrix}1&0&0&0.30\\0&1&0&0\\0&0&1&0.20\\0&0&0&1\end{bmatrix}
$$

La pose del sensor en W se calcula mediante el producto de las transformaciones W→B y B→S. La rueda virtual delantera está orientada un ángulo δ respecto a F.

## Deducción

La restricción de no deslizamiento lateral en B y la velocidad longitudinal son:

$$-\dot x\sin\theta+\dot y\cos\theta=0,\qquad v=\dot x\cos\theta+\dot y\sin\theta.$$

Resolviendo: $\dot x=v\cos\theta$, $\dot y=v\sin\theta$.

La posición del eje delantero es $(x+L\cos\theta,y+L\sin\theta)$. Al derivar y proyectar en B se obtiene la velocidad $(v,L\dot\theta)$. La componente perpendicular a la rueda orientada δ debe anularse:

$$-v\sin\delta+L\dot\theta\cos\delta=0.$$

Como la dirección está limitada a ±30°, se puede dividir por el coseno:

$$\dot\theta=\frac vL\tan\delta,\qquad\dot\delta=\nu.$$

La curvatura para v distinto de cero es $\kappa=\tan\delta/L$. El radio firmado es $R=L/\tan\delta$ en curva y el mínimo absoluto es $0.60/\tan30^\circ=1.03923$ m (en el centro del eje trasero).

Para una curva, la dirección de las ruedas reales se obtiene con $\tan\delta_I=L/(R-b/2)$ y $\tan\delta_D=L/(R+b/2)$, usando la rama próxima a cero; en recta ambas valen cero. La velocidad virtual trasera cumple $v=r\dot\phi$; las dos ruedas traseras reales pueden tener velocidades distintas en curva.

## Comprobaciones para realizar

- [ ] Volver a deducir las restricciones y comprobar los signos mediante un giro izquierdo y uno derecho.
- [ ] Calcular el radio mínimo y los ángulos individuales de ambas ruedas para R=1.20 m.
- [ ] Comprobar las transformaciones para una pose no nula y registrar el cálculo propio en este documento.
- [ ] Registrar las correcciones o ejemplos propios en un commit auténtico.

Referencias: R. Siegwart et al., *Introduction to Autonomous Mobile Robots*, 2.ª ed., 2011; R. Rajamani, *Vehicle Dynamics and Control*, 2.ª ed., 2012. Informe de avance, secciones 2–3.
