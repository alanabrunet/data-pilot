
import os
import json
from dotenv import load_dotenv

load_dotenv()
import streamlit as st
import pandas as pd
import plotly.express as px
from openai import (
    OpenAI,
    APIConnectionError,
    APITimeoutError,
    APIStatusError,
    AuthenticationError,
    BadRequestError,
    RateLimitError,
)

# Configuração da página
st.set_page_config(
    page_title="Data Pilot - Assistente de Vendas",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Pilot - Análise Inteligente de Vendas")
st.write("Painel de análise de vendas com assistente de IA")

# Conexão com OpenRouter
api_key = os.getenv("OPENROUTER_API_KEY")

# Carregar dados
@st.cache_data
def carregar_dados():
    # Leitura da base original
    df = pd.read_csv("sales.csv")

    # Tratamento dos dados
    df["data"] = pd.to_datetime(df["data"])
    df["status"] = df["status"].str.strip().str.lower()
    df["categoria"] = df["categoria"].str.strip().str.lower()

    # Remoção de registros duplicados
    df = df.drop_duplicates()

    # Cálculo da receita
    df["receita"] = df["quantidade"] * df["preco_unitario"]

    # Salvamento da base tratada
    df.to_csv(
        "sales_tratado.csv",
        sep=";",
        decimal=",",
        index=False
    )

    # Leitura da base tratada
    df = pd.read_csv(
        "sales_tratado.csv",
        sep=";",
        decimal=","
    )

    df["data"] = pd.to_datetime(df["data"])

    return df

df = carregar_dados()

# Filtro por categoria: a seleção será aplicada a todos os status.
st.subheader("Filtro de vendas")

categorias = ["Todas"] + sorted(df["categoria"].dropna().unique().tolist())

categoria_selecionada = st.selectbox(
    "Filtrar por categoria",
    categorias
)

if categoria_selecionada == "Todas":
    df_categoria = df.copy()
else:
    df_categoria = df[df["categoria"] == categoria_selecionada].copy()

# Indicadores e gráficos principais continuam considerando apenas concluídos.
df_filtrado = df_categoria[df_categoria["status"] == "concluido"].copy()

# Indicadores
receita = df_filtrado["receita"].sum()
pedidos = df_filtrado["pedido_id"].nunique()
ticket = receita / pedidos if pedidos else 0
clientes = df_filtrado["cliente_id"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Receita Total", f"R$ {receita:,.2f}")
col2.metric("Pedidos Concluídos", pedidos)
col3.metric("Ticket Médio", f"R$ {ticket:,.2f}")
col4.metric("Clientes Únicos", clientes)

# Gráfico mensal
st.subheader("Receita por mês")

mensal = df_filtrado.copy()
mensal["mes"] = mensal["data"].dt.to_period("M").astype(str)

receita_mensal = (
    mensal.groupby("mes")["receita"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    receita_mensal,
    x="mes",
    y="receita",
    markers=True,
    title="Evolução mensal"
)

st.plotly_chart(fig1, use_container_width=True)

# Gráfico por categoria
st.subheader("Receita por categoria")

categoria = (
    df_filtrado.groupby("categoria")["receita"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    categoria,
    x="categoria",
    y="receita",
    title="Faturamento por categoria"
)

st.plotly_chart(fig2, use_container_width=True)

# Funções de análise para a IA
def obter_metricas():
    pedidos = df_filtrado["pedido_id"].nunique()
    receita = float(df_filtrado["receita"].sum())

    return {
        "receita_total": round(receita, 2),
        "total_pedidos": int(pedidos),
        "ticket_medio": round(receita / pedidos, 2) if pedidos else 0,
        "clientes_unicos": int(df_filtrado["cliente_id"].nunique())
    }


def receita_por_categoria():
    resultado = (
        df_filtrado.groupby("categoria")["receita"]
        .sum()
        .sort_values(ascending=False)
    )

    return {
        str(nome): round(float(valor), 2)
        for nome, valor in resultado.items()
    }


def receita_por_mes():
    resultado = (
        df_filtrado.groupby(
            df_filtrado["data"].dt.to_period("M")
        )["receita"].sum()
    )

    return {
        str(mes): round(float(valor), 2)
        for mes, valor in resultado.items()
    }



# Novas ferramentas de análise
# Todas respeitam a categoria selecionada no painel.
def faturamento_total():
    concluidos = df_categoria[df_categoria["status"] == "concluido"]
    return round(float(concluidos["receita"].sum()), 2)


def pedidos_cancelados():
    cancelados = df_categoria[df_categoria["status"] == "cancelado"]
    return int(cancelados["pedido_id"].nunique())


def receita_por_status():
    resultado = df_categoria.groupby("status")["receita"].sum()
    return {
        str(status): round(float(valor), 2)
        for status, valor in resultado.items()
    }


def resumo_pedidos_categoria():
    concluidos = df_categoria[df_categoria["status"] == "concluido"]
    cancelados = df_categoria[df_categoria["status"] == "cancelado"]

    qtd_concluidos = int(concluidos["pedido_id"].nunique())
    qtd_cancelados = int(cancelados["pedido_id"].nunique())

    receita_concluidos = round(float(concluidos["receita"].sum()), 2)
    receita_cancelados = round(float(cancelados["receita"].sum()), 2)

    total_pedidos = qtd_concluidos + qtd_cancelados

    return {
        "categoria_selecionada": categoria_selecionada,
        "pedidos_concluidos": qtd_concluidos,
        "pedidos_cancelados": qtd_cancelados,
        "total_pedidos": total_pedidos,
        "faturamento_concluidos": receita_concluidos,
        "faturamento_cancelados": receita_cancelados,
        "taxa_cancelamento": round(
            qtd_cancelados / total_pedidos * 100, 2
        ) if total_pedidos else 0
    }


funcoes_disponiveis = {
    "obter_metricas": obter_metricas,
    "receita_por_categoria": receita_por_categoria,
    "receita_por_mes": receita_por_mes,
    "faturamento_total": faturamento_total,
    "pedidos_cancelados": pedidos_cancelados,
    "receita_por_status": receita_por_status,
    "resumo_pedidos_categoria": resumo_pedidos_categoria
}

# Descrição das ferramentas
ferramentas = [
    {
        "type": "function",
        "function": {
            "name": "obter_metricas",
            "description": "Retorna receita total, pedidos, ticket médio e clientes únicos.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "receita_por_categoria",
            "description": "Retorna o faturamento SOMENTE dos pedidos concluídos, separado por categoria, respeitando o filtro do painel. Use esta ferramenta para identificar e comparar as categorias com maior faturamento concluído.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "receita_por_mes",
            "description": "Retorna o faturamento mensal das vendas.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "faturamento_total",
            "description": "Retorna o faturamento dos pedidos concluídos na categoria selecionada no painel.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "pedidos_cancelados",
            "description": "Retorna a quantidade de pedidos cancelados na categoria selecionada no painel.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "receita_por_status",
            "description": "Retorna a receita separada por status, considerando a categoria selecionada no painel.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "resumo_pedidos_categoria",
            "description": "Retorna pedidos concluídos, cancelados, total, faturamento por status e taxa de cancelamento da categoria selecionada no painel. Use esta ferramenta para perguntas sobre esses indicadores.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    }
]

# Assistente de IA
st.divider()
st.header("🤖 Converse com o Data Pilot")

st.write(
    "Faça perguntas sobre suas vendas, categorias, "
    "faturamento e desempenho mensal."
)

if "historico" not in st.session_state:
    st.session_state.historico = []

if st.button("Limpar conversa"):
    st.session_state.historico = []
    st.rerun()

# Exibir histórico
for mensagem in st.session_state.historico:
    if mensagem["role"] in ["user", "assistant"]:
        with st.chat_message(mensagem["role"]):
            st.markdown(mensagem["content"])

# Campo de pergunta
pergunta = st.chat_input("Ex.: Qual categoria vendeu mais?")

if pergunta:

    if not api_key:
        st.error("Configure a variável OPENROUTER_API_KEY.")
    else:
        # Desativa novas tentativas automáticas para evitar chamadas extras
        # quando o provedor estiver indisponível ou limitando requisições.
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
            timeout=45.0,
            max_retries=0
        )

        st.session_state.historico.append({
            "role": "user",
            "content": pergunta
        })

        with st.spinner("Analisando os dados..."):

            try:
                mensagens = [
                    {
                        "role": "system",
                        "content": (
                    "Você é o Data Pilot, assistente especializado em análise de vendas. "
                    "Responda sempre em português, com clareza e precisão. "
                    "Utilize as ferramentas disponíveis para consultar os dados reais. "
                    "Nunca invente números ou resultados. "
                    "\n\nREGRAS DE CÁLCULO: "
                    "O total de pedidos é SEMPRE a soma dos pedidos concluídos e cancelados. "
                    "Nunca confunda pedidos concluídos com o total de pedidos. "
                    "A taxa de cancelamento é pedidos cancelados divididos pelo total de pedidos, vezes 100. "
                    "Na base completa: 295 concluídos + 205 cancelados = 500 pedidos totais. "
                    "A taxa correta nessa base é 205 dividido por 500, vezes 100 = 41%. "
                    "Nunca use 295 como denominador da taxa de cancelamento. "
                    "Consulte as ferramentas para obter separadamente as quantidades concluídas e canceladas. "
                    "Se não conseguir obter essas quantidades, não invente o total nem a taxa. "
                    "O ticket médio dos pedidos concluídos é a receita concluída dividida pela quantidade de pedidos concluídos. "
                    "Nunca use clientes ou pedidos cancelados como denominador do ticket médio. "
                    "Use os valores retornados pelas ferramentas como fonte principal. "
                    "Se uma informação não estiver disponível, informe isso claramente. "
                    "\n\nREGRAS DE FILTRO: "
                    "Todas as ferramentas devem considerar a categoria selecionada no painel. "
                    "Para perguntas sobre pedidos e faturamento por status, use resumo_pedidos_categoria. "
                    "Se a seleção for Todas, considere todas as categorias. "
                    "Os indicadores principais do painel consideram apenas pedidos concluídos. "
                    "\n\nREGRAS DE FORMATAÇÃO: "
                    "Responda em português claro e profissional. "
                    "Não exiba códigos HTML, comandos LaTeX ou cálculos em blocos de código. "
                    "Apresente operações matemáticas em frases normais, usando ÷ e = quando útil. "
                    "Formate valores monetários no padrão brasileiro, como R$ 1.234,56. "
                    "Apresente percentuais com duas casas decimais. "
                    "Use listas e tabelas Markdown quando forem úteis. "
                    "Destaque os resultados principais em negrito. "
                    "Não invente informações para completar tabelas. "
                    "REGRAS PARA COMPARAÇÕES PERCENTUAIS: "
                    "Antes de comparar dois valores, identifique qual é o maior e qual é o menor. "
                    "A diferença absoluta é sempre o maior valor menos o menor valor. "
                    "Para calcular quanto um valor está acima ou abaixo de outro, use como denominador o valor de referência indicado. "
                    "Se A for maior que B, diga que B está abaixo de A, e nunca o contrário. "
                    "Se A for menor que B, diga que A está abaixo de B. "
                    "Use a fórmula: (valor maior - valor menor) dividido pelo valor de referência, vezes 100. "
                    "Confira se o texto da conclusão corresponde ao resultado matemático. "
                    "Em toda comparação percentual solicitada, apresente obrigatoriamente a diferença em reais e o percentual. "
                    "Nunca encerre uma comparação percentual sem informar o percentual calculado. "
                    "Se a referência for Casa inteligente, divida a diferença pelo faturamento de Casa inteligente. "
                )
                    }
                ] + st.session_state.historico

                resposta_texto = None

                for tentativa in range(5):

                    resposta = client.chat.completions.create(
                        model="openrouter/free",
                        messages=mensagens,
                        tools=ferramentas,
                        tool_choice="auto",
                        max_tokens=4000
                    )

                    mensagem = resposta.choices[0].message

                    print("=== DIAGNOSTICO OPENROUTER ===")
                    print("Modelo:", resposta.model)
                    print("Motivo do término:",
                          resposta.choices[0].finish_reason)
                    print("Conteúdo recebido:", repr(mensagem.content))
                    print("Chamadas de ferramentas:",
                          bool(mensagem.tool_calls))
                    print("==============================")

                    if mensagem.tool_calls:

                        mensagens.append(
                            mensagem.model_dump(exclude_none=True)
                        )

                        for chamada in mensagem.tool_calls:

                            nome = chamada.function.name

                            if nome in funcoes_disponiveis:
                                resultado = funcoes_disponiveis[nome]()

                                conteudo = json.dumps(
                                    resultado,
                                    ensure_ascii=False
                                )
                            else:
                                conteudo = "Ferramenta não encontrada."

                            mensagens.append({
                                "role": "tool",
                                "tool_call_id": chamada.id,
                                "content": conteudo
                            })

                    else:
                        resposta_texto = (
                            mensagem.content
                            or "Não foi possível gerar uma resposta."
                        )
                        break

                if resposta_texto is None:
                    raise RuntimeError(
                        "O assistente não conseguiu concluir a consulta."
                    )

                st.session_state.historico.append({
                    "role": "assistant",
                    "content": resposta_texto
                })

            except RateLimitError:
                st.warning(
                    "O limite de requisições do OpenRouter foi atingido. "
                    "Aguarde a renovação da cota e tente novamente. "
                    "Nenhuma nova tentativa automática será feita."
                )
            except AuthenticationError:
                st.error(
                    "A chave do OpenRouter foi recusada. Confira o segredo "
                    "OPENROUTER_API_KEY no Colab, sem compartilhar a chave."
                )
            except APITimeoutError:
                st.warning(
                    "O OpenRouter demorou demais para responder. "
                    "Tente novamente mais tarde."
                )
            except APIConnectionError:
                st.warning(
                    "Não foi possível conectar ao OpenRouter. "
                    "Verifique a conexão e tente novamente."
                )
            except BadRequestError:
                st.error(
                    "O OpenRouter recusou o formato da solicitação. "
                    "A consulta não foi concluída; será necessário revisar a chamada."
                )
            except APIStatusError as erro:
                if erro.status_code == 429:
                    st.warning(
                        "O OpenRouter limitou temporariamente as requisições. "
                        "Aguarde antes de tentar novamente."
                    )
                elif erro.status_code >= 500:
                    st.warning(
                        "O serviço do OpenRouter apresentou uma instabilidade. "
                        "Tente novamente mais tarde."
                    )
                else:
                    st.error(
                        f"O OpenRouter retornou um erro (HTTP {erro.status_code}). "
                        "Confira a configuração da integração."
                    )
            except Exception as erro:
                print(
                    f"Erro inesperado no Data Pilot: "
                    f"{type(erro).__name__}: {erro}"
                )
                st.error(
                    "Ocorreu um erro inesperado ao consultar a IA. "
                    "Os detalhes foram registrados no log do servidor."
                )

        st.rerun()
