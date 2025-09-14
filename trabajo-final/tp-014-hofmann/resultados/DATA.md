## Sobre el dataset de entrada y el procesamiento
Este proyecto trabajó con un dataset original de 10.000 filas, donde cada fila representa una medición tomada en intervalos de un segundo (es decir, 10.000 segundos de registros continuos).

A partir de este dataset, se procesaron tres métricas distintas, cada una con una frecuencia de muestreo definida en su archivo de configuración .yaml, expresada en puntos por minuto. Dado que hay 60 segundos en un minuto, la lógica aplicada para obtener los datos finales fue:

intervalo = 60 / frecuencia
→ cada 'intervalo' segundos, se genera un nuevo punto en el archivo final

## Detalle por métrica:

* Calor y Humedad

    * Frecuencia: 10 puntos/minuto
    * Intervalo: 60 / 10 = 6 segundos
    * Resultado esperado: 10.000 / 6 ≈ 1667 filas
    * Resultado real: 1667 filas

* Ruido Corregido

    * Frecuencia: 12 puntos/minuto
    * Intervalo: 60 / 12 = 5 segundos
    * Resultado esperado: 10.000 / 5 = 2000 filas
    * Resultado real: 2000 filas

* Alerta Ambiental

    * Frecuencia: 6 puntos/minuto
    * Intervalo: 60 / 6 = 10 segundos
    * Resultado esperado: 10.000 / 10 = 1000 filas
    * Resultado real: 1000 filas

## Comentarios adicionales

* El comportamiento de los resultados es consistente con la lógica de muestreo establecida.
* El procesamiento respetó tanto la integridad de los datos originales como los parámetros definidos en los archivos de configuración .yaml.
* Si en alguna de las filas correspondientes a los timestamps que queríamos procesar había alguna de las métricas necesarias nula, se aplicó una lógica simple pero efectiva: si el dato faltante estaba al principio del archivo, se buscaba el primer valor válido hacia adelante; en los demás casos, se tomaba el valor no nulo más reciente hacia atrás. Esta estrategia garantizó continuidad en el procesamiento sin perder consistencia.