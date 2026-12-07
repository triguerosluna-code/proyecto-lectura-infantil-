# Análisis de Hábitos de Lectura Infantil y Juvenil frente a Pantallas e Inteligencia Artificial

**Autora:** Luna Trigueros Esquivel  
**Curso:** Programación en Python — Proyecto Final (Opción 2: Análisis de Datos)  

---

## 1. Descripción del Problema y Objetivos

El crecimiento acelerado en el uso de dispositivos digitales y herramientas basadas en Inteligencia Artificial (IA) ha modificado los hábitos diarios de estudio, entretenimiento y convivencia en niños y adolescentes. Este proyecto analiza cuantitativamente la relación entre el tiempo de exposición a pantallas, el uso de asistentes de IA, el tiempo dedicado a la lectura diaria y la socialización presencial en estudiantes de entre 8 y 16 años.

### Objetivos
* **Objetivo General:** Evaluar el impacto del uso de pantallas y herramientas de Inteligencia Artificial sobre los hábitos de lectura y el tiempo de socialización en población infantil y juvenil mediante Python.
* **Objetivos Específicos:**
  1. Depurar y validar un conjunto de datos de hábitos de lectura aplicando reglas de integridad con `pandas`.
  2. Calcular métricas estadísticas descriptivas y comparativas según el uso de herramientas de IA y formato de lectura.
  3. Generar visualizaciones claras que permitan responder a las preguntas de investigación planteadas.

---

## 2. Preguntas de Investigación

1. **Relación pantalla–lectura:** ¿Existe una relación inversa entre las horas diarias frente a pantallas y el tiempo dedicado a la lectura en estudiantes de 8 a 16 años?
2. **Impacto en la socialización:** ¿Cómo varía el tiempo diario de socialización presencial entre los estudiantes que utilizan herramientas de IA y quienes no las utilizan?
3. **Preferencia de formato:** ¿Cuál es el formato de lectura predominante (físico, digital o asistido por IA) según el rango de edad del estudiante?

---

## 3. Estructura del Proyecto

```text
proyecto-lectura-infantil-/
├── data/
│   └── datos_lectura.csv                  # Dataset con 155 registros (150 válidos tras limpieza)
├── graficos/
│   ├── 1_distribucion_edad_formato.png    # Histograma apilado de edad por formato
│   ├── 2_pantalla_vs_lectura.png          # Gráfico de dispersión y regresión lineal
│   └── 3_ia_vs_socializacion.png          # Diagrama de cajas de socialización según IA
├── src/
│   ├── __init__.py
│   ├── limpieza.py                        # Carga, validación y depuración de datos
│   └── analizador.py                      # Clase POO AnalizadorLectura (cálculos y gráficos)
├── tests/
│   ├── __init__.py
│   └── test_analizador.py                 # Pruebas unitarias con unittest
├── .gitignore
├── main.py                                # Punto de entrada principal del programa
├── README.md                              # Documentación completa del proyecto
└── requirements.txt                       # Dependencias externas del entorno

## 4. Requisitos e instalacion

lenguaje: Python 3.10 o superior
Librerias requeridas: pandas, matplotlib, seaborn 

