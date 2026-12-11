"""Figuras de las unidades 4, 5 y 6.

4.1 Nubes de puntos con distintas correlaciones (sección 4.2.4): src/img/unidad4/correlaciones.svg
5.1 Cota de Chebyshev frente a probabilidades exactas (sección 5.1.2): src/img/unidad5/chebyshev.svg
5.3 Trayectorias de la ley fuerte (laboratorio 5.3.5): src/img/unidad5/ley-grandes-numeros.svg
5.4 Teorema del límite central (laboratorio 5.4.5): src/img/unidad5/tlc-exponencial.svg
6.2 Transformada inversa (sección 6.2.1): src/img/unidad6/transformada-inversa.svg
6.3 Aceptación y rechazo (sección 6.2.2): src/img/unidad6/aceptacion-rechazo.svg

Todas las simulaciones usan la semilla 42, la del laboratorio de la sección 5.3.5.
"""

import numpy as np
from scipy import stats

from estilo import AMARILLO, AQUA, AZUL, NARANJA, SEMILLA, TEXTO, TEXTO_2, guardar, plt

# --- Figura 4.1 --------------------------------------------------------------
rng = np.random.default_rng(SEMILLA)
fig, ejes = plt.subplots(1, 5, figsize=(11.0, 2.6), sharey=True)
n = 200
for ax, rho in zip(ejes[:4], [-0.9, 0.0, 0.5, 0.9]):
    datos = rng.multivariate_normal([0, 0], [[1, rho], [rho, 1]], size=n)
    ax.scatter(datos[:, 0], datos[:, 1], s=8, color=AZUL, alpha=0.8)
    ax.set_title(f"ρ = {rho:g}".replace("-", "−"), color=TEXTO)
x = rng.uniform(-2, 2, n)
y = x**2 - 4 / 3 + rng.normal(0, 0.3, n)
ejes[4].scatter(x, y, s=8, color=NARANJA, alpha=0.8)
ejes[4].set_title("Y = X² + ruido: ρ = 0", color=TEXTO)
for ax in ejes:
    ax.set_xlim(-3.3, 3.3)
    ax.set_ylim(-3.3, 3.3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
fig.subplots_adjust(wspace=0.08)
guardar(fig, 4, "correlaciones")

# --- Figura 5.1 --------------------------------------------------------------
k = np.linspace(1, 5, 300)
fig, ax = plt.subplots(figsize=(6.8, 4.0))
ax.plot(k, 1 / k**2, color=TEXTO, lw=2, ls=(0, (5, 3)), label="cota de Chebyshev 1/k²")
ax.plot(k, 2 * stats.norm.sf(k), color=AZUL, lw=2, label="normal")
# Exponencial de media 1: |X − 1| ≥ k  ⇔  X ≥ 1 + k (para k ≥ 1)
ax.plot(k, np.exp(-(1 + k)), color=NARANJA, lw=2, label="exponencial")
# Uniforme: sigma = 1/sqrt(12) del ancho; |X − mu| ≥ k sigma es imposible si k > sqrt(3)
ax.plot(k, np.clip(1 - k / np.sqrt(3), 0, None), color=AQUA, lw=2, label="uniforme")
for kk in (2, 3):
    ax.scatter([kk], [1 / kk**2], s=40, color=TEXTO, zorder=4)
    ax.annotate(f"k = {kk}: cota {1 / kk**2:.3f}", xy=(kk, 1 / kk**2),
                xytext=(kk + 0.25, 1 / kk**2 + 0.12), fontsize=9.5, color=TEXTO,
                arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
ax.set_xlabel("k")
ax.set_ylabel("P(|X − μ| ≥ kσ)")
ax.set_ylim(0, 1.02)
ax.yaxis.grid(True)
ax.set_axisbelow(True)
ax.legend(fontsize=9.5)
guardar(fig, 5, "chebyshev")

# --- Figura 5.3 (misma simulación que el laboratorio 5.3.5) -----------------
np.random.seed(42)
mu, n_ensayos = 2.0, 10_000
fig, ax = plt.subplots(figsize=(7.4, 3.9))
colores = [AZUL, NARANJA, AQUA, AMARILLO, "#ee7fac"]
for tray in range(5):
    muestras = np.random.exponential(scale=mu, size=n_ensayos)
    medias = np.cumsum(muestras) / np.arange(1, n_ensayos + 1)
    ax.plot(np.arange(1, n_ensayos + 1), medias, color=colores[tray], lw=1.3, alpha=0.9)
ax.axhline(mu, color=TEXTO, lw=1.4, ls=(0, (5, 3)))
ax.text(9000, mu + 0.2, "μ = 2", fontsize=10, color=TEXTO, ha="right")
ax.set_xscale("log")
ax.set_xlim(1, n_ensayos)
ax.set_ylim(0, 5)
ax.set_xlabel("Número de observaciones n (escala logarítmica)")
ax.set_ylabel("Media muestral X̄ₙ")
guardar(fig, 5, "ley-grandes-numeros")

# --- Figura 5.4 (como el laboratorio 5.4.5, con semilla) ---------------------
np.random.seed(42)
tamanios = [1, 2, 5, 30, 100]
fig, ejes = plt.subplots(1, 5, figsize=(11.0, 2.9), sharey=True)
malla = np.linspace(-4, 4, 200)
for ax, n in zip(ejes, tamanios):
    muestras = np.random.exponential(scale=1.0, size=(50_000, n))
    z = (muestras.mean(axis=1) - 1.0) / (1.0 / np.sqrt(n))
    ax.hist(z, bins=60, range=(-4, 4), density=True, color=AZUL, edgecolor="white", linewidth=0.4)
    ax.plot(malla, stats.norm.pdf(malla), color=NARANJA, lw=2)
    ax.set_title(f"n = {n}", color=TEXTO)
    ax.set_xlim(-4, 4)
    ax.set_xlabel("Zₙ")
ejes[0].set_ylabel("Densidad")
fig.subplots_adjust(wspace=0.08)
guardar(fig, 5, "tlc-exponencial")

# --- Figura 6.2: transformada inversa ----------------------------------------
lam = 1.0
x = np.linspace(0, 5, 400)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.7))
a1.plot(x, 1 - np.exp(-lam * x), color=AZUL, lw=2)
for u in (0.2, 0.5, 0.85):
    xv = -np.log(1 - u) / lam
    a1.annotate("", xy=(xv, u), xytext=(0, u),
                arrowprops=dict(arrowstyle="-|>", color=NARANJA, lw=1.2, shrinkA=0, shrinkB=0))
    a1.annotate("", xy=(xv, 0), xytext=(xv, u),
                arrowprops=dict(arrowstyle="-|>", color=NARANJA, lw=1.2, shrinkA=0, shrinkB=0))
    a1.text(-0.1, u, f"u = {u}", ha="right", va="center", fontsize=9.5, color=TEXTO)
    a1.text(xv, -0.07, f"{xv:.2f}", ha="center", va="top", fontsize=9, color=TEXTO)
a1.set_xlim(0, 5)
a1.set_ylim(0, 1.05)
a1.set_yticks([])
a1.set_xticks([])
a1.set_xlabel("x = F⁻¹(u) = −ln(1 − u)", labelpad=22)
a1.set_title("F(x) = 1 − e⁻ˣ", color=TEXTO)
rng = np.random.default_rng(SEMILLA)
muestra = -np.log(1 - rng.uniform(size=5000)) / lam
a2.hist(muestra, bins=50, range=(0, 6), density=True, color=AZUL, edgecolor="white", linewidth=0.5)
a2.plot(np.linspace(0, 6, 300), stats.expon.pdf(np.linspace(0, 6, 300)), color=NARANJA, lw=2)
a2.set_xlabel("x")
a2.set_ylabel("Densidad")
a2.set_title("5000 valores generados y la densidad Exp(1)", color=TEXTO)
fig.subplots_adjust(wspace=0.3)
guardar(fig, 6, "transformada-inversa")

# --- Figura 6.3: aceptación y rechazo ----------------------------------------
f = stats.beta(2, 5)
c = f.pdf(0.2)  # máximo de la densidad Beta(2, 5); propuesta g = U(0, 1)
rng = np.random.default_rng(SEMILLA)
m = 2000
y = rng.uniform(size=m)
alturas = rng.uniform(size=m) * c
acepta = alturas <= f.pdf(y)
fig, ax = plt.subplots(figsize=(7.0, 4.0))
ax.scatter(y[~acepta], alturas[~acepta], s=6, color="#c9c9c9", label="rechazados")
ax.scatter(y[acepta], alturas[acepta], s=6, color=AZUL, label="aceptados")
xs = np.linspace(0, 1, 300)
ax.plot(xs, f.pdf(xs), color=NARANJA, lw=2.2, label="f(x): Beta(2, 5)")
ax.axhline(c, color=TEXTO, lw=1.4, ls=(0, (5, 3)), label=f"c·g(x) = {c:.3f}")
ax.set_xlim(0, 1)
ax.set_ylim(0, c * 1.12)
ax.set_xlabel("Candidato Y ~ U(0, 1)")
ax.set_ylabel("U · c · g(Y)")
ax.set_title(f"Aceptados: {acepta.mean():.3f} de los candidatos (teórico 1/c = {1 / c:.3f})",
             color=TEXTO)
ax.legend(loc="upper right", fontsize=9.5, markerscale=2.5, frameon=True, facecolor="white",
          edgecolor="none", framealpha=0.95)
guardar(fig, 6, "aceptacion-rechazo")
print(f"c = {c:.4f}, 1/c = {1 / c:.4f}, aceptación simulada = {acepta.mean():.4f}")
