"""
    Ejemplo de recursividad
"""

def ingresar_edad(numero):
    v = input(f"Ingrese la {numero} edad: ")
    v = int(v)

    if v>=0:

        return v
    else:
        return ingresar_edad(numero)

def ingresar_datos(valor):
    i = 1
    lista = []
    while i <= valor:
        edad = ingresar_edad(i)
        lista.append(edad)
        i = i + 1

    return lista

# Punto de entrada principal del script
if __name__ == '__main__':
    mi_lista = ingresar_datos(4)
    for l in mi_lista:
        print(l)
