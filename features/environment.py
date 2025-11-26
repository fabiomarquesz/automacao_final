from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
import os

def before_scenario(context, scenario):
    """Executado ANTES de cada cenário. Abre o navegador."""
    print(f"🚀 Iniciando cenário: {scenario.name}")
    
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    # Instala e configura o driver
    service = Service(ChromeDriverManager().install())
    context.driver = webdriver.Chrome(service=service, options=options)
    context.wait = WebDriverWait(context.driver, 20) # Wait global de 20s
    
    # Variáveis globais para os steps usarem
    context.site_url = "https://projetofinal.jogajuntoinstituto.org/"

def after_scenario(context, scenario):
    """Executado DEPOIS de cada cenário. Tira print se falhar e fecha."""
    driver = context.driver
    
    # Se o teste falhou, tira um print de erro
    if scenario.status == "failed":
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")
        driver.save_screenshot(f"screenshots/erro_{scenario.name}.png")
    
    print("👋 Encerrando navegador...")
    driver.quit()