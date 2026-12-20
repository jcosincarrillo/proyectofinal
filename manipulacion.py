# Tarea 4: manipulación de datos con condicionales y bucles

from estadisticas import calcular_media, calcular_desviacion, calcular_mediana, contar_valores
from limpieza import columnas_numericas
from excepciones import ColumnaNoEncontradaError, SinColumnasNumericasError


def buscar_columna(df, palabras):
    """Busca una columna numérica cuyo nombre contenga alguna de las palabras."""
    numericas = columnas_numericas(df)
    for palabra in palabras:
        for col in numericas:
            if palabra in col:
                return col
    raise ColumnaNoEncontradaError("No hay ninguna columna con: " + str(palabras))


def obtener_columna(df, palabras):
    """Como buscar_columna, pero si no la encuentra usa la primera columna numérica."""
    try:
        return buscar_columna(df, palabras)
    except ColumnaNoEncontradaError:
        numericas = columnas_numericas(df)
        if len(numericas) == 0:
            raise SinColumnasNumericasError("El dataset no tiene columnas numéricas.")
        print("  (aviso) No se encontró columna con " + str(palabras) + ", se usa '" + numericas[0] + "'")
        return numericas[0]


def primera_columna_texto(df):
    """Primera columna que no es numérica (normalmente el nombre del jugador)."""
    numericas = columnas_numericas(df)
    for col in df.columns:
        if col not in numericas:
            return col
    return df.columns[0]


def columna_categorias(df):
    """Primera columna de texto con pocos valores distintos (equipo, posición...)."""
    numericas = columnas_numericas(df)
    for col in df.columns:
        if col not in numericas and df[col].nunique() < len(df) / 3 and df[col].nunique() > 1:
            return col
    return None


def aplicar_filtros(df):
    print("--- Filtros ---")
    col_goles = obtener_columna(df, ["goles", "goals"])
    col_min = obtener_columna(df, ["minutos", "minutes"])

    # Filtro 1: valores por encima de la media + 1 desviación
    lista = df[col_goles].tolist()
    limite = calcular_media(lista) + calcular_desviacion(lista)
    filtro1 = df[df[col_goles] > limite]
    print("Filas con " + col_goles + " > " + str(round(limite, 2)) + ": " + str(len(filtro1)))

    # Filtro 2: dos condiciones a la vez
    mediana = calcular_mediana(df[col_min].tolist())
    filtro2 = df[(df[col_goles] > 0) & (df[col_min] >= mediana)]
    print("Filas con " + col_goles + " > 0 y " + col_min + " >= " + str(mediana) + ": " + str(len(filtro2)))

    # Filtro 3: por la categoría más frecuente (usamos un diccionario y un set)
    col_cat = columna_categorias(df)
    if col_cat is not None:
        conteo = contar_valores(df[col_cat].tolist())
        distintos = set(df[col_cat].tolist())
        mas_frecuente = None
        maximo = 0
        for categoria in conteo:
            if conteo[categoria] > maximo:
                maximo = conteo[categoria]
                mas_frecuente = categoria
        print("La columna '" + col_cat + "' tiene " + str(len(distintos)) + " valores distintos.")
        print("El más frecuente es '" + str(mas_frecuente) + "' con " + str(maximo) + " filas.")
        print("Conteo completo:", conteo)
    return filtro1


def crear_columnas(df):
    print("--- Nuevas columnas ---")
    col_goles = obtener_columna(df, ["goles", "goals"])
    col_min = obtener_columna(df, ["minutos", "minutes"])

    # Columna 1: goles cada 90 minutos
    goles_por_90 = []
    for i in range(len(df)):
        goles = df[col_goles].iloc[i]
        minutos = df[col_min].iloc[i]
        if minutos > 0:
            goles_por_90.append(round(goles * 90 / minutos, 3))
        else:
            goles_por_90.append(0)
    df["goles_por_90"] = goles_por_90
    print("Creada 'goles_por_90' = " + col_goles + " * 90 / " + col_min)

    # Columna 2: etiqueta alto / medio / bajo
    media = calcular_media(goles_por_90)
    desviacion = calcular_desviacion(goles_por_90)
    rendimiento = []
    for valor in goles_por_90:
        if valor > media + desviacion:
            rendimiento.append("alto")
        elif valor >= media:
            rendimiento.append("medio")
        else:
            rendimiento.append("bajo")
    df["rendimiento"] = rendimiento
    print("Creada 'rendimiento':", contar_valores(rendimiento))
    return df


def calculos_con_bucles(df):
    print("--- Bucles ---")

    # Bucle sobre columnas: mínimo, máximo y rango (guardados en tuplas)
    print("Mínimo, máximo y rango de cada columna numérica:")
    for col in columnas_numericas(df):
        minimo = df[col].min()
        maximo = df[col].max()
        resultado = (float(minimo), float(maximo), float(maximo - minimo))
        print("  " + col + ": " + str(resultado))

    # Bucle sobre filas: top 5 jugadores por goles_por_90
    col_min = obtener_columna(df, ["minutos", "minutes"])
    col_nombre = primera_columna_texto(df)
    mediana = calcular_mediana(df[col_min].tolist())
    candidatos = []
    for i in range(len(df)):
        if df[col_min].iloc[i] >= mediana:
            candidatos.append((df["goles_por_90"].iloc[i], df[col_nombre].iloc[i]))
    candidatos.sort(reverse=True)

    print("\nTop 5 por goles_por_90 (con " + col_min + " >= " + str(mediana) + "):")
    posicion = 1
    for candidato in candidatos[:5]:
        print("  " + str(posicion) + ". " + str(candidato[1]) + ": " + str(candidato[0]))
        posicion = posicion + 1
