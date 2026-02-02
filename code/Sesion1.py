import random
def esBisiesto(año): #Devolvemos verdadero si el año es bisiesto
    return (año % 100 != 0 or año % 400 == 0) and año % 4 == 0
def diaCorrecto(dia, mes, año):
    dia = int(dia)
    mes = int(mes)
    año = int(año) #Convertimos todas las variables a enteros para garantiar un correcto trabajo con ellas
    if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
        return 0 < dia <= 31 #Si el mes es uno que termina como mucho en 31, establecemos el rango en el que se pueden encontrar los días
    elif mes == 2:
        if esBisiesto(año):
            return 0 < dia <= 29 #Hacemos lo mismo con el mes de febrero, abarcando los casos de que el año es biesiesto o no
        else:
            return 0 < dia <= 28
    elif mes <= 0 or mes > 12: #Si el mes no es un mes en el rango 1-12 (ambos inclusive), devolver falso
        return False
    else:
        return 0 < dia <= 30 #Para los demás meses, hacer lo mismo que en el primer caso pero con 30
def horaCorrecta(hora, minutos, segundos):
    return 0 <= hora < 24 and 0 <= minutos < 60 and 0 <= segundos < 60 #Comprobamos si horas, minutos y segundos están en el rango establecido

def masAntiguo(dia1, mes1, año1, hora1, minutos1, segundos1, dia2, mes2, año2, hora2, minutos2, segundos2):
    if año1 < año2: #Si el primer año es menor que el segundo, devolvemos -1 (el primer instante es el más antiguo)
        return -1
    elif año1 > año2: #En el caso contrario, devolvemos 1 (el segundo instante es más antiguo)
        return 1
    else: #Si los años son iguales, hacemos lo mismo con los meses
        if mes1 < mes2:
            return -1
        elif mes1 > mes2:
            return 1
        else: #Si los meses son iguales, hacemos lo mismo con los días
            if dia1 < dia2:
                return -1
            elif dia1 > dia2:
                return 1
            else: #Si los días son iguales, hacemos lo mismo con las horas
                if hora1 < hora2:
                    return -1
                elif hora1 > hora2:
                    return 1
                else: #Si las horas son iguales, hacemos lo mismo con los minutos
                    if minutos1 < minutos2:
                        return -1
                    elif minutos1 > minutos2:
                        return 1
                    else: #Si los minutos son iguales, hacemos lo mismo con los segundos
                        if segundos1 < segundos2:
                            return -1
                        elif segundos1 > segundos2:
                            return 1
                        else: #Si los segundos son iguales, devolvemos 0 (ambos instantes son iguales)
                            return 0