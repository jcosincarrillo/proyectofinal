# Tarea 3 (parte gráfica): histogramas, diagramas de caja y correlaciones

import os

import matplotlib
matplotlib.use("Agg")  # guarda los gráficos en ficheros en vez de abrir ventanas
import matplotlib.pyplot as plt
import numpy as np


def histogramas(df, columnas, carpeta):
    """Un histograma por cada columna, todos en una misma imagen."""
    n = len(columnas)
    fig, ejes = plt.subplots(1, n, figsize=(4 * n, 4))
    if n == 1:
        ejes = [ejes]
    for i in range(n):
        ejes[i].hist(df[columnas[i]], bins=15)
        ejes[i].set_title(columnas[i])
    fig.tight_layout()
    ruta = os.path.join(carpeta, "histogramas.png")
    fig.savefig(ruta)
    plt.close(fig)
    return ruta


def diagramas_caja(df, columnas, carpeta):
    """Un diagrama de caja por cada columna, todos en una misma imagen."""
    n = len(columnas)
    fig, ejes = plt.subplots(1, n, figsize=(4 * n, 4))
    if n == 1:
        ejes = [ejes]
    for i in range(n):
        ejes[i].boxplot(df[columnas[i]])
        ejes[i].set_title(columnas[i])
    fig.tight_layout()
    ruta = os.path.join(carpeta, "diagramas_caja.png")
    fig.savefig(ruta)
    plt.close(fig)
    return ruta


def correlaciones(df, columnas, carpeta):
    """Calcula las correlaciones, muestra las más fuertes y guarda el mapa de calor."""
    matriz = df[columnas].corr()

    # Lista de tuplas (valor_absoluto, columna1, columna2, valor)
    parejas = []
    for i in range(len(columnas)):
        for j in range(i + 1, len(columnas)):
            valor = matriz.iloc[i, j]
            if not np.isnan(valor):
                parejas.append((abs(valor), columnas[i], columnas[j], valor))
    parejas.sort(reverse=True)

    print("Las 5 parejas de variables más correlacionadas:")
    for pareja in parejas[:5]:
        valor = pareja[3]
        if pareja[0] >= 0.7:
            fuerza = "fuerte"
        elif pareja[0] >= 0.4:
            fuerza = "moderada"
        else:
            fuerza = "débil"
        print("  " + pareja[1] + " y " + pareja[2] + ": " + str(round(valor, 3)) + " (correlación " + fuerza + ")")

    fig, eje = plt.subplots(figsize=(8, 7))
    imagen = eje.imshow(matriz, cmap="coolwarm", vmin=-1, vmax=1)
    eje.set_xticks(range(len(columnas)))
    eje.set_yticks(range(len(columnas)))
    eje.set_xticklabels(columnas, rotation=90)
    eje.set_yticklabels(columnas)
    fig.colorbar(imagen)
    fig.tight_layout()
    ruta = os.path.join(carpeta, "correlaciones.png")
    fig.savefig(ruta)
    plt.close(fig)
    return ruta
