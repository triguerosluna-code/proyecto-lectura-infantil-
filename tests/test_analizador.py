"""Pruebas unitarias para validar la limpieza de datos y el análisis estadístico."""

import os
import shutil
import unittest
import pandas as pd
from src.analizador import AnalizadorLectura
from src.limpieza import cargar_y_limpiar_datos


class TestAnalizadorLectura(unittest.TestCase):
    """Suite de pruebas unitarias para el proyecto de análisis de lectura."""

    def setUp(self) -> None:
        """Prepara un DataFrame de prueba válido antes de cada test."""
        self.df_prueba = pd.DataFrame({
            "student_id": ["T01", "T02", "T03"],
            "age": [10, 12, 14],
            "screen_time_hours": [2.0, 4.0, 6.0],
            "reading_time_hours": [2.0, 1.5, 0.5],
            "ai_tool_user": ["No", "Sí", "Sí"],
            "social_time_hours": [3.5, 2.0, 1.5],
            "reading_format": ["Físico", "Digital", "Asistido por IA"],
        })
        self.carpeta_test = "graficos_test"

    def tearDown(self) -> None:
        """Elimina archivos temporales generados durante las pruebas."""
        if os.path.exists(self.carpeta_test):
            shutil.rmtree(self.carpeta_test)

    def test_archivo_inexistente_retorna_none(self) -> None:
        """Verifica que al pasar una ruta inexistente la función maneje el error y devuelva None."""
        resultado = cargar_y_limpiar_datos("data/archivo_que_no_existe.csv")
        self.assertIsNone(resultado)

    def test_calcular_estadisticas_estructura_y_valores(self) -> None:
        """Verifica que calcular_estadisticas devuelva un diccionario con los cálculos esperados."""
        analizador = AnalizadorLectura(self.df_prueba, carpeta_graficos=self.carpeta_test)
        stats = analizador.calcular_estadisticas()

        self.assertIsInstance(stats, dict)
        self.assertEqual(stats["total_estudiantes"], 3)
        self.assertEqual(stats["maximo_horas_pantalla"], 6.0)
        self.assertIn("distribucion_formato", stats)

    def test_generar_graficos_crea_tres_archivos_png(self) -> None:
        """Verifica que generar_graficos exporte exactamente 3 imágenes en la carpeta de salida."""
        analizador = AnalizadorLectura(self.df_prueba, carpeta_graficos=self.carpeta_test)
        rutas = analizador.generar_graficos()

        self.assertEqual(len(rutas), 3)
        for ruta in rutas:
            self.assertTrue(os.path.exists(ruta))


if __name__ == "__main__":
    unittest.main()
    