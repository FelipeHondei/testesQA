import os

class Config:
    # URLs
    BASE_URL = "https://www.saucedemo.com"
    
    # Timeouts
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 15
    
    # Diretórios
    SCREENSHOTS_DIR = "screenshots"
    REPORTS_DIR = "reports"
    
    # Credenciais de teste
    VALID_USERNAME = "standard_user"
    VALID_PASSWORD = "secret_sauce"
    INVALID_USERNAME = "invalid_user"
    INVALID_PASSWORD = "wrong_password"
    
    # Criar diretórios se não existirem
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)