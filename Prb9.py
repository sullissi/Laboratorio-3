
def existe(lista_booleanos):
    for valor in lista_booleanos:
        if valor == True: 
            return True
    return False

print(f"Resultado con [False, False, True]: {existe([False, False, True])}")
print(f"Resultado con [False, False, False]: {existe([False, False, False])}")