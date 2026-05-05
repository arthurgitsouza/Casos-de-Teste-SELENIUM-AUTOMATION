import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


class TestValidarProdutoCarrinhoWorldTennis(unittest.TestCase):

    def setUp(self):
        servico = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=servico)
        self.driver.get("https://www.wtennis.com.br")
        self.wait = WebDriverWait(self.driver, 15)

        self.fechar_popups()

    # ✅ Função padrão (igual aos CTs anteriores)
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

    def adicionar_produto_ao_carrinho(self):
        driver = self.driver
        wait = self.wait

        # Buscar produto
        campo_busca = wait.until(
            EC.visibility_of_element_located((By.ID, "search"))
        )
        campo_busca.send_keys("Tênis Vans")
        campo_busca.submit()

        self.fechar_popups()

        # Abrir primeiro produto
        wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".products-grid .item a.product-image-href")
            )
        ).click()

        self.fechar_popups()

        # Selecionar tamanho
        wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "span.tamanho")
            )
        ).click()

        time.sleep(1)

        # Adicionar ao carrinho
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(@class,'btn-cart') or @title='Adicionar ao carrinho']")
            )
        ).click()

        time.sleep(3)

    def test_ct_004_remover_produto_do_minicarrinho(self):
        driver = self.driver
        wait = self.wait

        # ✅ Pré-condição: produto no carrinho
        self.adicionar_produto_ao_carrinho()

        # ✅ O minicarrinho JÁ está aberto automaticamente
        item = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".minicart-wrapper .item")
            )
        )
        self.assertTrue(item.is_displayed())

        # 🔴 PASSO NOVO — clicar na lixeira
        botao_lixeira = item.find_element(
            By.CSS_SELECTOR, "a.remove img[alt='Trash Bin Icon']"
        )
        botao_lixeira.click()

        # ✅ Tratar o ALERT JavaScript
        wait.until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()

        # ✅ Aguardar atualização do carrinho
        time.sleep(3)

        # ✅ Validar que o carrinho ficou vazio
        
        contador = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".header-minicart .count")
            )
        ).text

        self.assertEqual(contador.strip(), "0")


    
    def tearDown(self):
        print("\n✅ Teste finalizado. O navegador permanecerá aberto para visualização.")
        time.sleep(60)  # deixa aberto por 1 minuto
        # self.driver.quit()



if __name__ == "__main__":
    unittest.main()