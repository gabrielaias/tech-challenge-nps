# Principais insights da EDA

Resumo em linguagem de negócio. Detalhes e gráficos em `notebooks/01_eda.ipynb`.
Faixas de NPS aplicadas à nota contínua: detrator (< 7), neutro (7 a < 9), promotor (≥ 9).

## Situação atual
- **84% detratores, 11% neutros, 4% promotores.** NPS agregado: **-80**.
- O problema é generalizado, não está concentrado em poucos clientes.

## 1. Fatores mais críticos
| Fator | Peso relativo na explicação da nota |
|---|---|
| Dias de atraso na entrega | ~64% |
| Número de reclamações | ~23% |
| Tempo de resolução | ~5% |
| Contatos com o atendimento | ~5% |
| Todo o resto (valor, desconto, frete, parcelas, idade, região, tempo de casa, tentativas de entrega, prazo total) | < 3% somados |

## 2. O que gera detratores
- **Atraso:** sem atraso, 52% são detratores; com 1 dia, 74%; com 2 dias, 88%; com 3+ dias, 98%.
- **Reclamações:** 0–1 reclamação, 28% detratores; 3+ reclamações, 91%.
- **Contatos com o atendimento:** 0 contatos, 71% detratores; 3+ contatos, 95%.
- **Tempo de resolução:** de 78% (até 2 dias) a 90% (9 dias ou mais).

## 3. Ponto de ruptura
- A nota cai cerca de **1 ponto por dia de atraso** (6,9 sem atraso; 3,4 com 3 dias; 1,5 com 5 dias).
- **2 dias de atraso:** os promotores praticamente somem (2%).
- **3 dias de atraso:** 97% viram detratores.
- **Efeito combinado:** 3+ dias de atraso e 5+ reclamações → nota média 2,0; sem atraso e até 2 reclamações → nota média 7,8.
- **Entregar no prazo é necessário, mas não suficiente:** mesmo sem atraso, 52% são detratores.

## 4. Perfil do cliente
- Região, idade e tempo de relacionamento **quase não mudam a nota** (médias entre 4,1 e 4,6).
- O que separa promotores de detratores é a **experiência**: atraso médio de 0,7 dia contra 2,4; contatos com o atendimento 0,7 contra 1,6; resolução em 3,7 dias contra 5,7.
- O **prazo total de entrega** (`delivery_time_days`) não mostrou relação com a nota; o que pesa é **descumprir o prazo prometido**.

## Cuidados
- `repeat_purchase_30d` (100% dos promotores recompraram, 0% dos detratores) e `csat_internal_score` ficam **fora** de qualquer modelo preditivo, por vazamento de dados.
- É preciso confirmar com a empresa se `complaints_count` e `customer_service_contacts` já estão registrados **antes** da pesquisa de NPS.
- Os dados são observacionais: mostram associação, não prova de causa.
- A base é aparentemente simplificada (relações muito nítidas); em dados reais, os efeitos tendem a ser menos limpos.
