# Maqueta de la ventana del software de recepción del RS-TP-001
# Solo sirve para mostrar en el procedimiento cómo se vería la ventana.
# Los datos son simulados, el software todavía no existe.
import math
import os
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

CARPETA = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(CARPETA, "fig_ventana_rs.png")

# Frecuencias del laboratorio, de 80 MHz a 1 GHz en pasos del 1 %
frecuencias = []
f = 80.0
while f <= 1000:
    frecuencias.append(f)
    f = f * 1.01

# Pasada simulada, cortada a mitad de camino (la SDR va por 520 MHz)
leidas = [f for f in frecuencias if f <= 520]

# Nivel de cada canal (dBm), con una forma suave inventada
rx1 = []
rx2 = []
for f in leidas:
    rx1.append(-46 + 4 * math.sin(f / 90) + 2 * math.sin(f / 23))
    rx2.append(-47 + 4 * math.sin(f / 90 + 0.4) + 2 * math.sin(f / 23 + 0.3))

# Diferencia corregida del par (dB): patrón guardado y pasada de hoy
patron = []
medida = []
for f in frecuencias:
    patron.append(1.5 * math.sin(f / 60) + 0.8 * math.sin(f / 17))
for i in range(len(leidas)):
    medida.append(patron[i] + 0.4 * math.sin(leidas[i] / 7))

fig = plt.figure(figsize=(10, 5.6))

# Barra de título de la ventana
fig.patches.append(Rectangle((0, 0.94), 1, 0.06, transform=fig.transFigure,
                             facecolor="0.25", edgecolor="none"))
fig.text(0.015, 0.97, "RS-TP-001  Verificación del campo de RS", color="white",
         fontsize=11, va="center")
fig.text(0.985, 0.97, "maqueta con datos simulados", color="0.85", fontsize=9,
         va="center", ha="right")

# Gráfico de arriba, nivel de cada canal
arriba = fig.add_axes([0.07, 0.56, 0.62, 0.33])
arriba.plot(leidas, rx1, color="black", linewidth=1, label="RX1")
arriba.plot(leidas, rx2, color="0.55", linewidth=1, label="RX2")
arriba.axhline(-95, color="black", linestyle=":", linewidth=1, label="Piso (bloque 2)")
arriba.axhline(-15, color="black", linestyle="--", linewidth=1, label="Tope de entrada")
arriba.set_xlim(80, 1000)
arriba.set_ylim(-110, -5)
arriba.set_ylabel("Nivel (dBm)")
arriba.set_title("Nivel de cada canal, MAX HOLD", fontsize=10)
arriba.grid(True, color="0.85")
arriba.legend(fontsize=8, loc="lower right", ncol=2)
arriba.tick_params(labelbottom=False)

# Gráfico de abajo, forma del campo contra el patrón
abajo = fig.add_axes([0.07, 0.11, 0.62, 0.40])
banda_arriba = [p + 1.5 for p in patron]
banda_abajo = [p - 1.5 for p in patron]
abajo.fill_between(frecuencias, banda_abajo, banda_arriba, color="0.88",
                   label="Patrón $\\pm$1,5 dB")
abajo.plot(frecuencias, patron, color="black", linestyle="--", linewidth=1, label="Patrón")
abajo.plot(leidas, medida, color="black", linewidth=1.2, label="Hoy")
abajo.set_xlim(80, 1000)
abajo.set_ylim(-6, 6)
abajo.set_xlabel("Frecuencia (MHz)")
abajo.set_ylabel("Diferencia corregida (dB)")
abajo.set_title("Forma del campo, par vertical", fontsize=10)
abajo.grid(True, color="0.85")
abajo.legend(fontsize=8, loc="lower right", ncol=3)

# Panel de la derecha, selectores y botones dibujados
panel = fig.add_axes([0.73, 0.04, 0.26, 0.87])
panel.set_xlim(0, 1)
panel.set_ylim(0, 1)
panel.axis("off")

selectores = [("Polarización", "Vertical"), ("Par", "Arriba y abajo"),
              ("Conexión", "Cruzada"), ("Ganancia de RX", "30 dB (fija)")]
y = 0.96
for nombre, valor in selectores:
    panel.text(0.02, y, nombre, fontsize=9, va="center")
    panel.add_patch(Rectangle((0.47, y - 0.025), 0.51, 0.05, facecolor="white",
                              edgecolor="0.4"))
    panel.text(0.50, y, valor, fontsize=9, va="center")
    y = y - 0.075

botones = ["Ruido de fondo", "Empezar pasada", "Guardar patrón", "Cargar patrón",
           "Evaluar"]
y = 0.62
for nombre in botones:
    panel.add_patch(Rectangle((0.02, y - 0.03), 0.96, 0.06, facecolor="0.9",
                              edgecolor="0.3"))
    panel.text(0.5, y, nombre, fontsize=9, va="center", ha="center")
    y = y - 0.08

estado = ["Ventana 24 de 46, 512 MHz", "Frecuencias leídas: " + str(len(leidas)) +
          " de " + str(len(frecuencias)), "Mayor diferencia con el patrón: 0,4 dB",
          "Saturación: no", "Resultado: pasada en curso"]
y = 0.19
for linea in estado:
    panel.text(0.02, y, linea, fontsize=8.5, va="center")
    y = y - 0.045

fig.savefig(SALIDA, dpi=200)
print("Listo:", SALIDA)
