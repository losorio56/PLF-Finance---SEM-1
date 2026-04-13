
class Usuario:
    
    def __init__(self, nombre_completo:str, email:str, dni:int):-> None:
        self.nombre = nombre_completo
        self.email = email
        self.dni = dni
        
    def mostrar_informacion(self) -> str:
        return f"Nombre del usuario: {self.nombre}, Email: {self.email}, dni: {self.dni}"
    
    usuario1= usuario("pepito perez", "pperez@unisalle.com", 1234)
    
    print (usuario1.mostrar_informacion ())
    print (usuario1.nombre)
    print (usuario1.email)
    
    1. a partir de su proyecto va a diseñar una ZipFile The class for reading and writing ZIP files.  See section 
    2.crear una clase.
    3. crear objetos.
    
        