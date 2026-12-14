# Atividade 4: Testes Automatizados do LocalEats

- **Unidade Curricular:** Qualidade de Software
- **Aluno:** Álvaro Cantos Garcia
- **Modalidade:** Individual
- **Sistema testado:** [LocalEats](https://local-eats-unisenac.vercel.app/)

---

## 1. Identificação das responsabilidades

| ID | Integrante | Tipo | Comportamento verificado | Arquivo e função |
| :--- | :--- | :--- | :--- | :--- |
| TU01 | Álvaro Cantos Garcia | Unitário | Cálculo de 10% de desconto para pedido acima de R$ 100,00 | `tests/test_regras_localeats.py::test_calcular_desconto_pedido_acima_de_cem` |
| TU02 | Álvaro Cantos Garcia | Unitário | Retorno de desconto zero para pedido abaixo de R$ 100,00 | `tests/test_regras_localeats.py::test_calcular_desconto_pedido_abaixo_de_cem` |
| TU03 | Álvaro Cantos Garcia | Unitário | Caso de borda para pedido exatamente igual a R$ 100,00 | `tests/test_regras_localeats.py::test_calcular_desconto_valor_exato_limite_cem` |
| TU04 | Álvaro Cantos Garcia | Unitário | Lançamento de `ValueError` para valor de pedido negativo | `tests/test_regras_localeats.py::test_calcular_desconto_valor_negativo_gera_erro` |
| TU05 | Álvaro Cantos Garcia | Unitário | Validação parametrizada de múltiplas faixas de valores | `tests/test_regras_localeats.py::test_calcular_desconto_parametrizado` |
| TF01 | Álvaro Cantos Garcia | Funcional | Acesso à página inicial do LocalEats e interação com campo de busca | `tests/test_localeats.py::test_carregamento_e_pesquisa_localeats` |
| TF02 | Álvaro Cantos Garcia | Funcional | Verificação de estrutura inicial e interação com elemento clicável | `tests/test_localeats.py::test_exibicao_elementos_principais_localeats` |

---

## 2. Parte 1: Registro do TDD Simplificado

**TDD de Álvaro Cantos Garcia**

- **Regra escolhida:** Regra 2 – Calcular o desconto do pedido (`calcular_desconto(valor_pedido)`).
- **Primeiro teste escrito:** `test_calcular_desconto_pedido_acima_de_cem`, verificando se `calcular_desconto(150.0)` retorna `15.0`.
- **Por que o teste falhou inicialmente:** Na fase *Red*, a função `calcular_desconto` ainda não havia sido implementada em `src/regras_localeats.py`, gerando `ImportError` / `NameError` durante a coleta do `pytest`.
- **Implementação mínima realizada:** Criação da função `calcular_desconto(valor_pedido)` retornando `round(valor_pedido * 0.10, 2)` quando `valor_pedido >= 100` e `0.0` caso contrário, fazendo o primeiro teste passar (fase *Green*).
- **Segundo teste escrito:** `test_calcular_desconto_pedido_abaixo_de_cem` (verificando retorno `0.0` para `80.0`), seguido pelos testes de limite (`100.0`), exceção (`ValueError` para `-10.0`) e parametrização (`@pytest.mark.parametrize`).
- **Melhoria ou refatoração realizada:** Adição da validação de entrada `if valor_pedido < 0: raise ValueError(...)` no início da função (*guard clause*), tipagem dos parâmetros (`float`), docstring explicativa e arredondamento com `round(..., 2)` para evitar imprecisões de ponto flutuante em valores monetários.

---

## 3. Parte 2: Explicação Individual dos Testes

### Explicação dos Testes Unitários (`test_regras_localeats.py`)
Os testes unitários validam isoladamente a regra de negócio de desconto do LocalEats sem depender de banco de dados ou interface gráfica. O teste `test_calcular_desconto_pedido_acima_de_cem` garante que o sistema aplica corretamente 10% sobre valores elegíveis e retorna apenas o montante do desconto (e não o valor final já subtraído). Já `test_calcular_desconto_valor_exato_limite_cem` assegura que o limite inclusivo (`>= 100`) não sofra erro de fronteira (*off-by-one*), enquanto `test_calcular_desconto_valor_negativo_gera_erro` utiliza `pytest.raises` para garantir que entradas inválidas sejam bloqueadas com `ValueError`.

### Explicação do Teste Funcional (`test_localeats.py::test_carregamento_e_pesquisa_localeats`)
O teste funcional automatiza a jornada inicial do usuário no ambiente publicado do LocalEats utilizando Playwright. Ele acessa a URL da aplicação, valida o carregamento da página e do título esperado, localiza o campo de entrada de texto por meio do locator semântico `get_by_role("textbox")` e simula a digitação de um termo de busca (`"Burger"`). As assertions utilizam `expect(...)` do Playwright, que realiza esperas dinâmicas automáticas sem recorrer a `time.sleep`, confirmando que o campo aceitou o texto e que a interface permaneceu íntegra e visível após a interação.

---

## 4. Uso de Inteligência Artificial

- **Ferramenta utilizada:** Google Gemini.
- **Como a ferramenta foi utilizada:** Utilizada como apoio para estruturar o esqueleto inicial dos arquivos do projeto, revisar a cobertura de casos de borda na função `calcular_desconto` (incluindo parametrização e validação de exceção) e organizar a documentação em Markdown conforme o modelo da disciplina.
- **Uma sugestão que precisou ser alterada ou rejeitada:** A sugestão inicial utilizava seletores baseados em textos específicos de botões/placeholders supostos para a interface do LocalEats; o código foi ajustado para utilizar locators semânticos genéricos e verificados diretamente na aplicação real em execução (`https://local-eats-unisenac.vercel.app/`), garantindo estabilidade na execução.
- **Como o código sugerido foi verificado:** Todo o código foi revisado linha a linha, executado localmente no ambiente virtual Python com `pytest -v` e Playwright em navegador real, e validado por meio da geração e conferência do arquivo `relatorio-pytest.txt`.