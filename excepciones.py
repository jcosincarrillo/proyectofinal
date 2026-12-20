# Excepciones personalizadas del proyecto (Tarea 5)


class DatasetInvalidoError(Exception):
    """El dataset no tiene al menos 100 filas y 8 columnas."""
    pass


class ColumnaNoEncontradaError(Exception):
    """No existe la columna que necesitamos para un cálculo."""
    pass


class SinColumnasNumericasError(Exception):
    """El dataset no tiene ninguna columna numérica."""
    pass
