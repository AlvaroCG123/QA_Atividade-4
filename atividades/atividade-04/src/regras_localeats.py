# Responsável: Álvaro Cantos Garcia


def calcular_desconto(valor_pedido: float) -> float:
    """
    Calcula o valor do desconto de um pedido no LocalEats:
    - Valores negativos geram ValueError.
    - Pedidos abaixo de R$ 100,00 não recebem desconto (retorna 0.0).
    - Pedidos de R$ 100,00 ou mais recebem 10% de desconto.
    """
    if valor_pedido < 0:
        raise ValueError("O valor do pedido não pode ser negativo.")

    if valor_pedido >= 100:
        return round(valor_pedido * 0.10, 2)

    return 0.0