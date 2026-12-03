# TradeAgile

**Sistema de Gestão Comercial e Controle de Estoque**

O TradeAgile é uma aplicação web desenvolvida com Python e Django, com o objetivo de facilitar a organização e o gerenciamento de operações comerciais.

A plataforma oferece recursos para administração de produtos, categorias e controle de estoque, reunindo informações em um ambiente centralizado e de fácil utilização.

## Funcionalidades

- **Dashboard:** visualização dos produtos cadastrados.
- **Gerenciamento de produtos:** cadastro, edição e exclusão de produtos.
- **Categorias:** organização e gerenciamento das categorias.
- **Controle de estoque:** acompanhamento das quantidades disponíveis.
- **Movimentações de estoque:** estrutura para registro de entradas e saídas.
- **Autenticação:** sistema de cadastro e login de usuários.

## Tecnologias utilizadas

- Python
- Django
- Django REST Framework
- MySQL
- HTML5
- CSS3
- JavaScript
- Bootstrap

## Estrutura do projeto

```text
TradeAgile/
│
├── core/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── tradeagile_project/
│
├── manage.py
├── requirements.txt
└── .gitignore
```

## Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/leosilva-code/TradeAgile.git
```

### 2. Acesse a pasta

```bash
cd TradeAgile
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

Windows:

```bash
.venv\Scripts\activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute as migrações

```bash
python manage.py migrate
```

### 7. Inicie o servidor

```bash
python manage.py runserver
```

A aplicação estará disponível em:

```text
http://127.0.0.1:8000/
```

## Desenvolvedor

**Leonardo Silva**

- GitHub: [@leosilva-code](https://github.com/leosilva-code)
- LinkedIn: [Leonardo Silva](https://www.linkedin.com/in/leonardosilv4/)

---

*Projeto desenvolvido para fins educacionais e de aprimoramento técnico em desenvolvimento de sistemas.*
