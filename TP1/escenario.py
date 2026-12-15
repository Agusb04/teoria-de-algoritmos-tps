#!/usr/bin/env python3
import sys

def contar_frecuencias(sectores):
    """Cuenta cuántas veces aparece cada sector."""
    frecuencias = {}
    for sector in sectores:
        if sector not in frecuencias:
            frecuencias[sector] = 0
        frecuencias[sector] += 1
    return frecuencias

def buscar_impares(frecuencias):
    """Devuelve una lista de sectores con cantidad impar de butacas."""
    impares = []
    for clave, valor in frecuencias.items():
        if valor % 2 == 1:
            impares.append(clave)
    return impares

def ejecucion(sectores):
    """Construye el escenario espejado y lo imprime."""
    freq = contar_frecuencias(sectores)

    centro = ''
    impares = buscar_impares(freq)
    if len(impares) > 1:
        print("no es posible realizar el escenario")
        return
    elif len(impares) == 1:
        centro = impares[0]
        freq[impares[0]] -= 1  

    
    izquierda = []
    derecha = []
    
    for sector in map(str, range(9, -1, -1)):
        if sector in freq:
            pares = freq[sector] // 2
            izquierda.extend([sector] * pares)
            derecha.extend([sector] * pares)

    resultado = ''.join(izquierda) + centro + ''.join(reversed(derecha))
    print(resultado)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: escenario.py <sectores>")
        sys.exit(1)

    sectores_input = sys.argv[1]
    sectores_list = list(sectores_input)
    ejecucion(sectores_list)
