# Punto de arranque del proyecto: estadísticas de jugadores de LaLiga 2018/19
#
# Uso:
#   python main.py                       (usa data/laliga_player_stats_spanish.csv)
#   python main.py ruta/al/fichero.csv   (usa otro CSV)

import os
import sys

import numpy as np
import pandas as pd

import estadisticas
import graficos
import lectura
import limpieza
import manipulacion
from excepciones import DatasetInvalidoError, ColumnaNoEncontradaError, SinColumnasNumericasError

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_CSV = os.path.join(CARPETA, "data", "laliga_player_stats_spanish.csv")
CARPETA_SALIDA = os.path.join(CARPETA, "output")


def titulo(texto):
    print("\n" + "=" * 60)
    print(texto)
    print("=" * 60)


def main():
    ruta = RUTA_CSV
    if len(sys.argv) > 1:
        ruta = sys.argv[1]

    if not os.path.exists(CARPETA_SALIDA):
        os.makedirs(CARPETA_SALIDA)

    try:
        titulo("1. LECTURA Y EXPLORACIÓN INICIAL")
        df = lectura.cargar_dataset(ruta)
        lectura.validar_dimensiones(df)
        lectura.explorar(df)

        titulo("2. LIMPIEZA Y PREPROCESAMIENTO")
        df = limpieza.renombrar_columnas(df)
        print("Columnas:", list(df.columns))
        print("Conversión de tipos:")
        df = limpieza.convertir_tipos(df)
        print("Imputación:")
        df = limpieza.imputar_valores(df)

        titulo("3. ANÁLISIS EXPLORATORIO")
        numericas = limpieza.columnas_numericas(df)
        resumen = estadisticas.calcular_resumen(df, numericas)
        estadisticas.mostrar_resumen(resumen)
        estadisticas.guardar_resumen(resumen, os.path.join(CARPETA_SALIDA, "resumen_estadistico.csv"))

        # Para que los gráficos se vean bien usamos solo las 6 primeras columnas numéricas
        para_graficos = numericas[:6]
        print("\nGráficos guardados:")
        print(" ", graficos.histogramas(df, para_graficos, CARPETA_SALIDA))
        print(" ", graficos.diagramas_caja(df, para_graficos, CARPETA_SALIDA))
        print()
        print(" ", graficos.correlaciones(df, numericas[:12], CARPETA_SALIDA))

        titulo("4. MANIPULACIÓN CON CONDICIONALES Y BUCLES")
        manipulacion.aplicar_filtros(df)
        df = manipulacion.crear_columnas(df)
        manipulacion.calculos_con_bucles(df)

        df.to_csv(os.path.join(CARPETA_SALIDA, "dataset_procesado.csv"), index=False)
        print("\nDataset procesado guardado en la carpeta output.")

    except FileNotFoundError:
        print("ERROR: no se encuentra el fichero '" + ruta + "'.")
        print("Descarga el CSV de Kaggle y ponlo en la carpeta data (mira el README).")
    except DatasetInvalidoError as error:
        print("ERROR de dataset:", error)
    except (ColumnaNoEncontradaError, SinColumnasNumericasError) as error:
        print("ERROR de análisis:", error)
    except Exception as error:
        print("ERROR inesperado:", error)
    else:
        print("\nProyecto ejecutado correctamente.")
    finally:
        print("Fin de la ejecución.")


if __name__ == "__main__":
    main()
