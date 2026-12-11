# 2.4 Teorema de Bayes, pruebas diagnósticas y falacias condicionales

## 2.4.1 Enunciado y demostración del Teorema de Bayes

Publicado póstumamente en 1763 por Thomas Bayes y reformulado independientemente por Pierre-Simon Laplace en 1774, el **Teorema de Bayes** es la piedra angular del razonamiento condicional inverso: permite actualizar la probabilidad asignada a una hipótesis inicial (*a priori*) a la luz de una nueva evidencia observada (*a posteriori*).

**Teorema 2.17 (Teorema de Bayes).** *Sea \\(\\{B\_1, B\_2, \dots, B\_k\\}\\) una partición del espacio muestral \\(\Omega\\) con \\(\mathbb{P}(B\_i) > 0\\) para todo \\(i = 1, \dots, k\\). Sea \\(A \in \mathcal{F}\\) un evento con \\(\mathbb{P}(A) > 0\\). Entonces, para cualquier \\(j \in \\{1, \dots, k\\}\\):*

\\[
\mathbb{P}(B\_j \mid A) = \frac{\mathbb{P}(B\_j \cap A)}{\mathbb{P}(A)} = \frac{\mathbb{P}(B\_j) \mathbb{P}(A \mid B\_j)}{\sum\_{i=1}^k \mathbb{P}(B\_i) \mathbb{P}(A \mid B\_i)}.
\\]

*Demostración.*
Por la definición de probabilidad condicional:

\\[
\mathbb{P}(B\_j \mid A) = \frac{\mathbb{P}(B\_j \cap A)}{\mathbb{P}(A)}.
\\]

Por la regla de la multiplicación en el numerador:

\\[
\mathbb{P}(B\_j \cap A) = \mathbb{P}(B\_j) \mathbb{P}(A \mid B\_j).
\\]

Sustituyendo en el denominador la descomposición del Teorema de la Probabilidad Total (Teorema 2.13):

\\[
\mathbb{P}(A) = \sum\_{i=1}^k \mathbb{P}(B\_i) \mathbb{P}(A \mid B\_i).
\\]

Dividiendo ambas expresiones se obtiene la fórmula de Bayes. \\(\blacksquare\\)

### Terminología bayesiana fundamental
- \\(\mathbb{P}(B\_j)\\): **Probabilidad a priori (prior)** de la hipótesis \\(B\_j\\) antes de observar la evidencia \\(A\\).
- \\(\mathbb{P}(A \mid B\_j)\\): **Verosimilitud (likelihood)** de observar la evidencia \\(A\\) si la hipótesis \\(B\_j\\) fuera cierta.
- \\(\mathbb{P}(A) = \sum\_{i=1}^k \mathbb{P}(B\_i) \mathbb{P}(A \mid B\_i)\\): **Probabilidad marginal de la evidencia** (constante de normalización).
- \\(\mathbb{P}(B\_j \mid A)\\): **Probabilidad a posteriori (posterior)** de la hipótesis \\(B\_j\\) dada la evidencia observada \\(A\\).

---

## 2.4.2 Forma de Momios (Odds) y Razón de Verosimilitud

Para dos hipótesis rivales \\(H\_0\\) y \\(H\_1\\), definiendo los momios a priori como \\(\text{Odds}(H\_1) = \frac{\mathbb{P}(H\_1)}{\mathbb{P}(H\_0)}\\), el Teorema de Bayes se expresa de forma compacta:

\\[
\frac{\mathbb{P}(H\_1 \mid A)}{\mathbb{P}(H\_0 \mid A)} = \frac{\mathbb{P}(H\_1)}{\mathbb{P}(H\_0)} \times \frac{\mathbb{P}(A \mid H\_1)}{\mathbb{P}(A \mid H\_0)}.
\\]

\\[
\text{Odds a posteriori} = \text{Odds a priori} \times \text{Razón de Verosimilitudes (Bayes Factor)}.
\\]

---

## 2.4.3 Aplicación crítica: Pruebas diagnósticas y epidemiología

Consideremos una prueba clínica para detectar una enfermedad \\(E\\).
- \\(E\\): El paciente padece la enfermedad (prevalencia poblacional \\(\mathbb{P}(E) = \pi\_0\\)).
- \\(E^c\\): El paciente está sano (\\(\mathbb{P}(E^c) = 1 - \pi\_0\\)).
- \\(T^+\\): La prueba diagnóstica resulta **positiva**.
- \\(T^-\\): La prueba diagnóstica resulta **negativa**.

### Parámetros intrínsecos de la prueba diagnóstica
1. **Sensibilidad (\\(S\_e\\)):** Probabilidad de que la prueba sea positiva si el paciente está enfermo:

   \\[
   S\_e = \mathbb{P}(T^+ \mid E).
   \\]

   (La tasa de falsos negativos es \\(\mathbb{P}(T^- \mid E) = 1 - S\_e\\)).
2. **Especificidad (\\(S\_p\\)):** Probabilidad de que la prueba sea negativa si el paciente está sano:

   \\[
   S\_p = \mathbb{P}(T^- \mid E^c).
   \\]

   (La tasa de falsos positivos es \\(\mathbb{P}(T^+ \mid E^c) = 1 - S\_p\\)).

### Valores predictivos (Inferencia a posteriori)
- **Valor Predictivo Positivo (VPP):** Probabilidad de estar realmente enfermo dado un resultado positivo en la prueba:

  \\[
  \text{VPP} = \mathbb{P}(E \mid T^+) = \frac{\mathbb{P}(E)\mathbb{P}(T^+ \mid E)}{\mathbb{P}(E)\mathbb{P}(T^+ \mid E) + \mathbb{P}(E^c)\mathbb{P}(T^+ \mid E^c)} = \frac{\pi\_0 \cdot S\_e}{\pi\_0 \cdot S\_e + (1 - \pi\_0)(1 - S\_p)}.
  \\]

- **Valor Predictivo Negativo (VPN):** Probabilidad de estar sano dado un resultado negativo:

  \\[
  \text{VPN} = \mathbb{P}(E^c \mid T^-) = \frac{(1 - \pi\_0) S\_p}{(1 - \pi\_0) S\_p + \pi\_0 (1 - S\_e)}.
  \\]

---

## 2.4.4 Falacias bayesianas y la paradoja del falso positivo

### 1. La paradoja del falso positivo (Olvido de la tasa base / Base Rate Fallacy)

**Ejemplo 2.18 (El cribado de una enfermedad rara).**  
Supongamos una enfermedad con una prevalencia de 1 en cada 1\,000 habitantes en la población general (\\(\pi\_0 = 0.001\\)). Se desarrolla un test diagnóstico con alta precisión clínica:
- Sensibilidad: \\(S\_e = 99\\% = 0.99\\).
- Especificidad: \\(S\_p = 95\\% = 0.95\\) (tasa de falsos positivos \\(1 - S\_p = 5\\%\\)).

Una persona asintomática seleccionada al azar de la población se realiza el test y obtiene un resultado positivo (\\(T^+\\)). ¿Cuál es la probabilidad real de que padezca la enfermedad?

*Solución analítica:*  
Aplicando el Teorema de Bayes:

\\[
\begin{aligned}
\mathbb{P}(E \mid T^+) &= \frac{(0.001)(0.99)}{(0.001)(0.99) + (0.999)(0.05)} \\\\
&= \frac{0.00099}{0.00099 + 0.04995} = \frac{0.00099}{0.05094} \approx 0.01943 \quad (1.94\\%).
\end{aligned}
\\]

> **Conclusión contraintuitiva pero rigurosa:** A pesar de que la prueba tiene un 99% de sensibilidad y 95% de especificidad, una persona que da positivo **solo tiene un 1.94% de probabilidad real de estar enferma**. El 98.06% de los resultados positivos son en realidad falsos positivos.  
> **Explicación matemática:** En una población de 100\,000 personas:
> - Hay 100 enfermos; el test detecta a \\(100 \times 0.99 = 99\\) verdaderos positivos.
> - Hay 99\,900 sanos; el 5% de ellos da falso positivo: \\(99\\,900 \times 0.05 = 4\\,995\\) falsos positivos.
> - Total de positivos: \\(99 + 4\\,995 = 5\\,094\\). De ellos, solo 99 están realmente enfermos: \\(\frac{99}{5\\,094} \approx 1.94\\%\\).

La Figura 2.2 hace el mismo conteo con 1000 personas. Con una prevalencia de 1 por mil hay, en números redondos, una persona enferma, a la que la prueba detecta, y 50 personas sanas con un falso positivo. De los 51 positivos, solo uno corresponde a un enfermo.

<figure class="figura">
<img src="../img/unidad2/rejilla-cribado.svg" alt="Rejilla de 1000 puntos en 20 filas de 50. Un punto naranja es la persona enferma con prueba positiva; 50 puntos azules son personas sanas con prueba positiva; los 949 puntos grises restantes tienen prueba negativa." width="760">
<figcaption><strong>Figura 2.2.</strong> El ejemplo 2.18 en frecuencias naturales: 1000 personas con prevalencia 0.001, sensibilidad 0.99 y especificidad 0.95, con los conteos redondeados (49.95 falsos positivos se cuentan como 50). Generada con <code>graficas/u2_bayes.py</code>.</figcaption>
</figure>

### 2. La falacia del fiscal (Prosecutor's Fallacy)

Consiste en confundir la probabilidad condicional de la evidencia dada la inocencia con la probabilidad de inocencia dada la evidencia:

\\[
\mathbb{P}(\text{Evidencia coincidente} \mid \text{Inocente}) \neq \mathbb{P}(\text{Inocente} \mid \text{Evidencia coincidente}).
\\]

En un juicio, si una prueba de ADN tiene una tasa de coincidencia fortuita de 1 en 100\,000 en personas inocentes (\\(\mathbb{P}(M \mid I) = 10^{-5}\\)), el fiscal erróneamente alega que *"la probabilidad de que el acusado sea inocente es de 1 en 100\,000"*.  
Si la población sospechosa es de 1\,000\,000 de personas, habrá unas 10 personas inocentes con coincidencia genética. La probabilidad a posteriori de inocencia sin otras pruebas incriminatorias es de \\(\frac{10}{11} \approx 90.9\\%\\).

---

## 2.4.5 Laboratorio en Python: Calculadora e Inferencia Bayesiana
```python
import numpy as np
import matplotlib.pyplot as plt

def calcular_vpp(prevalencia, sensibilidad, especificidad):
    """Calcula el Valor Predictivo Positivo usando el Teorema de Bayes."""
    numerador = prevalencia * sensibilidad
    denominador = numerador + (1 - prevalencia) * (1 - especificidad)
    return numerador / denominador

# Variacion del VPP en funcion de la prevalencia para distintas especificidades
prevalencias = np.logspace(-4, -0.3, 500) # Desde 0.01% hasta 50%
sens = 0.99 # 99% de sensibilidad fija

especificidades = [0.90, 0.95, 0.99, 0.999]

print("Demostracion numerica del Teorema de Bayes:")
for sp in especificidades:
    vpp_ejemplo = calcular_vpp(0.001, sens, sp)
    print(f"Prevalencia = 0.1%, Sens = 99%, Espec = {sp*100:.1f}% -> VPP = {vpp_ejemplo*100:.2f}%")
```

La Figura 2.3 grafica la función `calcular_vpp` sobre la malla de prevalencias del código, para las cuatro especificidades. Las curvas muestran que el valor predictivo positivo depende sobre todo de la prevalencia: con especificidad del 95 % no llega a 0.5 hasta que la enfermedad afecta a cerca del 5 % de la población.

<figure class="figura">
<img src="../img/unidad2/vpp-prevalencia.svg" alt="Cuatro curvas crecientes del valor predictivo positivo contra la prevalencia, en escala logarítmica de 0.01 % a 50 %, para especificidades de 90, 95, 99 y 99.9 %. Las curvas se desplazan a la izquierda al aumentar la especificidad. Un punto marca el ejemplo 2.18: prevalencia 0.1 % y VPP de 1.94 %." width="640">
<figcaption><strong>Figura 2.3.</strong> Valor predictivo positivo en función de la prevalencia, con sensibilidad de 99 %. Generada con <code>graficas/u2_bayes.py</code>.</figcaption>
</figure>
