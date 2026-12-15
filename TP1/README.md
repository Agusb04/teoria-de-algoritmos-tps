# Trabajo Práctico N.º 1 — Teoría de Algoritmos

> Grupo **ATVM** · 2.ª entrega · 2.º cuatrimestre 2025

Resolución de los tres problemas del TP1. Las Partes 1 y 3 incluyen implementación en Python; la Parte 2 es una propuesta teórica de división y conquista.

## Contenido

| Parte | Problema | Técnica | Archivo |
|-------|----------|---------|---------|
| 1 | Escenario espejado | Greedy | `escenario.py` |
| 2 | Detectores de mentiras | División y conquista | *(teórico, sin código)* |
| 3 | Programación de otro planeta | Programación dinámica | `extraterrestres.py` |

## Requisitos

- Python 3.
- Sin librerías externas (según el enunciado).

---

## Parte 1 — Escenario espejado

### Problema

Se debe construir un escenario en forma de **V** a partir de un conjunto de `N` sectores, cada uno con una cantidad `Y` de butacas. Cada sector se ubica en una fila y el escenario debe ser **espejado**: cada fila tiene la misma cantidad de butacas a izquierda y a derecha (a excepción de la primera fila, que puede tener un solo sector o ninguno).

El precio de la entrada es mayor cuanto más lejos del centro está el sector, por lo que se busca **maximizar la ganancia**. Si no es posible construir un escenario espejado, se informa que no se puede.

### Algoritmo

La entrada es una cadena de dígitos donde **cada dígito representa un sector** con esa cantidad de butacas.

1. **Contar frecuencias** de cada sector.
2. Un sector con cantidad **par** puede repartirse en pares simétricos (mitad a la izquierda, mitad a la derecha).
3. Un sector con cantidad **impar** deja un sobrante que solo puede ir en el **centro**. Si hay **más de un** sector con cantidad impar, el escenario espejado es **imposible**.
4. Para maximizar la ganancia, los sectores más grandes (más butacas) se ubican **más lejos del centro**: se recorren de mayor a menor y se colocan de afuera hacia adentro.
5. Se arma el resultado como `izquierda + centro + reverso(derecha)`.

Es un algoritmo **Greedy**: en cada paso se toma la decisión local óptima (ubicar el sector más grande lo más lejos posible) y esta conduce al óptimo global.

### Complejidad

- **Temporal:** `O(N)` — contar frecuencias y construir el string son lineales.
- **Espacial:** `O(N)` — las listas de izquierda/derecha y el string de salida.

### Uso y ejemplos

```bash
python3 escenario.py 978695587655
# 987655556789

python3 escenario.py 113
# 131

python3 escenario.py 1134
# no es posible realizar el escenario
```

Salida del primer ejemplo (escenario en V):

```
9          9
 8        8
  7      7
   6    6
    5  5
     55
```

> El archivo `escenario.txt` contiene el análisis de complejidad (propuesta vs. programa).

---

## Parte 2 — Detectores de mentiras

### Problema

El profesor Charles Lying tiene `N` detectores de mentiras que se prueban de a pares. Un detector **confiable** siempre informa con precisión si el otro es confiable; de un detector **no confiable** no se puede confiar en la respuesta. Se sabe que **más de la mitad** de los detectores funcionan correctamente. Hay que encontrar **un detector que con seguridad funcione**.

### Propuesta (división y conquista)

- Se agrupan los detectores de a pares y se los prueba mutuamente.
- Los pares que **no aportan información útil** (respuestas contradictorias) se descartan.
- Como más de la mitad son confiables, la **mayoría de confiables se conserva** en el subconjunto que queda, y el tamaño del problema se reduce a la mitad.
- Se repite recursivamente hasta aislar un detector confiable.

### Recurrencia y complejidad

Cada nivel recorre los pares en tiempo lineal y reduce el tamaño a la mitad:

```
T(n) = T(n/2) + O(n)
```

Por el **teorema maestro** (o suma geométrica), resulta:

```
T(n) = O(n)
```

> Parte teórica: no incluye programa.

---

## Parte 3 — Programación de otro planeta

### Problema

Dada una frase (sin espacios), encontrar la **palabra más larga que sea palíndroma** (se lee igual de izquierda a derecha que de derecha a izquierda).

### Algoritmo (programación dinámica)

Se usa una matriz `dp` de `n × n`, donde `dp[i][j]` indica si la subcadena `frase[i..j]` es palíndroma.

- `dp[i][i] = True` (todo carácter es palíndroma de longitud 1).
- `dp[i][i+1] = (frase[i] == frase[i+1])` (longitud 2).
- Para longitudes `≥ 3`: `dp[i][j] = (frase[i] == frase[j]) and dp[i+1][j-1]`.

Se registra la subcadena palíndroma de mayor longitud encontrada.

### Complejidad

- **Temporal:** `O(n²)`.
- **Espacial:** `O(n²)` (matriz `dp`).

### Uso y ejemplos

```bash
python3 extraterrestres.py reconocerlapalabrasecreta
# reconocer

python3 extraterrestres.py provincianeuqueninvadir
# neuquen
```

> El archivo `extraterrestres.txt` contiene el análisis de complejidad (propuesta vs. programa).

---

## Estructura de archivos

```
TP1/
├── escenario.py          # Parte 1 — Greedy
├── escenario.txt         # Análisis de complejidad Parte 1
├── extraterrestres.py    # Parte 3 — Programación dinámica
├── extraterrestres.txt   # Análisis de complejidad Parte 3
├── TRABAJO_PRACTICO_1_TDA_REENTREGA.pdf   # Informe completo
└── README.md
```
