# Entendimento do negócio e definição da target

Tech Challenge Fase 1 – Case NPS Preditivo

Este documento responde aos itens 1 (Entendimento do negócio) e 2 (Definição da target) do enunciado.
Os números citados vêm da análise exploratória (`notebooks/01_eda.ipynb`) sobre 2.500 pedidos.

---

## 1. Entendimento do negócio

### 1.1 Qual problema de negócio está sendo resolvido?

O e-commerce cresceu rápido e passou a lidar com muito mais pedidos, entregas e contatos com clientes.
O ganho de escala veio acompanhado de um problema: **a satisfação dos clientes varia muito**, mesmo quando
os indicadores operacionais parecem semelhantes. Alguns clientes viram promotores da marca; outros, detratores.

Hoje o NPS só é coletado **depois** que a jornada de compra termina. Isso significa que a empresa descobre
o problema tarde demais: quando o cliente já está insatisfeito e não há mais tempo de agir.

O problema, portanto, tem duas partes:

1. **Entender** quais fatores operacionais realmente influenciam a satisfação (entrega, atendimento, pedido).
2. **Antecipar** a satisfação antes da pesquisa, para agir de forma preventiva (ex.: contatar proativamente
   um cliente cujo pedido tem alta chance de gerar uma nota ruim).

Os dados mostram que a urgência é real: na base analisada, **84% dos clientes são detratores**, apenas 4% são
promotores e o NPS agregado é de **-80**.

### 1.2 Por que o NPS é importante para um e-commerce?

- **É um indicador de lealdade, não só de satisfação.** Mede a disposição do cliente em recomendar a marca,
  que está ligada a comportamentos que geram receita.
- **No e-commerce, a experiência é toda operacional.** O cliente não vê loja, vendedor ou produto antes de
  comprar: ele avalia prazo, embalagem, entrega e atendimento. O NPS resume tudo isso em um número.
- **Adquirir cliente novo é caro.** Reter e fazer o cliente recomprar costuma custar menos do que conquistar
  um novo, então a satisfação influencia diretamente a rentabilidade.
- **Reputação é pública.** Avaliações ruins afetam a decisão de compra de quem ainda não é cliente.
- **É simples de comunicar.** Um único número, acompanhado ao longo do tempo, facilita a conversa entre
  áreas e com a liderança.

### 1.3 Quais áreas poderiam se beneficiar desses insights?

| Área | O que ela ganha | Exemplo de ação |
|---|---|---|
| **Logística** | Saber que o atraso é o principal motivo de nota baixa | Priorizar redução de atrasos e prometer prazos realistas |
| **Atendimento** | Identificar que muitos contatos e demora na resolução derrubam a nota | Resolver no primeiro contato; reduzir o tempo de resolução |
| **Experiência do Cliente** | Monitorar pedidos de risco antes da pesquisa | Contato proativo com clientes em risco de virar detratores |
| **Produto / Catálogo** | Entender se reclamações se concentram em certos tipos de pedido | Revisar itens e descrições que geram mais reclamações |
| **Pricing e Marketing** | Entender o peso de frete, desconto e parcelamento na satisfação | Revisar políticas de frete e promoções (na base, essas variáveis tiveram pouca relação com a nota) |
| **Estratégia / Liderança** | Acompanhar o NPS como indicador de negócio | Definir metas e investimentos com base nos fatores que mais pesam |

---

## 2. Reflexão: como o NPS impacta o negócio

### 2.1 Recompra
Promotores tendem a comprar de novo, e detratores tendem a abandonar a marca. Na base analisada, essa
relação aparece de forma extrema: **100% dos promotores recompraram em até 30 dias e nenhum detrator
recomprou**. Na vida real essa separação raramente é tão perfeita, o que indica que a base provavelmente é
simplificada. De qualquer forma, o recado é claro: cada ponto de NPS perdido tende a virar receita futura perdida.

### 2.2 Boca a boca
Promotores indicam a marca para amigos e familiares, o que traz clientes a custo baixo. Detratores fazem o
oposto: reclamam em redes sociais e sites de avaliação, e uma única experiência ruim pode alcançar muitas
pessoas. O NPS é, no fundo, uma medida da **força desse boca a boca**.

### 2.3 Market share
Em um mercado competitivo como o e-commerce brasileiro, a participação de mercado depende de atrair e reter
clientes. Um NPS alto reduz a perda de clientes para concorrentes e ajuda a atrair novos por indicação,
enquanto um NPS baixo exige gastar mais em marketing para repor quem foi embora. Ao longo do tempo, empresas
que entregam melhor experiência tendem a crescer mais do que as concorrentes.

### 2.4 Indicadores de mercado que complementariam a análise

| Indicador | O que é | Por que ajuda |
|---|---|---|
| **Benchmark de NPS** | NPS médio do setor ou de concorrentes diretos | Mostra se o NPS da empresa é bom ou ruim em comparação com o mercado. Um NPS de 40 pode ser excelente em um setor e fraco em outro |
| **SLA logístico** | Prazo e qualidade de entrega prometidos (ex.: "entrega em até 5 dias úteis") | Permite comparar o prometido com o realizado. Na base, a variável `delivery_delay_days` já mede isso |
| **Concorrência** | Prazo, frete, preço e reputação dos concorrentes | O cliente pode se decepcionar não porque a entrega foi ruim, mas porque o concorrente entrega mais rápido |

Outros indicadores úteis: taxa de recompra, taxa de reclamação por mil pedidos, tempo médio de resolução do
atendimento, taxa de cancelamento e avaliações em marketplaces e redes sociais.

> Observação: os benchmarks externos não foram incluídos neste trabalho, pois o enunciado não os exige.
> Para usá-los, é necessário citar fontes confiáveis e atuais.

---

## 3. Definição da target

### 3.1 Qual variável representa a satisfação do cliente?
**`nps_score`**: nota de satisfação de 0 a 10 dada pelo cliente após a experiência de compra.

### 3.2 Por que ela foi escolhida?
- É a medida **direta** da percepção do cliente, a mesma que a empresa já usa para acompanhar o NPS.
- As demais colunas relacionadas à satisfação são indiretas: `csat_internal_score` é um score interno e
  `repeat_purchase_30d` é um comportamento, não uma opinião.
- Permite dois tipos de modelagem: **regressão** (prever a nota) e **classificação** (prever a faixa:
  detrator, neutro ou promotor).

Faixas usadas: **detrator** (nota abaixo de 7), **neutro** (de 7 até abaixo de 9) e **promotor** (9 ou mais),
que são as faixas clássicas 0–6, 7–8 e 9–10 aplicadas à nota contínua (ex.: 4,3).

### 3.3 Em que momento da jornada essa informação é coletada?
**Depois** do encerramento da jornada de compra, ou seja, após a entrega e as eventuais interações com o
atendimento. Isso é exatamente a limitação do cenário atual: a empresa só sabe a nota quando já não pode
mais mudar a experiência.

### 3.4 Existe algum risco de usar essa variável de forma inadequada?

Sim. Os principais riscos são:

1. **Vazamento de dados (*data leakage*).** Variáveis medidas depois ou junto com a experiência, como
   `repeat_purchase_30d` e `csat_internal_score`, não podem entrar em um modelo que pretende prever o NPS
   *antes* da pesquisa. Se entrarem, o modelo parece excelente nos testes, mas é inútil na prática.
2. **Viés de resposta.** O NPS só existe para quem respondeu a pesquisa. Quem responde pode ser mais
   insatisfeito (ou mais entusiasmado) do que quem não responde, e a base pode não representar todos os clientes.
3. **Correlação não é causa.** Mostrar que atraso e nota baixa andam juntos não prova que eliminar o atraso
   resolverá tudo. A base é observacional.
4. **Pontos de corte arbitrários.** A divisão em detrator, neutro e promotor é uma convenção. Uma nota 6,0 e
   uma nota 6,1 são tratadas de forma diferente, mas o cliente praticamente não percebe diferença.
5. **Classes desbalanceadas.** Com 84% de detratores, um modelo que "chutasse sempre detrator" teria 84% de
   acerto sem aprender nada. A avaliação não pode olhar só para a acurácia.
6. **Uso individual.** O NPS de um único pedido é ruidoso. Ele é mais confiável para entender grupos e
   tendências do que para julgar um cliente isolado.
7. **Escala da nota.** O enunciado descreve a escala de 0 a 10, mas a base traz valores com decimais. Esse
   ponto deve ser registrado e, se possível, confirmado com os professores.
