import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración visual
sns.set_theme(style="whitegrid")

# Carga de datos
df = pd.read_csv("data/datos_lectura.csv")

# Inspección rápida
print("--- Primeros 5 registros ---")
print(df.head())

print("\n--- Información general del dataset ---")
print(df.info())

# Ejemplo de gráfico 1: Distribución del tiempo de pantalla vs lectura
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="screen_time_hours", y="reading_time_hours", color="b")
plt.title("Relación entre Tiempo de Pantalla y Tiempo de Lectura")
plt.xlabel("Horas diarias de Pantalla")
plt.ylabel("Horas diarias de Lectura")
plt.tight_layout()
plt.show()
