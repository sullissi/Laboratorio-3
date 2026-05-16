C = set(range(1, 21))
Pares = {n for n in C if n % 2 == 0}
Impares = {n for n in C if n % 2 != 0}

def es_primo(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

P = {n for n in C if es_primo(n)}

# Expresión a: Se usa residuo para evaluar si el resultado es par sin importar el límite de C
res_a = all(
    (not (x in Pares and y in Pares) or ((x + y) % 2 == 0))
    for x in C for y in C
)

# Expresión b
res_b = any((x**2 + y**2 == 25) for x in C for y in C)

# Expresión c
res_c = all(
    any(((2**(y - 1)) % x == 1) for y in C)
    for x in P
)

# Expresión d
res_d = any(
    all(((x + y) not in P) for y in P)
    for x in P
)

print(f"Resultado a: {res_a}")
print(f"Resultado b: {res_b}")
print(f"Resultado c: {res_c}")
print(f"Resultado d: {res_d}")