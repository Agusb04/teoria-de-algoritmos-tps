# Trabajo Práctico Final — Teoría de Algoritmos

> Grupo **ATVM** · 2.ª entrega · 2.º cuatrimestre 2025

Trabajo **teórico** (sin programación): formulaciones, pseudocódigo y desarrollo paso a paso. Incluye complejidad computacional, programación lineal entera y autómatas finitos.

## Contenido

| Parte | Tema | Técnicas |
|-------|------|----------|
| 1 | Los delegados del departamento | NP-Hard, programación lineal entera, relajación LP, simplex |
| 2 | Una solución concreta | Branch & Bound, Randomized Rounding |
| 3 | Autómatas finitos | AFD, intersección (construcción de producto), simplificación |

## Requisitos

- No requiere programación.
- Referencias en formato APA.

---

## Parte 1 — Los delegados del departamento

### Problema

Una empresa tiene `n` empleados, cada uno trabaja en uno o más proyectos. Se busca un subconjunto de empleados como **delegados** tal que **todo empleado sea delegado o trabaje con al menos un delegado**. Cada delegado tiene un costo y se busca **minimizar el costo total**.

### Propuesta

- **NP-Hard:** se demuestra por reducción polinomial desde **Dominating Set** (versión ponderada).
- **¿NP-Complete?** Sí: la versión de decisión (¿existe una selección de costo ≤ `B`?) es verificable en tiempo polinomial, por lo que pertenece a **NP** y, siendo NP-Hard, es **NP-Complete**.
- **Programación lineal entera:**
  - Variables `x_i ∈ {0,1}` (1 si el empleado `i` es delegado).
  - Minimizar `Σ c_i · x_i`.
  - Restricciones: para cada empleado `i`, `x_i + Σ_{j ∈ N(i)} x_j ≥ 1` (dominación).
- **Relajación:** `x_i ∈ [0,1]`, se resuelve el LP.
- **Instancia con solución fraccionaria:** se presenta un caso donde el óptimo relajado no es entero y por lo tanto no es válido para el problema original.
- **Simplex:** se resuelve esa instancia paso a paso, mostrando cada iteración y los cálculos.

> Desarrollo completo en el informe (PDF).

---

## Parte 2 — Una solución concreta

La dirección pide **dos propuestas** aplicables.

### Propuestas

- **Branch & Bound para PL entera:** se resuelve la relajación LP, se ramifica sobre variables fraccionarias y se poda con cotas. Incluye pseudocódigo.
- **Randomized Rounding:** se parte de la solución fraccionaria del LP y se redondea cada variable a entero de forma probabilística. Se discute la **factibilidad** (puede violar restricciones y requerir reparación) y la relación entre el **costo esperado** y el valor del LP.

### Comparación

- Optimalidad (B&B exacto vs. aproximación probabilística).
- Calidad de la solución y garantías de alta probabilidad.
- Complejidad temporal y espacial de cada método.
- Aplicación de ambos a la instancia de prueba de la Parte 1.

> Desarrollo completo en el informe (PDF).

---

## Parte 3 — Autómatas finitos

Se trabaja con dos lenguajes sobre el alfabeto `{0, 1}`, cada uno definido como **intersección** ("y") de dos lenguajes más simples.

### Lenguajes simples (4)

| Lenguaje | Definición |
|----------|------------|
| `L1` | contiene la subcadena `1011` |
| `L2` | todo `0` es seguido por al menos un `1` |
| `L3` | toda posición impar es un `1` |
| `L4` | termina con `1111` |

### Lenguajes complejos (2)

- **Lenguaje a:** `L1 ∩ L2` (contiene `1011` **y** todo `0` es seguido por al menos un `1`).
- **Lenguaje b:** `L3 ∩ L4` (toda posición impar es `1` **y** termina con `1111`).

### Propuesta

1. Construir un **AFD formal** (`Q, Σ, δ, q0, F`) para cada uno de los 4 lenguajes simples.
2. Generar formalmente los AFD de los lenguajes complejos mediante **construcción de producto** (intersección), aplicando **simplificación** cuando sea posible.
3. Representar cada AFD de forma **gráfica**.
4. Para cada AFD, dar una cadena **aceptada** y una **rechazada**, explicando el recorrido paso a paso.

> Desarrollo completo en el informe (PDF).

---

## Estructura de archivos

```
TP FINAL/
├── REENTREGA_TP_FINAL_TDA-2.pdf   # Informe completo
└── README.md
```
