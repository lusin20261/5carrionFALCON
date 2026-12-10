print("===========================================")
print("==MI CALCULADORA DE LOS MAS CHEVERES==")
print("===========================================")

while True:        
 print("")
 print("¿Que operacion mas chevere deseas realizar?")
 print("1. Sumar")
 print("2. restar")
 print("3. multiplicar")
 print("4. divicion")
 print("5. potencia")
 print("6. radicacion")
 print("7. salir")
 print("-------------------------------")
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
    num1 = input("ingresa el primer numero de los mas cheveres")
    num1 = int(num1)
    num2 = input("ingresa el segundo numero mas chevere")
    num2 = int(num2)
    print("el resultado de la multiplicacion mas chevere es:",num1*num2)

 elif opcion == "4":
    
    num1 = input("ingresa el primer numero de los mas cheveres")
    num1 = int(num1)
    num2 = input("ingresa el segundo numero mas chevere")
    num2 = int(num2)
    print("el resultado de la divicon mas chevere es:",num1/num2)
 
 elif opcion == "5":  
    
    num1 = input("ingresa el primer numero de los mas cheveres") 
    num1 = int(num1)
    num2 = input("ingresa el segundo numero mas chevere")
    num2 = int(num2)
    print("el resultado de la potencia mas cheveres es:",num1**num2)
 elif opcion == "6":
    num1 = input("ingresa el primer numero de los mas cheveres")
    num1 = int(num1)
    num2 = input("ingresa el segundo numero mas chevere ")
    num2 = int(num2)
    print("el resultado de la radicacion mas chevere es:",num1**(1/num2))
 elif opcion == "7":
       print("¡GRACIAS POR VISITAR LA CALCULADORA DE LOS MAS CHEVERES")
       break
 else: 
       print("=======================================")
       print("       ¡HASTA PRONTOOOO!       ")
       print("=======================================")