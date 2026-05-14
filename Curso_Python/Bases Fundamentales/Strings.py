mi_first_string = "mi string con comillas dobles"
mi_second_string = 'mi string con comillas simples'

print(mi_first_string, mi_second_string)
print('esto es un texto de una variable')

print (f'esto es un texto de una variable {mi_second_string} hola como estas')
#SE LE AGREGA F PARA NO TENER QUE HACERLO TAN LARGO Y COLOCARN STRING + STRING

Other_string = 'hola'
a,b,c,d= Other_string #esto da la posision de la letra, es decir la a seria h ya que es la priemr letra del hola
print (a)
print (b)
print (c)
print (d)


#Funciones 

print(mi_first_string.upper()) #PASA EL TEXTO A MAYUSCULA
print(mi_first_string.capitalize()) #pONE LA PRIMERA LETRA EN MAYUSCULA
print(len(mi_first_string))#LEN SE ENCARGA DE CONTAR CUANTOS CARACTERES HAY
print(mi_first_string.find('r')) #SE ENCARGA DE ENCONTRAR LA POSICION DE CARACTERES ESPECIFICOS 
#EN ESTE CASO R ESTA EN LA POSICION 5
print(mi_first_string.count('o'))#SE ENCARGA DE CONTAR CUANTOS CARACTERES ESPECIFICOS HAY
#EN ESTE CASO HAY 3 O
print(mi_first_string.upper().isupper())#SE ENCARGA DE VERIFICAR SI UPPER ES UPPER POR ESO DA TRUE

