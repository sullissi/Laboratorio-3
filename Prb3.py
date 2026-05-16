def implica(p, q):
    """
    Realiza la evaluación de la condicional material p -> q.
    Lógicamente equivale a: (not p) or q.
    """
    return not p or q

valores = [True, False]
print(f"{'p':<7} | {'q':<7} | {'p -> q':<7}")
print("-" * 25)
for p in valores:
    for q in valores:
        resultado = implica(p, q)
        print(f"{str(p):<7} | {str(q):<7} | {str(resultado):<7}")