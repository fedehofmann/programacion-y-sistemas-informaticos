# Revisión de Pares - Análisis Comparativo de Métricas

## Análisis comparativo de resultados

Para la segunda parte del trabajo práctico, utilicé el código de mi compañero para procesar mi propio dataset crudo (`dataset_nro020_n10000.csv`). Luego, comparé los resultados generados por su código con los resultados obtenidos previamente con mi propio código, utilizando exactamente el mismo archivo de entrada. La comparación se realizó sobre las métricas de Calor Húmedo, Ruido Corregido y Alerta Ambiental.

### Calor Húmedo
- **Filas comparadas:** 1667
- **Coincidencia exacta (tolerancia 0.01):** 0.06%
- **Diferencia promedio:** 11.19
- **Diferencia máxima:** 46.42

La coincidencia exacta entre los valores generados por ambos códigos es prácticamente nula, y la diferencia promedio es considerable.

### Ruido Corregido
- **Filas comparadas:** 1000
- **Coincidencia exacta (tolerancia 0.01):** 0.10%
- **Diferencia promedio:** 5.65
- **Diferencia máxima:** 26.77

En la métrica de Ruido Corregido, la coincidencia también es muy baja y las diferencias numéricas son notorias.

### Alerta Ambiental
- **Filas comparadas:** 1000
- **Coincidencia de alertas:** 60.90%
- **Cantidad de alertas detectadas por el código de mi compañero:** 0
- **Cantidad de alertas detectadas por mi código:** 391

En el caso de la métrica de Alerta Ambiental, la diferencia es aún más marcada: el código de mi compañero no detectó ninguna alerta, mientras que mi código detectó 391 alertas.

---

## Análisis de diferencias de criterio en las métricas

### 1. Calor Húmedo

**Mi implementación:**
- Agrupo los datos en intervalos según la frecuencia configurada.
- Para cada grupo, tomo el último valor disponible de temperatura y humedad.
- Calculo el índice como:  
  `calor_humedo = temperatura + 0.1 * humedad`
- El resultado se redondea a dos decimales.

**Implementación de mi compañero:**
- Recorre el dataset saltando de a un intervalo fijo (por ejemplo, cada 6 filas si la frecuencia es 10 puntos/minuto).
- Para cada fila seleccionada, toma la temperatura y humedad de esa fila.
- Si alguno de esos valores es nulo, busca el valor no nulo más cercano:  
  - Si está al principio, busca hacia adelante.  
  - Si está en otra posición, busca hacia atrás.
- Aplica la misma fórmula:  
  `calor_humedo = temperatura + 0.1 * humedad`
- No utiliza agrupamiento real, sino muestreo puntual cada N filas.

**Diferencias concretas:**
- Yo agrupo por intervalos y uso el último valor del grupo; mi compañero toma una sola fila cada intervalo fijo.
- El manejo de valores nulos es más exhaustivo en el código de mi compañero, siempre asegurando que haya un valor válido para cada medición.
- Esto puede generar diferencias importantes si hay muchos valores nulos o si la variabilidad dentro de los grupos es alta.

---

### 2. Ruido Corregido

**Mi implementación:**
- Agrupo los datos en intervalos según la frecuencia.
- Para cada grupo, tomo el último valor de ruido y presión.
- Calculo:  
  `ruido_corregido = ruido - 0.05 * (presion - 1013)`

**Implementación de mi compañero:**
- Igual que en la métrica anterior, recorre el dataset saltando de a un intervalo fijo.
- Para cada fila seleccionada, toma el valor de ruido y presión.
- Si alguno es nulo, busca el valor no nulo más cercano (hacia adelante si está al principio, hacia atrás en otro caso).
- Aplica la misma fórmula:  
  `ruido_corregido = ruido - 0.05 * (presion - 1013)`

**Diferencias concretas:**
- El criterio de muestreo es diferente: yo agrupo y uso el último valor del grupo, mi compañero toma una fila puntual cada intervalo.
- El manejo de nulos es más robusto en el código de mi compañero, lo que puede evitar valores perdidos pero también puede introducir valores de otras partes del dataset.
- Esto puede explicar la diferencia promedio de 5.65 en los resultados.

---

### 3. Alerta Ambiental

**Mi implementación:**
- Para cada grupo, genero una alerta (1) si al menos uno de estos criterios se cumple:
  - Temperatura > 35°C
  - Humedad < 20%
  - Ruido > 90 dB

**Implementación de mi compañero:**
- Para cada fila seleccionada (cada intervalo), toma los valores de temperatura, humedad y ruido (aplicando la misma lógica de búsqueda de nulos).
- Solo genera una alerta (1) si **todas** las condiciones se cumplen simultáneamente:
  - Temperatura > 35°C **y**
  - Humedad < 20% **y**
  - Ruido > 90 dB
- Si no se cumplen todas, el valor es 0.

**Diferencias concretas:**
- Yo genero una alerta si se cumple **al menos una** de las condiciones (criterio inclusivo).
- Mi compañero solo genera alerta si se cumplen **todas a la vez** (criterio excluyente).
- Esto explica por qué mi código detectó 391 alertas y el de mi compañero ninguna: es mucho más difícil que se cumplan las tres condiciones simultáneamente.

---

## Reflexión final

Las diferencias en los resultados se explican por:
- Diferente criterio de agrupamiento/muestreo (agrupamiento vs. muestreo puntual).
- Diferente manejo de valores nulos (mi compañero siempre busca el valor válido más cercano).
- Diferente lógica booleana en la métrica de alerta ambiental (criterio inclusivo vs. excluyente).

Este análisis muestra la importancia de definir y documentar claramente los criterios de procesamiento y las condiciones de activación de alertas, para evitar ambigüedades y asegurar la comparabilidad de los resultados.

---

## Evaluación de tests y factibilidad de integración

### Ejecución y cobertura de los tests

Corrí los casos de test provistos en el repositorio de mi compañero utilizando `python tests.py` y todos los tests fueron superados exitosamente. Los tests cubren:
- Carga de configuración desde YAML.
- Lectura y estructura del CSV.
- Procesamiento de cada métrica (Calor Húmedo, Ruido Corregido, Alerta Ambiental) sobre un dataset ficticio, incluyendo casos con valores nulos y condiciones límite.

Considero que los tests son abarcativos y evalúan tanto la robustez ante datos faltantes como la lógica de cálculo y la cantidad de resultados esperados. Además, validan explícitamente la lógica de imputación de valores nulos y la activación de alertas.

### Factibilidad de conectar una métrica propia

Analicé la posibilidad de integrar una métrica propia (por ejemplo, una versión alternativa de Calor Húmedo) dentro del ecosistema del repositorio recibido. La estructura del código de mi compañero permite heredar de la clase base `Metrica` y definir la lógica de procesamiento en un nuevo método `procesar_datos`. Para lograr una integración completa, sería necesario:
- Crear una nueva clase (por ejemplo, `MetricaCalorHumedo2`) que herede de `Metrica`.
- Implementar la lógica de agrupamiento y cálculo según mi propio criterio.
- Asegurarse de que la nueva clase utilice los métodos de lectura y guardado de datos ya provistos.

No sería necesario modificar el código base del repositorio, ya que la estructura es lo suficientemente flexible para admitir nuevas métricas como subclases.

### Cambios respecto al enunciado y aclaraciones

El código del repositorio implementa fielmente lo pedido en el enunciado en cuanto a la estructura general, el uso de archivos de configuración y la exportación de resultados. Sin embargo, existen diferencias de criterio en la lógica de procesamiento de las métricas, especialmente en la forma de muestreo, el manejo de valores nulos y la lógica de activación de alertas. Estas diferencias no se aclaran explícitamente en el enunciado, lo que puede dar lugar a interpretaciones distintas.

**Conclusión:**
- Los tests son robustos y abarcativos.
- Es factible integrar métricas propias sin modificar el código base.
- El código cumple el enunciado, pero sería recomendable aclarar criterios de procesamiento y activación de alertas para evitar ambigüedades en futuras implementaciones. 