"""Figuras de la unidad 1.

1.1 Operaciones con eventos (sección 1.2.2): src/img/unidad1/operaciones-eventos.svg
1.2 Problema del encuentro (ejemplo 1.32): src/img/unidad1/problema-encuentro.svg
1.3 Aguja de Buffon (teorema 1.33): src/img/unidad1/aguja-buffon.svg
1.4 Paradoja de Bertrand (sección 1.4.4): src/img/unidad1/paradoja-bertrand.svg
"""

import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle, Wedge

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

RELLENO = "#9dc8f7"

# --- Figura 1.1: operaciones con eventos ------------------------------------
fig, ejes = plt.subplots(2, 3, figsize=(9.0, 5.4))
xx, yy = np.meshgrid(np.linspace(-1.6, 1.6, 500), np.linspace(-1.15, 1.15, 400))
centro_a, centro_b, r = (-0.42, 0), (0.42, 0), 0.72
en_a = (xx - centro_a[0]) ** 2 + (yy - centro_a[1]) ** 2 <= r**2
en_b = (xx - centro_b[0]) ** 2 + (yy - centro_b[1]) ** 2 <= r**2
casos = [
    ("A ∪ B", en_a | en_b, False),
    ("A ∩ B", en_a & en_b, False),
    ("Aᶜ", ~en_a, False),
    ("A ∖ B = A ∩ Bᶜ", en_a & ~en_b, False),
    ("A Δ B", en_a ^ en_b, False),
    ("A ∩ B = ∅ (disjuntos)", None, True),
]
for ax, (titulo, region, disjuntos) in zip(ejes.ravel(), casos):
    if disjuntos:
        ca, cb, rr = (-0.75, 0), (0.75, 0), 0.55
    else:
        ca, cb, rr = centro_a, centro_b, r
        dentro = (np.abs(xx) <= 1.5) & (np.abs(yy) <= 1.05)
        ax.contourf(xx, yy, (region & dentro).astype(float), levels=[0.5, 1.5], colors=[RELLENO])
    ax.add_patch(Rectangle((-1.5, -1.05), 3.0, 2.1, fill=False, edgecolor=TEXTO_2, lw=1.2))
    for c, nombre, dx in [(ca, "A", -1), (cb, "B", 1)]:
        ax.add_patch(Circle(c, rr, fill=False, edgecolor=TEXTO, lw=1.4))
        ax.text(c[0] + dx * rr * 0.55, rr * 0.95, nombre, ha="center", va="bottom", fontsize=11,
                color=TEXTO, fontweight="bold")
    ax.text(1.42, -0.98, "Ω", ha="right", va="bottom", fontsize=10, color=TEXTO_2)
    ax.set_title(titulo, color=TEXTO, fontsize=11)
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.axis("off")
fig.subplots_adjust(wspace=0.05, hspace=0.25)
guardar(fig, 1, "operaciones-eventos")

# --- Figura 1.2: problema del encuentro --------------------------------------
fig, ax = plt.subplots(figsize=(4.8, 4.6))
banda = Polygon([(0, 0), (15, 0), (60, 45), (60, 60), (45, 60), (0, 15)], closed=True,
                facecolor=RELLENO, edgecolor=AZUL, lw=1.6)
ax.add_patch(Rectangle((0, 0), 60, 60, fill=False, edgecolor=TEXTO, lw=1.2))
ax.add_patch(banda)
ax.plot([0, 60], [0, 60], color=TEXTO_2, lw=0.8, ls=":")
ax.text(30, 30, "|x − y| ≤ 15\nÁrea = 1 575", ha="center", va="center", fontsize=10,
        color=TEXTO, rotation=45)
ax.text(13, 47, "y − x > 15", ha="center", va="center", fontsize=9.5, color=TEXTO_2)
ax.text(47, 13, "x − y > 15", ha="center", va="center", fontsize=9.5, color=TEXTO_2)
ax.set_xlim(0, 60)
ax.set_ylim(0, 60)
ax.set_xticks([0, 15, 30, 45, 60])
ax.set_yticks([0, 15, 30, 45, 60])
ax.set_xlabel("Llegada de la primera persona, x (min)")
ax.set_ylabel("Llegada de la segunda, y (min)")
ax.set_aspect("equal")
ax.set_title("P(A) = 1 575 / 3 600 = 7/16", color=TEXTO)
guardar(fig, 1, "problema-encuentro")

# --- Figura 1.3: aguja de Buffon --------------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.2, 3.8), gridspec_kw={"width_ratios": [1, 1.25]})
D, L = 2.0, 1.4
for yl in (0, D, 2 * D):
    a1.axhline(yl, color=TEXTO_2, lw=1.2)
cx, cy, th = 1.6, 0.55, np.radians(40)
dx, dy = (L / 2) * np.cos(th), (L / 2) * np.sin(th)
a1.plot([cx - dx, cx + dx], [cy - dy, cy + dy], color=NARANJA, lw=3, solid_capstyle="round")
a1.scatter([cx], [cy], s=18, color=TEXTO, zorder=4)
a1.annotate("", xy=(cx, 0), xytext=(cx, cy), arrowprops=dict(arrowstyle="<->", color=AZUL, lw=1.3))
a1.text(cx + 0.08, cy / 2, "x", color=AZUL, fontsize=11, va="center")
a1.plot([cx, cx + 0.5], [cy, cy], color=TEXTO_2, lw=0.8, ls=":")
ang = np.linspace(0, th, 30)
a1.plot(cx + 0.35 * np.cos(ang), cy + 0.35 * np.sin(ang), color=TEXTO, lw=1)
a1.text(cx + 0.42, cy + 0.12, "θ", fontsize=11, color=TEXTO)
a1.annotate("", xy=(0.35, 0), xytext=(0.35, D), arrowprops=dict(arrowstyle="<->", color=TEXTO_2, lw=1))
a1.text(0.42, D / 2, "D", fontsize=11, color=TEXTO_2, va="center")
cx2, cy2, th2 = 3.4, 2.25, np.radians(70)
dx2, dy2 = (L / 2) * np.cos(th2), (L / 2) * np.sin(th2)
a1.plot([cx2 - dx2, cx2 + dx2], [cy2 - dy2, cy2 + dy2], color=NARANJA, lw=3, solid_capstyle="round")
a1.text(cx2 + 0.25, cy2 + 0.55, "cruza", fontsize=9.5, color=TEXTO)
a1.text(cx + 0.55, cy - 0.38, "no cruza", fontsize=9.5, color=TEXTO)
a1.set_xlim(0, 4.6)
a1.set_ylim(-0.5, 2 * D + 0.3)
a1.set_aspect("equal")
a1.axis("off")
a1.set_title("Aguja de longitud L ≤ D", color=TEXTO)

theta = np.linspace(0, np.pi / 2, 200)
a2.add_patch(Rectangle((0, 0), np.pi / 2, D / 2, fill=False, edgecolor=TEXTO, lw=1.2))
a2.fill_between(theta, 0, (L / 2) * np.sin(theta), color=RELLENO, lw=0)
a2.plot(theta, (L / 2) * np.sin(theta), color=AZUL, lw=2)
a2.text(1.05, 0.25, "cruce:\nx ≤ (L/2) sen θ\nárea = L/2", ha="center", fontsize=9.5, color=TEXTO)
a2.set_xticks([0, np.pi / 4, np.pi / 2], ["0", "π/4", "π/2"])
a2.set_yticks([0, L / 2, D / 2], ["0", "L/2", "D/2"])
a2.set_xlabel("θ")
a2.set_ylabel("x")
a2.set_xlim(0, np.pi / 2 * 1.02)
a2.set_ylim(0, D / 2 * 1.06)
a2.set_title("Espacio muestral (área πD/4)", color=TEXTO)
fig.subplots_adjust(wspace=0.15)
guardar(fig, 1, "aguja-buffon")

# --- Figura 1.4: paradoja de Bertrand ---------------------------------------
fig, ejes = plt.subplots(1, 3, figsize=(9.6, 3.6))
R = 1.0
tri = [(R * np.cos(a), R * np.sin(a)) for a in np.radians([90, 210, 330])]
for ax in ejes:
    ax.add_patch(Circle((0, 0), R, fill=False, edgecolor=TEXTO, lw=1.4))
    ax.add_patch(Polygon(tri, closed=True, fill=False, edgecolor=TEXTO_2, lw=1, ls=(0, (3, 2))))
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.3, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")
# Método 1: extremo fijo A arriba; B en el arco opuesto de 120°.
a1, a2, a3 = ejes
a1.add_patch(Wedge((0, 0), R, 210, 330, width=0.09, facecolor=NARANJA, edgecolor="none"))
for ang in (240, 270, 300):
    b = (R * np.cos(np.radians(ang)), R * np.sin(np.radians(ang)))
    a1.plot([0, b[0]], [R, b[1]], color=AZUL, lw=1.3)
a1.scatter([0], [R], s=30, color=TEXTO, zorder=5)
a1.text(0, R + 0.08, "A", ha="center", va="bottom", fontsize=10, color=TEXTO)
a1.set_title("1. Extremos al azar: 1/3", color=TEXTO)
a1.text(0, -1.28, "B en el arco de 120°", ha="center", fontsize=9, color=TEXTO_2)
# Método 2: radio; punto medio en la mitad interior del radio.
a2.plot([0, 0], [0, -R], color=TEXTO_2, lw=1)
a2.plot([0, 0], [0, -R / 2], color=NARANJA, lw=4)
for d in (-0.15, -0.3, -0.45):
    h = np.sqrt(R**2 - d**2)
    a2.plot([-h, h], [d, d], color=AZUL, lw=1.3)
a2.set_title("2. Radio al azar: 1/2", color=TEXTO)
a2.text(0, -1.28, "punto medio a distancia < R/2", ha="center", fontsize=9, color=TEXTO_2)
# Método 3: punto medio uniforme en el disco; disco interior de radio R/2.
a3.add_patch(Circle((0, 0), R / 2, facecolor=RELLENO, edgecolor=AZUL, lw=1.2))
for (mx, my) in [(0.2, 0.15), (-0.25, -0.1), (0.05, -0.3)]:
    d = np.hypot(mx, my)
    ux, uy = -my / d, mx / d
    h = np.sqrt(R**2 - d**2)
    a3.plot([mx - h * ux, mx + h * ux], [my - h * uy, my + h * uy], color=AZUL, lw=1.3)
    a3.scatter([mx], [my], s=14, color=TEXTO, zorder=5)
a3.set_title("3. Punto medio al azar: 1/4", color=TEXTO)
a3.text(0, -1.28, "punto medio en el disco de radio R/2", ha="center", fontsize=9, color=TEXTO_2)
fig.subplots_adjust(wspace=0.08)
guardar(fig, 1, "paradoja-bertrand")
