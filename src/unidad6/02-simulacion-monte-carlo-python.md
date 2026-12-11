# 6.2 Simulación de Monte Carlo y método de la transformada inversa

## 6.2.1 El método de la transformada inversa

La **simulación estocástica** descansa sobre la capacidad de generar muestras numéricas de cualquier distribución de probabilidad a partir de un generador de números pseudoaleatorios uniformes \\(U \sim \mathcal{U}(0, 1)\\). El método más directo y elegante es el **método de la transformada inversa**.

**Teorema 6.7 (Teorema de la Transformada Inversa).** *Sea \\(F: \mathbb{R} \to [0, 1]\\) una función de distribución acumulada continua y estrictamente creciente en el conjunto \\(\\{x : 0 < F(x) < 1\\}\\), de modo que tiene función inversa ordinaria \\(F^{-1}: (0, 1) \to \mathbb{R}\\) (por ejemplo, la Exponencial). Para una \\(F\\) arbitraria, el mismo resultado vale con la inversa generalizada de la Definición 3.12. Si \\(U \sim \mathcal{U}(0, 1)\\), entonces la variable aleatoria transformada:*

\\[
X = F^{-1}(U)
\\]

*tiene exactamente la función de distribución \\(F\\).*

*Demostración analítica.*  
Calculamos la función de distribución acumulada de la variable \\(X = F^{-1}(U)\\):

\\[
F\_X(x) = \mathbb{P}(X \le x) = \mathbb{P}(F^{-1}(U) \le x).
\\]

Dado que \\(F\\) es monótona estrictamente creciente, aplicar \\(F\\) en ambos lados de la desigualdad preserva la relación de orden:

\\[
\mathbb{P}(F^{-1}(U) \le x) = \mathbb{P}(F(F^{-1}(U)) \le F(x)) = \mathbb{P}(U \le F(x)).
\\]

Como \\(U \sim \mathcal{U}(0, 1)\\), su CDF es \\(\mathbb{P}(U \le u) = u\\) para todo \\(u \in [0, 1]\\). Por tanto:

\\[
\mathbb{P}(U \le F(x)) = F(x).
\\]

Esto demuestra que \\(F\_X(x) = F(x)\\) para todo \\(x \in \mathbb{R}\\). \\(\blacksquare\\)

### Aplicación: Generación de la distribución Exponencial
Para \\(X \sim \text{Exp}(\lambda)\\), su CDF es \\(F(x) = 1 - e^{-\lambda x}\\) para \\(x \ge 0\\).  
Igualando a \\(u \in (0, 1)\\) y despejando \\(x\\):

\\[
1 - e^{-\lambda x} = u \implies e^{-\lambda x} = 1 - u \implies -\lambda x = \ln(1 - u) \implies x = -\frac{1}{\lambda} \ln(1 - u).
\\]

Dado que si \\(U \sim \mathcal{U}(0, 1)\\), entonces \\(1 - U \sim \mathcal{U}(0, 1)\\), el algoritmo de generación es simplemente:

\\[
X = -\frac{1}{\lambda} \ln(U).
\\]

La Figura 6.2 muestra el método con \\(\lambda = 1\\). Cada número uniforme \\(u\\) se lleva horizontalmente hasta la gráfica de \\(F\\) y de ahí al eje, donde se lee \\(x = F^{-1}(u)\\). A la derecha, 5000 valores generados así reproducen la densidad exponencial.

<figure class="figura">
<img src="../img/unidad6/transformada-inversa.svg" alt="Izquierda: la función de distribución 1 menos e a la menos x; flechas desde u = 0.2, 0.5 y 0.85 en el eje vertical hasta la curva y bajan al eje horizontal en 0.22, 0.69 y 1.90. Derecha: histograma de 5000 valores generados, con la densidad exponencial encima." width="760">
<figcaption><strong>Figura 6.2.</strong> Método de la transformada inversa para \(\mathrm{Exp}(1)\): \(x = -\ln(1 - u)\). El histograma usa 5000 uniformes simulados (semilla 42). Generada con <code>graficas/u4_u5_u6.py</code>.</figcaption>
</figure>

---

## 6.2.2 El método de Aceptación y Rechazo (von Neumann)

Cuando la función inversa \\(F^{-1}\\) no tiene forma analítica cerrada (como en la distribución Normal, Gamma o Beta), se utiliza el **método de aceptación y rechazo**.

Sea \\(f(x)\\) la densidad objetivo que deseamos simular, y sea \\(g(x)\\) una densidad propuesta (candidata) fácil de simular, tal que existe una constante \\(c \ge 1\\) con:

\\[
f(x) \le c \cdot g(x), \quad \forall x \in \mathbb{R}.
\\]

**Algoritmo de Aceptación-Rechazo:**
1. Generar una muestra candidata \\(Y \sim g(y)\\).
2. Generar independientemente \\(U \sim \mathcal{U}(0, 1)\\).
3. Si \\(U \le \frac{f(Y)}{c \cdot g(Y)}\\), **aceptar** \\(X = Y\\). En caso contrario, **rechazar** \\(Y\\) y volver al paso 1.

**Teorema 6.8.** *La variable aceptada \\(X\\) tiene exactamente la densidad \\(f(x)\\), y el número de intentos hasta la primera aceptación sigue una distribución geométrica con probabilidad de éxito \\(p = 1/c\\).*

La Figura 6.3 aplica el algoritmo a la densidad \\(\mathrm{Beta}(2, 5)\\), que no tiene inversa explícita, con propuesta uniforme en \\((0, 1)\\) y \\(c = f(0.2) \approx 2.458\\), el máximo de \\(f\\). Cada candidato es un punto \\((Y, U c\,g(Y))\\) del rectángulo, y se aceptan los que caen bajo la gráfica de \\(f\\). La proporción aceptada, 0.411 en esta simulación, se acerca a \\(1/c \approx 0.407\\), como afirma el teorema.

<figure class="figura">
<img src="../img/unidad6/aceptacion-rechazo.svg" alt="Rectángulo de base 0 a 1 y altura 2.458 lleno de 2000 puntos. La densidad Beta(2, 5) es una curva con máximo 2.458 en x = 0.2. Los puntos bajo la curva, en azul, son aceptados; los que quedan arriba, en gris, son rechazados. Se aceptó una proporción de 0.411, frente al valor teórico 0.407." width="640">
<figcaption><strong>Figura 6.3.</strong> Aceptación y rechazo para \(\mathrm{Beta}(2, 5)\) con propuesta \(\mathcal{U}(0, 1)\): 2000 candidatos simulados (semilla 42). Generada con <code>graficas/u4_u5_u6.py</code>.</figcaption>
</figure>

---

## 6.2.3 Integración de Monte Carlo y análisis de error

Deseamos aproximar el valor de una integral definida multidimensional compleja:

\\[
I = \int\_D h(\mathbf{x}) \\, d\mathbf{x}.
\\]

Reescribiendo la integral como el valor esperado de una función respecto a una densidad uniforme \\(f(\mathbf{x}) = \frac{1}{\text{Vol}(D)}\\):

\\[
I = \text{Vol}(D) \int\_D h(\mathbf{x}) \frac{1}{\text{Vol}(D)} \\, d\mathbf{x} = \text{Vol}(D) \cdot \mathbb{E}[h(\mathbf{X})], \quad \text{donde } \mathbf{X} \sim \mathcal{U}(D).
\\]

El **estimador de Monte Carlo** basado en \\(N\\) puntos independientes generados uniformemente en \\(D\\) es:

\\[
\hat{I}\_N = \frac{\text{Vol}(D)}{N} \sum\_{i=1}^N h(\mathbf{X}\_i).
\\]

**Propiedades del estimador de Monte Carlo:**
1. **Insesgamiento:** \\(\mathbb{E}[\hat{I}\_N] = I\\).
2. **Convergencia casi segura:** Por la Ley Fuerte de los Grandes Números, \\(\hat{I}\_N \xrightarrow{\text{c.s.}} I\\).
3. **Error estándar asintótico:** Por el Teorema del Límite Central:

   \\[
   \text{Error} = |\hat{I}\_N - I| \sim \mathcal{O}\left(\frac{\sigma\_h}{\sqrt{N}}\right).
   \\]

> **Ventaja decisiva en alta dimensión:** Mientras que las reglas de cuadratura numéricas tradicionales (como Simpson o Gauss) sufren la *maldición de la dimensionalidad* (el error decae como \\(\mathcal{O}(N^{-k/d})\\), volviéndose inútiles para \\(d \ge 4\\)), **la tasa de convergencia de Monte Carlo \\(\mathcal{O}(N^{-1/2})\\) es completamente independiente de la dimensión \\(d\\)**.

---

## 6.2.4 Implementación en Python: Integración Monte Carlo y Transformada Inversa
```python
import numpy as np
import scipy.stats as stats

def integracion_monte_carlo(funcion, limites, N=1_000_000):
    """Calcula una integral definida en R^d mediante Monte Carlo."""
    # limites: lista de tuplas [(a1, b1), (a2, b2), ...]
    d = len(limites)
    volumen = np.prod([b - a for a, b in limites])
    
    # Genera puntos uniformes en la caja hiperrectangular
    puntos = np.zeros((N, d))
    for i, (a, b) in enumerate(limites):
        puntos[:, i] = np.random.uniform(a, b, size=N)
        
    evaluaciones = funcion(puntos)
    estimacion = volumen * np.mean(evaluaciones)
    error_estandar = volumen * (np.std(evaluaciones) / np.sqrt(N))
    
    return estimacion, error_estandar

# Ejemplo: Integral de Gauss en 3D en la esfera unitaria: \iiint exp(-(x^2+y^2+z^2)) dV
def f_gauss_3d(pts):
    radio_sq = np.sum(pts**2, axis=1)
    # Dentro de la esfera unitaria radio_sq <= 1, fuera vale 0
    return np.where(radio_sq <= 1.0, np.exp(-radio_sq), 0.0)

limites_cubo = [(-1, 1), (-1, 1), (-1, 1)]
I_est, err = integracion_monte_carlo(f_gauss_3d, limites_cubo, N=2_000_000)

print(f"Estimación de Monte Carlo: {I_est:.6f} +/- {1.96*err:.6f} (IC 95%)")
```