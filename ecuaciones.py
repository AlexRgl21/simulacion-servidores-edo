import numpy as np
import matplotlib.pyplot as plt

# --- 1. Parámetros y Condiciones Iniciales ---
M0 = 100               # Peticiones iniciales
mu_base = 800          # Tasa de procesamiento (peticiones/minuto)
M_max = 10000          # Capacidad máxima
lambda_0 = 500         # Tasa inicial de llegada
a = 50                 # Crecimiento lineal de la tasa

# Parámetros para el "aumento repentino de tráfico" (Pico)
A_pico = 1500          # Amplitud del pico
t_pico = 20            # Minuto en el que ocurre el pico mayor
sigma = 2              # Ancho del pico

# --- 2. Configuración de la simulación numérica ---
dt = 0.1               # Tamaño del paso (h)
t_final = 50           # Minutos totales a simular
tiempos = np.arange(0, t_final + dt, dt)
n_pasos = len(tiempos)

# Arreglos para guardar los datos
M = np.zeros(n_pasos)
lambdas = np.zeros(n_pasos)
mus = np.zeros(n_pasos)

M[0] = M0
lambdas[0] = lambda_0
mus[0] = mu_base

# Variables para guardar los tiempos de alerta
t_alerta, t_critico, t_colapso = None, None, None

# --- 3. Método de Euler iterativo ---
for i in range(n_pasos - 1):
    t = tiempos[i]
    
    # Calcular la tasa de llegada actual (lineal + pico exponencial)
    tasa_llegada = (lambda_0 + a * t) + A_pico * np.exp(-((t - t_pico)**2) / (2 * sigma**2))
    lambdas[i] = tasa_llegada
    
    # Estrategia de Autoescalamiento: aumentar mu si entramos en alerta (50% de M_max)
    mu_actual = mu_base
    if M[i] >= 0.50 * M_max:
        mu_actual = 1600  # Duplicamos la capacidad del servidor
    mus[i] = mu_actual
    
    # Ecuación diferencial: dM/dt = lambda(t) - mu
    dM_dt = tasa_llegada - mu_actual
    
    # Método de Euler: M_n+1 = M_n + h * f(t, M_n)
    M_siguiente = M[i] + dt * dM_dt
    
    # Aplicar la restricción 0 <= M(t) <= M_max
    M_siguiente = max(0, min(M_siguiente, M_max))
    M[i+1] = M_siguiente
    
    # Registrar estados para responder las preguntas de ingeniería
    if t_alerta is None and M_siguiente >= 0.50 * M_max: t_alerta = tiempos[i+1]
    if t_critico is None and M_siguiente >= 0.80 * M_max: t_critico = tiempos[i+1]
    if t_colapso is None and M_siguiente >= M_max: t_colapso = tiempos[i+1]

lambdas[-1] = (lambda_0 + a * tiempos[-1]) + A_pico * np.exp(-((tiempos[-1] - t_pico)**2) / (2 * sigma**2))
mus[-1] = mus[-2]

# --- 4. Resultados y Gráficas ---
print("--- Resultados de la Simulación ---")
print(f"Tiempo de Alerta (50%): {t_alerta:.2f} min" if t_alerta else "No hubo alerta")
print(f"Tiempo de Estado Crítico (80%): {t_critico:.2f} min" if t_critico else "No llegó a estado crítico")
print(f"Tiempo de Colapso (100%): {t_colapso:.2f} min" if t_colapso else "No colapsó")

plt.figure(figsize=(10, 8))

# Gráfica de Tasas
plt.subplot(2, 1, 1)
plt.plot(tiempos, lambdas, 'b-', label='Llegada de peticiones $\lambda(t)$')
plt.plot(tiempos, mus, 'g--', label='Procesamiento del servidor $\mu$')
plt.title('Tasas de Llegada y Procesamiento')
plt.ylabel('Peticiones / minuto')
plt.legend()
plt.grid(True)

# Gráfica de Memoria/Cola
plt.subplot(2, 1, 2)
plt.plot(tiempos, M, 'r-', label='Peticiones acumuladas $M(t)$')
plt.axhline(0.50 * M_max, color='orange', linestyle=':', label='Alerta (50%)')
plt.axhline(0.80 * M_max, color='purple', linestyle=':', label='Crítico (80%)')
plt.axhline(M_max, color='black', linestyle='-', label='Colapso (100%)')
plt.title('Desbordamiento de Memoria')
plt.xlabel('Tiempo (minutos)')
plt.ylabel('Cantidad en cola')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()