# Trabajo Práctico Final - Programación y Sistemas Informáticos - HOFMANN (#14)

## Objetivo

El trabajo tiene como propósito procesar datos ambientales recolectados por sensores —como temperatura, humedad, presión y ruido— para generar distintas métricas que puedan ser exportadas en formato .csv. Estas métricas permiten realizar análisis posteriores o integrarse a otros sistemas. Cada métrica tiene su propia lógica de cálculo y puede configurarse externamente a través de un archivo .yaml.

## Autoría

El proyecto fue realizado por el alumno Federico Hofmann como trabajo práctico final de informática, perteneciente al primer año del Msc en Inteligencia Artificial (Universidad de San Andrés).

## Organización del repositorio

El repositorio está estructurado de la siguiente manera:

* main.py: Contiene la clase base Metrica y las clases hijas que definen la lógica específica de cada métrica.
    * class Metrica: Contiene los métodos necesarios para la carga de configuración, lectura de datos y guardado del CSV final.
    * class MetricaCalorHumedo: Calcula el índice de calor húmedo combinando temperatura y humedad.
    * class MetricaRuidoCorregido: Ajusta el nivel de ruido teniendo en cuenta la presión atmosférica.
    * class MetricaAlertaAmbiental: Detecta condiciones ambientales críticas que activan una alerta.
* tests.py: Incluye todos los tests automatizados usando la biblioteca unittest.
    * class TestCodigo: Contiene los tests automatizados para verificar la lógica y el procesamiento de las métricas.
* datos.csv: Archivo con los datos brutos provenientes de los sensores.
* config_calor_humedo.yaml: Configuración para la métrica de calor húmedo.
* config_ruido_corregido.yaml: Configuración para la métrica de ruido corregido.
* config_alerta_ambiental.yaml: Configuración para la métrica de alerta ambiental.
* resultados: Carpeta donde se guardan los archivos .csv generados.
* README.md: Este archivo, con toda la información relevante del proyecto.

Es importante mencionar que todos los archivos .yaml cuentan con dos claves, entrada y salida. La entrada posee el nombre del .csv que contiene las mediciones arrojadas por los sensores (en este caso llamado datos.csv). La salida posee la frecuencia que queremos utilizar (en unidades puntos / minuto) y el nombre del archivo final que queremos crear.

Respecto a la frecuencia, es importante tener en cuenta que cada fila del archivo .csv representa un timestamp en segundos. Como la frecuencia se expresa en puntos por minuto, se utiliza la fórmula 60 / frecuencia para determinar el intervalo de tiempo entre registros en el archivo resultante. Es decir, esta operación indica cada cuántos timestamps se incluirá un nuevo punto de medición, lo que a su vez determina la cantidad total de filas del archivo final. Se amplía la información de esta lógica en el archivo DATA.md.

## Instalación de requerimientos
Este proyecto requiere:

* Python 3
* PyYAML

Para instalar las dependencias, corré por consola:

pip install -r requirements.txt

El resto de las bibliotecas importadas y utilizadas son nativas de python por lo que su importación es redundante.

## Instrucciones para ejecutarlo / ejemplo

Desde una terminal o consola de Python, se puede ejecutar cualquier métrica de la siguiente manera:

1. Importa la clase correspondiente, por ejemplo:

from main import MetricaCalorHumedo

2. Crea el objeto con su ID y el archivo .yaml de configuración:

met = MetricaCalorHumedo(12, "config_calor_humedo.yaml")

3. Lee los datos:

met.leer_datos()

4. Procesa los resultados:

resultados = met.procesar_datos()

5. Guarda los resultados:

met.guardar_csv(resultados)

Esto va a generar un archivo .csv en la ruta especificada por el archivo .yaml.