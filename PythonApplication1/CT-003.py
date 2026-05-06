import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


class TestAdicionarProdutoCarrinhoWorldTennis(unittest.TestCase):

    def setUp(self):
        servico = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=servico)
        self.driver.get("https://www.wtennis.com.br")
        self.wait = WebDriverWait(self.driver, 15)

        # ✅ Fecha pop-ups iniciais
        self.fechar_popups()

    # ✅ Função padrão (HERDADA dos CT-001 e CT-002)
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

        # Banner de cookies (clique via JS)
        try:
            cookie_btn = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//div[@class='cookies-warning']//a[text()='Concordar e fechar']")
                )
            )
            driver.execute_script("arguments[0].click();", cookie_btn)
        except:
            pass

    def test_ct_003_adicionar_produto_ao_carrinho(self):
        driver = self.driver
        wait = self.wait

        # Passo 1: Buscar produto
        campo_busca = wait.until(
            EC.visibility_of_element_located((By.ID, "search"))
        )
        campo_busca.send_keys("Tênis Vans")
        campo_busca.submit()

        self.fechar_popups()

        # Passo 2: Abrir primeiro produto
        primeiro_produto = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".products-grid .item a.product-image-href")
            )
        )
        primeiro_produto.click()

        self.fechar_popups()

        # ✅ Passo 3: Selecionar o PRIMEIRO TAMANHO disponível
       
        tamanho = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "span.tamanho")
            )
        )
        tamanho.click()

        time.sleep(1)


        # Pequena pausa para o Magento registrar a seleção
        time.sleep(1)

        # ✅ Passo 4: Adicionar ao carrinho
        botao_add_carrinho = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(@class,'btn-cart') or @title='Adicionar ao carrinho']")
            )
        )
        botao_add_carrinho.click()

        # Aguarda atualização do carrinho
        time.sleep(3)

        # ✅ Passo 5: Validar carrinho
        contador = driver.find_element(By.CSS_SELECTOR, ".header-minicart .count").text
        self.assertNotEqual(contador, "(0)")

    def tearDown(self):
        time.sleep(5)
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()