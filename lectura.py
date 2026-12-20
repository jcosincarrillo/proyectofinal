# Tarea 1: lectura y exploración inicial del dataset

import numpy as np
import pandas as pd

from excepciones import DatasetInvalidoError


def cargar_dataset(ruta):
    """Lee el CSV con pandas. Si falla por la codificación, prueba con latin-1."""
    try:
        df = pd.read_csv(ruta)
    except UnicodeDecodeError:
        df = pd.read_csv(ruta, encoding="latin-1")

    # Si el separador era ";" pandas lo lee todo en una sola columna
    if df.shape[1] == 1:
        df = pd.read_csv(ruta, sep=";")
    return df


def validar_dimensiones(df):
    """El enunciado pide al menos 100 filas y 8 columnas."""
    filas = df.shape[0]
    columnas = df.shape[1]
    if filas < 100 or columnas < 8:
        raise DatasetInvalidoError(
            "El dataset tiene " + str(filas) + " filas y " + str(columnas)
            + " columnas (se piden al menos 100 filas y 8 columnas)."
        )


def explorar(df):
    """Muestra primeras y últimas filas, dimensiones y tipos de datos."""
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)

    print("--- Primeras 5 filas ---")
    print(df.head())

    print("\n--- Últimas 5 filas ---")
    print(df.tail())

    print("\n--- Dimensiones ---")
    print("Filas:", df.shape[0])
    print("Columnas:", df.shape[1])

    print("\n--- Tipos de datos ---")
    print(df.dtypes)

    print("\n--- Información general ---")
    df.info()

    print("\n--- Valores nulos (NaN) por columna ---")
    nulos = df.isna().sum()
    if nulos.sum() == 0:
        print("No hay valores NaN.")
    else:
        print(nulos[nulos > 0])
