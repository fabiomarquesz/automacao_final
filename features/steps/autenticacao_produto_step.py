from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time  # Usando time.sleep explicitamente
import os
import requests
import datetime

# ==============================================================================
# FUNÇÕES AUXILIARES (Para não repetir código)
# ==============================================================================
def pausa_visual(segundos=2):
    """Pausa para conseguir ver o que está acontecendo"""
    print(f"   ...aguardando {segundos}s...")
    time.sleep(segundos)

# ==============================================================================
# STEPS
# ==============================================================================

@given('que acesso o site do projeto')
def step_acesse_site(context):
    # O driver já vem aberto do environment.py
    print("🌐 Acessando o site...")
    context.driver.get(context.site_url)
    pausa_visual(3) # Pausa inicial para ver o site carregar

@when('eu faço login')
def step_fazer_login(context):
    wait = context.wait
    driver = context.driver
    email = "fabinho_marquez@hotmail.com.br"
    senha = "1234"

    try:
        # Verifica se já está logado
        if len(driver.find_elements(By.XPATH, "//button[contains(text(), 'Adicionar')]")) > 0:
            print("ℹ️ Já estava logado.")
            return

        # Preenche login
        print("🔐 Preenchendo Login...")
        campo_email = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Digite seu e-mail!']")))
        campo_email.send_keys(email)
        pausa_visual(1)
        
        driver.find_element(By.XPATH, "//input[@name='password']").send_keys(senha)
        pausa_visual(1)
        
        print("🖱️ Clicando em entrar...")
        btn_login = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Iniciar sessão')]")))
        btn_login.click()
        
        # Espera logar (botão Adicionar aparecer)
        wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Adicionar')]")))
        print("✅ Login realizado com sucesso")
        pausa_visual(3) # Pausa para ver a tela de logado
        
    except Exception as e:
        print(f"⚠️ Erro no login (pode já estar logado?): {e}")

@when('cadastro um novo produto com imagem')
def step_cadastrar_produto(context):
    wait = context.wait
    driver = context.driver
    
    print("📦 Iniciando cadastro...")
    
    # 1. Abrir Modal
    print("🖱️ Abrindo modal de cadastro...")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Adicionar')]"))).click()
    pausa_visual(3) # Pausa maior para ver o modal abrindo
    
    # 2. Preencher Texto (com pausas entre campos)
    print("📝 Preenchendo Nome...")
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']"))).send_keys("Tênis Preto")
    pausa_visual(2)
    
    print("📝 Preenchendo Descrição...")
    driver.find_element(By.XPATH, "//input[@name='description']").send_keys("Tênis Esportivo")
    pausa_visual(2)
    
    print("📝 Selecionando Categoria...")
    categoria = driver.find_element(By.XPATH, "//*[@id='radix-6']/form/div[3]/div/label[2]/span")
    driver.execute_script("arguments[0].click();", categoria)
    pausa_visual(2)
    
    print("📝 Preenchendo Preço...")
    driver.find_element(By.XPATH, "//input[@name='price']").send_keys("200.00")
    pausa_visual(2)
    
    # -----------------------------------------------------------
    # 3. UPLOAD DA IMAGEM
    # -----------------------------------------------------------
    print("📷 Preparando imagem...")
    url_img = "https://cdn.shoppub.io/cdn-cgi/image/w=1000,h=1000,q=80,f=auto/difranca/media/uploads/produtos/foto/b727519024d30whatsapp-image-2022-02-04-at-143241-2.jpeg"
    caminho_local = os.path.abspath("temp_img.jpg")
    
    with open(caminho_local, 'wb') as f:
        f.write(requests.get(url_img).content)
        
    input_file = driver.find_element(By.XPATH, "//input[@type='file']")
    
    # Tornar visível (truque do CSS)
    driver.execute_script("""
        arguments[0].style.display = 'block';
        arguments[0].style.visibility = 'visible';
        arguments[0].style.opacity = '0';
        arguments[0].style.height = '1px';
        arguments[0].style.width = '1px';
        arguments[0].style.overflow = 'hidden';
    """, input_file)
    
    print("📤 Enviando imagem para o input...")
    input_file.send_keys(caminho_local)
    driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", input_file)
    print("✅ Imagem enviada!")
    pausa_visual(4) # Pausa MAIOR aqui para você ver que a imagem foi carregada no formulário
    
    # 4. Frete e Enviar
    print("📝 Preenchendo Frete...")
    driver.find_element(By.XPATH, "//input[@name='shipment']").send_keys("10.00")
    pausa_visual(2)
    
    btn_enviar = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'ENVIAR')]")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn_enviar)
    
    print("🚀 Clicando em ENVIAR! Aguardando...")
    pausa_visual(1)
    btn_enviar.click()

@then('o produto deve ser salvo e tiro um print')
def step_validar_e_printar(context):
    driver = context.driver
    wait = context.wait
    
    print("⏳ Verificando se deu certo...")
    
    try:
        # Espera técnica para detectar sucesso
        wait.until(EC.any_of(
            EC.invisibility_of_element_located((By.XPATH, "//form")),
            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'sucesso')]"))
        ))
        print("✅ Sucesso detectado pelo sistema!")
        
        print("="*60)
        print("📸 PREPARANDO PARA O PRINT FINAL")
        print("   Vou aguardar 1 segundos para a tela ficar perfeita...")
        print("="*60)
        # --- AQUI ESTÁ O SEGREDO DO PRINT PERFEITO ---
        # Espera 1 segundos para animações terminarem e a tela estabilizar
        time.sleep(1) 
        # --------------------------------------------
        
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")
            
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        arquivo = f"screenshots/sucesso_final_{timestamp}.png"
        driver.save_screenshot(arquivo)
        print(f"🖼️ Print salvo com sucesso em: {arquivo}")
        
    except Exception as e:
        print(f"❌ Falha na validação: {e}")
        raise e