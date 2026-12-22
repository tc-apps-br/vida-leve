import os, pytest
from dotenv import load_dotenv
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
load_dotenv()
@pytest.fixture
def driver(request):
    platform=os.getenv("PLATFORM","Android")
    if platform.lower()=="ios":
        o=XCUITestOptions(); o.platform_name="iOS"; o.automation_name="XCUITest"; o.device_name=os.getenv("DEVICE_NAME","iPhone"); o.bundle_id=os.getenv("BUNDLE_ID")
    else:
        o=UiAutomator2Options(); o.platform_name="Android"; o.automation_name="UiAutomator2"; o.device_name=os.getenv("DEVICE_NAME","Android Emulator"); o.app_package=os.getenv("APP_PACKAGE"); o.app_activity=os.getenv("APP_ACTIVITY")
    if os.getenv("APP_PATH"): o.app=os.getenv("APP_PATH")
    d=webdriver.Remote(os.getenv("APPIUM_SERVER","http://127.0.0.1:4723"),options=o)
    yield d
    if request.node.rep_call.failed:
        d.save_screenshot(f"falha-{request.node.name}.png")
    d.quit()
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome=yield; rep=outcome.get_result(); setattr(item,"rep_"+rep.when,rep)

# Saídas pipeline: vídeo falha, RAM, visual, métricas/críticos
import base64, json, subprocess, time
from pathlib import Path
try:
    from PIL import Image, ImageChops
except Exception:
    Image=None
METRICAS={"tempo_abertura_s":0,"ram_pico_mb":0,"toques_fluxo":0,"criticos":0}
CRITICOS=[]
def ram_mb():
    pkg=os.getenv("APP_PACKAGE")
    if not pkg: return 0
    try:
        out=subprocess.check_output(["adb","shell","dumpsys","meminfo",pkg],text=True,timeout=10)
        for line in out.splitlines():
            if "TOTAL PSS:" in line: return round(int(line.split(":")[1].split()[0])/1024)
    except Exception: pass
    return 0
def comparar_visual(driver,tela):
    Path("evidencias").mkdir(exist_ok=True)
    atual=f"evidencias/{tela}.png"; driver.save_screenshot(atual)
    base=f"historico/baseline_screens/{tela}.png"
    if Image and Path(base).exists():
        a=Image.open(atual).convert("RGB"); b=Image.open(base).convert("RGB").resize(a.size)
        diff=ImageChops.difference(a,b); pixels=sum(1 for p in diff.getdata() if max(p)>25)
        pct=round(pixels*100/(a.width*a.height),2)
        if pct>5:
            CRITICOS.append({"titulo":f"Layout mudou {tela}","passo":tela,"detalhe":f"{pct}%","sugestao":"Revisar tela"})
        return pct
    return 0
def pytest_sessionfinish(session,exitstatus):
    METRICAS["ram_pico_mb"]=ram_mb(); METRICAS["criticos"]=len(CRITICOS)
    Path("metricas.json").write_text(json.dumps(METRICAS),encoding="utf-8")
    Path("criticos.json").write_text(json.dumps(CRITICOS,ensure_ascii=False),encoding="utf-8")
    anterior=Path("historico/metricas_anterior.json")
    texto="# Relatório de melhorias\n\n"+json.dumps(METRICAS,ensure_ascii=False)+"\n"
    if anterior.exists(): texto+="\nAnterior: "+anterior.read_text(encoding="utf-8")+"\n"
    Path("relatorio_melhorias.md").write_text(texto,encoding="utf-8")
