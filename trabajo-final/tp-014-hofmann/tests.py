# Importo biblioteca
import unittest
from main import MetricaCalorHumedo, MetricaRuidoCorregido, MetricaAlertaAmbiental

class TestCodigo(unittest.TestCase):
    def test_carga_configuracion_yaml(self):
        # Act
        met = MetricaCalorHumedo(12, "config_calor_humedo.yaml")
        # Assert
        self.assertEqual(met.id_metrica, 12) # ID cargado correctamente
        self.assertEqual(met.frecuencia, 10) # Valor cargado desde el YAML, verifiqué que efectivamente sea 10
        self.assertIsInstance(met.frecuencia, int) # Asegura que es un entero

    def test_lectura_csv(self):
        # Act
        met = MetricaCalorHumedo(12, "config_calor_humedo.yaml")
        met.leer_datos()
        # Assert
        self.assertIsInstance(met.datos, list) # Me aseguro de que self.datos sea una lista
        self.assertTrue(all(isinstance(fila, dict) for fila in met.datos))  # Cada fila debe ser un dict
        self.assertGreater(len(met.datos), 0) # Quiero confirmar que la lista no esté vacía
        # Reviso que las claves importantes existan en la primera fila (formato esperado), después son muy utilizadas en el código
        self.assertIn('temperatura', met.datos[0]) # La primera fila debe tener 'temperatura'
        self.assertIn('humedad', met.datos[0]) # 'humedad'
        self.assertIn('ruido', met.datos[0]) # 'ruido'

    def setUp(self):
        # Armo un dataset ficticio utilizando un LLM, este me va a servir para testear resultados esperados
        self.datos = [
            {'timestamp': '1',  'temperatura': '',    'humedad': '40', 'ruido': '95',  'presion': '1012'},
            {'timestamp': '2',  'temperatura': '',    'humedad': '41', 'ruido': '91',  'presion': ''},
            {'timestamp': '3',  'temperatura': '20',  'humedad': '42', 'ruido': '88',  'presion': '1010'},
            {'timestamp': '4',  'temperatura': '21',  'humedad': '43', 'ruido': '',    'presion': '1011'},
            {'timestamp': '5',  'temperatura': '22',  'humedad': '',   'ruido': '90',  'presion': '1013'},
            {'timestamp': '6',  'temperatura': '23',  'humedad': '45', 'ruido': '85',  'presion': '1012'},
            {'timestamp': '7',  'temperatura': '24',  'humedad': '46', 'ruido': '86',  'presion': '1013'},
            {'timestamp': '8',  'temperatura': '',    'humedad': '47', 'ruido': '87',  'presion': ''},
            {'timestamp': '9',  'temperatura': '26',  'humedad': '48', 'ruido': '84',  'presion': '1014'},
            {'timestamp': '10', 'temperatura': '27',  'humedad': '',   'ruido': '82',  'presion': ''},
            {'timestamp': '11', 'temperatura': '28',  'humedad': '50', 'ruido': '89',  'presion': ''},
            {'timestamp': '12', 'temperatura': '30',  'humedad': '', 'ruido': '92',  'presion': '1010'},
            {'timestamp': '13', 'temperatura': '36',  'humedad': '', 'ruido': '93',  'presion': '1011'},
            {'timestamp': '14', 'temperatura': '',    'humedad': '',   'ruido': '',    'presion': ''},
            {'timestamp': '15', 'temperatura': '38',  'humedad': '22', 'ruido': '70',  'presion': '1013'},
            {'timestamp': '16', 'temperatura': '39',  'humedad': '',   'ruido': '',    'presion': ''},
            {'timestamp': '17', 'temperatura': '40',  'humedad': '19', 'ruido': '95',  'presion': '1012'},
            {'timestamp': '18', 'temperatura': '',    'humedad': '',   'ruido': '',    'presion': ''},
            {'timestamp': '19', 'temperatura': '42',  'humedad': '28', 'ruido': '75',  'presion': '1011'},
            {'timestamp': '20', 'temperatura': '',    'humedad': '30', 'ruido': '76',  'presion': '1010'},
            {'timestamp': '21', 'temperatura': '44',  'humedad': '',   'ruido': '77',  'presion': '1009'},
            {'timestamp': '22', 'temperatura': '45',  'humedad': '32', 'ruido': '',    'presion': '1008'},
            {'timestamp': '23', 'temperatura': '',    'humedad': '',   'ruido': '78',  'presion': '1007'},
            {'timestamp': '24', 'temperatura': '47',  'humedad': '34', 'ruido': '79',  'presion': '1006'},
            {'timestamp': '25', 'temperatura': '48',  'humedad': '',   'ruido': '',    'presion': ''},
            {'timestamp': '26', 'temperatura': '49',  'humedad': '35', 'ruido': '80',  'presion': '1005'},
            {'timestamp': '27', 'temperatura': '50',  'humedad': '36', 'ruido': '81',  'presion': '1004'},
            {'timestamp': '28', 'temperatura': '51',  'humedad': '',   'ruido': '82',  'presion': '1003'},
            {'timestamp': '29', 'temperatura': '52',  'humedad': '38', 'ruido': '83',  'presion': '1002'},
            {'timestamp': '30', 'temperatura': '53',  'humedad': '39', 'ruido': '84',  'presion': '1001'},
        ]

    def test_calorhumedo(self):
        met = MetricaCalorHumedo(12, "config_calor_humedo.yaml")
        met.frecuencia = 10
        met.datos = self.datos
        resultados = met.procesar_datos()
        self.assertEqual(len(resultados), 5) # Si tengo 30 filas, y la frecuencia (random en puntos por minuto) es 10, debo retornar valores cada 6 timestamps (segundos), lo que equivale a 5 filas
        self.assertAlmostEqual(resultados[0]['valor'], 20 + 0.1 * 40) # temperatura nula y en la primera posición, por lo que busco "hacia adelante" (20)
        self.assertAlmostEqual(resultados[1]['valor'], 24 + 0.1 * 46) # timestamp = 7 (va del 1 al 7 - 6 elementos)
        self.assertAlmostEqual(resultados[2]['valor'], 36 + 0.1 * 50) # timestamp = 13, humedad nula en una posición avanzada (i != 0) por lo que busco hacia atrás el no nulo más reciente (50)
        self.assertAlmostEqual(resultados[3]['valor'], 42 + 0.1 * 28) # timestamp = 19
        self.assertAlmostEqual(resultados[4]['valor'], 48 + 0.1 * 34) # timestamp = 25

    def test_ruido_correjido(self):
        met = MetricaRuidoCorregido(31, "config_ruido_corregido.yaml")
        met.frecuencia = 6
        met.datos = self.datos
        resultados = met.procesar_datos()
        self.assertEqual(len(resultados), 3) # Si tengo 30 filas, y la frecuencia (random en puntos por minuto) as 6, debo retornar valores cada 10 timestamps (segundos), lo que equivale a 3 filas
        self.assertAlmostEqual(resultados[0]['valor'], 95 - 0.05 * (1012 - 1013)) # timestamp = 1
        self.assertAlmostEqual(resultados[1]['valor'], 89 - 0.05 * (1014 - 1013)) # timestamp = 11, presion nula por lo que busco el primer valor no nulo hacia atrás (1014)
        self.assertAlmostEqual(resultados[2]['valor'], 77 - 0.05 * (1009 - 1013)) # timestamp = 21

    def test_alerta_ambiental(self):
        met = MetricaAlertaAmbiental(87, "config_alerta_ambiental.yaml")
        met.frecuencia = 15
        met.datos = self.datos
        resultados = met.procesar_datos()
        self.assertEqual(len(resultados), 8) # Si tengo 30 filas, y la frecuencia (random en puntos por minuto) as 15, debo retornar valores cada 4 timestamps (segundos) -> el primer for va de 0 a 30 en pasos de a intervalo = 4 por lo que retorna 8 elementos
        self.assertEqual(resultados[0]['valor'], 0) # timestamp = 1
        self.assertEqual(resultados[1]['valor'], 0) # timestamp = 5
        self.assertEqual(resultados[2]['valor'], 0) # timestamp = 9
        self.assertEqual(resultados[3]['valor'], 0) # timestamp = 13
        self.assertEqual(resultados[4]['valor'], 1) # timestamp = 17
        self.assertEqual(resultados[5]['valor'], 0) # timestamp = 21
        self.assertEqual(resultados[6]['valor'], 0) # timestamp = 25
        self.assertEqual(resultados[7]['valor'], 0) # timestamp = 29

if __name__ == '__main__':
    unittest.main()