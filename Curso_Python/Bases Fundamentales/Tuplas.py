#TUPLAS
#Las tuplas en Python son un tipo o estructura de datos que permite almacenar datos de una manera muy parecida a las listas, con la salvedad de que son inmutables.

My_tupla = (53, 'Perro', 7.4, True)
print(type(My_tupla))

#no se puede modificar, se puede utilizar count index

My_tupla =list(My_tupla)
print(type(My_tupla))

#ahora si se puede modificar

My_tupla.pop()
print(My_tupla)