

tupla=('a','b','c','d','e','a','g','a')
primero = tupla[0]
ultimo = tupla[-1]
lista = tupla[1:7]


primero, *lista, ultimo = tupla
print(primero,ultimo,lista)
print(tupla.index('a'))
print(tupla.count('a'))

precio ={
    'manzana': 10000,
    'banano': 2000,
    'yuka': 1000,
}

print(precio.get['manzana'])




#como en un diccionario creo, leo, actualizo, elimino 
#como puedo crear un diccionario que contiene lista







