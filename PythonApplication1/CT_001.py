import unittest
import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


load_dotenv()

class TestLoginWorldTennis(unittest.TestCase):

    def setUp(self):
        servico = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=servico)
        self.driver.implicitly_wait(10)
        self.driver.get("https://www.wtennis.com.br")

    
    def test_ct_001_login_valido(self):
        driver = self.driver

        email = os.getenv("WT_EMAIL")
        senha = os.getenv("WT_PASSWORD")

        
        wait = WebDriverWait(driver, 15)

        # Fechar popup de cupom (primeiro modal)
        try:
            wait.until(EC.element_to_be_clickable(
                (By.LINK_TEXT, "Não quero desconto exclusivo")
            )).click()
        except:
            pass

        # Fechar banner de cookies (CLIQUE VIA JS)
        try:
            cookie_btn = wait.until(EC.presence_of_element_located(
                (By.XPATH, "//div[@class='cookies-warning']//a[text()='Concordar e fechar']")
            ))
            driver.execute_script("arguments[0].click();", cookie_btn)
        except:
            pass

        # clicar em "Faça login ou cadastre-se"
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(@href, '/customer/account/login')]")
        )).click()

        
        # preencher e-mail
        wait.until(EC.visibility_of_element_located(
            (By.ID, "email")
        )).send_keys(email)

        # preencher senha
        driver.find_element(By.ID, "pass").send_keys(senha)
        time.sleep(1)

        #  clicar em Entrar
        driver.find_element(By.ID, "login-form").submit()




    def tearDown(self):
        time.sleep(10)
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()