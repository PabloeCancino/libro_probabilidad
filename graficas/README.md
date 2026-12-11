# Figuras del libro

Cada script de esta carpeta produce las figuras de una o varias unidades y las guarda como SVG en `src/img/unidadN/`. Las figuras generadas se suben al repositorio junto con sus scripts, así que la publicación en GitHub Pages no necesita Python; los scripts sirven para volver a generarlas cuando cambie el texto.

## Volver a generar

Con NumPy, SciPy y Matplotlib instalados:

```bash
cd graficas
for f in u*.py; do python "$f"; done
```

| Script | Figuras |
|---|---|
| `u1_geometria.py` | 1.1 operaciones con eventos (1.2.2), 1.2 problema del encuentro (1.4.2), 1.3 aguja de Buffon (1.4.3), 1.4 paradoja de Bertrand (1.4.4) |
| `u2_bayes.py` | 2.2 rejilla de 1000 personas del ejemplo 2.18 (2.4.4), 2.3 valor predictivo positivo contra prevalencia (2.4.5) |
| `u3_distribuciones.py` | 3.1 masa y distribución acumulada de Bin(3, 1/2) (3.2.5), 3.2 convolución de uniformes (3.3.6), 3.3 familias discretas (3.4), 3.4 familias continuas (3.5) |
| `u4_u5_u6.py` | 4.1 correlaciones (4.2.4), 5.1 cota de Chebyshev (5.1.2), 5.3 ley de los grandes números (5.3.5), 5.4 teorema del límite central (5.4.5), 6.2 transformada inversa (6.2.1), 6.3 aceptación y rechazo (6.2.2) |

Las Figuras 2.1 (árbol del ejemplo 2.4) y 5.2 (jerarquía de convergencias) no tienen script: están escritas en Mermaid dentro del Markdown. La Figura 6.1 (cadena del clima) es un SVG escrito a mano dentro del Markdown, con `currentColor` para que se lea en todos los temas; se dibujó así para fijar los bucles a los lados de cada estado, algo que Mermaid no permite. `theme/mermaid-init.js` carga `src/js/mermaid.min.js` (Mermaid 11.17.2, licencia MIT) solo en las páginas que tienen diagramas.

## Convenciones

- `estilo.py` fija la tipografía, los colores, la semilla 42 de las simulaciones (la del laboratorio de la sección 5.3.5) y el formato de salida.
- Las figuras se guardan con fondo blanco y con el texto como texto (`svg.fonttype = "none"`).
- En el Markdown cada figura va dentro de `<figure class="figura">` con su `<figcaption>` numerado por unidad, texto alternativo que describe lo que muestra y una referencia desde el párrafo que la usa. `theme/figuras.css` les da formato.
- Una figura simulada lo dice en su pie, con la semilla. Las Figuras 5.3 y 5.4 reproducen la salida de los códigos de laboratorio de las secciones 5.3.5 y 5.4.5.
- No se usa notación de MathText en las etiquetas: se escriben los símbolos con caracteres Unicode.
