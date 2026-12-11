"""Figuras de la unidad 3.

3.1 Masa y distribución acumulada de Bin(3, 1/2) (sección 3.2.5): src/img/unidad3/masa-acumulada.svg
3.2 Convolución de uniformes (teorema 3.20): src/img/unidad3/convolucion-uniformes.svg
3.3 Familias discretas (sección 3.4): src/img/unidad3/familias-discretas.svg
3.4 Familias continuas (sección 3.5): src/img/unidad3/familias-continuas.svg
"""

import numpy as np
from scipy import stats

from estilo import AMARILLO, AQUA, AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

COLORES = [AZUL, NARANJA, AQUA, AMARILLO]

# --- Figura 3.1: PMF y CDF ---------------------------------------------------
x = np.arange(4)
p = stats.binom.pmf(x, 3, 0.5)
F = np.cumsum(p)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.6))
a1.vlines(x, 0, p, color=AZUL, lw=3)
a1.scatter(x, p, s=40, color=AZUL, zorder=3)
for xi, pi in zip(x, p):
    a1.text(xi, pi + 0.02, f"{int(round(pi * 8))}/8", ha="center", va="bottom", fontsize=10,
            color=TEXTO)
a1.set_xticks(x)
a1.set_xlim(-0.8, 3.8)
a1.set_ylim(0, 0.5)
a1.set_xlabel("x")
a1.set_ylabel("p(x)")
a1.set_title("Función de masa", color=TEXTO)

bordes = [-1.0] + list(x) + [4.0]
valores = [0.0] + list(F)
for i in range(len(valores)):
    a2.hlines(valores[i], bordes[i], bordes[i + 1], color=AZUL, lw=2.4)
for xi, Fi, pi in zip(x, F, p):
    a2.scatter([xi], [Fi], s=40, color=AZUL, zorder=4)
    a2.scatter([xi], [Fi - pi], s=40, facecolor="white", edgecolor=AZUL, linewidth=1.6, zorder=4)
    a2.vlines(xi, Fi - pi, Fi, color=TEXTO_2, lw=0.8, ls=":")
a2.annotate("salto = P(X = 1) = 3/8", xy=(1, 0.32), xytext=(1.35, 0.2), fontsize=9.5, color=TEXTO,
            arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
a2.axhline(0.5, color=NARANJA, lw=1, ls=(0, (4, 3)))
a2.annotate("F(x) ≥ 1/2 desde x = 1:\nla mediana es 1", xy=(1.05, 0.5), xytext=(2.08, 0.6),
            fontsize=9, color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
a2.set_xticks(x)
a2.set_yticks([0, 1 / 8, 0.5, 7 / 8, 1], ["0", "1/8", "1/2", "7/8", "1"])
a2.set_xlim(-0.8, 3.8)
a2.set_ylim(-0.03, 1.08)
a2.set_xlabel("x")
a2.set_ylabel("F(x)")
a2.set_title("Función de distribución acumulada", color=TEXTO)
fig.subplots_adjust(wspace=0.3)
guardar(fig, 3, "masa-acumulada")

# --- Figura 3.2: convolución --------------------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.6))
u0 = 0.7
v = np.linspace(-0.6, 1.8, 400)
fy = ((v >= 0) & (v <= 1)).astype(float)
fx_desp = ((u0 - v >= 0) & (u0 - v <= 1)).astype(float)
a1.fill_between(v, 0, np.minimum(fy, fx_desp), color="#9dc8f7", lw=0, step="mid")
a1.plot(v, fy, color=AZUL, lw=2, label="f_Y(v)")
a1.plot(v, fx_desp * 0.97, color=NARANJA, lw=2, ls=(0, (5, 3)), label=f"f_X({u0} − v)")
a1.text(0.35, 0.45, f"área = {u0}\n= f_U({u0})", ha="center", fontsize=10, color=TEXTO)
a1.set_ylim(0, 1.35)
a1.set_xlabel("v")
a1.set_title(f"El integrando en u = {u0}", color=TEXTO)
a1.legend(loc="upper right", fontsize=9.5)

def irwin_hall(u, n):
    from math import comb, factorial
    s = np.zeros_like(u)
    for k in range(n + 1):
        s += (-1) ** k * comb(n, k) * np.clip(u - k, 0, None) ** (n - 1)
    return np.where((u >= 0) & (u <= n), s / factorial(n - 1), 0.0)

u = np.linspace(-0.2, 4.2, 800)
for n, color in zip([1, 2, 3, 4], COLORES):
    dens = ((u >= 0) & (u <= 1)).astype(float) if n == 1 else irwin_hall(u, n)
    a2.plot(u, dens, color=color, lw=2, label=f"n = {n}")
a2.set_ylim(0, 1.2)
a2.set_xlabel("u")
a2.set_title("Densidad de U₁ + ⋯ + Uₙ, Uᵢ ~ U(0, 1)", color=TEXTO)
a2.legend(fontsize=9.5)
fig.subplots_adjust(wspace=0.25)
guardar(fig, 3, "convolucion-uniformes")

# --- Figura 3.3: familias discretas ------------------------------------------
fig, ejes = plt.subplots(2, 2, figsize=(9.2, 6.0))
paneles = [
    ("Binomial(n = 10, p)", [(f"p = {q}", stats.binom(10, q)) for q in (0.2, 0.5, 0.8)], 11),
    ("Geométrica(p), ensayos hasta el primer éxito",
     [(f"p = {q}", stats.geom(q)) for q in (0.2, 0.5, 0.8)], 21),  # con p = 0.2, P(X > 20) ≈ 1 %
    ("Poisson(λ)", [(f"λ = {lam}", stats.poisson(lam)) for lam in (1, 4, 9)], 18),
    ("Hipergeométrica (N = 20, n = 8, K éxitos)",
     [(f"K = {K}", stats.hypergeom(20, K, 8)) for K in (4, 10, 16)], 9),
]
for ax, (titulo, dists, xmax) in zip(ejes.ravel(), paneles):
    xs = np.arange(0, xmax)
    for j, (nombre, d) in enumerate(dists):
        off = (j - 1) * 0.25
        ax.vlines(xs + off, 0, d.pmf(xs), color=COLORES[j], lw=2.4, label=nombre)
    ax.set_title(titulo, color=TEXTO, fontsize=10.5)
    ax.legend(fontsize=9, frameon=True, facecolor="white", edgecolor="none", framealpha=0.92)
    ax.set_xlabel("x")
for ax in ejes[:, 0]:
    ax.set_ylabel("p(x)")
fig.subplots_adjust(wspace=0.22, hspace=0.42)
guardar(fig, 3, "familias-discretas")

# --- Figura 3.4: familias continuas ------------------------------------------
fig, ejes = plt.subplots(2, 2, figsize=(9.2, 6.0))
x1 = np.linspace(-6, 6, 500)
x2 = np.linspace(0, 6, 500)
x3 = np.linspace(0, 15, 500)
x4 = np.linspace(0.001, 0.999, 500)
paneles = [
    ("Normal(μ, σ²)", x1, [("μ = 0, σ = 1", stats.norm(0, 1)), ("μ = 0, σ = 2", stats.norm(0, 2)),
                            ("μ = 2, σ = 0.7", stats.norm(2, 0.7))], (0, 0.62)),
    ("Exponencial(λ)", x2, [(f"λ = {lam}", stats.expon(scale=1 / lam)) for lam in (0.5, 1, 2)],
     (0, 2.05)),
    ("Gamma(α, β = 1)", x3, [(f"α = {a}", stats.gamma(a)) for a in (1, 2, 4, 8)], (0, 1.02)),
    ("Beta(α, β)", x4, [("α = β = 0.5", stats.beta(0.5, 0.5)), ("α = β = 2", stats.beta(2, 2)),
                         ("α = 2, β = 5", stats.beta(2, 5)), ("α = 5, β = 2", stats.beta(5, 2))],
     (0, 3.0)),
]
for ax, (titulo, xs, dists, ylim) in zip(ejes.ravel(), paneles):
    for j, (nombre, d) in enumerate(dists):
        ax.plot(xs, d.pdf(xs), color=COLORES[j], lw=2, label=nombre)
    ax.set_ylim(*ylim)
    ax.set_title(titulo, color=TEXTO, fontsize=10.5)
    ax.legend(fontsize=9, frameon=True, facecolor="white", edgecolor="none", framealpha=0.92)
    ax.set_xlabel("x")
for ax in ejes[:, 0]:
    ax.set_ylabel("f(x)")
fig.subplots_adjust(wspace=0.22, hspace=0.42)
# La Beta(0.5, 0.5) crece sin cota cerca de 0 y de 1; el pie de la Figura 3.4 avisa que el panel la corta.
guardar(fig, 3, "familias-continuas")
