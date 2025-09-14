# TEST.md

## Enfoque general

Para asegurarme de que la lógica del programa se ejecuta correctamente y que los resultados generados tienen sentido según las configuraciones establecidas, desarrollé una suite de tests utilizando la biblioteca `unittest`.

En lugar de usar directamente el dataset real (`datos.csv`), opté por generar un dataset ficticio personalizado con la ayuda de un modelo de lenguaje (LLM). Esta decisión me permitió tener un control total sobre los casos que quería validar, incluyendo la distribución de valores nulos, los patrones de datos y los escenarios límite. De esta forma, pude diseñar pruebas más precisas, con valores esperados claros, lo que me dio mayor seguridad a la hora de validar la lógica de las funciones de procesamiento.

---

## Casos evaluados y su justificación

### 1. Carga de configuración desde YAML

**Objetivo:** Verificar que la clase `MetricaCalorHumedo` cargue correctamente los valores desde su archivo `.yaml`.

**Qué validé:**

- Que el `id_metrica` se cargue correctamente.
- Que la frecuencia definida en el archivo YAML sea leída con precisión.
- Que el tipo de dato de la frecuencia sea `int`.

> **Justificación:** La configuración YAML es un punto central del programa. Si no se lee correctamente, toda la lógica posterior puede fallar o arrojar resultados inconsistentes.

---

### 2. Lectura del archivo CSV

**Objetivo:** Confirmar que los datos del archivo CSV se cargan correctamente en la estructura esperada (`self.datos`).

**Qué validé:**

- Que `self.datos` sea una lista.
- Que cada elemento de esa lista sea un diccionario.
- Que la lista no esté vacía.
- Que las claves esperadas (`temperatura`, `humedad`, `ruido`) estén presentes.

> **Justificación:** Estos datos son la base para todas las métricas, por lo que es crítico validar su estructura y contenido.

---

### 3. Procesamiento de la métrica Calor y Humedad

**Objetivo:** Validar la lógica de cálculo de la métrica combinada de calor y humedad.

**Qué validé:**

- Que el número de resultados coincida con el esperado según la frecuencia de muestreo.
- Que el cálculo de `valor = temperatura + 0.1 * humedad` sea correcto.
- Que se completen correctamente los valores nulos (buscando hacia adelante si está al inicio, hacia atrás en otros casos).

> **Justificación:** Esta métrica incluye una lógica combinada y requiere una estrategia clara de imputación de valores faltantes. Por eso, testearla a fondo era clave.

---

### 4. Procesamiento de la métrica Ruido Corregido

**Objetivo:** Verificar que el ajuste del ruido con la presión atmosférica se realice correctamente.

**Qué validé:**

- Que se respete la frecuencia esperada en la cantidad de filas resultantes.
- Que se aplique bien la fórmula: `ruido - 0.05 * (presion - 1013)`.
- Que se completen correctamente las presiones faltantes (buscando hacia atrás).

> **Justificación:** Esta métrica aplica una fórmula con referencia a un valor externo (presión estándar), lo cual podía introducir errores si no se completaban bien los datos faltantes.

---

### 5. Procesamiento de la métrica Alerta Ambiental

**Objetivo:** Comprobar que se active correctamente la alerta ante condiciones críticas.

**Qué validé:**

- Que se genere la cantidad correcta de resultados según la frecuencia.
- Que la lógica booleana de alerta (`1` o `0`) funcione bien dependiendo de temperatura, humedad y ruido.
- Que se testee tanto para condiciones normales como para disparo de alerta.

> **Justificación:** Esta es la única métrica que no devuelve un valor numérico sino una alerta binaria. Asegurar que las condiciones se evalúan correctamente era fundamental.

---

## Consideraciones finales

- Cada test cubre no solo el resultado final esperado, sino también casos con valores nulos, para asegurar robustez.
- Si bien el dataset real podría haber sido suficiente, usar un dataset ficticio me dio la posibilidad de escribir tests mucho más controlados y claros.
- Los tests se pueden correr fácilmente con `python tests.py` desde consola.