import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import Config

class TestProducts:
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        '''Fazer login antes de cada teste'''
        login_page = LoginPage(driver)
        login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
    
    def test_visualizar_lista_de_produtos(self, driver):
        '''Verificar se a lista de produtos é exibida'''
        products_page = ProductsPage(driver)
        
        # Verificar se existem produtos na página
        products_count = products_page.get_products_count()
        assert products_count > 0, "Nenhum produto encontrado na página"
        assert products_count == 6, f"Esperado 6 produtos, encontrado {products_count}"
    
    def test_adicionar_produto_ao_carrinho(self, driver):
        '''Testar adição de produto ao carrinho'''
        products_page = ProductsPage(driver)
        
        # Verificar carrinho vazio
        assert products_page.get_cart_items_count() == 0, "Carrinho deveria estar vazio"
        
        # Adicionar produto
        products_page.add_first_product_to_cart()
        
        # Verificar badge do carrinho
        cart_count = products_page.get_cart_items_count()
        assert cart_count == 1, f"Esperado 1 item no carrinho, encontrado {cart_count}"