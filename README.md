# Análisis de estadísticas de jugadores de LaLiga 2018/19

Trabajo final de Programación en Python.

## Miembros del grupo

- _Nombre y apellidos del miembro 1_
- _Nombre y apellidos del miembro 2_

## Dataset

**LaLiga 2018/19 Season Player Stats** (Kaggle, autor: alvarob96)
Fichero utilizado: `laliga_player_stats_spanish.csv`

https://www.kaggle.com/datasets/alvarob96/laliga_2018-19_season_player_stats?select=laliga_player_stats_spanish.csv

El fichero debe estar en `data/laliga_player_stats_spanish.csv`.

## Instrucciones de ejecución

1. Instalar las dependencias (Python 3.9 o superior):

   ```bash
   pip install -r requirements.txt
   ```

2. Ejecutar el proyecto desde la carpeta raíz del repositorio. El único punto de arranque es `main.py`:

   ```bash
   python main.py
   ```

   Opcionalmente se puede indicar otra ruta al CSV: `python main.py ruta/al/fichero.csv`.

Los gráficos (`histogramas.png`, `diagramas_caja.png`, `correlaciones.png`), el resumen estadístico
(`resumen_estadistico.csv`) y el dataset procesado (`dataset_procesado.csv`) se guardan en la carpeta `output/`.

## Estructura del proyecto

| Fichero | Contenido |
|---|---|
| `main.py` | Punto de arranque; orquesta todas las tareas y gestiona las excepciones |
| `lectura.py` | Tarea 1: lectura con pandas, validación (≥ 100 filas y ≥ 8 columnas), head/tail/info |
| `limpieza.py` | Tarea 2: renombrado de columnas, conversión de tipos, imputación de NaN/atípicos |
| `estadisticas.py` | Tarea 3: media, mediana, desviación típica y moda implementadas a mano |
| `graficos.py` | Tarea 3: histogramas, diagramas de caja y correlaciones |
| `manipulacion.py` | Tarea 4: filtros, columnas nuevas y bucles |
| `excepciones.py` | Tarea 5: excepciones personalizadas |

## Decisiones de diseño

- **Imputación**: si hay NaN, las columnas numéricas se rellenan con la media y las de texto con la moda.
  Si no hay ningún NaN, los valores numéricos a más de 2 desviaciones típicas de la media se sustituyen por la media.
- **Estadísticas**: no se usan `mean()`, `median()` ni `std()` de pandas/numpy; son funciones propias
  (la desviación típica es la muestral, n − 1).
- **Columnas nuevas**: `goles_por_90` (goles × 90 / minutos) y `rendimiento` (bajo/medio/alto por terciles).
- **Excepciones**: `DatasetInvalidoError`, `ColumnaNoEncontradaError` y `SinColumnasNumericasError`,
  además de `try-except` en la lectura del fichero.
- No se usan Jupyter Notebooks.
