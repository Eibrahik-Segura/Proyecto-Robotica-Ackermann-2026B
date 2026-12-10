# Espacio de estados, equilibrios y linealización — Hito 1

Responsable de revisión y desarrollo: Eibrahik Segura. Los controladores se diseñarán en el segundo hito.

## Estados y entradas

$$X=[x,y,\theta,\delta]^T,\quad U=[v,\nu]^T$$

El punto de referencia es el centro del eje trasero. L=0.60 m. El estado tiene orden n=4 y la entrada dimensión m=2; δ es un estado porque su velocidad de cambio ν es una entrada independiente.

$$f(X,U)=\begin{bmatrix}v\cos\theta\\v\sin\theta\\(v/L)\tan\delta\\\nu\end{bmatrix}$$

## Equilibrios

Las primeras dos componentes son simultáneamente nulas solo cuando v=0, pues $\cos^2\theta+\sin^2\theta=1$. La cuarta requiere ν=0. Así, toda pose y dirección admisible es equilibrio para $U^*=(0,0)^T$.

## Jacobianos

$$A=\frac{\partial f}{\partial X}=\begin{bmatrix}0&0&-v\sin\theta&0\\0&0&v\cos\theta&0\\0&0&0&(v/L)\sec^2\delta\\0&0&0&0\end{bmatrix}$$

$$B=\frac{\partial f}{\partial U}=\begin{bmatrix}\cos\theta&0\\\sin\theta&0\\\tan\delta/L&0\\0&1\end{bmatrix}$$

En reposo, A*=0 para cualquier equilibrio. En el origen:

$$A_0=0_{4\times4},\qquad B_0=\begin{bmatrix}1&0\\0&0\\0&0\\0&1\end{bmatrix}$$

$$\mathcal C=[B_0\quad A_0B_0\quad A_0^2B_0\quad A_0^3B_0],\quad\operatorname{rank}(\mathcal C)=2<4.$$

La linealización en reposo no es controlable; pierde las direcciones instantáneas de desplazamiento lateral y guiñada en el origen. La maniobra no lineal requiere avance y dirección. Los cuatro autovalores de A son cero; no existe convergencia asintótica hacia una pose particular bajo entrada nula. Para seguimiento se analizarán errores alrededor de movimiento a velocidad positiva.

## Control futuro

Pure Pursuit y Stanley se compararán con idénticas referencias, planta dinámica y restricciones. Se prevén circuitos oval y de curvas enlazadas, velocidades 0.20, 0.30 y 0.50 m/s, variaciones paramétricas ±20 % y perturbaciones. Las metas de error lateral RMS ≤0.08 m y máximo ≤0.15 m son objetivos de diseño, no resultados alcanzados. Los parámetros dinámicos de partida del informe son M=12 kg, I_z=1.025 kg·m² y a=0.30 m; son estimaciones de diseño.

## Verificación propia

- [ ] Deducir ambos jacobianos y verificar unidades y signos.
- [ ] Ejecutar `python Control/Comprobar_linealizacion.py`, que contrasta los jacobianos mediante diferencias finitas y calcula el rango.
- [ ] Explicar la pérdida de rango y agregar un ejemplo de maniobra no lineal.
- [ ] Registrar las correcciones o cálculos propios en un commit real.

Registro de revisión: pendiente.
