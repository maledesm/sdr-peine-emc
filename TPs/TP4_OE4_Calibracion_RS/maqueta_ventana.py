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

# Forma de los dos pares en las dos polarizaciones, menos su patrón (dB).
# Las tres primeras ya se midieron, la cuarta es la de la pasada en curso.
nombres = ["Vertical, arriba y abajo", "Vertical, izquierda y derecha",
           "Horizontal, arriba y abajo", "Horizontal, izquierda y derecha"]
colores = ["tab:blue", "tab:orange", "tab:green", "tab:purple"]
desvios = []
for k in range(4):
    if k < 3:
        hasta = frecuencias
    else:
        hasta = leidas
    curva = []
    for f in hasta:
        curva.append(0.5 * math.sin(f / (45 + 12 * k) + 1.3 * k) + 0.2 * math.sin(f / (19 + 5 * k) + k))
    desvios.append(curva)

# La mayor diferencia con el patrón, para el panel de la derecha
mayor = 0
for curva in desvios:
    for d in curva:
        if abs(d) > mayor:
            mayor = abs(d)
mayor_texto = ("%.1f" % mayor).replace(".", ",")

fig = plt.figure(figsize=(10, 5.6))

# Barra de título de la ventana
fig.patches.append(Rectangle((0, 0.94), 1, 0.06, transform=fig.transFigure,
                             facecolor="0.25", edgecolor="none"))
fig.text(0.015, 0.97, "RS-TP-001  Verificación del campo de RS", color="white",
         fontsize=11, va="center")

# Gráfico de arriba, nivel de cada canal
arriba = fig.add_axes([0.07, 0.56, 0.62, 0.33])
arriba.plot(leidas, rx1, color="black", linewidth=1, label="RX1")
arriba.plot(leidas, rx2, color="0.55", linewidth=1, label="RX2")
arriba.axhline(-95, color="black", linestyle=":", linewidth=1, label="Piso (bloque 2)")
arriba.axhline(-15, color="black", linestyle="--", linewidth=1, label="Tope de entrada")
arriba.set_xlim(80, 1000)
arriba.set_ylim(-110, -5)
arriba.set_ylabel("Nivel (dBm)")
arriba.set_title("Nivel leído de cada canal", fontsize=10)
arriba.grid(True, color="0.85")
arriba.legend(fontsize=8, loc="lower right", ncol=2)
arriba.tick_params(labelbottom=False)

# Gráfico de abajo, forma de los cuatro pares contra su patrón
abajo = fig.add_axes([0.07, 0.11, 0.62, 0.40])
abajo.fill_between([80, 1000], [-1.5, -1.5], [1.5, 1.5], color="0.88",
                   label="Patrón $\\pm$1,5 dB")
abajo.axhline(0, color="black", linestyle="--", linewidth=1, label="Patrón")
for k in range(4):
    if k < 3:
        hasta = frecuencias
    else:
        hasta = leidas
    abajo.plot(hasta, desvios[k], color=colores[k], linewidth=1.2, label=nombres[k])
abajo.set_xlim(80, 1000)
abajo.set_ylim(-6, 6)
abajo.set_xlabel("Frecuencia (MHz)")
abajo.set_ylabel("Diferencia con el patrón (dB)")
abajo.set_title("Forma del campo de los dos pares en las dos polarizaciones", fontsize=10)
abajo.grid(True, color="0.85")
abajo.legend(fontsize=7.5, loc="lower right", ncol=3)

# Panel de la derecha, selectores y botones dibujados
panel = fig.add_axes([0.73, 0.04, 0.26, 0.87])
panel.set_xlim(0, 1)
panel.set_ylim(0, 1)
panel.axis("off")

selectores = [("Polarización", "Horizontal"), ("Par", "Izquierda y derecha"),
              ("Conexión", "Cruzada"), ("Permanencia", "2 s"),
              ("Ganancia de RX", "30 dB (fija)")]
y = 0.96
for nombre, valor in selectores:
    panel.text(0.02, y, nombre, fontsize=9, va="center")
    panel.add_patch(Rectangle((0.44, y - 0.025), 0.54, 0.05, facecolor="white",
                              edgecolor="0.4"))
    panel.text(0.46, y, valor, fontsize=9, va="center")
    y = y - 0.075

botones = ["Ruido de fondo", "Empezar pasada", "Guardar patrón", "Cargar patrón",
           "Evaluar"]
y = 0.58
for nombre in botones:
    panel.add_patch(Rectangle((0.02, y - 0.03), 0.96, 0.06, facecolor="0.9",
                              edgecolor="0.3"))
    panel.text(0.5, y, nombre, fontsize=9, va="center", ha="center")
    y = y - 0.075

estado = ["Ventana 25 de 52, esperando 524,6 MHz", "Frecuencias leídas: " + str(len(leidas)) +
          " de " + str(len(frecuencias)), "Mayor diferencia con el patrón: " + mayor_texto + " dB",
          "Saturación: no", "Resultado: pasada en curso"]
y = 0.19
for linea in estado:
    panel.text(0.02, y, linea, fontsize=8.5, va="center")
    y = y - 0.045

fig.savefig(SALIDA, dpi=200)
print("Listo:", SALIDA)
