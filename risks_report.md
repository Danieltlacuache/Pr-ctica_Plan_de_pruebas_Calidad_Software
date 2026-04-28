# Reporte de Riesgos - Sistema IoT con Detección de Anomalías (IA)

## 1. Introducción
El presente reporte identifica los riesgos críticos asociados al desarrollo y despliegue del sistema de telemetría IoT y su componente de Inteligencia Artificial basado en PySpark. La evaluación se realiza mediante una matriz de **Probabilidad × Impacto**, donde la criticidad resultante define la prioridad de atención.

## 2. Metodología de Evaluación
- **Probabilidad (1-5):** Frecuencia estimada de ocurrencia (1: Muy baja, 5: Muy alta).
- **Impacto (1-5):** Gravedad del daño al sistema o negocio (1: Insignificante, 5: Catastrófico).
- **Criticidad:** Resultado de la multiplicación (Probabilidad × Impacto).
    - **1-8:** Riesgo Bajo.
    - **9-14:** Riesgo Medio.
    - **15-25:** Riesgo Alto.

## 3. Matriz de Riesgos

| ID | Riesgo | Probabilidad (1-5) | Impacto (1-5) | Criticidad | Mitigación apoyada por IA / Testing |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **R1** | Falsos positivos del modelo de IA saturando las alertas. | 3 | 4 | **12** | Monitoreo continuo de matriz de confusión; reentrenamiento del *Decision Tree* mensualmente para evitar el *Concept Drift*. |
| **R2** | Caída del Broker MQTT por ráfaga de datos (DDoS). | 2 | 5 | **10** | Ejecución de pruebas de estrés (JMeter/Locust) y configuración de escalado automático del Backend en nube. |
| **R3** | Pérdida de conectividad de dispositivos Edge. | 4 | 3 | **12** | Implementar almacenamiento local temporal (buffer) en el Gateway local para evitar pérdida de datos hacia la IA. |
| **R4** | *Data Leakage* durante el entrenamiento del modelo Spark. | 2 | 4 | **8** | Automatizar la limpieza de datos y asegurar el uso de semilla estática (`seed`) en la función `.randomSplit()`. |

## 4. Estrategias de Mitigación de IA (Detalle)

### R1: Control de Alertas Erróneas
Para mitigar el riesgo de falsos positivos, se implementará un **Modo Shadow (Sombra)** donde la IA clasifica en paralelo sin disparar acciones correctivas hasta que el *False Positive Rate (FPR)* sea menor al 5% de manera consistente.

### R4: Integridad de los Datos de Entrenamiento
El *Data Leakage* es un riesgo crítico en Calidad de Software de IA. Se han establecido pruebas unitarias automatizadas que verifican que los datos del conjunto de prueba (*Test Set*) nunca hayan sido vistos por el modelo durante la fase de ajuste de hiperparámetros.

---
**Fecha de última revisión:** 24 de mayo de 2024
**Responsable de Calidad:** Equipo de QA & Data Engineering