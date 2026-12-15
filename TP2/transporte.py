import sys


def ejecucion(productos, subconjuntos):
   
    productos_set = set(map(int, productos.split(",")))

    subconjuntos_list = []
    raw = subconjuntos.strip()
    raw = raw.replace(" ", "")
    grupos = raw.split("),")

    for g in grupos:
        g = g.replace("(", "").replace(")", "")
        if g:
            orden = [int(x) for x in g.split(",")]
            subconjuntos_list.append((orden, set(orden)))

  
    subconjuntos_list.sort(key=lambda par: len(par[0]))

   
    tam_max = max(len(par[0]) for par in subconjuntos_list)

   
    mejor_costo = [float("inf")]
    mejor_solucion = [[]]

    def BnB(elegidos, restantes):
       
        if len(restantes) == 0:
            if len(elegidos) < mejor_costo[0]:
                mejor_costo[0] = len(elegidos)
                mejor_solucion[0] = elegidos[:]
            return

       
        for subconj_ordenado, subconj_set in subconjuntos_list:
            if len(restantes.intersection(subconj_set)) == 0:
                continue  # No aporta nada

            nuevos_restantes = restantes - subconj_set
            costo_actual = len(elegidos) + 1

   
            limite = costo_actual + (len(nuevos_restantes) / tam_max)

            
            if limite >= mejor_costo[0]:
                continue

            
            BnB(elegidos + [subconj_ordenado], nuevos_restantes)

   
    BnB([], productos_set)

   
    salida = []
    for s in mejor_solucion[0]:
        salida.append("(" + ",".join(map(str, s)) + ")")

    print(",".join(salida))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: transporte.py '1,2,3' '(1,2),(3,4)'")
        sys.exit(1)

    ejecucion(sys.argv[1], sys.argv[2])

