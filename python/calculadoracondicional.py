print("===========================================")
print("==MI CALCULADORA DE LOS MAS CHEVERES==")
print("===========================================")

while True:        
 print("")
 print("¿Que operacion mas chevere deseas realizar?")
 print("1. Sumar")
 print("2. restar")
 print("3. salir")
 print("-----------------------------------------")

 opcion = input("elige la opcion mas chevere")

 if opcion == "1":
     num1 = input("ingresa el primer numero de los mas cheveres")
     num1 = int(num1)
     num2 = input("ingresa el segundo numero mas chevere")
     num2 = int(num2)
     print("El resultado de la suma es:", num1 + num2)

 elif opcion == "2":
    num1 = input("ingresa el primer numero de los mas cheveres")
    num1 = int(num1)
    num2 = input("ingresa el segundo numero mas cheveres")
    num2 = int(num2)
    print("el resultado de la resta mas chevere es:",num1 - num2)

 elif opcion == "3":
    print("¡gracias por visitar mi calculadora de lo cheveres!")
    break

 else:
    print("opcion incorrecta. intenta nuevamente.")   
    
    print("==================================")
    print("       ¡HASTA PRONTO!")
    print("==================================")
