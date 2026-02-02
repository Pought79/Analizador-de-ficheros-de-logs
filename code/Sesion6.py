import regex as re
from Sesion1 import *
from Sesion2 import *
#1) Escribe una función que, dada una cadena de texto con un teléfono, determine si el
#formato es válido y, en caso afirmativo, extraiga el número.
def validarTelefono(ntelefono):
    ntelefono = str(ntelefono)
    telefono = r'^(?P<grupo1>\d{3})\s*(?P<grupo2>\d{3})\s*(?P<grupo3>\d{3})$'
    er_telefono = re.compile(telefono)
    res = er_telefono.fullmatch(ntelefono.rstrip()) #res será el valor que nos dirá si el formato de la cadena es válida
    if res:
        diccionario = {'grupo1' : res.group('grupo1'), 'grupo2' : res.group('grupo2'), 'grupo3' : res.group('grupo3')} #Devolvemos un diccionario con los tres grupos
        return diccionario
    else:
        return None
#2) Escribe una función que, dada una cadena de texto con un NIF, determine si el formato
#es válido y, en caso afirmativo, extraiga el número y la letra y compruebe si es un NIF
#correcto usando las funciones de las sesiones anteriores.
def validarNIF(nif):
    nif = str(nif)
    validar_dni = r'^(?P<numeros>\d{8})(?P<letras>[A-Z])$'
    validar_nie = r'^(?P<letra_inicial>[X|Y|Z])(?P<numeros>\d{7})(?P<letras>[A-Z])$'
    er_nif = re.compile(validar_dni)
    res = er_nif.fullmatch(nif.strip()) #res será el valor que nos dirá si el formato de la cadena es válida
    if res:
        numero = int(res.group('numeros'))
        letra = res.group('letras')
        if letra == determinaLetra(numero): #Miramos si el resultado de determinaLetra es igual a la letra del DNI
            diccionario = {'letra_inicial' : None, 'numero' : str(numero), 'letra' : letra}
            return diccionario
        else:
            return None
    else: #Si res no es válido, intentamos hacer lo mismo con el formato 2 (NIE)
        er_nif = re.compile(validar_nie)
        res = er_nif.fullmatch(nif.strip())
        if res:
            letra_inicial = res.group('letra_inicial')
            numero = res.group('numeros')
            letra = res.group('letras')
            if letra_inicial == 'X':
                numero_total = '0' + numero
            elif letra_inicial == 'Y':
                numero_total = '1' + numero
            elif letra_inicial == 'Z':
                numero_total = '2' + numero
            else:
                return None
            numero_total = int(numero_total)
            if letra == determinaLetra(numero_total): #Hacemos lo mismo en el caso del NIE
                diccionario = {'letra_inicial' : res.group('letra_inicial'), 'numero': numero, 'letra': letra}
                return diccionario
            else:
                return None


#3) Escribe una función que, dada una cadena de texto con un instante temporal,
#determine si el formato es válido y, en caso afirmativo, extraiga el día, el mes y el año,
#la hora, los minutos y los segundos y compruebe si es una fecha y hora válidas usando
#las funciones de las sesiones anteriores.
def validarInstanteTemporal(fecha):
    fecha = str(fecha)
    validar_formato1 = r'^(?P<anio>\d{4})-(?P<mes>(0[1-9]|1[0-2]))-(?P<dia>(0[1-9]|[12]\d|3[01]))\s(?P<horas>([01]\d|2[0-3])):(?P<minutos>([0-5]\d))$'
    validar_formato2 = r'^(?P<mes>January|February|March|April|May|June|July|August|September|October|November|December)\s(?P<dia>[0-2]\d|3[0-1]),\s(?P<anio>\d{4})\s(?P<horas>[0-1]\d|2[0-3]):(?P<minutos>[0-5]\d)\s(?P<maniana_o_tarde>AM|PM|am|pm)$'
    validar_formato3 = r'^(?P<horas>[0-1]\d|2[0-3]):(?P<minutos>[0-5]\d):(?P<segundos>[0-5]\d)\s(?P<dia>[0-2]\d|3[0-1])\/(?P<mes>0[1-9]|1[0-2])\/(?P<anio>\d{4})$'
    er_fecha = re.compile(validar_formato1)
    res = er_fecha.fullmatch(fecha) #res será el valor que nos dirá si el formato de la cadena es válida
    if res:
        año = int(res.group('anio'))
        mes = int(res.group('mes'))
        dia = int(res.group('dia'))
        horas = int(res.group('horas'))
        minutos = int(res.group('minutos'))
        segundos = 0
        if diaCorrecto(dia, mes, año) and horaCorrecta(horas, minutos, segundos): #Si la fecha es correcta, devolver su diccionario correspondiente
            diccionario = {'año' : res.group('anio'), 'mes' : res.group('mes'), 'dia' : res.group('dia'), 'hora' : res.group('horas'), 'minuto' : res.group('minutos'), 'segundos' : str(segundos), 'formato' : 1}
            return diccionario
        else:
            return None
    else: #Si el formato 1 es incorrecto, probamos con el formato 2
        er_fecha = re.compile(validar_formato2)
        res = er_fecha.fullmatch(fecha)
        if res:
            año = int(res.group('anio'))
            dia = int(res.group('dia'))
            horas = int(res.group('horas'))
            minutos = int(res.group('minutos'))
            segundos = 0  # Ponemos un valor válido
            if res.group('maniana_o_tarde') == 'pm' and horas < 12:
                horas = horas + 12
            meses = {'January' : '01', 'February' : '02', 'March' : '03', 'April' : '04', 'May' : '05', 'June' : '06', 'July' : '07', 'August' : '08', 'September' : '09', 'October' : '10', 'November' : '11', 'December' : '12'}
            mes = meses[res.group('mes')]
            if diaCorrecto(dia, mes, año) and horaCorrecta(horas, minutos, segundos): #Si la fecha es correcta, devolver su diccionario correspondiente
                diccionario = {'año': res.group('anio'), 'mes': res.group('mes'), 'dia': res.group('dia'),
                               'hora': res.group('horas'), 'minuto': res.group('minutos'), 'segundos' : str(segundos), 'formato' : 2}
                return diccionario
            else:
                return None
        else: #Si no, lo comprobamos con el formato 3
            er_fecha = re.compile(validar_formato3)
            res = er_fecha.fullmatch(fecha)
            if res:
                año = int(res.group('anio'))
                mes = int(res.group('mes'))
                dia = int(res.group('dia'))
                horas = int(res.group('horas'))
                minutos = int(res.group('minutos'))
                segundos = 0  # Ponemos un valor válido
                if diaCorrecto(dia, mes, año) and horaCorrecta(horas, minutos, segundos): #Si la fecha es correcta, devolver su diccionario correspondiente
                    diccionario = {'año': res.group('anio'), 'mes': res.group('mes'), 'dia': res.group('dia'),
                                   'hora': res.group('horas'), 'minuto': res.group('minutos'), 'segundos' : res.group('segundos'), 'formato' : 3}
                    return diccionario
                else:
                    return None
            else:
                return None

#4) Escribe una función que, dada una cadena de texto con una coordenada geográfica
#determine si el formato es válido y, en caso afirmativo, extraiga la longitud y latitud de
#la coordenada, y compruebe si se trata de un dato correcto.
def validarCoordenadaGeografica(coordenada):
    coordenada = str(coordenada)
    validar_formato1 = r'^((?P<latitud>[+-]?\d{1,2}(\.\d{1,4})?)),\s*(?P<longitud>([+-]?(\d{1,3})(\.\d{1,4})?))$'
    validar_formato2 = r'^(?P<latitud_grados>\d{1,2})º\s*(?P<latitud_minutos>\d{1,2})‘\s*(?P<latitud_segundos>\d{1,2}(\.\d{4})?)\"\s*(?P<norte_sur>N|S),\s*(?P<longitud_grados>\d{1,3})º\s*(?P<longitud_minutos>\d{1,2})‘\s*(?P<longitud_segundos>\d{1,2}(\.\d{4})?)\"\s*(?P<este_oeste>W|E)$'
    validar_formato3 = r'^(?P<latitud_grados>\d{3})(?P<latitud_minutos>\d{2})(?P<latitud_segundos>(\d{2})(\.\d{4})?)(?P<norte_sur>N|S)(?P<longitud_grados>\d{3})(?P<longitud_minutos>\d{2})(?P<longitud_segundos>(\d{2})(\.\d{4})?)(?P<este_oeste>W|E)$'
    er_coordenada = re.compile(validar_formato1)
    res = er_coordenada.fullmatch(coordenada.strip()) #res será el valor que nos dirá si el formato de la cadena es válida
    if res: #Probamos con el formato 1
        if -90 <= float(res.group('latitud')) <= 90 and -180 <= float(res.group('longitud')) <= 180: #Si la latitud y la longitud son correctos, devolver el diccionario
            diccionario = {'latitud' : float(res.group('latitud')), 'longitud' : float(res.group('longitud')), 'formato' : 1}
            return diccionario
        else:
            return None
    else: #Si no es correcto, probamos con el formato 2
        er_coordenada = re.compile(validar_formato2)
        res = er_coordenada.fullmatch(coordenada.strip())
        if res:
            if 0 <= float(res.group('latitud_grados')) <= 90 and float( #Si la latitud y la longitud son correctos, devolver el diccionario
                    res.group('latitud_minutos')) >= 0 and float(res.group('latitud_minutos')) < 60 and float(
                    res.group('latitud_segundos')) >= 0 and float(res.group('latitud_segundos')) < 60 and float(
                    res.group('longitud_grados')) >= 0 and float(res.group('longitud_grados')) <= 180 and float(
                    res.group('longitud_minutos')) >= 0 and float(res.group('longitud_minutos')) < 60 and float(
                    res.group('longitud_segundos')) >= 0 and float(res.group('longitud_segundos')) < 60:
                diccionario = {'latitud_grados': float(res.group('latitud_grados')),
                   'latitud_minutos': float(res.group('latitud_minutos')),
                   'latitud_segundos': float(res.group('latitud_segundos')),
                   'norte_sur' : res.group('norte_sur'),
                   'este_oeste' : res.group('este_oeste'),
                   'longitud_grados': float(res.group('longitud_grados')),
                   'longitud_minutos': float(res.group('longitud_minutos')),
                   'longitud_segundos': float(res.group('longitud_segundos')),
                   'formato' : 2}
                return diccionario
            else:
                return None
        else: #Y si el formato 2 no es correcto, probamos con el formato 3
            er_coordenada = re.compile(validar_formato3)
            res = er_coordenada.fullmatch(coordenada.strip())
            if res:
                if 0 <= float(res.group('latitud_grados')) <= 90 and float( #Si la latitud y la longitud son correctos, devolver el diccionario
                    res.group('latitud_minutos')) >= 0 and float(res.group('latitud_minutos')) < 60 and float(
                    res.group('latitud_segundos')) >= 0 and float(res.group('latitud_segundos')) < 60 and float(
                    res.group('longitud_grados')) >= 0 and float(res.group('longitud_grados')) <= 180 and float(
                    res.group('longitud_minutos')) >= 0 and float(res.group('longitud_minutos')) < 60 and float(
                    res.group('longitud_segundos')) >= 0 and float(res.group('longitud_segundos')) < 60:
                    diccionario = {'latitud_grados': float(res.group('latitud_grados')),
                                'latitud_minutos': float(res.group('latitud_minutos')),
                                'latitud_segundos': float(res.group('latitud_segundos')),
                                'norte_sur' : res.group('norte_sur'),
                                'longitud_grados': float(res.group('longitud_grados')),
                                'longitud_minutos': float(res.group('longitud_minutos')),
                                'longitud_segundos': float(res.group('longitud_segundos')),
                                'este_oeste' : res.group('este_oeste'),
                                'formato' : 3}
                    return diccionario
                else:
                    return None
            else: #Si ningún formato es válido, devolver None
                return None
