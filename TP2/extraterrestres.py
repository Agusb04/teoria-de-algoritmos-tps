from collections import deque, defaultdict
import sys

def leer_red(archivo):
    """
    Lee el archivo txt y construye el grafo original (solo aristas tal como aparecen en el archivo).
    Formato por línea: origen,destino,capacidad
    """
    grafo = defaultdict(dict)
    with open(archivo, "r") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            partes = [p.strip() for p in linea.split(",")]
            if len(partes) != 3:
                continue
            origen, destino, capacidad_s = partes
            try:
                capacidad = int(capacidad_s)
            except ValueError:
                continue
           
            grafo[origen][destino] = capacidad
  
    return grafo

def bfs(residual, fuente, sumidero, padre):
    """BFS que rellena el dict 'padre' y retorna True si llega a sumidero."""
    visitados = set([fuente])
    cola = deque([fuente])
    while cola:
        u = cola.popleft()
        for v, cap in residual[u].items():
            if v not in visitados and cap > 0:
                visitados.add(v)
                padre[v] = u
                if v == sumidero:
                    return True
                cola.append(v)
    return False

def edmonds_karp(grafo, fuente, sumidero):
    """
    Construye el grafo residual a partir del grafo original (aqui sí añadimos aristas inversas con 0)
    y ejecuta Edmonds-Karp. Retorna (flujo_maximo, grafo_residual).
    """
    grafo_residual = defaultdict(dict)
    
    for u in grafo:
        for v in grafo[u]:
            grafo_residual[u][v] = grafo[u][v]
          
            grafo_residual[v].setdefault(u, 0)

    flujo_maximo = 0

    while True:
        padre = {}  
        encontrado = bfs(grafo_residual, fuente, sumidero, padre)
        if not encontrado:
            break

       
        flujo_camino = float('inf')
        s = sumidero
        while s != fuente:
            p = padre[s]
            flujo_camino = min(flujo_camino, grafo_residual[p][s])
            s = p

        v = sumidero
        while v != fuente:
            u = padre[v]
            grafo_residual[u][v] -= flujo_camino
            grafo_residual[v][u] = grafo_residual.get(v, {}).get(u, 0) + flujo_camino
            v = u

        flujo_maximo += flujo_camino

    return flujo_maximo, grafo_residual

def encontrar_criticas(grafo, grafo_residual, fuente):
    """
    Tras calcular flujo máximo, hacer BFS sobre residual (cap > 0) desde fuente.
    Luego las críticas son las aristas (u,v) que están en el grafo original con u alcanzable y v no alcanzable.
    """
    visitados = set([fuente])
    cola = deque([fuente])
    while cola:
        u = cola.popleft()
        for v, cap in grafo_residual[u].items():
            if v not in visitados and cap > 0:
                visitados.add(v)
                cola.append(v)

    criticas = []
 
    for u in grafo:
        for v in grafo[u]:
            if u in visitados and v not in visitados:
                criticas.append((u, v, grafo[u][v]))
    return criticas

def ejecucion(archivo):
    grafo = leer_red(archivo)
    fuente = "P"
    sumidero = "R"

    flujo_maximo, residual = edmonds_karp(grafo, fuente, sumidero)
    criticas = encontrar_criticas(grafo, residual, fuente)

    
    if criticas:
       
        corte_str = "[" + ",".join(f"({u},{v})" for u, v, _ in criticas) + "]"
        
        mas_critica = max(criticas, key=lambda x: x[2])
        mas_critica_str = f"({mas_critica[0]},{mas_critica[1]})"
        print(f"{corte_str},{mas_critica_str}")
    else:
        print("[],()")  

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python extraterrestres.py red.txt")
    else:
        ejecucion(sys.argv[1])

