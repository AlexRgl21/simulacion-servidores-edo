import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Cargar el dataset que acaban de generar
df = pd.read_csv('logs_servidor.csv') 

# Separar las métricas (X) y el estado que queremos predecir (y)
X = df[['cpu_usage', 'memory_usage', 'response_time', 'active_connections', 'queue_size']]
y = df['estado']

# 2. Dividir los datos: 70% para entrenar la IA y 30% para ponerla a prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 3. Entrenar el modelo de Machine Learning (Random Forest)
print("Entrenando la Inteligencia Artificial...")
modelo_ia = RandomForestClassifier(n_estimators=100, random_state=42)
modelo_ia.fit(X_train, y_train)

# Hacer que la IA intente adivinar los estados del 30% de prueba
predicciones = modelo_ia.predict(X_test)

# 4. Mostrar las métricas de evaluación solicitadas por la rúbrica
print("\n--- Evaluación del Modelo de IA ---")
print(f"Precisión (Accuracy): {accuracy_score(y_test, predicciones) * 100:.2f}%")
print("\nReporte de Clasificación:\n", classification_report(y_test, predicciones))

# Generar la Matriz de Confusión visual
matriz = confusion_matrix(y_test, predicciones)
plt.figure(figsize=(6, 5))
sns.heatmap(matriz, annot=True, fmt='d', cmap='Blues', 
            xticklabels=['Estable (0)', 'Alerta (1)', 'Crítico (2)'], 
            yticklabels=['Estable (0)', 'Alerta (1)', 'Crítico (2)'])
plt.title('Matriz de Confusión - IA del Servidor')
plt.xlabel('Predicción de la IA')
plt.ylabel('Estado Real')
plt.tight_layout()
plt.show()