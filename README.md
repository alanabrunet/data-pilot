# 📊 Data Pilot — Análise Inteligente de Vendas

O **Data Pilot** é uma aplicação desenvolvida em Python que combina um painel interativo de vendas com um assistente de Inteligência Artificial. O projeto permite acompanhar indicadores comerciais e consultar os dados por meio de perguntas em português.

A aplicação foi desenvolvida como parte do desafio prático da **DIO**, envolvendo análise de dados, visualização e integração com modelos de linguagem por meio do OpenRouter.

## 🎯 Objetivo

Transformar dados de vendas em informações úteis para análise e tomada de decisão, utilizando Python para realizar os cálculos e Inteligência Artificial para interpretar as perguntas e apresentar os resultados.

**Princípio do projeto:** o Python calcula; a IA interpreta e explica os resultados.

## 🚀 Funcionalidades

### Painel de vendas
- Receita total de pedidos concluídos.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Filtro de análise por categoria.
- Gráficos de faturamento por categoria e evolução mensal.

### Assistente de IA
- Perguntas em linguagem natural, em português.
- Consulta de indicadores de vendas.
- Seleção de ferramentas (*Function Calling*) pelo modelo.
- Respostas baseadas nos resultados calculados pelo Python.

### Ferramentas disponíveis

O assistente utiliza funções Python para consultar os dados:

- `obter_metricas`: consulta receita, pedidos concluídos, ticket médio e clientes únicos.
- `receita_por_categoria`: consulta o faturamento por categoria.
- `receita_por_mes`: consulta a evolução mensal da receita.
- `faturamento_total`: consulta o faturamento total.
- `pedidos_cancelados`: consulta informações sobre pedidos cancelados.
- `receita_por_status`: consulta a receita conforme o status dos pedidos.
- `resumo_pedidos_categoria`: retorna pedidos concluídos, cancelados, faturamento por status e taxa de cancelamento da categoria selecionada.

## 💡 Melhoria implementada

Foi adicionada a ferramenta `resumo_pedidos_categoria`, permitindo analisar separadamente pedidos concluídos e cancelados, seus respectivos faturamentos e a taxa de cancelamento da categoria selecionada.

Essa melhoria amplia as possibilidades de consulta do assistente e permite investigar o desempenho das categorias além da receita de vendas concluídas.

## 📈 Base de dados

O projeto utiliza o arquivo `sales.csv`, uma base de dados de vendas utilizada no desafio da DIO, contendo 500 registros e informações como:

- Identificação do pedido;
- Data;
- Produto;
- Categoria;
- Cliente;
- Cidade;
- Canal de venda;
- Quantidade;
- Preço unitário;
- Status do pedido.

Os dados são tratados com Pandas, incluindo padronização de informações, tratamento de datas, cálculo da receita e análise dos status dos pedidos.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenAI Python SDK
- OpenRouter API

## 📁 Estrutura do projeto

```text
data-pilot/
├── app.py
├── sales.csv
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/alanabrunet/data-pilot.git
```

### 2. Entre na pasta do projeto

```bash
cd data-pilot
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a chave da API

Crie uma conta no [OpenRouter](https://openrouter.ai/) e obtenha uma chave de API.

Copie o arquivo `.env.example` para `.env`:

```bash
cp .env.example .env
```

No Windows, também é possível copiar o arquivo manualmente.

Edite o `.env` e informe sua chave:

```env
OPENROUTER_API_KEY=sua_chave_aqui
```

O projeto utiliza o modelo `openrouter/free`.

**Importante:** nunca publique sua chave de API. O arquivo `.env` está incluído no `.gitignore`; somente o `.env.example` deve ser enviado ao GitHub.

### 5. Execute a aplicação

```bash
streamlit run app.py
```

A aplicação será disponibilizada no endereço local informado pelo Streamlit.

## 🤖 Integração com Inteligência Artificial

A integração com o OpenRouter permite que o modelo selecione ferramentas conforme a pergunta do usuário.

As funções são descritas com nome, descrição e parâmetros. Quando o modelo solicita uma ferramenta, o Python executa o cálculo correspondente e devolve o resultado para a geração da resposta.

O modelo não deve inventar indicadores: os valores são obtidos por meio das funções de análise implementadas no projeto.

**Observação:** modelos gratuitos podem apresentar limites diários de utilização e variações de disponibilidade.

## 📚 Aprendizados

Durante o desenvolvimento foram praticados conceitos de:

- Manipulação e tratamento de dados com Pandas;
- Cálculo de indicadores de negócio;
- Construção de dashboards com Streamlit;
- Visualização de dados com Plotly;
- Integração com APIs de Inteligência Artificial;
- Function Calling;
- Organização e documentação de projetos Python.

## 📸 Demonstração

As capturas de tela do dashboard e das conversas com o assistente serão adicionadas nesta seção após a validação final da aplicação.

## 👩‍💻 Autora

**Alana Brunet**

GitHub: [@alanabrunet](https://github.com/alanabrunet)

---

Projeto desenvolvido como parte dos estudos em Python, Análise de Dados e Inteligência Artificial.
