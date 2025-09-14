# Programación y Sistemas Informáticos · Entregas Semanales

Este repositorio recopila mis entregas semanales para la materia **Programación y Sistemas Informáticos**, parte del plan de estudios de la **Maestría en Inteligencia Artificial (UBA)**.

Cada archivo refleja ejercicios prácticos y resoluciones progresivas orientadas al desarrollo de habilidades en programación estructurada, manejo de datos, automatización de tareas y análisis computacional con Python.

El objetivo de este repositorio es documentar el aprendizaje adquirido y servir como portafolio técnico de referencia, tanto para fines académicos como profesionales.

> **Nota:** Todos los ejercicios fueron realizados en Python y están organizados por semana de cursada.

---

## Consignas Semanales

A continuación se detallan los ejercicios que resuelven los archivos `.py` incluidos en este repositorio. Las consignas provienen de las entregas semanales del curso.

---

### Semana 02 — Ejercicios de Programación en Python

Archivo correspondiente: `semana_02.py`

Objetivo: Familiarizarse con estructuras básicas y funciones en Python mediante la resolución de ejercicios prácticos.

Ejercicios:

1. **Invertir una lista**  
   Implementar la función `invertir_lista(lista)` que retorne la misma lista en orden inverso.

2. **Conjetura de Collatz**  
   Implementar la función `collatz(nro)` que aplique la conjetur

### Semana 03 — Simulación: Las figuritas del Mundial

Archivo correspondiente: `semana_03.py`

Objetivo: Modelar y simular en Python el llenado de un álbum de figuritas del Mundial, primero comprando figuritas sueltas y luego en paquetes, para estimar cuántas compras se necesitan para completarlo.

Primera parte: Figus sueltas

1. `crear_album(figus_total)`: crea una lista de ceros representando un álbum vacío.
2. `album_incompleto(A)`: devuelve `True` si hay al menos un cero (álbum incompleto).
3. `comprar_figu(figus_total)`: devuelve una figurita aleatoria (índice entre 0 y `figus_total - 1`).
4. `cuantas_figus(figus_total)`: simula la compra de figuritas sueltas hasta llenar el álbum; retorna la cantidad total de compras.
5. Ejecutar `cuantas_figus(figus_total=6)` 1000 veces y calcular el promedio.
6. `experimento_figus(n_repeticiones, figus_total)`: realiza el experimento anterior `n_repeticiones` veces y retorna el promedio de compras.

Segunda parte: Paquetes

7. Simular un paquete aleatorio de 5 figuritas para un álbum de 860.
8. `comprar_paquete(figus_total, figus_paquete)`: genera un paquete aleatorio de `figus_paquete` figuritas.
9. `cuantos_paquetes(figus_total, figus_paquete)`: simula la compra de paquetes hasta llenar el álbum.
10. Ejecutar `cuantos_paquetes(figus_total=860, figus_paquete=5)` al menos 100 veces y calcular el promedio.

Nota: El archivo `semana_03.py` debe poder importarse sin ejecutar código automáticamente, para facilitar el testeo de las funciones.

### Semana 04 — Análisis de arbolado en espacios verdes

Archivos correspondientes: `semana_04.py` y `semana_04.md`

Objetivo: Analizar datos reales del arbolado de la Ciudad de Buenos Aires utilizando herramientas de lectura y procesamiento de archivos CSV en Python.

Ejercicios:

1. `arboles_parque(nombre_archivo, nombre_parque)`: devuelve una lista de diccionarios, uno por árbol presente en el parque especificado.

2. `arbol_mas_popular(nombre_parque)`: indica cuál es la especie de árbol con mayor cantidad de ejemplares en el parque.

3. `n_mas_altos(nombre_parque, n)`: devuelve los `n` árboles más altos del parque dado.

4. `altura_promedio(nombre_parque, especie)`: calcula la altura promedio para una especie específica dentro del parque.

5. Definir funciones auxiliares para responder:

   - Qué parque tiene mayor cantidad de árboles.  
   - Qué parque tiene árboles más altos en promedio.  
   - Qué parque tiene mayor variedad de especies.  
   - Cuál es la especie más común en toda la ciudad.  
   - Cuál es la proporción entre especies exóticas y autóctonas.

Los resultados de esta exploración deben registrarse en un archivo adicional llamado `semana_04.md`, junto con las funciones implementadas.