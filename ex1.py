# Exercício 1: Calculadora de Descontos
# Objetivo: Desenvolver uma função que calcule o valor final de um produto após a
# aplicação de um desconto.

# Regras de Negócio:
# 1. A função deve receber o valor_original do produto e o percentual_desconto.
# 2. O percentual_desconto deve ser um número entre 0 e 100.
# 3. Se o percentual_desconto for maior que 100 ou menor que 0, deve-se lançar
# uma exceção (ex: ValueError).
# 4. O valor final deve ser o valor_original menos o desconto aplicado.
# 5. O valor final não pode ser negativo (se o desconto for maior que o valor original,
# o valor final deve ser 0).

# Sugestão de TDD:
# • Comece testando um cenário básico de desconto (ex: 10% de desconto em R$100).
# • Em seguida, adicione testes para os casos de exceção (percentual inválido).
# • Por fim, teste o cenário onde o desconto é maior que o valor original.

import unittest

def calcular_desconto(valor_original, percentual_desconto):
    if percentual_desconto < 0 or percentual_desconto > 100:
        raise ValueError("Valor de desconto inválido!!")
    
    desconto = valor_original * (percentual_desconto / 100)
    valor_final = valor_original - desconto
    if valor_final < 0:
        valor_final = 0
    return valor_final


class TestCalcularDesconto(unittest.TestCase):

    def test_descontocomum(self):
        # Arrange
        valor_original = 100
        percentual_desconto = 10
        resultado_esperado = 90
        # Act
        resultado = calcular_desconto(valor_original, percentual_desconto)
        # Assert
        self.assertEqual(resultado, resultado_esperado)


    def test_descontoinvalido(self):
        # Arrange 
        valor_original = 100
        percentual_desconto = 115
        
        with self.assertRaises(ValueError):
            calcular_desconto(valor_original, percentual_desconto)


# Devido a regra de négocio onde o desconto não pode ultrapassar o valor 100, é impossivel 
# calcular um desconto que seja maior que o valor original
    def test_descontomaior(self):
        # Arrange 
        valor_original = 100
        percentual_desconto = 100
        resultado_esperado = 0
        # Act 
        resultado = calcular_desconto(valor_original, percentual_desconto)
        # Assert 
        self.assertEqual(resultado, resultado_esperado)


if __name__ == "__main__":
    unittest.main()