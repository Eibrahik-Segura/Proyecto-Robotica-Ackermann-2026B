import csv
import math
from pathlib import Path

archivo = Path(__file__).resolve().parents[1] / "Resultados" / "Series_temporales.csv"
L = 0.60
casos = {
    "Reposo": (0.0, 0.0, 0.0, 3.0),
    "Recta": (0.30, 0.0, 0.0, 4.0),
    "Curva izquierda": (0.30, math.atan(L / 1.20), 0.0, 4.0),
    "Curva derecha": (0.30, -math.atan(L / 1.20), 0.0, 4.0),
    "Dirección en reposo": (0.0, 0.0, 0.20, 2.0),
}
maximos = {c: [0.0, 0.0, 0.0] for c in casos}
tiempos = {c: [] for c in casos}
with archivo.open(encoding="utf-8", newline="") as f:
    for fila in csv.DictReader(f):
        c = fila["caso"]
        v, d0, nu, T = casos[c]
        t = float(fila["t_s"])
        assert abs(float(fila["v_m_s"]) - v) < 1e-10
        assert abs(float(fila["nu_rad_s"]) - nu) < 1e-10
        w = v * math.tan(d0) / L
        if abs(w) < 1e-12:
            x, y = v * t, 0.0
        else:
            x, y = v / w * math.sin(w * t), v / w * (1 - math.cos(w * t))
        errores = [math.hypot(float(fila["x_m"]) - x, float(fila["y_m"]) - y),
                   abs(float(fila["theta_rad"]) - w * t),
                   abs(float(fila["delta_rad"]) - (d0 + nu * t))]
        maximos[c] = [max(m, err) for m, err in zip(maximos[c], errores)]
        tiempos[c].append(t)
for c, m in maximos.items():
    T = casos[c][3]
    ts = tiempos[c]
    assert len(ts) == round(T / 0.01) + 1
    assert abs(ts[0]) < 1e-10 and abs(ts[-1] - T) < 1e-10
    assert all(abs(b - a - 0.01) < 1e-10 for a, b in zip(ts, ts[1:]))
    assert max(m) < 1e-8, (c, m)
    print(f"{c}: posición={m[0]:.3e} m, orientación={m[1]:.3e} rad, dirección={m[2]:.3e} rad")
print("Cinco ensayos verificados independientemente.")
