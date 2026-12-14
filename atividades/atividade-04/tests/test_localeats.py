# Responsável: Álvaro Cantos Garcia
import re
from playwright.sync_api import Page, expect

BASE_URL = "https://local-eats-unisenac.vercel.app/"


# TF01 - Fluxo funcional principal: carregamento da página inicial e busca/interação
def test_carregamento_e_pesquisa_localeats(page: Page):
    page.goto(BASE_URL)

    # Assertion 1: Verifica se a URL e o título da aplicação carregaram corretamente
    expect(page).to_have_url(BASE_URL)
    expect(page).to_have_title(re.compile(r"LocalEats", re.IGNORECASE))

    # Interação pela interface: localiza o campo de busca e digita um termo
    campo_busca = page.get_by_role("textbox").first
    expect(campo_busca).to_be_visible()
    campo_busca.fill("Burger")

    # Assertion 2: Verifica se o valor digitado permaneceu no campo e a página continua responsiva
    expect(campo_busca).to_have_value("Burger")
    expect(page.locator("body")).to_be_visible()


# TF02 - Diferencial opcional: segundo fluxo funcional (navegação/visualização de elementos na vitrine)
def test_exibicao_elementos_principais_localeats(page: Page):
    page.goto(BASE_URL)

    # Assertion 1: Verifica se existe um cabeçalho principal (h1 ou nav) visível na página
    cabecalho = page.locator("header, nav, h1").first
    expect(cabecalho).to_be_visible()

    # Interação: clica no primeiro botão ou link interativo visível (ex: categoria ou filtro)
    primeiro_botao = page.locator("button, a").first
    expect(primeiro_botao).to_be_enabled()
    primeiro_botao.click()

    # Assertion 2: Garante que a interface não quebrou e mantém conteúdo visível após o clique
    expect(page.locator("main, #root, body").first).to_be_visible()