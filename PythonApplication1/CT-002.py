import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


class TestBuscarProdutoWorldTennis(unittest.TestCase):

    def setUp(self):
        servico = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=servico)
        self.driver.get("https://www.wtennis.com.br")
        self.wait = WebDriverWait(self.driver, 15)

        # ✅ Fecha pop-ups iniciais (mesma lógica do CT-001)
        self.fechar_popups()

    # ✅ Função reutilizada do CT-001 (SEM ALTERAR A LÓGICA)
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

        # Banner de cookies (clique via JS, igual ao CT-001)
        try:
            cookie_btn = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//div[@class='cookies-warning']//a[text()='Concordar e fechar']")
                )
            )
            driver.execute_script("arguments[0].click();", cookie_btn)
        except:
            pass

    def test_ct_002_buscar_produto(self):
        driver = self.driver
        wait = self.wait

        # Passo 1: localizar barra de busca
        campo_busca = wait.until(
            EC.visibility_of_element_located((By.ID, "search"))
        )

        # Passo 2: digitar produto
        campo_busca.send_keys("Tênis Vans")

        # Passo 3: submeter busca
        campo_busca.submit()

        # ✅ Fecha pop-ups que podem reaparecer após a busca
        self.fechar_popups()

        # ✅ Validação correta (URL SEO)
        self.assertTrue(
            "tenis" in driver.current_url.lower()
        )

        # ✅ Validação principal: produtos exibidos
        produtos = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "item"))
        )
        self.assertGreater(len(produtos), 0)

        # Tempo para VISUALIZAR os resultados
        time.sleep(10)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()