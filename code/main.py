from opciones import *
import sys

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Uso: python script.py <opción> [argumentos]") #Si el número de argumentos es menor que 2, imprimir los argumentos pasados
    else:
        opcion = sys.argv[1]
        if opcion == "-n" and len(sys.argv) == 3:
            opcion_n(sys.argv[2]) #Llamamos a la función de opción -n
        elif opcion == "-sphone" and len(sys.argv) == 4:
            opcion_sphone(sys.argv[2], sys.argv[3]) #Llamamos a la función de opción -sphone
        elif opcion == "-snif" and len(sys.argv) == 4:
            opcion_snif(sys.argv[2], sys.argv[3]) #Llamamos a la función de opción -snif
        elif opcion == "-stime" and len(sys.argv) == 5:
            opcion_stime(sys.argv[2], sys.argv[3], sys.argv[4]) #Llamamos a la función de opción -stime
        elif opcion == "-slocation" and len(sys.argv) == 5:
            opcion_slocation(sys.argv[2], sys.argv[3], sys.argv[4]) #Llamamos a la función de opción -slocation
        else:
            print("Opción no válida o número incorrecto de argumentos.") #En cualquier otro caso, imprimir que no es válido
