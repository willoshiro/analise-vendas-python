"""
Analise da Base de Dados de Vendas
==================================
Responde as 5 perguntas da avaliação:

  1. Qual a região com a maior quantidade de vendas?
  2. Qual vendedor teve a maior soma de Total ($)?
  3. Qual foi o produto mais vendido?
  4. Qual a taxa de devolucao global?
  5. Qual o tipo de envio mais usado?
"""

# ---------------------------------------------------------------------------
# 1. IMPORTAÇÕES
# ---------------------------------------------------------------------------
import sys                      # lê o caminho do arquivo passado na linha de comando
import pandas as pd             # manipulação e agregação dos dados (DataFrame)

# ---------------------------------------------------------------------------
# 2. CONFIGURAÇÕES
# ---------------------------------------------------------------------------
ARQUIVO_PADRAO = "Base de Dados.xlsx"

# Valor da coluna "Devolucao" que indica que o pedido NAO teve problema.
# Qualquer outro valor (Cancelamento, Erro de Endereco, Extravio) conta como devolucao.
SEM_DEVOLUCAO = "Sem devolução"


# ---------------------------------------------------------------------------
# 3. FUNCOES
# ---------------------------------------------------------------------------
def carregar_dados(caminho):
    """Le a planilha Excel e valida se as colunas necessarias existem."""
    df = pd.read_excel(caminho)

    colunas_necessarias = {"ID", "Vendedor", "Produto", "Quantidade", "Total",
                           "Devolucao", "Tipo de Envio", "Regiao"}
    faltando = colunas_necessarias - set(df.columns)
    if faltando:
        raise ValueError(f"Colunas ausentes na planilha: {sorted(faltando)}")
    return df


def verificar_qualidade(df):
    """Checagens basicas: valores nulos, IDs duplicados e consistencia do Total."""
    return {
        "linhas": len(df),
        "colunas": df.shape[1],
        "valores_nulos": int(df.isna().sum().sum()),
        "ids_duplicados": int(df["ID"].duplicated().sum()),
        # Total deve ser igual a Quantidade x Preco (tolerancia de 1 centavo)
        "total_inconsistente": int(
            ((df["Quantidade"] * df["Preco"] - df["Total"]).abs() > 0.01).sum()
        ),
    }


def resumo_por(df, coluna):
    """
    Agrupa por 'coluna' e calcula, para cada grupo:
      - Pedidos    : numero de linhas (cada linha = 1 venda/pedido)
      - Unidades   : soma da coluna Quantidade
      - Total ($)  : soma da coluna Total
    """
    return (
        df.groupby(coluna)
          .agg(Pedidos=("ID", "count"),
               Unidades=("Quantidade", "sum"),
               Total=("Total", "sum"))
    )


def executar_analise(caminho):
    """Executa as 5 analises e devolve tudo em um dicionario."""
    df = carregar_dados(caminho)
    r = {"qualidade": verificar_qualidade(df)}

    # --- Pergunta 1: regiao com maior quantidade de vendas ------------------
    # Criterio principal: numero de vendas (pedidos). Unidades mostradas como
    # conferencia: o resultado e o mesmo nos dois criterios.
    reg = resumo_por(df, "Regiao").sort_values("Pedidos", ascending=False)
    r["regiao"] = reg
    r["regiao_top"] = reg.index[0]

    # --- Pergunta 2: vendedor com maior soma de Total ($) -------------------
    vend = resumo_por(df, "Vendedor").sort_values("Total", ascending=False)
    r["vendedor"] = vend
    r["vendedor_top"] = vend.index[0]

    # --- Pergunta 3: produto mais vendido -----------------------------------
    # Criterio principal: unidades vendidas (soma de Quantidade).
    prod = resumo_por(df, "Produto").sort_values("Unidades", ascending=False)
    r["produto"] = prod
    r["produto_top"] = prod.index[0]

    # Conferencia: as camisetas estao divididas por tamanho (PP, P, M, G, GG).
    # Somando todas em uma unica familia "Camiseta", o resultado muda?
    familia = df["Produto"].where(~df["Produto"].str.startswith("Camiseta"), "Camiseta")
    prod_familia = (
        df.assign(Familia=familia)
          .groupby("Familia")
          .agg(Pedidos=("ID", "count"), Unidades=("Quantidade", "sum"))
          .sort_values("Unidades", ascending=False)
    )
    r["produto_familia"] = prod_familia
    r["produto_familia_top"] = prod_familia.index[0]

    # --- Pergunta 4: taxa de devolucao global -------------------------------
    # Taxa = pedidos com devolucao / total de pedidos x 100
    df["Teve_Devolucao"] = df["Devolucao"] != SEM_DEVOLUCAO
    n_dev = int(df["Teve_Devolucao"].sum())
    n_total = len(df)
    r["devolucao_n"] = n_dev
    r["devolucao_total"] = n_total
    r["devolucao_taxa"] = n_dev / n_total * 100
    r["devolucao_tipos"] = df["Devolucao"].value_counts()
    # Conferencia por unidades e por valor ($)
    r["devolucao_taxa_unid"] = (
        df.loc[df["Teve_Devolucao"], "Quantidade"].sum() / df["Quantidade"].sum() * 100
    )
    r["devolucao_taxa_valor"] = (
        df.loc[df["Teve_Devolucao"], "Total"].sum() / df["Total"].sum() * 100
    )

    # --- Pergunta 5: tipo de envio mais usado -------------------------------
    envio = df["Tipo de Envio"].value_counts().to_frame("Pedidos")
    envio["Percentual"] = envio["Pedidos"] / envio["Pedidos"].sum() * 100
    r["envio"] = envio
    r["envio_top"] = envio.index[0]

    return r


def imprimir_resultados(r):
    """Mostra as respostas no terminal de forma organizada."""
    q = r["qualidade"]
    print("=" * 66)
    print("VERIFICACAO DOS DADOS")
    print("=" * 66)
    print(f"Linhas: {q['linhas']} | Colunas: {q['colunas']} | "
          f"Nulos: {q['valores_nulos']} | IDs duplicados: {q['ids_duplicados']} | "
          f"Total inconsistente: {q['total_inconsistente']}")

    print("\n" + "=" * 66)
    print("1) REGIAO COM MAIOR QUANTIDADE DE VENDAS")
    print("=" * 66)
    print(r["regiao"].to_string(float_format=lambda x: f"{x:,.2f}"))
    print(f"--> RESPOSTA: {r['regiao_top']}")

    print("\n" + "=" * 66)
    print("2) VENDEDOR COM MAIOR SOMA DE TOTAL ($)")
    print("=" * 66)
    print(r["vendedor"].to_string(float_format=lambda x: f"{x:,.2f}"))
    print(f"--> RESPOSTA: {r['vendedor_top']} "
          f"($ {r['vendedor'].loc[r['vendedor_top'], 'Total']:,.2f})")

    print("\n" + "=" * 66)
    print("3) PRODUTO MAIS VENDIDO (por unidades)")
    print("=" * 66)
    print(r["produto"].to_string(float_format=lambda x: f"{x:,.2f}"))
    print(f"--> RESPOSTA: {r['produto_top']}")
    print(f"    Conferencia (camisetas agrupadas): {r['produto_familia_top']}")

    print("\n" + "=" * 66)
    print("4) TAXA DE DEVOLUCAO GLOBAL")
    print("=" * 66)
    print(r["devolucao_tipos"].to_string())
    print(f"--> RESPOSTA: {r['devolucao_n']} de {r['devolucao_total']} pedidos "
          f"= {r['devolucao_taxa']:.2f}%")
    print(f"    Por unidades: {r['devolucao_taxa_unid']:.2f}% | "
          f"Por valor: {r['devolucao_taxa_valor']:.2f}%")

    print("\n" + "=" * 66)
    print("5) TIPO DE ENVIO MAIS USADO")
    print("=" * 66)
    print(r["envio"].to_string(float_format=lambda x: f"{x:,.2f}"))
    print(f"--> RESPOSTA: {r['envio_top']}")


# ---------------------------------------------------------------------------
# 4. PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    caminho = sys.argv[1] if len(sys.argv) > 1 else ARQUIVO_PADRAO
    resultados = executar_analise(caminho)
    imprimir_resultados(resultados)
