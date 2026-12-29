# 📊 Data Pilot — Análise Inteligente de Vendas

O **Data Pilot** é uma aplicação desenvolvida em Python que combina um painel interativo de vendas com um assistente de Inteligência Artificial. O projeto permite acompanhar indicadores comerciais e consultar os dados por meio de perguntas em português.

Desenvolvido como parte do desafio prático da **DIO**, envolvendo análise de dados, visualização e integração com modelos de linguagem por meio do OpenRouter.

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

- `obter_metricas`: consulta receita, pedidos concluídos, ticket médio e clientes únicos.
- `receita_por_categoria`: consulta o faturamento por categoria.
- `receita_por_mes`: consulta a evolução mensal da receita.
- `faturamento_total`: consulta o faturamento dos pedidos concluídos.
- `pedidos_cancelados`: consulta a quantidade de pedidos cancelados.
- `receita_por_status`: consulta a receita conforme o status dos pedidos.
- `resumo_pedidos_categoria`: retorna pedidos concluídos, cancelados, faturamento por status e taxa de cancelamento da categoria selecionada.

## 💡 Melhoria implementada

Foi adicionada a ferramenta `resumo_pedidos_categoria`, permitindo analisar separadamente pedidos concluídos e cancelados, seus respectivos faturamentos e a taxa de cancelamento da categoria selecionada.

Essa melhoria amplia as possibilidades de consulta do assistente e permite investigar o desempenho das categorias além da receita de vendas concluídas.

## 📈 Base de dados e tratamento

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

O tratamento é realizado com Pandas e inclui:

- Conversão das datas;
- Padronização dos campos de status e categoria;
- Remoção de registros duplicados;
- Cálculo da receita de cada registro;
- Exportação da base tratada em CSV, com separador `;` e vírgula como separador decimal;
- Leitura da base tratada para utilização na aplicação.

O arquivo `sales_tratado.csv` é gerado pelo aplicativo a partir da base original.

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
├── sales_tratado.csv
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 📸 Demonstração

### Dashboard de vendas

![Dashboard do Data Pilot](imagens/dashboard.webp)

A imagem apresenta os indicadores gerais de vendas, considerando todas as categorias.
