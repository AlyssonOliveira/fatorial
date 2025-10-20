#!/usr/bin/env python3
"""
fatorial.py

Template de implementação para cálculo do fatorial em Python.
Os alunos devem implementar as três abordagens abaixo:

1. Método Iterativo
2. Método Recursivo
3. Método Recursivo com uso de functools.lru_cache
"""

import functools


# ---------------------------
# Implementação Iterativa
# ---------------------------
def fatorial_iterativo(n):
    if n < 0:
        raise ValueError("O fatorial não está definido para números negativos.")
    
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


# ---------------------------
# Implementação Recursiva
# ---------------------------
def fatorial_recursivo(n):
    if n < 0:
        raise ValueError("O fatorial não está definido para números negativos.")
    if n == 0 or n == 1:
        return 1
    return n * fatorial_recursivo(n - 1)


# ---------------------------
# Implementação com LRU Cache
# ---------------------------
@functools.lru_cache(maxsize=None)
def fatorial_lru(n):
    if n < 0:
        raise ValueError("O fatorial não está definido para números negativos.")
    if n == 0 or n == 1:
        return 1
    return n * fatorial_lru(n - 1)


# ---------------------------
# Função Principal (testes)
# ---------------------------
if __name__ == "__main__":
    numero = 5  # valor de exemplo; pode ser alterado

    print(f"Iterativo: {numero}! = {fatorial_iterativo(numero)}")
    print(f"Recursivo: {numero}! = {fatorial_recursivo(numero)}")
    print(f"LRU Cache: {numero}! = {fatorial_lru(numero)}")
