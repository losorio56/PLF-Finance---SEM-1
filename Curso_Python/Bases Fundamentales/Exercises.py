#Login Exercise
#WHILE AND FOR = cyclic structures
# While: Indeterminado
#for: Finita
USERNAME = 'admin'
PASSWORD = 'admin123'

attempts = 0
max_attempts = 3

# Usamos un bucle que controle los intentos de forma global
while attempts < max_attempts:
    user = input("Enter your username: ")
    passcode = input("Enter your password: ")

    if user == USERNAME and passcode == PASSWORD:
        print("WELCOME TO THE SYSTEM")
        break  # Salimos del bucle si los datos son correctos
    else:
        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"Incorrect. You have {remaining} attempts left.")
        else:
            print("Your account has been blocked.")
    
    
#Como validar el password para que contenga, 8 caracteres, mayusculas, minusculas, numeros y caracteres especiales.
    
        
def validar_password(password: str) -> bool:
    # 1. First, check if it is too short
    if len(password) < 8:
        return False

    # 2. Set up our checklist (all start as False)
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False
    tiene_especial = False

    # 3. Look at every single letter in the password one by one
    for letra in password:
        if letra.isupper():
            tiene_mayuscula = True
        elif letra.islower():
            tiene_minuscula = True
        elif letra.isdigit():
            tiene_numero = True
        elif not letra.isalnum(): 
            # isalnum() checks if it's a letter or number. 
            # If it's NOT a letter or number, it must be a special character!
            tiene_especial = True

    # 4. Did we check off everything on our list?
    if tiene_mayuscula and tiene_minuscula and tiene_numero and tiene_especial:
        return True
    else:
        return False

