
exp1 = (2 == 8 and -10 > -80) or (not (2 < 8))
exp2 = 2 == 8 and (-10 > -80 or (not (2 < 8)))
exp3 = 2 == 8 and (-10 > -80 or (not 2 < 8))
exp4 = 2 == 8 and -10 > -80 or not 2 < 8

print(f"Resultado Expresión 1: {exp1}")
print(f"Resultado Expresión 2: {exp2}")
print(f"Resultado Expresión 3: {exp3}")
print(f"Resultado Expresión 4: {exp4}")

print(f"\n¿Son todas iguales?: {exp1 == exp2 == exp3 == exp4}")