import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import Config

class TestLogin:
    
    def test_login_com_credenciais_validas(self, driver):
        '''Teste de login com usuário e senha válidos'''
        login_page = LoginPage(driver)
        products_page = ProductsPage(driver)
        
        # Realizar login
        login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        
        # Verificar se chegou na página de produtos
        assert products_page.is_on_products_page(), "Não redirecionou para página de produtos"
        assert products_page.get_page_title() == "Products", "Título da página incorreto"
    
    def test_login_com_credenciais_invalidas(self, driver):
        '''Teste de login com credenciais inválidas'''
        login_page = LoginPage(driver)
        
        # Tentar login com credenciais inválidas
        login_page.login(Config.INVALID_USERNAME, Config.INVALID_PASSWORD)
        
        # Verificar mensagem de erro
        assert login_page.is_error_displayed(), "Mensagem de erro não foi exibida"
        error_text = login_page.get_error_message()
        assert "Epic sadface" in error_text, "Mensagem de erro incorreta"
    
    def test_login_sem_username(self, driver):
        '''Teste de login sem preencher username'''
        login_page = LoginPage(driver)
        
        # Tentar login apenas com senha
        login_page.login("", Config.VALID_PASSWORD)
        
        # Verificar mensagem de erro
        assert login_page.is_error_displayed(), "Mensagem de erro não foi exibida"
        assert "Username is required" in login_page.get_error_message()
    
    def test_login_sem_password(self, driver):
        '''Teste de login sem preencher password'''
        login_page = LoginPage(driver)
        
        # Tentar login apenas com username
        login_page.login(Config.VALID_USERNAME, "")
        
        # Verificar mensagem de erro
        assert login_page.is_error_displayed(), "Mensagem de erro não foi exibida"
        assert "Password is required" in login_page.get_error_message()