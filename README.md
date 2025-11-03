# 🧪 Projeto de Automação de Testes - Selenium + Python

Projeto completo de automação de testes web usando Selenium WebDriver com Python, seguindo o padrão Page Object Model (POM).

## 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Google Chrome instalado

## 🚀 Instalação

1. Clone ou baixe este projeto
2. Crie um ambiente virtual:
```bash
python -m venv venv
```

3. Ative o ambiente virtual:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 📁 Estrutura do Projeto

```
projeto-qa-selenium/
├── config/
│   └── config.py              # Configurações do projeto
├── pages/
│   ├── base_page.py           # Classe base com métodos reutilizáveis
│   ├── login_page.py          # Page Object da página de login
│   └── products_page.py       # Page Object da página de produtos
├── tests/
│   ├── conftest.py            # Fixtures do pytest
│   ├── test_login.py          # Testes de login
│   └── test_products.py       # Testes de produtos
├── screenshots/               # Screenshots de falhas
├── reports/                   # Relatórios HTML
├── requirements.txt           # Dependências do projeto
└── README.md                  # Documentação
```

## 🧪 Executando os Testes

### Executar todos os testes:
```bash
pytest
```

### Executar testes com relatório HTML:
```bash
pytest --html=reports/report.html --self-contained-html
```

### Executar testes específicos:
```bash
# Apenas testes de login
pytest tests/test_login.py

# Um teste específico
pytest tests/test_login.py::TestLogin::test_login_com_credenciais_validas
```

### Executar com verbose:
```bash
pytest -v
```

### Executar em modo headless (sem abrir navegador):
Descomente a linha `options.add_argument("--headless")` no arquivo `tests/conftest.py`

## 📊 Relatórios

- **HTML Report**: Gerado na pasta `reports/` após execução com flag `--html`
- **Screenshots**: Capturas de tela automáticas em caso de falha na pasta `screenshots/`

## 🎯 Funcionalidades Implementadas

- ✅ Page Object Model (POM)
- ✅ Configuração centralizada
- ✅ WebDriver Manager (instalação automática do ChromeDriver)
- ✅ Waits explícitos e implícitos
- ✅ Captura de screenshots em falhas
- ✅ Relatórios HTML detalhados
- ✅ Fixtures reutilizáveis
- ✅ Organização profissional do código

## 🔧 Personalização

### Alterar site de teste:
Edite `BASE_URL` em `config/config.py`

### Adicionar novos testes:
1. Crie um novo arquivo na pasta `tests/`
2. Importe as Page Objects necessárias
3. Escreva seus casos de teste

### Criar novas Page Objects:
1. Crie um novo arquivo na pasta `pages/`
2. Herde de `BasePage`
3. Defina os locators e métodos da página

## 📚 Próximos Passos

- [ ] Integrar com CI/CD (GitHub Actions, Jenkins)
- [ ] Adicionar testes de API
- [ ] Implementar Data-Driven Testing
- [ ] Adicionar testes de performance
- [ ] Integrar com Allure Reports

## 🤝 Contribuindo

Este é um projeto de portfólio educacional. Sinta-se livre para:
- Adicionar novos testes
- Melhorar a estrutura
- Implementar novas funcionalidades
- Corrigir bugs

## 📝 Licença

Projeto livre para uso educacional e portfólio.