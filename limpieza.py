# Tarea 2: limpieza y preprocesamiento

import numpy as np
import pandas as pd

from estadisticas import calcular_media, calcular_moda, calcular_desviacion

# Diccionario con los caracteres que hay que cambiar en los nombres de columnas
REEMPLAZOS = {
    "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u", "ñ": "n",
    " ": "_", "-": "_", "/": "_", ".": "", "(": "", ")": "", "%": "pct",
}


def columnas_numericas(df):
    """Lista con los nombres de las columnas numéricas."""
    return df.select_dtypes(include="number").columns.tolist()


def normalizar_nombre(nombre):
    """Pasa a minúsculas, quita tildes y cambia los espacios por _."""
    nombre = str(nombre).strip().lower()
    for viejo in REEMPLAZOS:
        nombre = nombre.replace(viejo, REEMPLAZOS[viejo])
    return nombre


def renombrar_columnas(df):
    nombres_nuevos = []
    vistos = set()  # para detectar nombres repetidos
    for col in df.columns:
        nuevo = normalizar_nombre(col)
        if nuevo in vistos:
            nuevo = nuevo + "_2"
        vistos.add(nuevo)
        nombres_nuevos.append(nuevo)
    df.columns = nombres_nuevos
    return df


def convertir_tipos(df):
    """Intenta convertir a número las columnas de texto que en realidad son números."""
    numericas = columnas_numericas(df)
    for col in df.columns:
        if col not in numericas:
            try:
                df[col] = pd.to_numeric(df[col])
                print("  Columna '" + col + "' convertida a numérica.")
            except (ValueError, TypeError):
                pass  # es texto de verdad, se queda como está
    return df


def imputar_nan(df):
    """Numéricas -> media. Texto -> moda."""
    numericas = columnas_numericas(df)
    for col in df.columns:
        cantidad = df[col].isna().sum()
        if cantidad > 0:
            lista = df[col].tolist()
            if col in numericas:
                valor = calcular_media(lista)
                tipo = "media"
            else:
                valor = calcular_moda(lista)
                tipo = "moda"
            df[col] = df[col].fillna(valor)
            print("  '" + col + "': " + str(cantidad) + " NaN sustituidos por la " + tipo + " (" + str(valor) + ")")
    return df


def imputar_atipicos(df):
    """Valores a más de 2 desviaciones típicas de la media -> media."""
    total = 0
    for col in columnas_numericas(df):
        lista = df[col].tolist()
        media = calcular_media(lista)
        desviacion = calcular_desviacion(lista)
        if pd.isna(desviacion) or desviacion == 0:
            continue
        limite_inferior = media - 2 * desviacion
        limite_superior = media + 2 * desviacion

        # Si la columna es de enteros, sustituimos por la media redondeada
        sustituto = media
        if df[col].dtype == "int64":
            sustituto = round(media)

        nueva_lista = []
        cambios = 0
        for valor in lista:
            if valor < limite_inferior or valor > limite_superior:
                nueva_lista.append(sustituto)
                cambios = cambios + 1
            else:
                nueva_lista.append(valor)

        if cambios > 0:
            df[col] = nueva_lista
            total = total + cambios
            print("  '" + col + "': " + str(cambios) + " valores atípicos sustituidos por la media (" + str(round(media, 3)) + ")")
    print("  Total de valores atípicos sustituidos:", total)
    return df


def imputar_valores(df):
    """Si hay NaN se imputan; si no hay ninguno, se imputan los valores atípicos."""
    total_nan = df.isna().sum().sum()
    if total_nan > 0:
        print("  Hay " + str(total_nan) + " valores NaN.")
        return imputar_nan(df)
    print("  No hay NaN: se tratan los valores atípicos (a más de 2 desviaciones de la media).")
    return imputar_atipicos(df)
