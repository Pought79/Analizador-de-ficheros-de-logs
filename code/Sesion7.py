from Sesion6 import *
def formatearTelefono(dic_telefono):
    if dic_telefono is not None:
        return f"{dic_telefono['grupo1']} {dic_telefono['grupo2']} {dic_telefono['grupo3']}" #Devolver la cadena con los tres grupos del diccionario de teléfono
def formatearNIF(dic_nif):
    if dic_nif['letra_inicial'] is not None: #Si no hay letra inicial (no es un NIE)
        return f"{dic_nif['letra_inicial']}{dic_nif['numero']}{dic_nif['letra']};" #Devolvemos una cadena con el diccionario sin letra inicial
    else:
        return f"{dic_nif['numero']}{dic_nif['letra']}" #Si no, devolvemos una cadena con la letra que esté en el diccionario del NIF

def formatearFecha(dic_fecha, normalizar = False): #De normal normalizar va a ser False hasta que explícitamente se haga una llamada a la función en la que se pase "True" como parámetro
    if normalizar: #Si normalizar es "True", el formato será 1
        formato = 1
    else: #Si no, el formato será el del diccionario de la fecha
        formato = dic_fecha['formato']
    if formato == 1: #Devolvemos las cadenas en base al formato establecido
        if dic_fecha['formato'] == 2:
            meses = {'January' : '01', 'February' : '02', 'March': '03', 'April': '04', 'May': '05', 'June': '06', 'July': '07', 'August': '08', 'September': '09', 'October': '10', 'November': '11', 'December': '12'}
            mes = meses[dic_fecha['mes']]
        else:
            mes = dic_fecha['mes']
        return f"{dic_fecha['año']}-{mes}-{dic_fecha['dia']} {dic_fecha['hora']}:{dic_fecha['minuto']}"
    elif formato == 2:
        if int(dic_fecha['hora']) >= 12:
            return f"{dic_fecha['mes']} {dic_fecha['dia']}, {dic_fecha['año']} {dic_fecha['hora'] - 12}:{dic_fecha['minuto']} PM"
        else:
            return f"{dic_fecha['mes']} {dic_fecha['dia']}, {dic_fecha['año']} {dic_fecha['hora']}:{dic_fecha['minuto']} AM"
    elif formato == 3:
        if dic_fecha['formato'] == 2:
            if dic_fecha['hora'] >= 12:
                return f"{int(dic_fecha['hora']) - 12}:{dic_fecha['minuto']}:{dic_fecha['segundos']} {dic_fecha['dia']}/{dic_fecha['mes']}/{dic_fecha['año']}"
        return f"{int(dic_fecha['hora'])}:{dic_fecha['minuto']}:{dic_fecha['segundos']} {dic_fecha['dia']}/{dic_fecha['mes']}/{dic_fecha['año']}"
    else: #Si no hay un diccionario válido, devolver que el formato de fecha es incorrecto
        return 'Formato de fecha incorrecto'

def formatearCoordenadas(dic_coordenada, normalizar = False):
    if normalizar: #Si normalizar es "True", en este caso, ponemos que el formato sea 3
        formato = 3
    else:
        formato = dic_coordenada['formato'] #Si no lo es, entonces el formato será el del diccionario
    if formato == 1: #Devolvemos cadenas escritas con el formato establecido
        return f"{dic_coordenada['latitud']}, {dic_coordenada['longitud']}"
    elif formato == 2:
        return f"{dic_coordenada['latitud_grados']}° {dic_coordenada['latitud_minutos']}‘ {dic_coordenada['latitud_segundos']} {dic_coordenda['norte_sur']}, {dic_coordenada['longitud_grados']}° {dic_coordenada['longitud_minutos']}‘ {dic_coordenada['longitud_segundos']} {dic_coordenda['este_oeste']}"
    elif formato == 3:
        if dic_coordenada['formato'] == 1:
            latitud_grados = int(dic_coordenada['latitud'])  # Tomamos la parte entera
            latitud_minutos = int(60 * abs(dic_coordenada['latitud'] - latitud_grados))  # Tomamos la parte decimal y la pasamos a minutos multiplicando por 60
            latitud_segundos = int(60 * (60 * abs(dic_coordenada['longitud'] - latitud_grados) - latitud_minutos))  # Ahora tomamos la parte decimal de los minutos y lo multiplicamos por 60 para hallar los segundos
            longitud_grados = int(dic_coordenada['longitud'])  # Tomamos la parte entera
            longitud_minutos = int(60 * abs(dic_coordenada['longitud'] - longitud_grados))  # Tomamos la parte decimal y la pasamos a minutos multiplicando por 60
            longitud_segundos = int(60 * (60 * abs(dic_coordenada['longitud'] - longitud_grados) - longitud_minutos))  # Ahora tomamos la parte decimal de los minutos y lo multiplicamos por 60 para hallar los segundos

            if dic_coordenada['latitud'] < 0 and dic_coordenada['longitud'] < 0:
                return f"{abs(latitud_grados)}{abs(latitud_minutos)}{abs(latitud_segundos)}S{abs(longitud_grados)}{abs(longitud_minutos)}{abs(longitud_segundos)}W"
            elif dic_coordenada['latitud'] < 0 <= dic_coordenada['longitud']:
                return f"{abs(latitud_grados)}{abs(latitud_minutos)}{abs(latitud_segundos)}S{longitud_grados}{longitud_minutos}{longitud_segundos}E"
            elif dic_coordenada['latitud'] >= 0 > dic_coordenada['longitud']:
                return f"{latitud_grados}{latitud_minutos}{latitud_segundos}N{abs(longitud_grados)}{abs(longitud_minutos)}{abs(longitud_segundos)}W"
            else:
                return f"{latitud_grados}{latitud_minutos}{latitud_segundos}N{longitud_grados}{longitud_minutos}{longitud_segundos}E"
        else:
            return f"{int(dic_coordenada['latitud_grados'])}{int(dic_coordenada['latitud_minutos'])}{dic_coordenada['latitud_segundos']}{dic_coordenada['norte_sur']}{int(dic_coordenada['longitud_grados'])}{int(dic_coordenada['longitud_minutos'])}{dic_coordenada['longitud_segundos']}{dic_coordenada['este_oeste']}"
    else:
        return 'Formato de coordenadas incorrecto'

def validarFormatoListadoCompras(entrada): #Validamos una entrada del fichero
    campos = entrada.split(';') #Separamos por campos los elementos separados por ";"
    telefono = validarTelefono(campos[0]) #Validamos el teléfono
    nif = validarNIF(campos[1]) #Validamos el NIF
    instante = validarInstanteTemporal(campos[2]) #Validamos el instante temporal
    coordenada = validarCoordenadaGeografica(campos[3]) #Validamos la coordenada geográfica
    producto = campos[4] #No hay producto que validar, así que lo dejamos tal cual
    precio = campos[5] #Lo mismo con el precio
    if telefono and nif and instante and coordenada:
        diccionario = { #Creamos un diccionario con todos los elementos en caso de que todos sean validados correctamente
            'telefono' : telefono,
            'nif' : nif,
            'instante' : instante,
            'coordenada' : coordenada,
            'producto' : producto,
            'precio' : precio
        }
        return diccionario #Devolvemos el diccionario
    else:
        return None #Devolvemos None en el caso de que haya mínimo un campo que no sea validad correctamente