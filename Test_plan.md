
## •  Objetivo: 

    Validar la conectividad, ingesta de datos, y precisión del modelo de Machine Learning (Decision Tree) del sistema IoT, asegurando la detección oportuna de anomalías.

## •  Alcance:

    •	Edge/Gateway: Pruebas de conectividad MQTT/LoRaWAN, encriptación y formato de payloads.
    •	Cloud: Ingesta de datos en Base de Datos Time-series y disponibilidad de la API REST.
    •	IA: Evaluación de precisión y falsos positivos del modelo de Decision Tree en PySpark.
    •	Cliente: Pruebas UI/UX del dashboard web/móvil.

## •  Entornos: 

    Python (PySpark) para IA, GitHub Actions para CI/CD, Entorno Staging para el Broker MQTT.

## •  Criterios de Aceptación: 

    El modelo IA debe mantener un F1-Score $> 0.90$ (como el de tu notebook). Pérdida de paquetes de red $< 1\%$.


## Estrategia de Validación del Modelo (Decision Tree):

## Train/Test Split: 

Se utilizó la función .randomSplit([0.8, 0.2]) en PySpark para dividir el dataset generado (que contiene anomalías sintéticas).

## Despliegue en Shadow Mode: 

Inicialmente, el modelo correrá en modo sombra, escuchando el tráfico MQTT del IoT y registrando anomalías en los logs sin disparar alertas al cliente, para medir su eficacia sin afectar la operación real.

## Active Learning: 

Se implementó un ciclo donde los falsos positivos detectados por el modelo son etiquetados manualmente por el equipo de QA para reentrenar el modelo y mejorar su F1-Score.