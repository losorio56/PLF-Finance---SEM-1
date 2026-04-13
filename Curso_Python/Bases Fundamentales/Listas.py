#listas
#Una lista es algo que contiene varios valores

my_list= ['pytonh', 53, False] #hace una lista de variables y valores correctos
#pueden ser numeros, palabras, booleano

print(type(my_list)) #print type dice que typo es, en este caso es una lista

print(my_list) #muestra toda la lista
print(my_list [1]) #imprime el numero de valor de la lista
#en programacion los numeros empiezan desde el 0
print(my_list[-1])# cuando se pone el - nos llama a la ultima variable y asi susecivamente

#my_list.append()
#metodo incorporado que se utiliza para añadir un solo elemento final de una lista existente
#Añadir un número: mi_lista = [1, 2]; mi_lista.append(3) [1, 2, 3]

my_list.append(53)
print(my_list)

my_list.insert(3,'SQL')
print(my_list)

my_list.remove('SQL')
print(my_list)
#remove remueve algun dato de la lista

my_list.pop(2)
print(my_list)
#pop remueve cierto dato con el numerop es decir quiero remover el dato#2 
print(my_list.pop(2))
print(my_list)
#nos devuelve la palabra que borr

my_list.reverse()
print(my_list)
#voltea la lista

my_list.clear()
print(my_list)
#elimina la lista  
