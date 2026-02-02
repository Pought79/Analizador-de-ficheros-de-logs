import random
def determinaLetra(dni):
    modulo_dni = 23
    letra = 'TRWAGMYFPDXBNJZSQVHLCKE' #Creamos una cadena de carácteres
    return letra[dni % modulo_dni] #Elegimos el elemento el cual es el módulo del número de DNI con el número 23
def esNIFValido(dni):
    return determinaLetra(int(dni[0:8])) == dni[8] #Devolvemos verdadero si la letra devuelta por la función determinaLetra es igual que la letra del DNI
def listaDNI(tamaño):
    numero_minimo_dni = 10000000
    numero_maximo_dni = 99999999
    lista = []
    for i in range(tamaño): #Creamos una lista con el tamaño pasado como parámetro
        numero = random.randint(numero_minimo_dni, numero_maximo_dni) #Generamos un número de DNI aleatorio
        letra = determinaLetra(numero) #Generamos una letra en base al número generado anteriormente
        lista.append(f"{numero}{letra}") #Añadimos a la lista el DNI completo
    return lista #Devolvemos la lista

