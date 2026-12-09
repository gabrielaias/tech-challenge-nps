# Tech Challenge Fase 1 – NPS Preditivo

> Tech Challenge Fase 1 da pós-graduação: análise e previsão de NPS em e-commerce (EDA + modelo preditivo).

## Objetivo do projeto
Entender quais fatores operacionais (entrega, atendimento, pedido) influenciam a satisfação
do cliente em um e-commerce e como antecipar o NPS **antes** da aplicação da pesquisa.

## Descrição da base de dados
`data/raw/desafio_nps_fase_1.csv`: 2.500 pedidos (1 linha por cliente/pedido) e 19 colunas
com dados do cliente, do pedido, da logística e do atendimento. Alvo: `nps_score`
(nota de 0 a 10, coletada após a compra). Dicionário completo no enunciado do desafio.

**Observação sobre a nota:** apesar de o enunciado descrever a escala de 0 a 10, na base o `nps_score` é contínuo (valores com decimais, como 4,3 ou 7,8). Para a análise, as faixas clássicas de NPS foram aplicadas à nota contínua: detrator (nota < 7), neutro (7 a < 9) e promotor (≥ 9).

**Variáveis fora do modelo (risco de vazamento):** `repeat_purchase_30d` e `csat_internal_score` são medidas depois ou junto com a experiência, por isso não devem ser usadas para prever o NPS antes da pesquisa.

## Metodologia
1. Entendimento do negócio e definição da target (`reports/`).
2. Análise exploratória com foco em negócio (`notebooks/01_eda.ipynb`).
3. Modelo preditivo: regressão linear (prever a nota) e regressão logística (prever risco crítico, nota < 4), sem as variáveis com vazamento de dados (`notebooks/02_modelo.ipynb`, resumo em `reports/03_modelo_preditivo.md`).
4. Storytelling gerencial (slides em `reports/04_slides_storytelling.pdf`) e vídeo executivo.

## Estrutura
```
data/raw/        base original
data/processed/  base tratada
notebooks/       análises (EDA e modelo)
src/             funções reutilizáveis
models/          modelos treinados
reports/         gráficos e textos de apoio
```

## Como reproduzir
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/01_eda.ipynb              # EDA (execute na raiz do projeto)
jupyter notebook notebooks/02_modelo.ipynb           # modelo preditivo (gera models/ e reports/metricas_modelo.json)
```
## Entregáveis

| Entregável | Onde encontrar |
|---|---|
| Repositório | Este repositório |
| Slides de storytelling | [reports/04_slides_storytelling.pdf](reports/04_slides_storytelling.pdf) |
| Vídeo executivo (até 5 min) | _link será adicionado após a gravação_ |

Autor: Gabriel Mafra
