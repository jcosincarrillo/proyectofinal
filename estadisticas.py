# Tarea 3: estadísticas

import numpy as np
import pandas as pd


def quitar_nan(lista):
    resultado = []
    for valor in lista:
        if not pd.isna(valor):
            resultado.append(valor)
    return resultado


def calcular_media(lista):
    lista = quitar_nan(lista)
    if len(lista) == 0:
        return np.nan
    suma = 0
    for valor in lista:
        suma = suma + valor
    return suma / len(lista)


def calcular_mediana(lista):
    lista = quitar_nan(lista)
    if len(lista) == 0:
        return np.nan
    lista = sorted(lista)
    n = len(lista)
    mitad = n // 2
    if n % 2 == 1:
        return lista[mitad]
    return (lista[mitad - 1] + lista[mitad]) / 2


def calcular_desviacion(lista):
    lista = quitar_nan(lista)
    n = len(lista)
    if n < 2:
        return np.nan
    media = calcular_media(lista)
    suma = 0
    for valor in lista:
        suma = suma + (valor - media) ** 2
    return np.sqrt(suma / (n - 1))


def contar_valores(lista):
    conteo = {}
    for valor in quitar_nan(lista):
        if valor in conteo:
            conteo[valor] = conteo[valor] + 1
        else:
            conteo[valor] = 1
    return conteo


def calcular_moda(lista):
    """Valor que más se repite."""
    conteo = contar_valores(lista)
    moda = None
    maximo = 0
    for valor in conteo:
        if conteo[valor] > maximo:
            maximo = conteo[valor]
            moda = valor
    return moda


def calcular_resumen(df, columnas):
    resumen = {}
    for col in columnas:
        lista = df[col].tolist()
        resumen[col] = (calcular_media(lista), calcular_mediana(lista), calcular_desviacion(lista))
    return resumen


def mostrar_resumen(resumen):
    print("Columna".ljust(30), "Media".rjust(12), "Mediana".rjust(12), "Desv.".rjust(12))
    for col in resumen:
        media, mediana, desviacion = resumen[col]
        print(col.ljust(30), str(round(media, 3)).rjust(12),
              str(round(mediana, 3)).rjust(12), str(round(desviacion, 3)).rjust(12))


def guardar_resumen(resumen, ruta):
    fichero = open(ruta, "w", encoding="utf-8")
    fichero.write("columna;media;mediana;desviacion\n")
    for col in resumen:
        media, mediana, desviacion = resumen[col]
        fichero.write(col + ";" + str(round(media, 3)) + ";"
                      + str(round(mediana, 3)) + ";" + str(round(desviacion, 3)) + "\n")
    fichero.close()
