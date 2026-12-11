"""Figuras de la unidad 2.

2.2 Rejilla de 1000 personas para el ejemplo 2.18: src/img/unidad2/rejilla-cribado.svg
2.3 Valor predictivo positivo contra prevalencia (sección 2.4.5): src/img/unidad2/vpp-prevalencia.svg
"""

import numpy as np

from estilo import AMARILLO, AQUA, AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

# --- Figura 2.2: frecuencias naturales del ejemplo 2.18 ---------------------
prev, sens, esp = 0.001, 0.99, 0.95
N = 1000
enfermos = round(N * prev)                    # 1
verdaderos = round(enfermos * sens)           # 1
falsos = round((N - enfermos) * (1 - esp))    # 50 (49.95)
columnas, filas = 50, 20
fig, ax = plt.subplots(figsize=(9.2, 4.4))
k = 0
for f in range(filas):
    for c in range(columnas):
        if k < verdaderos:
            color, tam = NARANJA, 44
        elif k < verdaderos + falsos:
            color, tam = AZUL, 30
        else:
            color, tam = "#d9d9d9", 18
        ax.scatter([c], [filas - 1 - f], s=tam, color=color, edgecolor="white", linewidth=0.5)
        k += 1
ax.set_xlim(-1, columnas)
ax.set_ylim(-1.5, filas)
ax.set_aspect("equal")
ax.axis("off")
ax.scatter([], [], s=44, color=NARANJA, label=f"enfermo con prueba positiva: {verdaderos}")
ax.scatter([], [], s=30, color=AZUL, label=f"sano con prueba positiva: {falsos}")
ax.scatter([], [], s=18, color="#d9d9d9", label=f"prueba negativa: {N - verdaderos - falsos}")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.0), ncol=3, fontsize=9.5,
          handletextpad=0.3, columnspacing=1.6)
ax.set_title(f"De {verdaderos + falsos} positivos, solo {verdaderos} está enfermo "
             f"(≈ {100 * verdaderos / (verdaderos + falsos):.0f} %)", color=TEXTO)
guardar(fig, 2, "rejilla-cribado")

# --- Figura 2.3: VPP contra prevalencia --------------------------------------
def calcular_vpp(prevalencia, sensibilidad, especificidad):
    numerador = prevalencia * sensibilidad
    return numerador / (numerador + (1 - prevalencia) * (1 - especificidad))

prevalencias = np.logspace(-4, -0.3, 500)
fig, ax = plt.subplots(figsize=(7.0, 4.2))
for sp, color in zip([0.90, 0.95, 0.99, 0.999], [AZUL, NARANJA, AQUA, AMARILLO]):
    ax.plot(prevalencias, calcular_vpp(prevalencias, 0.99, sp), color=color, lw=2,
            label=f"especificidad {100 * sp:g} %")
v = calcular_vpp(0.001, 0.99, 0.95)
ax.scatter([0.001], [v], s=70, facecolor="white", edgecolor=NARANJA, linewidth=2, zorder=4)
ax.annotate(f"ejemplo 2.18:\nVPP = {100 * v:.2f} %", xy=(0.001, v), xytext=(0.0024, 0.30),
            fontsize=9.5, color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
ax.set_xscale("log")
ax.set_xticks([1e-4, 1e-3, 1e-2, 1e-1, 0.5], ["0.01 %", "0.1 %", "1 %", "10 %", "50 %"])
ax.set_ylim(0, 1.02)
ax.set_xlabel("Prevalencia π₀ (escala logarítmica)")
ax.set_ylabel("Valor predictivo positivo")
ax.yaxis.grid(True)
ax.set_axisbelow(True)
ax.legend(loc="upper left", fontsize=9.5)
guardar(fig, 2, "vpp-prevalencia")
print(f"VPP ejemplo = {v:.5f}; positivos por 1000: {verdaderos} + {falsos}")
