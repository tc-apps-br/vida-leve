from pages.app_page import AppPage
def test_campos_vazios(driver):
    p=AppPage(driver); p.tap("botao_entrar"); assert p.visible("erro_campos_obrigatorios")
def test_email_invalido(driver):
    p=AppPage(driver); p.type("campo_email","sem-arroba"); p.type("campo_senha","errada"); p.tap("botao_entrar"); assert p.visible("erro_login")
def test_duplo_clique(driver):
    p=AppPage(driver); p.tap("botao_confirmar"); p.tap("botao_confirmar"); assert driver.session_id
def test_voltar(driver):
    driver.back(); assert driver.session_id
