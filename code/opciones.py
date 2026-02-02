from Sesion7 import *
import sys
def opcion_n(fichero): #Función que devuelve las entradas del fichero válidas y normalizadas
    archivo = open(fichero, 'r')
    while True:
        linea = archivo.readline()
        if not linea: #Nos salimos del bucle en caso de que no haya más líneas
            break
        else:
            diccionario = validarFormatoListadoCompras(linea.strip()) #Llamamos a la función que valida una entrada del listado de compras
            if diccionario is not None: #Si el diccionario no es None
                print(formatearTelefono(diccionario['telefono']) + ';' + formatearNIF(diccionario['nif']) + ';'
                    + formatearFecha(diccionario['instante'], True) + ';' + formatearCoordenadas(diccionario['coordenada'], True) + ';'
                    + diccionario['producto'] + ';' + diccionario['precio']) #Imprimimos la línea
    archivo.close()
def opcion_sphone(telefono, fichero): #Función que devuelve las entradas del fichero válidas y que tengan el nº de teléfono pasado como parámetro
    archivo = open(fichero, 'r')
    while True:
        linea = archivo.readline()
        if not linea:
            break
        else:
            diccionario = validarFormatoListadoCompras(linea.strip())
            dic_telefono = validarTelefono(telefono)
            if diccionario is not None: #Si el diccionario no es None
                mostrado_telefono = formatearTelefono(diccionario['telefono']) #Llamamos a la función "formatearTelefono" para el argumento
                mostrado_telefono1 = formatearTelefono(dic_telefono)           #y para el diccionario de teléfono para el diccionario obtenido
                if mostrado_telefono is None or mostrado_telefono1 is None:
                    continue
                if mostrado_telefono == mostrado_telefono1: #Si diccionario no es None y coinciden ambas cadenas
                    print(formatearTelefono(diccionario['telefono']) + ';' + formatearNIF(diccionario['nif']) + ';'
                        + formatearFecha(diccionario['instante'], True) + ';' + formatearCoordenadas(diccionario['coordenada'], True) + ';'
                        + diccionario['producto'] + ';' + diccionario['precio']) #Imprimimos las entradas que cumplan esta condición
    archivo.close()
def opcion_snif(nif, fichero): #Función que devuelve las entradas del fichero válidas y que tengan el NIF pasado como parámetro
    archivo = open(fichero, 'r')
    while True:
        linea = archivo.readline()
        if not linea:
            break
        else:
            diccionario = validarFormatoListadoCompras(linea.strip())
            if diccionario is not None:
                mostrar_diccionarionif = formatearNIF(diccionario['nif'])
                dic_nif = validarNIF(nif)
                mostrar_nif = formatearNIF(dic_nif)
                if mostrar_nif is None or mostrar_nif is None:
                    continue
                if mostrar_diccionarionif == mostrar_nif: #Hacemos lo mismo que con la función anterior, pero en vez de comparar los teléfonos, comparamos los NIF's
                    print(formatearTelefono(diccionario['telefono']) + ';' + formatearNIF(diccionario['nif']) + ';'
                        + formatearFecha(diccionario['instante'], True) + ';' + formatearCoordenadas(diccionario['coordenada'], True) + ';'
                        + diccionario['producto'] + ';' + diccionario['precio'])
    archivo.close()
def opcion_stime(desde, hasta, fichero): #Función que devuelve las entradas del fichero válidas y que estén entre "desde" y "hasta"
    archivo = open(fichero, 'r')
    while True:
        linea = archivo.readline()
        if not linea:
            break
        else:
            diccionario = validarFormatoListadoCompras(linea.strip())
            diccionario_desde = validarInstanteTemporal(desde)
            diccionario_hasta = validarInstanteTemporal(hasta)
            if diccionario is not None and diccionario_desde is not None and diccionario_hasta is not None:
                desde = formatearFecha(diccionario_desde, True)
                hasta = formatearFecha(diccionario_hasta, True)
                actual = formatearFecha(diccionario['instante'], True)
            else:
                continue
            if diccionario is not None and desde<=actual<=hasta : #Aquí mostramos las líneas las cuales están temporalmente entre la fecha "desde" y la fecha "hasta"
                print(formatearTelefono(diccionario['telefono']) + ';' + formatearNIF(diccionario['nif']) + ';'
                    + formatearFecha(diccionario['instante']) + ';' + formatearCoordenadas(diccionario['coordenada']) + ';'
                    + diccionario['producto'] + ';' + diccionario['precio'])
    archivo.close()
def opcion_slocation(desde, hasta, fichero):
    print(desde, hasta, fichero) #Como no hemos implementado aún la función, nos vamos a limitar a mostrar sus argumentos
