
def para_todo(lista_booleanos):
    
    for valor in lista_booleanos:
        if valor == False: 
            return False
    return True

print(f"Resultado con [True, True, True]: {para_todo([True, True, True])}")
print(f"Resultado con [True, True, False]: {para_todo([True, True, False])}")