from temas.basicos.ejercicio_1 import ejercicio_1
import temas.basicos.ejercicio_2 as fn
from temas.graficas.ejercicio_6 import ejercicio_6

def menu_principal():
    while True:
        print('Menú principal')
        print('1.- Ejercicio 1')
        print('2.- Ejercicio 2')
        print('3.- Ejercicio 3')
        print('4.- Ejercicio 4')
        print('5.- Ejercicio 5')
        print('6.- Ejercicio 6')
        print('7.- Ejercicio 7')
        print('8.- Salir')
        op = int(input('Elija opción:'))
        match(op):
            case 1:
                ejercicio_1()
            case 2:
                fn.ejercicio_2()
            case 3:
                pass
            case 4:
                pass
            case 5:
                pass
            case 6:
                ejercicio_6()
            case 7:
                pass
            case 8:
                break
            case _:
                print('Opción no válida')
