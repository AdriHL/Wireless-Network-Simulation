\# 📡 Wireless Network Simulation \& Mobility Analysis (Python)



Este proyecto es un simulador de redes inalámbricas desarrollado en Python. Modeliza un entorno de telecomunicaciones con múltiples antenas transmisoras (WiFi 2.4 GHz y 6 GHz) y dispositivos receptores, permitiendo calcular métricas clave de radiofrecuencia (RF) y simular escenarios de movilidad (\*Handover\*).



El objetivo principal es demostrar la aplicación de \*\*Programación Orientada a Objetos (POO)\*\* para la creación de entidades de red y la implementación de algoritmos matemáticos para el cálculo de pérdidas, interferencias y capacidad de canal.



\## 🚀 Características Principales



\* \*\*Modelado Orientado a Objetos:\*\* Clases dedicadas para Transmisores (`TransmitterAntenna`) y Receptores (`RxDevice`) con seguimiento dinámico de estado.

\* \*\*Cálculo de Link Budget:\*\* Implementación de fórmulas de propagación para calcular las Pérdidas en el Espacio Libre (Free Space Path Loss) y la Potencia Recibida basándose en la distancia euclidiana.

\* \*\*Análisis de Interferencias y SINR:\*\* Algoritmos para identificar antenas operando en la misma frecuencia (co-channel interference) y calcular la Relación Señal a Interferencia más Ruido (SINR).

\* \*\*Teorema de Shannon-Hartley:\*\* Cálculo de la capacidad teórica máxima del enlace (en Mbps) en función del ancho de banda y la SINR.

\* \*\*Simulación de Movilidad (Handover):\*\* Script dinámico que simula el movimiento de un receptor a través de un vector de coordenadas, evaluando en tiempo real la potencia de todos los transmisores para conectarse automáticamente a la antena con mejor señal.



\## 🏗️ Estructura del Proyecto



El código está diseñado de forma modular, separando la lógica matemática de la ejecución de los escenarios:



\### 🧮 Core Matemático y Métricas

\* `math\_utils.py`: Utilidades matemáticas para conversión de unidades (Lineal <-> dBm) y cálculo vectorial de distancias espaciales.

\* `metrics.py`: Módulo que concentra las fórmulas de telecomunicaciones (Capacidad, FSPL, SINR, Potencia Recibida).



\### 📻 Entidades de Red (POO)

\* `transmitter\_antenna.py` / `\_nuevo.py`: Define los atributos del transmisor (frecuencia, ganancia, potencia, ancho de banda) y métodos para exportar telemetría a JSON.

\* `rx\_device.py` / `\_nuevo.py`: Define el equipo de usuario (UE), gestionando su posición actual, historial de movimiento (`steps`) y el transmisor al que está vinculado.



\### 🏃‍♂️ Escenarios de Simulación

\* `ejercicio\_examen.py`: Simulación de un escenario estático con 6 transmisores y 3 receptores. Incluye cálculos paralelos y metodologías alternativas de ponderación de interferencia.

\* `prueba\_movilidad\_2.py`: Escenario dinámico donde un receptor se desplaza por diferentes coordenadas, actualizando dinámicamente su \*Link Budget\* y ejecutando traspasos (\*handovers\*) a la mejor antena disponible.



\## 💻 Tech Stack



\* \*\*Lenguaje:\*\* Python 3.x

\* \*\*Librerías estándar:\*\* `math`, `typing`, `json`

\* \*\*Paradigmas:\*\* OOP (Object-Oriented Programming), Modular Design, Mathematical Modeling.



\## ⚙️ Cómo ejecutar las simulaciones



1\. Clona el repositorio en tu entorno local.

2\. Asegúrate de tener Python 3.x instalado.

3\. Para ejecutar el escenario estático:

&#x20;  ```bash

&#x20;  python ejercicio\_examen.py

