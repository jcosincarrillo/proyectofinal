# Tarea 3: estadísticas básicas hechas a mano (sin usar mean, median ni std)

import numpy as np
import pandas as pd


def quitar_nan(lista):
    """Devuelve una lista nueva sin los valores NaN."""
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
    """Desviación típica muestral (dividiendo entre n - 1, como hace pandas)."""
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
    """Devuelve un diccionario {valor: veces que aparece}."""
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
    """Devuelve un diccionario {columna: (media, mediana, desviación)}."""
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
    """Guarda el resumen en un fichero de texto."""
    fichero = open(ruta, "w", encoding="utf-8")
    fichero.write("columna;media;mediana;desviacion\n")
    for col in resumen:
        media, mediana, desviacion = resumen[col]
        fichero.write(col + ";" + str(round(media, 3)) + ";"
                      + str(round(mediana, 3)) + ";" + str(round(desviacion, 3)) + "\n")
    fichero.close()
