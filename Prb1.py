TRUE = True
FALSE = False

exp1 = (FALSE and TRUE) or (not FALSE)
exp2 = FALSE and (TRUE or (not FALSE))
exp3 = FALSE and TRUE or not FALSE

print ("RESULTADOS DE LAS EXPRESIONES")
print(f"Expresón 1: (⊥ ∧ ⊤) ∨ (¬⊥)   {exp1}")
print(f"Expresón 1: ⊥ ∧ (⊤ ∨ (¬⊥))   {exp2}")
print(f"Expresón 1: ⊥ ∧ ⊤ ∨ ¬⊥   {exp3}\n")