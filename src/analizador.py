"""Módulo principal de análisis estadístico y generación de visualizaciones."""

import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


class AnalizadorLectura:
    """Clase encargada de procesar métricas y exportar gráficos de hábitos de lectura."""

    def __init__(self, df: pd.DataFrame, carpeta_graficos: str = "graficos") -> None:
        """Inicializa el analizador con un DataFrame limpio y la carpeta de salida.

        Args:
            df (pd.DataFrame): Dataset depurado de hábitos de lectura.
            carpeta_graficos (str): Ruta donde se exportarán las imágenes .png.
        """
        self.df = df
        self.carpeta_graficos = carpeta_graficos
        os.makedirs(self.carpeta_graficos, exist_ok=True)

    def calcular_estadisticas(self) -> dict:
        """Calcula indicadores clave sobre lectura, uso de pantallas y herramientas de IA.

        Returns:
            dict: Diccionario con promedios, máximos, agrupaciones y conteos.
        """
        estadisticas = {
            "total_estudiantes": int(len(self.df)),
            "promedio_horas_lectura": round(float(self.df["reading_time_hours"].mean()), 2),
            "promedio_horas_pantalla": round(float(self.df["screen_time_hours"].mean()), 2),
            "maximo_horas_pantalla": round(float(self.df["screen_time_hours"].max()), 2),
            "lectura_promedio_por_ia": (
                self.df.groupby("ai_tool_user")["reading_time_hours"]
                .mean()
                .round(2)
                .to_dict()
            ),
            "socializacion_promedio_por_ia": (
                self.df.groupby("ai_tool_user")["social_time_hours"]
                .mean()
                .round(2)
                .to_dict()
            ),
            "distribucion_formato": self.df["reading_format"].value_counts().to_dict(),
        }
        return estadisticas

    def generar_graficos(self) -> list[str]:
        """Genera y exporta tres visualizaciones en formato PNG dentro de la carpeta asignada.

        Returns:
            list[str]: Lista con las rutas de los archivos de imagen generados.
        """
        sns.set_theme(style="whitegrid")
        rutas_generadas = []

        # Gráfico 1: Histograma de distribución de edad según formato de lectura
        plt.figure(figsize=(8, 5))
        sns.histplot(
            data=self.df,
            x="age",
            hue="reading_format",
            multiple="stack",
            bins=9,
            palette="Set2",
        )
        plt.title("Distribución de Edad por Formato de Lectura Preferido")
        plt.xlabel("Edad del Estudiante (años)")
        plt.ylabel("Cantidad de Estudiantes")
        ruta_1 = os.path.join(self.carpeta_graficos, "1_distribucion_edad_formato.png")
        plt.tight_layout()
        plt.savefig(ruta_1, dpi=300)
        plt.close()
        rutas_generadas.append(ruta_1)

        # Gráfico 2: Dispersión y regresión entre horas de pantalla y horas de lectura
        plt.figure(figsize=(8, 5))
        sns.regplot(
            data=self.df,
            x="screen_time_hours",
            y="reading_time_hours",
            scatter_kws={"alpha": 0.6, "color": "#2b5c8f"},
            line_kws={"color": "#d95f02"},
        )
        plt.title("Relación entre Tiempo Diario de Pantalla y Tiempo de Lectura")
        plt.xlabel("Horas Diarias frente a Pantallas")
        plt.ylabel("Horas Diarias de Lectura")
        ruta_2 = os.path.join(self.carpeta_graficos, "2_pantalla_vs_lectura.png")
        plt.tight_layout()
        plt.savefig(ruta_2, dpi=300)
        plt.close()
        rutas_generadas.append(ruta_2)

        # Gráfico 3: Diagrama de cajas de socialización según uso de herramientas de IA
        plt.figure(figsize=(8, 5))
        sns.boxplot(
            data=self.df,
            x="ai_tool_user",
            y="social_time_hours",
            hue="ai_tool_user",
            palette="pastel",
            legend=False,
        )
        plt.title("Tiempo Diario de Socialización según Uso de Herramientas de IA")
        plt.xlabel("¿Utiliza Herramientas de Inteligencia Artificial?")
        plt.ylabel("Horas Diarias de Socialización")
        ruta_3 = os.path.join(self.carpeta_graficos, "3_ia_vs_socializacion.png")
        plt.tight_layout()
        plt.savefig(ruta_3, dpi=300)
        plt.close()
        rutas_generadas.append(ruta_3)

        return rutas_generadas
    