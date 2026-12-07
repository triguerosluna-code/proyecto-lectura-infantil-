"""Punto de entrada principal para el análisis de hábitos de lectura infantil y juvenil."""

from src.analizador import AnalizadorLectura
from src.limpieza import cargar_y_limpiar_datos


def main() -> None:
    """Ejecuta el flujo completo de carga, limpieza, análisis y exportación de gráficos."""
    ruta_dataset = "data/datos_lectura.csv"
    print("=== INICIANDO ANÁLISIS DE HÁBITOS DE LECTURA ===\n")

    try:
        df_limpio = cargar_y_limpiar_datos(ruta_dataset)
        if df_limpio is None or df_limpio.empty:
            print("No se pudo continuar con el análisis debido a problemas con los datos.")
            return

        analizador = AnalizadorLectura(df_limpio, carpeta_graficos="graficos")
        estadisticas = analizador.calcular_estadisticas()

        print("\n--- RESUMEN ESTADÍSTICO ---")
        for clave, valor in estadisticas.items():
            print(f"- {clave}: {valor}")

        print("\n--- GENERANDO VISUALIZACIONES ---")
        rutas = analizador.generar_graficos()
        for ruta in rutas:
            print(f"Gráfico exportado exitosamente en: {ruta}")

        print("\n=== PROCESO FINALIZADO CON ÉXITO ===")

    except Exception as error:
        print(f"Ocurrió un error inesperado durante la ejecución del programa: {error}")


if __name__ == "__main__":
    main()
    