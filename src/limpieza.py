"""Módulo encargado de la carga y limpieza del dataset de hábitos de lectura."""

import pandas as pd


def cargar_y_limpiar_datos(ruta_csv: str) -> pd.DataFrame | None:
    """Carga un archivo CSV y aplica reglas de limpieza y validación.

    Args:
        ruta_csv (str): Ruta relativa o absoluta hacia el archivo .csv.

    Returns:
        pd.DataFrame | None: DataFrame depurado listo para el análisis,
        o None si ocurre un error al leer o validar el archivo.
    """
    try:
        df = pd.read_csv(ruta_csv)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo en la ruta '{ruta_csv}'.")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: El archivo '{ruta_csv}' está vacío.")
        return None
    except Exception as error:
        print(f"Error inesperado al leer el archivo CSV: {error}")
        return None

    columnas_requeridas = [
        "student_id", "age", "screen_time_hours", "reading_time_hours",
        "ai_tool_user", "social_time_hours", "reading_format"
    ]

    # Verificar que existan todas las columnas esperadas
    for col in columnas_requeridas:
        if col not in df.columns:
            print(f"Error de formato: Falta la columna obligatoria '{col}'.")
            return None

    registros_iniciales = len(df)

    # 1. Eliminar filas con valores nulos
    df = df.dropna(subset=columnas_requeridas)

    # 2. Eliminar registros duplicados por identificador de estudiante
    df = df.drop_duplicates(subset=["student_id"], keep="first")

    # 3. Filtrar rangos válidos de edad (8 a 16 años) y horas (0 a 24 h)
    df = df[(df["age"] >= 8) & (df["age"] <= 16)]
    df = df[(df["screen_time_hours"] >= 0) & (df["screen_time_hours"] <= 24)]
    df = df[(df["reading_time_hours"] >= 0) & (df["reading_time_hours"] <= 24)]
    df = df[(df["social_time_hours"] >= 0) & (df["social_time_hours"] <= 24)]

    # Reiniciar el índice tras el filtrado
    df = df.reset_index(drop=True)
    registros_finales = len(df)

    print(
        f"Limpieza completada: {registros_iniciales} registros leídos -> "
        f"{registros_finales} registros válidos ({registros_iniciales - registros_finales} depurados)."
    )
    return df
