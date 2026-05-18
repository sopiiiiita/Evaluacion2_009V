from random import randint

while True:
    try:
        num1= int(input("Ingrese el primer número: "))
        num2= int(input("Ingrese el segundo número: "))
        if num1 >= num2:
            print("El primer número debe ser menor que el segundo número.")
        else:
            break
    except:
           print("Por favor, debe ingresar numeros enteros.")

numero= randint(num1, num2)

if numero % 2 != 0:
    if numero + 1 <= num2:
        numero = numero + 1
    else:
        numero = numero - 1

print("\nAdivina el numero par generado")

intento1 =int(input("Intento 1:  "))

if intento1 == numero:
    print("¡Felicidades! Has adivinado el número.")
else:
    if intento1 < numero:
        print("El número es mayor")
    else:
        print("El número es menor")

    intento2= int(input("Intento 2:  "))

    if intento2 == numero:
       print("¡Felicidades! Has adivinado el número.")
    else:
      if intento2 < numero:
          print("El número es mayor")
      else:
          print("El número es menor")

      diferencia1 = abs(numero - intento1)
      diferencia2 = abs(numero - intento2)

    if diferencia1 < diferencia2:
      print("El intento 1 estuvo más cerca, Vamos que se puede!!.")
    elif diferencia2 < diferencia1:
      print("El intento 2 estuvo más cerca, vamosssss!!!!!!!!!!!!.")
    else:    
      print("Ambos intentos estuvieron igual de cerca, ¡bien hecho!")

    intento3 = int(input("Intento 3:  "))

    if intento3 == numero:
      print("¡Felicidades! Has adivinado el número.")
    else:
      print("¡Lo siento! No has adivinado el número. El número correcto era:", numero)

