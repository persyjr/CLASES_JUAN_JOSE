
def suma(a,b):
    suma=int(a)+int(b)
    return suma




print('INICIANDO PROGRAMA')
print('########### MENU ###########')
print('#\t[1] sumar          #')
print('#\t[2] restar         #')
print('#\t[3] graficaTabla   #')
print('#\t[4] salir          #')
opcion = input('\nIngrese una opción del menú:\t')
try:
    opcion=int(opcion)
except:
    opcion=0

print(f'la opcion legida es {opcion}')
intentos=0
while opcion<1 or opcion>4:
    intentos+=1
    print('\nOpción no válida!\n')
    if intentos>=3:
        print('Excediste el numero de intentos')
        break
    opcion = input('\nIngrese una opción del menú:\t')
    try:
        opcion=int(opcion)
    except:
        opcion=0

while opcion!=4:
    if opcion==1:
        print("INCIA SUMA")
        num1=input(' ingrese un numero: ')
        num2=input('ingrese otro numero: ')
        resultado_suma=suma(num1,num2)
        print("la suma de los numeros es :", resultado_suma )
    elif opcion==2:
        print("\nINCIA RESTAR")
    elif opcion ==3:
        print("\nINCIA graficaTabla ")
    
    else:
        print('\nOPCION NO VALIDA\n')
    print('########### MENU ###########')
    print('#\t[1] sumar          #')
    print('#\t[2] restar         #')
    print('#\t[3] graficaTabla   #')
    print('#\t[4] salir          #')
    opcion = input('\nIngrese una opción del menú:\t')
    try:
        opcion=int(opcion)
    except:
        opcion=0
