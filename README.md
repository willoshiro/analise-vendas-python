# Análise de Vendas em Python

Análise de uma base de vendas com **1.668 pedidos** usando Python e pandas, respondendo cinco perguntas de negócio: onde vende mais, quem vende mais, qual produto lidera, qual a taxa de devolução e qual tipo de envio é mais usado.

Projeto desenvolvido no curso de **Fundamentos de IA e Análise de Dados** do **SENAI**, dentro dos meus estudos de dados aplicados a vendas e clientes.

![Resultados da análise](imagens/resultados-analise-vendas.png)

## Perguntas e respostas

| Nº | Pergunta | Resposta |
| --- | --- | --- |
| 1 | Região com maior quantidade de vendas | **Sudeste** — 752 pedidos (45,1%), 2.762 unidades |
| 2 | Vendedor com maior soma de Total ($) | **Caio** — $ 170.454,70 (41,0% do total), 620 pedidos |
| 3 | Produto mais vendido | **Calça** — 1.761 unidades em 504 pedidos |
| 4 | Taxa de devolução global | **16,79%** — 280 de 1.668 pedidos |
| 5 | Tipo de envio mais usado | **Loja Física** — 798 pedidos (47,8%) |

## Dados

- Planilha `Base de Dados.xlsx` com **1.668 registros** (cada linha é um pedido) e **20 colunas**, com pedidos de 27/12/2014 a 21/09/2015.
- Colunas utilizadas: `ID`, `Regiao`, `Vendedor`, `Produto`, `Quantidade`, `Preco`, `Total`, `Devolucao` e `Tipo de Envio`.
- A base é **fictícia**, criada para o curso com dados semelhantes aos de uma operação real de varejo. O arquivo original não está neste repositório — aqui ficam o código e os resultados da análise.

## O que foi feito

1. **Verificação de qualidade antes de calcular:** valores nulos = 0, IDs duplicados = 0 e nenhuma linha com `Total` diferente de `Quantidade × Preco`. Os dados estavam consistentes e não precisaram de limpeza.
2. **Agrupamentos com `groupby`** por região, vendedor e produto, calculando pedidos, unidades e total ($) de cada grupo.
3. **Critérios explícitos para perguntas ambíguas:**
   - "Quantidade de vendas" = número de pedidos; conferido também por unidades — o resultado é o mesmo (Sudeste).
   - "Produto mais vendido" = unidades vendidas; as camisetas estão separadas por tamanho (PP, P, M, G, GG), então testei agrupá-las em uma única família "Camiseta" (1.041 unidades) — Calça continua em primeiro.
   - "Devolução" = qualquer pedido com `Devolucao` diferente de "Sem devolução" (Cancelamento Loja, Cancelamento Cliente, Erro Endereço e Extravio).
4. **Taxa de devolução em três leituras:** 16,79% dos pedidos, 15,44% das unidades e 15,33% do valor — ou seja, os pedidos com problema tendem a ser um pouco menores que a média.

![Devoluções](imagens/devolucoes-analise-vendas.png)

## Principais resultados

- **Sudeste concentra 45,1% dos pedidos** (752), seguido do Sul (671) e do Centro-Oeste (245).
- **Caio responde por 41,0% do valor vendido** ($ 170.454,70), bem à frente de Patrícia ($ 101.998,80), Fernando ($ 77.203,30) e Francisca ($ 65.837,00).
- **Calça é o produto líder** com 1.761 unidades, seguida de Bota (1.374) e Casaco (908).
- **16,79% dos pedidos tiveram algum problema**, com Cancelamento Loja como motivo mais frequente (86 pedidos), seguido de Cancelamento Cliente (69), Erro Endereço (66) e Extravio (59).
- **Loja Física é o canal de entrega dominante** (47,8%), à frente de Correio (31,5%) e dos envios do Mercado Livre somados (20,7%).

## O que aprendi

- Conferir a qualidade dos dados antes de responder qualquer pergunta — e registrar o que foi verificado.
- Definir o critério de cada métrica antes de calcular (pedidos x unidades x valor mudam a leitura).
- Testar a robustez do resultado: agrupar as camisetas por família e medir a devolução de três formas para confirmar que a conclusão se sustenta.
- Organizar o código em funções pequenas e reutilizáveis (`carregar_dados`, `verificar_qualidade`, `resumo_por`), com validação das colunas necessárias.

## Como rodar

Requer Python 3 com pandas e openpyxl:

```bash
pip install pandas openpyxl
python analise_vendas.py                  # usa "Base de Dados.xlsx" na mesma pasta
python analise_vendas.py caminho/base.xlsx  # ou informe outro caminho
```

O programa imprime a verificação de qualidade e as cinco respostas no terminal.

## Estrutura do repositório

```
├── analise_vendas.py
├── imagens/
│   ├── resultados-analise-vendas.png
│   └── devolucoes-analise-vendas.png
└── README.md
```

---

**William Oshiro** — Customer Success/CX com dados aplicados a vendas e clientes; estudando Banco de Dados no Mackenzie EAD.
[LinkedIn](https://www.linkedin.com/in/williamoshiro/) · [GitHub](https://github.com/willoshiro)

## Outros projetos

- 📊 **[Dashboard de Vendas de Eletrodomésticos — Power BI](https://github.com/willoshiro/power-bi-vendas-eletrodomesticos)** — dashboard de vendas por estado, item e ano, com 2.121 unidades analisadas.
- 🗄️ **[SQL — Banco de Dados para Data Science](https://github.com/willoshiro/sql-banco-de-dados-data-science)** — modelagem da Fábrica Aurora em SQL Server 2025 Express.
- 👤 **[Meu perfil no GitHub](https://github.com/willoshiro)** — CS/CX com dados aplicados a vendas e clientes.
