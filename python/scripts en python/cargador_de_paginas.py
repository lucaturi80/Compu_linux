import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# --- CONFIGURACIÓN ---
URL_TURNOS = "https://ventanilla.ushuaia.gob.ar/tad/turnos" # La URL donde aparecen los trámites
USUARIO = "44576821"       # Ya lo puse según tu código
CONTRASEÑA = "tulu1203"
TRAMITE_OBJETIVO = "AUTOS/CAMIONETAS - Examen práctico para particulares"
# ---------------------

options = webdriver.ChromeOptions()
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def sonar_alarma():
    """Hace sonar la PC sin llenar la terminal de mensajes."""
    for _ in range(5):
        # El comando 'beep' o 'speaker-test' redirigido a /dev/null para no ensuciar
        os.system('speaker-test -t sine -f 1000 -l 1 > /dev/null 2>&1 & sleep 0.3 && kill -9 $!')
        print('\a', end='', flush=True) # Beep de sistema estándar

def realizar_login():
    """Detecta si estamos en la pantalla de login y entra automáticamente."""
    try:
        # Buscamos el campo 'username' que me pasaste
        print(f"[{time.strftime('%H:%M:%S')}] Detectando pantalla de inicio de sesión...")
        
        # Esperar hasta 10 segundos a que cargue el formulario
        wait = WebDriverWait(driver, 10)
        user_input = wait.until(EC.presence_of_element_located((By.ID, "username")))
        pass_input = driver.find_element(By.ID, "password")
        btn_login = driver.find_element(By.ID, "kc-login")

        print("Completando credenciales...")
        user_input.clear()
        user_input.send_keys(USUARIO)
        pass_input.clear()
        pass_input.send_keys(CONTRASEÑA)
        
        btn_login.click()
        time.sleep(5) # Esperar a que redireccione
        return True
    except Exception:
        # Si no encuentra 'username', asumimos que ya estamos adentro
        return False

def buscar():
    print(f"\n[{time.strftime('%H:%M:%S')}] --- Iniciando revisión ---")
    driver.get(URL_TURNOS)
    time.sleep(7)

    # 1. Verificar si pide login
    if "kc-login" in driver.page_source or "login" in driver.current_url:
        if realizar_login():
            print("Login exitoso. Reintentando cargar trámites...")
            driver.get(URL_TURNOS)
            time.sleep(7)

    # 2. Buscar el trámite específico
    try:
        # XPath optimizado: busca el título y verifica el estado en su contenedor
        # Usamos un texto parcial del trámite para evitar errores por espacios
        texto_parcial = "Examen práctico para particulares"
        xpath_contenedor = f"//h6[contains(text(), '{texto_parcial}')]/ancestor::div[contains(@class, 'MuiBox-root')]"
        
        contenedor = driver.find_element(By.XPATH, xpath_contenedor)
        
        # Ahora vemos si dentro de ESE contenedor aparece "Turnos agotados"
        if "Turnos agotados" in contenedor.text:
            print(f"Estado: '{TRAMITE_OBJETIVO}' sigue agotado.")
        else:
            print("¡¡¡ ALERTA: EL MENSAJE DE AGOTADO DESAPARECIÓ !!!")
            sonar_alarma()
            input("REVISA EL NAVEGADOR AHORA. Presiona Enter para seguir monitoreando...")

    except Exception as e:
        print(f"Error: No se encontró el trámite en la página. ¿URL correcta?")

# Bucle principal
try:
    print("Monitor de turnos iniciado. No cierres la ventana de Chrome.")
    while True:
        buscar()
        print("Esperando 5 minutos para la próxima vuelta...")
        time.sleep(300)
except KeyboardInterrupt:
    print("\nPrograma detenido por el usuario.")
finally:
    driver.quit()
