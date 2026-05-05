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


class TestRemoverProdutoCarrinhoWorldTennis(unittest.TestCase):

    def setUp(self):
        servico = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=servico)
        self.driver.get("https://www.wtennis.com.br")
        self.wait = WebDriverWait(self.driver, 15)

        self.fechar_popups()
        self.realizar_login()

    # ✅ Função padrão de pop-ups
    def fechar_popups(self):
        driver = self.driver
        wait = self.wait

        try:
            wait.until(
                EC.element_to_be_clickable(
                    (By.LINK_TEXT, "Não quero desconto exclusivo")
                )
            ).click()
        except:
            pass

        try:
            cookie_btn = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//div[@class='cookies-warning']//a[text()='Concordar e fechar']")
                )
            )
            driver.execute_script("arguments[0].click();", cookie_btn)
        except:
            pass

    # ✅ Login (CT-001 reutilizado)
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

    # ✅ Adicionar produto (CT-003 reutilizado)
    def adicionar_produto_no_carrinho(self):
        driver = self.driver
        wait = self.wait

        campo_busca = wait.until(
            EC.visibility_of_element_located((By.ID, "search"))
        )
        campo_busca.send_keys("Tênis Vans")
        campo_busca.submit()

        self.fechar_popups()

        wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".products-grid .item a.product-image-href")
            )
        ).click()

        self.fechar_popups()

        wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "span.tamanho")
            )
        ).click()

        time.sleep(1)

        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(@class,'btn-cart') or @title='Adicionar ao carrinho']")
            )
        ).click()

        time.sleep(3)

    def test_ct_004_remover_produto_do_carrinho(self):
        driver = self.driver
        wait = self.wait

        # ✅ Pré-condição
        self.adicionar_produto_no_carrinho()

        # ✅ Abrir minicarrinho
        wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".header-minicart > a")
            )
        ).click()

        # ✅ Clicar na lixeira (ícone remover)
        btn_remover = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a.remove img[alt='Trash Bin Icon']")
            )
        )
        btn_remover.click()

        # ✅ Confirmar alert JS
        wait.until(EC.alert_is_present())
        driver.switch_to.alert.accept()

        time.sleep(3)

        # ✅ Validar carrinho vazio
        contador = driver.find_element(By.CSS_SELECTOR, ".header-minicart .count").text
        self.assertEqual(contador, "(0)")

    def tearDown(self):
        time.sleep(5)
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()