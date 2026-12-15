# Teoría de Algoritmos — Trabajos Prácticos

> Grupo **ATVM** · 2.º cuatrimestre 2025

Repositorio con los trabajos prácticos de la materia. Cada carpeta contiene su enunciado, el informe, las resoluciones y un `README.md` propio con el detalle de cada parte.

## Trabajos

| Trabajo | Temas | Técnicas | Detalle |
|---------|-------|----------|---------|
| [TP1](./TP1/README.md) | Escenario espejado · Detectores de mentiras · Palíndromos | Greedy · División y conquista · Programación dinámica | [TP1/README.md](./TP1/README.md) |
| [TP2](./TP2/README.md) | Distribución eficiente · Redes de flujo · Redes antisociales | Branch & Bound · Edmonds-Karp · NP-Completitud | [TP2/README.md](./TP2/README.md) |
| [TP Final](./TP%20FINAL/README.md) | Delegados · Solución concreta · Autómatas finitos | NP-Hard · PL entera · Branch & Bound · Randomized Rounding · AFD | [TP FINAL/README.md](./TP%20FINAL/README.md) |

## Resumen

### TP1 — Algoritmos clásicos

- **Parte 1 — Escenario espejado:** algoritmo **Greedy** `O(N)` que arma un escenario en V con sectores espejados, maximizando la ganancia (`escenario.py`).
- **Parte 2 — Detectores de mentiras:** propuesta de **división y conquista** `O(N)` para encontrar un detector confiable sabiendo que más de la mitad lo son (teórico).
- **Parte 3 — Programación de otro planeta:** **programación dinámica** `O(n²)` para la subcadena palíndroma más larga (`extraterrestres.py`).

### TP2 — Optimización y flujo

- **Parte 1 — Distribución eficiente:** **Branch & Bound** para minimizar la cantidad de camiones (`transporte.py`).
- **Parte 2 — La guerra continúa:** **redes de flujo** con Edmonds-Karp para hallar el corte mínimo y la conexión más crítica (`extraterrestres.py`).
- **Parte 3 — Redes antisociales:** demostración de **NP-Completitud** por reducción desde NAE-3SAT (teórico).

### TP Final — Complejidad y autómatas

- **Parte 1:** NP-Hard por reducción desde *Dominating Set*, formulación como **programación lineal entera**, relajación y simplex.
- **Parte 2:** **Branch & Bound** y **Randomized Rounding** para resolver el problema de forma concreta.
- **Parte 3:** **autómatas finitos deterministas** (AFD) y su intersección por construcción de producto.
- Trabajo **teórico**: no requiere programación.

## Estructura del repositorio

```
TPS/
├── README.md              # Este archivo
├── TP1/
│   ├── README.md
│   ├── escenario.py
│   ├── extraterrestres.py
│   ├── *.txt              # Análisis de complejidad
│   └── *.pdf              # Informe
├── TP2/
│   ├── README.md
│   ├── transporte.py
│   ├── extraterrestres.py
│   ├── red.txt
│   ├── *.txt              # Análisis de complejidad
│   └── *.pdf              # Informe
└── TP FINAL/
    ├── README.md
    └── *.pdf              # Informe
```

## Requisitos

- **Python 3** para TP1 y TP2.
- **Sin librerías externas** (según los enunciados).
- El TP Final es teórico y no requiere ejecución.

## Cómo ejecutar (TP1 y TP2)

```bash
# TP1
python3 TP1/escenario.py 978695587655
python3 TP1/extraterrestres.py reconocerlapalabrasecreta

# TP2
python3 TP2/transporte.py '1,2,3,4' '(1,2),(1,4,3),(1,3),(1,4),(2),(1)'
python3 TP2/extraterrestres.py TP2/red.txt
```

Cada trabajo incluye su propio `README.md` con ejemplos, complejidades y notas.
