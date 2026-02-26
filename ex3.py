# Exercício 3: Sistema de Estacionamento
# Objetivo: Desenvolver uma função que calcule o valor a ser pago por um veículo
# em um estacionamento, com base no tempo de permanência.

# Regras de Negócio:
# 1. A função calcular_valor_estacionamento deve receber o tempo_em_minutos
# como entrada.
# 2. A primeira hora (até 60 minutos) custa R$ 10,00.
# 3. Cada hora adicional (ou fração de hora) custa R$ 5,00.
# 4. O valor máximo a ser cobrado por um período de 24 horas é R$ 50,00.
# 5. Se o tempo_em_minutos for zero ou negativo, deve-se lançar uma exceção (ex:
# ValueError).
# 6. A função deve retornar o valor total a ser pago.

# Sugestão de TDD:
# • Comece com o caso mais simples: tempo menor ou igual a 60 minutos.
# • Adicione um teste para um tempo um pouco maior que 60 minutos (ex: 70
# minutos).
# • Teste múltiplos períodos de horas adicionais.
# • Implemente o limite máximo de 24 horas (R$ 50,00).
# • Por fim, adicione testes para entradas inválidas de tempo.

import unittest

def calcular_valor_estacionamento(tempo_em_minutos):
    if not isinstance(tempo_em_minutos, (int, float)) or tempo_em_minutos <= 0:
        raise ValueError("Valor inválido!!")
    
    valor = 10.0  # primeira hora

    
    if tempo_em_minutos > 60:
        minutos_adicionais = tempo_em_minutos - 60
        horas_adicionais = int(minutos_adicionais // 60)
        if minutos_adicionais % 60 != 0:
            horas_adicionais += 1
        valor += horas_adicionais * 5.0
    
    if valor > 50.0:
        valor = 50.0
    
    return valor

import unittest

class TestCalcularValorEstacionamento(unittest.TestCase):

    def test_simples(self):
        tempo_em_minutos = 60
        resultado_esperado = 10
        resultado = calcular_valor_estacionamento(tempo_em_minutos)
        self.assertEqual(resultado, resultado_esperado)

    def test_maior(self):
        tempo_em_minutos = 70
        resultado_esperado = 15
        resultado = calcular_valor_estacionamento(tempo_em_minutos)
        self.assertEqual(resultado, resultado_esperado)

    def test_multiplosperiodos(self):
        tempo_em_minutos = 150
        resultado_esperado = 20
        resultado = calcular_valor_estacionamento(tempo_em_minutos)
        self.assertEqual(resultado, resultado_esperado)

        tempo_em_minutos = 300
        resultado_esperado = 30
        resultado = calcular_valor_estacionamento(tempo_em_minutos)
        self.assertEqual(resultado, resultado_esperado)

    def test_valor24h(self):
        tempo_em_minutos = 1440
        resultado_esperado = 50.0
        resultado = calcular_valor_estacionamento(tempo_em_minutos)
        self.assertEqual(resultado, resultado_esperado)

    def test_entradas_invalidas(self):
        tempo_em_minutos = 0
        with self.assertRaises(ValueError):
            calcular_valor_estacionamento(tempo_em_minutos)

        tempo_em_minutos = "abc"
        with self.assertRaises(ValueError):
            calcular_valor_estacionamento(tempo_em_minutos)


if __name__ == "__main__":
    unittest.main()