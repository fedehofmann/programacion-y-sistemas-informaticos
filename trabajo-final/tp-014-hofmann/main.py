# Importo bibliotecas
import csv
import yaml

class Metrica():
    def __init__(self, id_metrica, configuracion):
        self.id_metrica = id_metrica
        self.configuracion = configuracion

        # Leo configuración desde el archivo .yaml
        with open(configuracion, 'r') as file:
            self.config = yaml.safe_load(file) # yaml guarda datos en forma de pares clave-valor (símil diccionario)

        # Extraigo rutas y frecuencia desde el diccionario, features que van a ser usadas más adelante en los distintos métodos
        self.ruta_csv = self.config['entrada']['archivo_datos'] # Creo una variable propia del objeto llamada ruta_csv
        self.ruta_salida = self.config['salida']['nombre_archivo'] # Creo otra variable propia del objeto llamada ruta_salida
        self.frecuencia = self.config['salida']['puntos_minuto'] # Creo otra variable propia del objeto llamada frecuencia

        # Inicializo una lista vacía para guardar los datos
        self.datos = [] # Lista propia del objeto para guardar los datos leídos del CSV

    def leer_datos(self):
        # Leo los datos del CSV como lista de diccionarios
        with open(self.ruta_csv, 'r', newline='') as f:
            lector = csv.DictReader(f)
            for fila in lector:
                self.datos.append(fila)

    def imprimir_csv(self): # Método provisorio para verificar que esté trayendo bien las cosas
      print(self.datos)

    def guardar_csv(self, lista_resultados):
      with open(self.ruta_salida, 'w', newline='') as archivo_csv:
          nombres_columnas = ['timestamp', 'id_metrica', 'numero_medida', 'valor']
          escritor = csv.DictWriter(archivo_csv, fieldnames=nombres_columnas)
          escritor.writeheader()
          for fila in lista_resultados:
              escritor.writerow(fila)


class MetricaCalorHumedo(Metrica):
    def procesar_datos(self):
        resultados = [] # Esta es la lista de diccionarios (en principio vacía, que voy a ir completando a medida que avanzo en los distintos timestamps)
        # La frecuencia está en unidades puntos/minuto --> 1 minuto = 60s --> intervalo = 60 / frecuencia
        intervalo = int(60 / self.frecuencia)
        for i in range(0, len(self.datos), intervalo): # Recorro la lista de diccionarios (timestamps dando pasos del tamaño intervalo)
            fila = self.datos[i] # Cada fila es un diccionario diferente
            temperatura = fila['temperatura']
            humedad = fila['humedad']

            # Si el valor de temperatura es nulo, tengo que buscar el valor observado más cercano no nulo
            if temperatura == '' or temperatura is None:
                if i == 0: # Si estoy en la primera fila, no puedo mirar hacia atrás, así que busco hacia adelante
                    for x in range(i, len(self.datos)): # Voy hasta el final de la lista para garantizarme encontrar alguno
                        fila_2 = self.datos[x]
                        temp_2 = fila_2['temperatura']
                        if temp_2 != '' and temp_2 is not None:
                            temperatura = float(temp_2)
                            break # Corto apenas encuentro el primer valor válido
                if i != 0: # En cualquier otra fila, busco hacia atrás
                    for x in range(i - 1, -1, -1):  # Recorro en reversa desde i-1 hasta 0 inclusive, en sentido derecha izquierda por lo que me sirve guardar el primer valor que encuentre y cortar el ciclo
                        temp_2 = self.datos[x]['temperatura']
                        if temp_2 != '' and temp_2 is not None:
                            temperatura = float(temp_2)
                            break # Corto apenas encuentro el primer valor válido

            else:
                temperatura = float(temperatura) # Lo quiero guardar como float por eso agrego esta condición final

            # Aplico la misma lógica de búsqueda hacia adelante o atrás para humedad
            if humedad == '' or humedad is None:
                if i == 0:
                    for x in range(i, len(self.datos)):
                        fila_2 = self.datos[x]
                        hum_2 = fila_2['humedad']
                        if hum_2 != '' and hum_2 is not None:
                            humedad = float(hum_2)
                            break
                if i != 0:
                    for x in range(i - 1, -1, -1):
                        hum_2 = self.datos[x]['humedad']
                        if hum_2 != '' and hum_2 is not None:
                            humedad = float(hum_2)
                            break

            else:
                humedad = float(humedad)

            # Aplico la fórmula pedida para sintetizar el valor a guardar
            valor = temperatura + 0.1 * humedad

            # Ahora si agrego a mi lista final de diccionarios cada timestamp con su respectivo id_metrica, numero_medida y valor
            resultados.append({
                'timestamp': int(fila['timestamp']),
                'id_metrica': self.id_metrica,
                'numero_medida': len(resultados),
                'valor': valor
            })
        return resultados

# Ahora repito exactamente la misma lógica para el resto de las métricas, por lo que voy a obviar los comentarios.
# El algoritmo hace siempre lo mismo, recorre el diccionario de listas, fila por fila, y separa las métricas necesarias en cada caso.
# Si alguna de las métricas es nula, comienza un segundo ciclo para buscar el valor cercano observado (no nulo)
# Hay un último condicional, dependiendo de si estoy en mi primera fila (i = 0 ) del diccionario o no:
# a) Si lo estoy, debo buscar el valor más cercano mirando "hacia adelante" -> el primer valor no nulo corta el ciclo para evitar código inútil
# b) Si no lo estoy (i != 0), debo buscar el valor más cercanno mirando "hacia atrás" -> el primer valor no nulo corta el ciclo para evitar código inútil

class MetricaRuidoCorregido(Metrica):
    def procesar_datos(self):
        resultados = []
        intervalo = int(60 / self.frecuencia)
        for i in range(0, len(self.datos), intervalo):
            fila = self.datos[i]
            ruido = fila['ruido']
            presion = fila['presion']

            if ruido == '' or ruido is None:
                if i == 0:
                    for x in range(i, len(self.datos)):
                        fila_2 = self.datos[x]
                        ruido_2 = fila_2['ruido']
                        if ruido_2 != '' and ruido_2 is not None:
                            ruido = float(ruido_2)
                            break
                if i != 0:
                    for x in range(i - 1, -1, -1):
                        ruido_2 = self.datos[x]['ruido']
                        if ruido_2 != '' and ruido_2 is not None:
                            ruido = float(ruido_2)
                            break
            else:
                ruido = float(ruido)

            if presion == '' or presion is None:
                if i == 0:
                    for x in range(i, len(self.datos)):
                        fila_2 = self.datos[x]
                        pres_2 = fila_2['presion']
                        if pres_2 != '' and pres_2 is not None:
                            presion = float(pres_2)
                            break
                if i != 0:
                    for x in range(i - 1, -1, -1):
                        pres_2 = self.datos[x]['presion']
                        if pres_2 != '' and pres_2 is not None:
                            presion = float(pres_2)
                            break
            else:
                presion = float(presion)

            valor = ruido - 0.05 * (presion - 1013)

            resultados.append({
                'timestamp': int(fila['timestamp']),
                'id_metrica': self.id_metrica,
                'numero_medida': len(resultados),
                'valor': valor
            })
        return resultados

class MetricaAlertaAmbiental(Metrica):
    def procesar_datos(self):
        resultados = []
        intervalo = int(60 / self.frecuencia)
        for i in range(0, len(self.datos), intervalo):
            fila = self.datos[i]
            temperatura = fila['temperatura']
            humedad = fila['humedad']
            ruido = fila['ruido']

            if ruido == '' or ruido is None:
                if i == 0:
                    for x in range(i, len(self.datos)):
                        ruido_2 = self.datos[x]['ruido']
                        if ruido_2 != '' and ruido_2 is not None:
                            ruido = float(ruido_2)
                            break
                else:
                    for x in range(i - 1, -1, -1):
                        ruido_2 = self.datos[x]['ruido']
                        if ruido_2 != '' and ruido_2 is not None:
                            ruido = float(ruido_2)
                            break
            else:
                ruido = float(ruido)

            if humedad == '' or humedad is None:
                if i == 0:
                    for x in range(i, len(self.datos)):
                        hum_2 = self.datos[x]['humedad']
                        if hum_2 != '' and hum_2 is not None:
                            humedad = float(hum_2)
                            break
                else:
                    for x in range(i - 1, -1, -1):
                        hum_2 = self.datos[x]['humedad']
                        if hum_2 != '' and hum_2 is not None:
                            humedad = float(hum_2)
                            break
            else:
                humedad = float(humedad)

            if temperatura == '' or temperatura is None:
                if i == 0:
                    for x in range(i, len(self.datos)):
                        temp_2 = self.datos[x]['temperatura']
                        if temp_2 != '' and temp_2 is not None:
                            temperatura = float(temp_2)
                            break
                else:
                    for x in range(i - 1, -1, -1):
                        temp_2 = self.datos[x]['temperatura']
                        if temp_2 != '' and temp_2 is not None:
                            temperatura = float(temp_2)
                            break
            else:
                temperatura = float(temperatura)

            if ruido > 90 and humedad < 20 and temperatura > 35:
                valor = 1
            else:
                valor = 0

            resultados.append({
                'timestamp': int(fila['timestamp']),
                'id_metrica': self.id_metrica,
                'numero_medida': len(resultados),
                'valor': valor
            })
        return resultados