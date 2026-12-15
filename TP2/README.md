# Trabajo Práctico N.º 2 — Teoría de Algoritmos

> Grupo **ATVM** · 2.ª entrega · 2.º cuatrimestre 2025

Resolución de los tres problemas del TP2. Las Partes 1 y 2 incluyen implementación en Python; la Parte 3 es una demostración teórica de NP-Completitud.

## Contenido

| Parte | Problema | Técnica | Archivo |
|-------|----------|---------|---------|
| 1 | Distribución eficiente | Branch & Bound | `transporte.py` |
| 2 | La guerra continúa | Redes de flujo (Edmonds-Karp) | `extraterrestres.py` |
| 3 | Redes antisociales | NP-Completitud (reducciones) | *(teórico, sin código)* |

## Requisitos

- Python 3.
- Sin librerías externas (según el enunciado).

---

## Parte 1 — Distribución eficiente

### Problema

Una empresa de transportes debe distribuir un conjunto de **productos** usando **combinaciones** predefinidas de productos. Cada camión transporta **una sola combinación** y cada producto va en **un único camión**. Se busca **minimizar la cantidad de camiones** usados. Se sugiere resolverlo con **Branch & Bound**.

### Solución (Branch & Bound)

Se modela como un árbol de estados donde cada nivel representa un camión (combinación) elegido:

- **Branch:** en cada nodo se prueban las combinaciones candidatas como "siguiente camión".
- **Función costo:** `C(x)` = cantidad de combinaciones elegidas hasta el nodo `x`.
- **Función límite:** `L(x) = C(x) + (productos_restantes / tamaño_máximo_de_combinación)`, una cota inferior de los camiones que faltarían.
- **Poda:** si `L(x)` no puede mejorar la mejor solución encontrada, se descarta la rama.

### Complejidad

- **Temporal:** `O(2^m)` en el peor caso (`m` = cantidad de combinaciones), cuando no se puede podar ninguna rama.
- **Espacial:** `O(m·(n+m))` en el peor caso (`n` = productos); en la práctica, por la poda, se mantiene una rama activa a la vez: `O(m+n)`.

### Uso y ejemplo

```bash
python3 transporte.py '1,2,3,4' '(1,2),(1,4,3),(1,3),(1,4),(2),(1)'
# (2),(1,4,3)
```

> El programa preserva el orden de los elementos tal como aparecen en cada subconjunto de entrada.
>
> El archivo `transporte.txt` contiene el análisis de complejidad (propuesta vs. programa).

---

## Parte 2 — La guerra continúa

### Problema

Se tiene una red de **servidores espaciales** con conexiones bidireccionales, cada una con una **velocidad máxima**. Algunos servidores se conectan al **servidor principal** (`P`) y otros a un **receptor** (`R`). Hay que determinar:

- la **mínima cantidad de conexiones** que se pueden romper antes de perder la comunicación (corte mínimo), y
- **la conexión más crítica**, es decir, la que más disminuye la velocidad (mayor capacidad dentro del corte).

### Solución (redes de flujo)

1. **Reducción:** modelar servidores como nodos y conexiones como aristas dirigidas con capacidad = velocidad. El problema del mínimo conjunto de conexiones a romper equivale al **corte mínimo**, que por el teorema max-flow/min-cut se obtiene del **flujo máximo**.
2. **Flujo máximo:** se resuelve con **Edmonds-Karp** (Ford-Fulkerson con BFS sobre el grafo residual).
3. **Corte mínimo:** tras el flujo máximo, se hace BFS desde `P` sobre el residual; las aristas críticas son las que van de un nodo alcanzable a uno no alcanzable.
4. **Conexión más crítica:** entre las aristas del corte, la de mayor capacidad.

### Complejidad

- **Temporal:** `O(V·E²)`.
- **Espacial:** `O(V+E)` (grafo original y residual).

### Uso y ejemplo

`red.txt`:

```
P,1,10
P,2,10
P,3,10
1,2,10
2,1,10
1,3,10
2,R,10
```

```bash
python3 extraterrestres.py red.txt
# [(2,R)],(2,R)
```

Formato de salida: `[lista de conexiones críticas],(conexión más crítica)`.

> El archivo `extraterrestres.txt` contiene el análisis de complejidad (propuesta vs. programa).

---

## Parte 3 — Redes antisociales

### Problema

Dada una red social (usuarios y amistades), se busca **particionar** a los usuarios en **dos grupos** de modo que el número de conexiones **entre** los grupos sea **al menos `K`**.

### Propuesta (NP-Completitud)

- **Pertenece a NP-C:** se demuestra con una reducción polinomial desde **NAE-3SAT**.
- **Variante con grupos iguales:** si además se exige que ambos grupos tengan la **misma cantidad** de usuarios, se demuestra que sigue siendo NP-C reduciendo desde el problema anterior.
- **Transitividad:** si existiera un método eficiente para cualquier instancia, entonces `P = NP` (el problema sería tratable, contradiciendo que es NP-C salvo que `P = NP`).
- **Problema `X` que se reduce a Redes antisociales (`X ≤p Redes antisociales`):** como Redes antisociales está en NP, se concluye que `X ∈ NP` (es "a lo sumo tan difícil" como un problema NP-C).

> Parte teórica: no incluye programa.

---

## Estructura de archivos

```
TP2/
├── transporte.py         # Parte 1 — Branch & Bound
├── transporte.txt        # Análisis de complejidad Parte 1
├── extraterrestres.py    # Parte 2 — Redes de flujo (Edmonds-Karp)
├── extraterrestres.txt   # Análisis de complejidad Parte 2
├── red.txt               # Red de ejemplo para extraterrestres.py
├── TRABAJO_PRACTICO_2_TDA_REENTREGA-2.pdf   # Informe completo
└── README.md
```

