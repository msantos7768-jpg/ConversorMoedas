# 💱 Conversor de Moedas

Aplicação web desenvolvida em Python para conversão de moedas em tempo real, utilizando o framework Flask e a API Frankfurter.

O projeto foi desenvolvido com o objetivo de praticar o consumo de APIs REST, manipulação de dados JSON, requisições HTTP e integração entre frontend e backend.

## 📋 Funcionalidades

- Conversão entre diferentes moedas.
- Consulta de taxas de câmbio.
- Exibição da data da cotação.
- Cálculo automático do valor convertido.
- Interface web para entrada de dados.
- Tratamento de erros na comunicação com a API.

## 🚀 Tecnologias utilizadas

### Backend
- Python
- Flask
- Requests

### Frontend
- HTML5
- CSS3
- Jinja2

### API externa
- Frankfurter API (v2)

## 📂 Estrutura do projeto

```text
conversor-moedas/
│
├── conversorMoedas.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

### Responsabilidades

| Arquivo | Descrição |
|---|---|
| `conversorMoedas.py` | Gerenciamento das rotas, consumo da API e processamento da conversão. |
| `index.html` | Interface e formulário de conversão. |
| `style.css` | Estilização da aplicação. |
| `requirements.txt` | Dependências do projeto. |

## ⚙️ Como funciona

1. O usuário acessa a aplicação pelo navegador.
2. Informa a moeda de origem, a moeda de destino e o valor.
3. O formulário envia os dados ao backend através de uma requisição HTTP POST.
4. O Flask recebe e processa os dados.
5. O Python consulta a API Frankfurter utilizando a biblioteca Requests.
6. A API retorna a taxa de câmbio em formato JSON.
7. O backend realiza o cálculo da conversão.
8. O resultado é apresentado na interface através do Jinja2.

### Fluxo da aplicação

```mermaid
flowchart TD
    A[Usuário] --> B[Interface HTML e CSS]
    B -->|HTTP POST| C[Backend Flask]
    C -->|HTTP GET| D[API Frankfurter]
    D -->|JSON| C
    C --> E[Cálculo da conversão]
    E --> F[Renderização Jinja2]
    F --> B
```

## 🌐 Consumo da API

A aplicação utiliza o seguinte endpoint da Frankfurter:

```http
GET https://api.frankfurter.dev/v2/rate/{base}/{quote}
```

### Exemplo de requisição

```http
GET https://api.frankfurter.dev/v2/rate/USD/BRL
```

### Exemplo de resposta JSON

```json
{
    "date": "2026-12-31",
    "base": "USD",
    "quote": "BRL",
    "rate": 5.50
}
```

*Os valores apresentados são apenas ilustrativos.*

### Parâmetros

| Parâmetro | Descrição |
|---|---|
| `base` | Moeda de origem. |
| `quote` | Moeda de destino. |
| `rate` | Taxa de câmbio retornada pela API. |
| `date` | Data de referência da cotação. |

## 🧮 Lógica de conversão

A conversão é realizada através da multiplicação do valor informado pela taxa de câmbio retornada pela API.

```python
valorConvertido = float(valor) * float(rate)
```

### Exemplo

```text
Moeda base: USD
Moeda de destino: BRL
Valor informado: 100
Taxa de câmbio: 5.50

Resultado: 550.00 BRL
```

## 🔧 Como executar o projeto

### Pré-requisitos

- Python 3
- Pip
- Conexão com a internet

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acesse a pasta do projeto

```bash
cd conversor-moedas
```

### 3. Crie um ambiente virtual (opcional)

```bash
python -m venv venv
```

Ativação no Windows:

```bash
venv\Scripts\activate
```

Ativação no Linux ou macOS:

```bash
source venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a aplicação

```bash
python conversorMoedas.py
```

### 6. Acesse no navegador

```text
http://127.0.0.1:5000
```

## 🧠 Conhecimentos aplicados

- Programação em Python.
- Desenvolvimento web com Flask.
- Consumo de APIs REST.
- Requisições HTTP GET e POST.
- Manipulação de JSON.
- Tratamento de exceções.
- Rotas e decorators.
- Renderização de templates.
- Integração entre frontend e backend.
- Manipulação de formulários HTML.

## 📈 Melhorias futuras

- [ ] Implementar seleção de moedas através de dropdown.
- [ ] Adicionar validação de dados no backend.
- [ ] Implementar conversão por data histórica.
- [ ] Separar o consumo da API em um módulo próprio.
- [ ] Criar uma API REST própria.
- [ ] Implementar requisições assíncronas com JavaScript.
- [ ] Adicionar testes automatizados.
- [ ] Implementar histórico de conversões.
- [ ] Realizar o deploy da aplicação.

## 📚 Documentação

- [Frankfurter API](https://frankfurter.dev/)
- [Flask](https://flask.palletsprojects.com/)
- [Requests](https://requests.readthedocs.io/)
- [Jinja2](https://jinja.palletsprojects.com/)

## 👨‍💻 Autor

**Matheus Souza**

Estudante de Engenharia de Software, com foco em desenvolvimento backend, APIs e arquitetura de software.

---

Projeto desenvolvido para fins de estudo e aprimoramento de habilidades em desenvolvimento backend.