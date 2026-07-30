# Simulación de Congestión de Servidores y Desbordamiento de Memoria con Ecuaciones Diferenciales e Inteligencia Artificial

Proyecto desarrollado para la materia de Ecuaciones Diferenciales que modela, simula y predice el desbordamiento de memoria en un servidor web ante picos de tráfico.

## Descripción del Proyecto
El sistema aborda un problema real en la ingeniería de software: cuando un servidor recibe más solicitudes de las que puede procesar ($u$), las peticiones se acumulan en la memoria $M(t)$ hasta provocar un colapso. El proyecto compara tres enfoques:
1. **Solución Analítica:** Resolución matemática exacta mediante una EDO de primer orden y lineal.
2. **Enfoque Numérico:** Simulación computacional implementando el Método de Euler en Python ante picos de tráfico masivos.
3. **Inteligencia Artificial:** Modelo de clasificación entrenado para predecir y detectar estados de alerta y prevenir fallas de manera proactiva.

---

## Estructura del Repositorio
* `ecuaciones.py`: Script con los cálculos analíticos y las fórmulas del modelo matemático.
* `generador_datos.py`: Script encargado de generar los registros de prueba simulando el comportamiento del servidor.
* `logs_servidor.csv`: Dataset con 5,000 registros ficticios de métricas (CPU, memoria, tiempo de respuesta y estado).
* `modelo_ia.py`: Script de Machine Learning (Scikit-Learn) que entrena el modelo de clasificación y genera la matriz de confusión.

---

## Tecnologías y Librerías Utilizadas
* **Python**
* **NumPy / Pandas** (Manipulación de datos y análisis numérico)
* **Scikit-Learn** (Modelo de clasificación y evaluación)
* **Matplotlib** (Gráficas de simulación)

---

## Integrantes
* Brayan Alexander Rangel Trejo
* Diego Angel Romero Guerra
* Cristian Jovany Jimenez Mendez
* Jesus Sanchez Vargas
* Luis Azael Sánchez Villegas
