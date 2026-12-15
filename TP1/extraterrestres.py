#!/usr/bin/env python3
import sys


ERROR_LONGITUD = "Error: Debe ingresar una cadena con al menos una letra"

def construir_matriz(n):
    """
    Construye una matriz n x n inicializada en False
    """
    dp = []
    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(False)
        dp.append(fila)
    return dp

def ejecucion(frase):
    """
    Encuentra la subcadena palíndroma más larga dentro
    de la frase usando programación dinámica.
    """
    n = len(frase)
    
    if n == 0:
        return ERROR_LONGITUD

    
    dp = construir_matriz(n)

    for i in range(n):
        dp[i][i] = True

    maxima_longitud = 1
    inicio = 0
    
    for i in range(n-1):
        if frase[i] == frase[i+1]:
            dp[i][i+1] = True
            if 2 > maxima_longitud:
                maxima_longitud = 2
                inicio = i

    for largo in range(3, n+1):
        for i in range(n - largo + 1):
            j = i + largo - 1
            if frase[i] == frase[j] and dp[i+1][j-1]:
                dp[i][j] = True
                if largo > maxima_longitud:
                    maxima_longitud = largo
                    inicio = i

    subcadena = frase[inicio:inicio+maxima_longitud]
    return subcadena

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: extraterrestres.py <frase>")
        sys.exit(1)
    
    frase = sys.argv[1]
    resultado = ejecucion(frase)
    print(resultado)
