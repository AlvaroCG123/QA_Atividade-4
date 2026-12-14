# Responsável: Álvaro Cantos Garcia
import pytest
from src.regras_localeats import calcular_desconto


# TU01 - Comportamento esperado (com desconto)
def test_calcular_desconto_pedido_acima_de_cem():
    resultado = calcular_desconto(150.0)
    assert resultado == 15.0


# TU02 - Comportamento alternativo (sem desconto)
def test_calcular_desconto_pedido_abaixo_de_cem():
    resultado = calcular_desconto(80.0)
    assert resultado == 0.0


# TU03 - Diferencial opcional: caso de borda exato (R$ 100,00)
def test_calcular_desconto_valor_exato_limite_cem():
    resultado = calcular_desconto(100.0)
    assert resultado == 10.0


# TU04 - Diferencial opcional: validação de exceção com pytest.raises
def test_calcular_desconto_valor_negativo_gera_erro():
    with pytest.raises(ValueError, match="não pode ser negativo"):
        calcular_desconto(-10.0)


# TU05 - Diferencial opcional: parametrização com múltiplos cenários
@pytest.mark.parametrize(
    "valor_pedido, desconto_esperado",
    [
        (0.0, 0.0),
        (99.99, 0.0),
        (100.0, 10.0),
        (250.0, 25.0),
    ],
)
def test_calcular_desconto_parametrizado(valor_pedido, desconto_esperado):
    assert calcular_desconto(valor_pedido) == desconto_esperado