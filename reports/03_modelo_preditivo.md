# Modelo preditivo de NPS

Resumo em linguagem de negócio. Código e gráficos em `notebooks/02_modelo.ipynb`.

## Pergunta que o modelo responde
Dado o que a empresa já sabe sobre um pedido (cliente, pedido, entrega e atendimento), **qual nota o cliente tende a dar e quais pedidos estão em risco crítico**, antes da pesquisa de NPS?

## Estratégia
| | Regressão | Classificação |
|---|---|---|
| Alvo | `nps_score` (0 a 10) | Risco crítico (nota < 4) |
| Uso | Ranquear pedidos e estimar "o quão ruim" | Alerta simples: agir / não agir |
| Modelo escolhido | Regressão linear | Regressão logística |

**Por que o alvo "risco crítico" e não "detrator"?** 84% dos clientes já são detratores. Um modelo que sempre previsse "detrator" acertaria 84% sem aprender nada. Com o corte em nota < 4, a classe fica equilibrada (43,5%) e o alerta é acionável.

**Por que modelos simples?** Os modelos lineares empataram com Random Forest e Gradient Boosting. A relação entre os fatores e a nota é, em grande parte, linear. O modelo simples é mais fácil de explicar para a operação e menos propenso a superajuste.

## Dados e separação
- Variáveis de entrada: 14 (cliente, pedido, logística e atendimento). **Fora:** `repeat_purchase_30d` e `csat_internal_score` (vazamento de dados) e identificadores.
- Treino 75% (1.875 pedidos) / teste 25% (625 pedidos), estratificado, semente 42. Seleção de modelos por validação cruzada (5 partes) apenas no treino.
- A base não tem data, então não foi possível separar por tempo.

## Resultados no conjunto de teste (cenário completo)
**Regressão linear**
- R² = 0,56; erro médio (MAE) = 1,3 ponto de nota.
- Em metade dos pedidos o erro é de até 1,2 ponto; em 80%, de até 2,2 pontos.

**Regressão logística (risco crítico)**
- ROC-AUC = 0,87; precisão = 72%; recall = 81%.
- Referência ingênua (sempre "não crítico"): 56% de acurácia e nenhum pedido crítico encontrado.

**O limite de decisão é escolha de negócio** (regressão logística):
| Limite | % de pedidos com alerta | Precisão | Recall |
|---|---|---|---|
| 0,3 | 65% | 62% | 93% |
| 0,5 | 49% | 72% | 81% |
| 0,7 | 33% | 82% | 61% |

## O que pesa na previsão
- **Cada dia de atraso reduz a nota esperada em cerca de 0,95 ponto.**
- Cada reclamação a mais: cerca de -0,37. Cada contato a mais com o atendimento: cerca de -0,32. Cada dia a mais de resolução: cerca de -0,15.
- Por importância, atraso (≈ 58% da capacidade de explicar a nota) e reclamações (≈ 15%) lideram; o resto é pouco relevante.

## Quando o alerta pode disparar
| Cenário | R² | MAE | ROC-AUC | Precisão | Recall |
|---|---|---|---|---|---|
| A – na entrega (sem atendimento) | 0,35 | 1,7 | 0,79 | 69% | 72% |
| B – completo (com atendimento) | 0,56 | 1,3 | 0,87 | 72% | 81% |

Já na entrega, o modelo tem valor para agir cedo. Com os dados de atendimento, a previsão melhora bastante. O ideal é reavaliar o risco a cada novo evento do pedido.

## Uso prático: lista de prioridade
Ordenando os pedidos do maior para o menor risco:
| Pedidos contatados (topo da lista) | % dos críticos alcançados | % de acerto no topo |
|---|---|---|
| 10% | 21% | 94% |
| 20% | 41% | 90% |
| 30% | 58% | 84% |
| 50% | 82% | 72% |

Se a equipe só consegue contatar 20% dos pedidos, o modelo faz com que 9 em cada 10 contatos sejam em pedidos realmente críticos.

## Limitações
- Sem separação temporal; o desempenho real pode ser menor.
- Base aparentemente simplificada (relações muito nítidas).
- É preciso confirmar que reclamações, contatos e tempo de resolução são registrados **antes** da pesquisa.
- Correlação não é causa: as ações devem ser testadas em pequena escala.
- Viés de resposta: só se aprende com quem respondeu a pesquisa.
- O modelo serve melhor para **priorizar** do que para julgar um cliente específico.
- É preciso monitorar e retreinar o modelo ao longo do tempo.
