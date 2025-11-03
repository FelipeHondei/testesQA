import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from config.config import Config

@pytest.fixture(scope="function")
def driver():
    # Configurar Chrome options
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    # Descomente a linha abaixo para rodar headless
    # options.add_argument("--headless")
    
    # Inicializar driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    
    # Navegar para a URL base
    driver.get(Config.BASE_URL)
    
    yield driver
    
    # Teardown
    driver.quit()

@pytest.fixture(scope="function")
def take_screenshot_on_failure(request, driver):
    yield
    if request.node.rep_call.failed:
        from pages.base_page import BasePage
        page = BasePage(driver)
        page.take_screenshot(f"failure_{request.node.name}")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)