import os
from pages.app_page import AppPage
def test_fluxo_normal(driver):
    p=AppPage(driver)
    assert p.visible("tela_inicial")
    p.type("campo_email",os.environ["USER_TEST"])
    p.type("campo_senha",os.environ["PASS_TEST"])
    p.tap("botao_entrar")
    assert p.visible("mensagem_sucesso")
    print("PASSOU fluxo normal")
