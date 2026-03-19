import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

def carregar_dados(caminho: str) -> pd.DataFrame:
    return pd.read_csv(caminho)

def gerar_kpis(df: pd.DataFrame) -> dict:
    faturamento = float(df["valor_total"].sum())
    pedidos = int(df["pedido_id"].nunique())
    ticket_medio = faturamento / pedidos if pedidos else 0
    return {
        "faturamento": faturamento,
        "pedidos": pedidos,
        "ticket_medio": ticket_medio
    }

def gerar_resumo(df: pd.DataFrame) -> str:
    if df.empty:
        return "Nenhum dado encontrado para os filtros selecionados."

    top_categoria = df.groupby("categoria")["valor_total"].sum().sort_values(ascending=False).index[0]
    top_regiao = df.groupby("regiao")["valor_total"].sum().sort_values(ascending=False).index[0]
    total = df["valor_total"].sum()

    return (
        f"O faturamento total analisado é de R$ {total:,.2f}. "
        f"A categoria com melhor desempenho é {top_categoria} e a região com maior resultado é {top_regiao}. "
        f"Use a caixa de perguntas para investigar causas, padrões e comparações."
    )

def _resposta_regra(df: pd.DataFrame, pergunta: str) -> str:
    p = pergunta.lower()

    if "categoria" in p and ("vende mais" in p or "maior" in p):
        serie = df.groupby("categoria")["valor_total"].sum().sort_values(ascending=False)
        if serie.empty:
            return "Não há dados suficientes para responder."
        return f"A categoria com maior faturamento é {serie.index[0]}, com R$ {serie.iloc[0]:,.2f}."

    if "região" in p or "regiao" in p:
        serie = df.groupby("regiao")["valor_total"].sum().sort_values(ascending=False)
        if serie.empty:
            return "Não há dados suficientes para responder."
        return f"A região com maior faturamento é {serie.index[0]}, com R$ {serie.iloc[0]:,.2f}."

    if "ticket" in p:
        kpis = gerar_kpis(df)
        return f"O ticket médio é de R$ {kpis['ticket_medio']:,.2f}."

    if "faturamento" in p or "receita" in p:
        total = df["valor_total"].sum()
        return f"O faturamento total é de R$ {total:,.2f}."

    return (
        "Posso responder perguntas sobre faturamento, ticket médio, região e categoria. "
        "Exemplos: 'Qual categoria vende mais?' ou 'Qual região tem maior faturamento?'"
    )

def _resposta_openai(df: pd.DataFrame, pergunta: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY não configurada.")

    from openai import OpenAI

    resumo = df.to_csv(index=False)
    client = OpenAI(api_key=api_key)

    prompt = f"""
Você é um analista de dados de negócio.
Responda em português do Brasil, de forma objetiva e profissional.

Pergunta:
{pergunta}

Dados CSV:
{resumo}

Regras:
- Use apenas os dados fornecidos.
- Se não houver base suficiente, diga isso.
- Responda de forma curta e clara.
"""
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": "Você é um assistente especialista em análise de dados e negócio."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content.strip()

def responder_pergunta(df: pd.DataFrame, pergunta: str, usar_llm: bool = True):
    if usar_llm:
        try:
            return _resposta_openai(df, pergunta), "OpenAI"
        except Exception:
            pass
    return _resposta_regra(df, pergunta), "Simulação local"
