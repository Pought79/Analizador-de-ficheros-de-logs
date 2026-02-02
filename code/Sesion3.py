from Sesion1 import *
from Sesion2 import *
import sys

def generarNIE(tamaño): #Función para generar un NIE aleatorio
    lista = []
    for i in range(tamaño): #Creamos una lista de NIE's del tamaño pasado como parámetro
        letra_primera = 'XYZ'
        minimo_nie = 1000000
        maximo_nie = 9999999
        primer_num = random.randint(0, 2) #Elegimos un número aleatorio para luego elegir una de las tres letras 'XYZ'
        numero = random.randint(minimo_nie, maximo_nie) #Elegimos un número entre el mínimo y el máximo de los posibles para un DNI
        letra = determinaLetra(primer_num * 10000000 + numero) #Elegimos una letra para el DNI
        lista.append(f"{letra_primera[primer_num]}{numero}{letra}") #Añadir a la lista el nuevo NIE
    return lista
def generarLista():
    resultado = ""
    numero_tel = random.randint(000000000, 999999999) #Generamos un número de teléfono de 9 dígitos
    cadena_tel = str(numero_tel)
    numero_aleatorio = random.randint(1, 100)

    resultado += f"{cadena_tel[:3]} {cadena_tel[3:6]} {cadena_tel[6:9]};"
    if numero_aleatorio % 8 == 0: #Si el número aleatorio generado es divisible entre 8
        resultado += f"{generarNIE(1)[0]};" #Creamos un NIE
    else:
        resultado += f"{listaDNI(1)[0]};" #Si no, creamos un DNI
    formato = random.randint(1, 3) #Elegimos un formato del 1 al 3, para escribir una fecha
    if formato == 1:
        resultado += escribirFechaForm1()
    elif formato == 2:
        resultado += escribirFechaForm2()
    elif formato == 3:
        resultado += escribirFechaForm3()
    formato = random.randint(1, 3) #Hacemos lo mismo pero con las coordenadas
    if formato == 1:
        resultado += escribirCoordenadasForm1()
    elif formato == 2:
        resultado +=escribirCoordenadasForm2()
    elif formato == 3:
        resultado += escribirCoordenadasForm3()
    resultado += f"{devolverNombreProducto(random.randint(0, 10000))};" #Añadimos el nombre del producto
    resultado += f"{devolverPrecioProductos()}€\n" #Generamos un precio aleatorio
    return resultado #Devolvemos la lista

def devolverNombreProducto(indice):
    try:
        archivo = open('NombresProductos.txt','r')
        lista_productos = []
        while True:
            linea = archivo.readline()
            if not linea:
                break
            else:
                lista_productos.append(linea.strip()) #Vamos leyendo entrada por entrada en el archivo y añadiendo dicha entrada en una lista
        indice = indice % len(lista_productos)
        return lista_productos[indice] #Elegimos un elemento aleatorio de la lista
    except FileNotFoundError:
        print('Ups!', file=sys.stderr)
def devolverPrecioProductos():
    return round(random.uniform(600.0, 1500.0), 2) #Devolver un precio aleatorio del producto
def generarFechaAleatoria(): #Generamos una fecha aleatoria
    año = random.randint(1970, 2024)
    mes = random.randint(1, 12)
    dia = random.randint(1, 31)
    hora = random.randint(1, 23)
    minuto = random.randint(1, 59)
    segundo = random.randint(1, 59)
    listafecha = [año, mes, dia, hora, minuto, segundo]
    while not(diaCorrecto(dia, mes, año)) or not(horaCorrecta(hora, minuto, segundo)):
        año = random.randint(1970, 2024)
        mes = random.randint(1, 12)
        dia = random.randint(1, 31)
        hora = random.randint(1, 23)
        minuto = random.randint(1, 59)
        segundo = random.randint(1, 59)
        listafecha = [año, mes, dia, hora, minuto, segundo]
    return listafecha
def escribirFechaForm1(): #Escribimos la fecha en el formato 1
    listafecha = generarFechaAleatoria()
    return f"{listafecha[0]}-{listafecha[1]:02}-{listafecha[2]:02} {listafecha[3]:02}:{listafecha[4]:02};"
def escribirFechaForm2(): #Escribimos la fecha en el formato 2
    listafecha = generarFechaAleatoria()
    meses = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    if listafecha[3] <= 12:
        return f"{meses[listafecha[1] - 1]} {listafecha[2]:02}, {listafecha[0]:02} {listafecha[3]:02}:{listafecha[4]:02} am;"
    else:
        return f"{meses[listafecha[1] - 1]} {listafecha[2]:02}, {listafecha[0]:02} {listafecha[3]-12:02}:{listafecha[4]:02} pm;"
def escribirFechaForm3(): #Escribimos la fecha en el formato 3
    listafecha = generarFechaAleatoria()
    return f"{listafecha[3]:02}:{listafecha[4]:02}:{listafecha[5]:02} {listafecha[2]:02}/{listafecha[1]:02}/{listafecha[0]:02};"
def generarCoordenadasAleatorias(): #Hacemos lo mismo con las coordenadas
    latitud = random.uniform(-90.0, 90.0)
    latitud = round(latitud, 2)
    longitud = random.uniform(-180.0, 180.0)
    longitud = round(longitud, 2)
    listacoordenadas = [latitud, longitud]
    return listacoordenadas
def escribirCoordenadasForm1():
    listacoordenadas = generarCoordenadasAleatorias()
    return f"{listacoordenadas[0]:02}, {listacoordenadas[1]:02};"
def escribirCoordenadasForm2():
    listacoordenadas = generarCoordenadasAleatorias()
    listacoordenadas[0] = int(listacoordenadas[0]) # Coordenadas Norte o Sur
    listacoordenadas[1] = int(listacoordenadas[1]) # Coordenadas Este u Oeste
    minutos = [random.randint(0, 59), random.randint(0, 59)]
    segundos = [random.uniform(0, 59), random.uniform(0, 59)]
    for i in range(len(segundos)):
        segundos[i] = round(segundos[i], 4)
    if listaCoordenadas[0] >= 0 and listaCoordenadas[1] >= 0:
        return f"{listaCoordenadas[0]:02}°{minutos[0]}‘{segundos[0]}\" N, {listaCoordenadas[1]:02}º{minutos[1]}‘{segundos[1]}\" E;"
    elif listaCoordenadas[0] >= 0 > listaCoordenadas[1]:
        return f"{listaCoordenadas[0]:02}º{minutos[0]}‘{segundos[0]}\" N, {abs(listaCoordenadas[1]):02}º{minutos[1]}‘{segundos[1]}\" W;"
    elif listaCoordenadas[0] < 0 <= listaCoordenadas[1]:
        return f"{abs(listaCoordenadas[0]):02}º{minutos[0]}‘{segundos[0]}\" S, {listaCoordenadas[1]:02}º{minutos[1]}‘{segundos[1]}\" E;"
    else:
        return f"{abs(listaCoordenadas[0]):02}º{minutos[0]}‘{segundos[0]}\" S, {abs(listaCoordenadas[1]):02}º{minutos[1]}‘{segundos[1]}\" W;"
def escribirCoordenadasForm3():
    listacoordenadas = generarCoordenadasAleatorias()
    listacoordenadas[0] = int(listacoordenadas[0]) # Coordenadas Norte o Sur
    listacoordenadas[1] = int(listacoordenadas[1]) # Coordenadas Este u Oeste
    minutos = [random.randint(0, 59), random.randint(0, 59)]
    segundos_entero = [random.randint(0, 59), random.randint(0, 59)]
    segundos_decimal = [random.randint(1, 1000), random.randint(1, 1000)]
    if listacoordenadas[0] >= 0 and listacoordenadas[1] >= 0:
        return f"{listacoordenadas[0]:03}{minutos[0]:02}{segundos_entero[0]:02}.{segundos_decimal[0]:04}N{listacoordenadas[1]:02}{minutos[1]:02}{segundos_entero[1]:02}.{segundos_decimal[1]:04}E;"
    elif listacoordenadas[0] >= 0 > listacoordenadas[1]:
        return f"{listacoordenadas[0]:03}{minutos[0]:02}{segundos_entero[0]:02}.{segundos_decimal[0]:04}N{abs(listacoordenadas[1]):02}{minutos[1]:02}{segundos_entero[1]:02}.{segundos_decimal[1]:04}W;"
    elif listacoordenadas[0] < 0 <= listacoordenadas[1]:
        return f"{abs(listacoordenadas[0]):03}{minutos[0]:02}{segundos_entero[0]:02}.{segundos_decimal[0]:04}S{listacoordenadas[1]:02}{minutos[1]:02}{segundos_entero[1]:02}.{segundos_decimal[1]:04}E;"
    else:
        return f"{abs(listaCoordenadas[0]):03}{minutos[0]:02}{segundos_entero[0]:02}.{segundos_decimal[0]:04}S{abs(listaCoordenadas[1]):02}{minutos[1]:02}{segundos_entero[1]:02}.{segundos_decimal[1]:04}W;"

def escribirArchivo():
    archivo = open('listado_compras.csv','w')
    try:
        numero_lineas_archivo = 50
        for i in range(numero_lineas_archivo):
            archivo.write(str(generarLista())) #Escribir la lista el número de líneas de archivo
        archivo.close()
    except FileNotFoundError:
        print('Ups!', file=sys.stderr)

if __name__ == '__main__':
    escribirArchivo() #Llamamos a la función para escribir en el archivo