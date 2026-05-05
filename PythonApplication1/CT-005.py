import unittest
import time
import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()


class TestLogoutWorldTennis(unittest.TestCase):

    def setUp(self):
        servico = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=servico)
        self.driver.get("https://www.wtennis.com.br")
        self.wait = WebDriverWait(self.driver, 15)

        self.fechar_popups()
        self.realizar_login()

    # ✅ Fechar pop-ups iniciais
    def fechar_popups(self):
        driver = self.driver
        wait = self.wait

        # Popup promocional
        try:
            wait.until(
                EC.element_to_be_clickable(
                    (By.LINK_TEXT, "Não quero desconto exclusivo")
                )
            ).click()
        except:
            pass

        # Banner de cookies
        try:
            cookie_btn = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//div[@class='cookies-warning']//a[text()='Concordar e fechar']")
                )
            )
            driver.execute_script("arguments[0].click();", cookie_btn)
        except:
            pass

    # ✅ Fechar popup “Mude sua senha” (OBRIGATÓRIO)
    def fechar_popup_mude_sua_senha(self):
        wait = self.wait

        try:
            botao_ok = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[.//text()='OK']")
                )
            )
            botao_ok.click()
            time.sleep(1)
        except:
            pass

    # ✅ Login (reutilizado do CT-001)
    def realizar_login(self):
        driver = self.driver
        wait = self.wait

        email = os.getenv("WT_EMAIL")
        senha = os.getenv("WT_PASSWORD")

        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@href, '/customer/account/login')]")
            )
        ).click()

        wait.until(
            EC.visibility_of_element_located((By.ID, "email"))
        ).send_keys(email)

        driver.find_element(By.ID, "pass").send_keys(senha)
        driver.find_element(By.ID, "login-form").submit()

        time.sleep(3)

        # ✅ Tratamento crítico do modal
        self.fechar_popup_mude_sua_senha()

    
    
    def test_ct_005_logout(self):
        driver = self.driver
        wait = self.wait

        # ✅ Clicar em "Sair"
        botao_sair = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@href,'/customer/account/logout')]")
            )
        )
        botao_sair.click()

        time.sleep(3)

        # ✅ Fechar popup "Mude sua senha" se reaparecer
        try:
            botao_ok = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[.//text()='OK']")
                )
            )
            botao_ok.click()
            time.sleep(1)
        except:
            pass

        # ✅ VALIDAÇÃO REAL DE LOGOUT:
        # O botão "Sair" NÃO deve mais existir
        botoes_sair = driver.find_elements(
            By.XPATH, "//a[contains(@href,'/customer/account/logout')]"
        )

        self.assertEqual(
            len(botoes_sair),
            0,
            "Usuário ainda aparenta estar logado após logout"
        )


if __name__ == "__main__":
    unittest.main()
