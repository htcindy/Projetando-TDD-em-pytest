# Exercício 2: Conversor de Temperatura
# Objetivo: Criar um módulo com funções para converter temperaturas entre Celsius
# e Fahrenheit.

# Regras de Negócio:
# 1. A função celsius_para_fahrenheit deve converter uma temperatura de Celsius
# para Fahrenheit.
# • Fórmula: F = C * 9/5 + 32
# 2. A função fahrenheit_para_celsius deve converter uma temperatura de
# Fahrenheit para Celsius.
# • Fórmula: C = (F - 32) * 5/9
# 3. Ambas as funções devem aceitar apenas entradas numéricas. Se uma entrada não
# numérica for fornecida, deve-se lançar uma exceção (ex: TypeError).
# 4. As funções devem retornar valores com precisão de duas casas decimais.

# Sugestão de TDD:
# • Comece com um teste simples para celsius_para_fahrenheit (ex: 0°C para 32°F).
# • Adicione testes para outros valores conhecidos.
# • Implemente a função fahrenheit_para_celsius seguindo o mesmo padrão.

import unittest

def celsius_para_fahrenheit(celsius):
    if not isinstance(celsius, (int, float)):
        raise TypeError("O valor é inválido!!")
    
    celsius_fahrenheit = celsius * 9/5 + 32
    return celsius_fahrenheit

def fahrenheit_para_celsius(fahrenheit):
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("O valor é inválido!!")
    
    fahrenheit_celsius = (fahrenheit - 32) * 5/9
    return fahrenheit_celsius

class TestCelsiusParaFahrenheit(unittest.TestCase):

    def test_simplesCelsius(self):
 
        celsius = 0
        resultado_esperado = 32

        resultado = celsius_para_fahrenheit(celsius)

        self.assertEqual(resultado, resultado_esperado)


    def test_valorCelsius(self):
        celsius = 25
        resultado_esperado = 77
        resultado = celsius_para_fahrenheit(celsius)
        self.assertEqual(resultado, resultado_esperado)


    def test_simplesFahrenheit(self):
 
        fahrenheit = 50
        resultado_esperado = 10
        resultado = fahrenheit_para_celsius(fahrenheit)
        self.assertEqual(resultado, resultado_esperado)


    def test_valorFahrenheit(self):
        fahrenheit = 68
        resultado_esperado = 20
        resultado = fahrenheit_para_celsius(fahrenheit)
        self.assertEqual(resultado, resultado_esperado)

    def test_celsiusInvalido(self):
        celsius = "abc"
        with self.assertRaises(TypeError):
            celsius_para_fahrenheit(celsius)    

    def test_fahrenheitInvalido(self):
        fahrenheit = "xyz"
        with self.assertRaises(TypeError):
            fahrenheit_para_celsius(fahrenheit)

if __name__ == "__main__":
    unittest.main()