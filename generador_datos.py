import pandas as pd
import numpy as np

# --- 1. Configuración del Dataset ---
num_registros = 5000   # Cantidad de filas de datos simulados
M_max = 10000          # Capacidad máxima de la memoria/cola

# Generar diferentes tamaños de cola de forma aleatoria (entre 0 y 10,500)
# para que la IA aprenda a identificar todos los escenarios.
queue_sizes = np.random.randint(0, M_max + 500, num_registros)

# Listas para almacenar las variables simuladas
cpu_usage = []
memory_usage = []
response_time = []
active_connections = []
estados = []

# --- 2. Reglas de Simulación Lógica ---
for q in queue_sizes:
    if q < 0.50 * M_max:
        # ESTADO 0: Estable (La cola está a menos del 50%)
        cpu = np.random.uniform(10, 50)          # CPU bajo/normal (10% - 50%)
        mem = np.random.uniform(20, 50)          # Uso de memoria normal
        resp = np.random.uniform(50, 200)        # Tiempo de respuesta rápido (50-200 ms)
        conn = np.random.randint(100, 500)       # Conexiones activas normales
        estado = 0
        
    elif q < 0.80 * M_max:
        # ESTADO 1: Alerta (La cola está entre el 50% y el 80%)
        cpu = np.random.uniform(50, 80)          # CPU elevado (50% - 80%)
        mem = np.random.uniform(50, 80)          # Memoria llenándose
        resp = np.random.uniform(200, 800)       # Tiempos de respuesta lentos (200-800 ms)
        conn = np.random.randint(500, 1500)      # Aumento de conexiones
        estado = 1
        
    else:
        # ESTADO 2: Crítico (La cola está al 80% o más, a punto del colapso)
        cpu = np.random.uniform(80, 100)         # CPU al límite (80% - 100%)
        mem = np.random.uniform(80, 100)         # Memoria saturada
        resp = np.random.uniform(800, 3000)      # Tiempos de respuesta críticos (hasta 3 seg)
        conn = np.random.randint(1500, 3000)     # Exceso de conexiones (pico de tráfico)
        estado = 2
        
    # Agregar los valores redondeados a las listas
    cpu_usage.append(round(cpu, 2))
    memory_usage.append(round(mem, 2))
    response_time.append(round(resp, 2))
    active_connections.append(conn)
    estados.append(estado)

# --- 3. Construcción y Exportación del CSV ---
# Crear un DataFrame con la librería Pandas
df = pd.DataFrame({
    'cpu_usage': cpu_usage,
    'memory_usage': memory_usage,
    'response_time': response_time,
    'active_connections': active_connections,
    'queue_size': queue_sizes,
    'estado': estados
})

# Guardar el DataFrame como un archivo CSV
df.to_csv('logs_servidor.csv', index=False)

print(f"Éxito: Se generó el dataset 'logs_servidor.csv' con {num_registros} filas de datos simulados.")