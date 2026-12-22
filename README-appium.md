# Bots Appium
1. Instale Node.js, Python, Android Studio/Xcode.
2. `npm i -g appium`
3. Android: `appium driver install uiautomator2`
   iOS: `appium driver install xcuitest`
4. `pip install -r requirements.txt`
5. Copie `.env.example` para `.env`, preencha dados.
6. Terminal 1: `appium`
7. Terminal 2: `pytest -v -s`
Falha gera screenshot. Inspector: conecte `http://127.0.0.1:4723`, use mesmas capabilities, copie accessibility_id.
Troque seletores: tela_inicial, campo_email, campo_senha, botao_entrar, mensagem_sucesso, erro_campos_obrigatorios, erro_login, botao_confirmar.
