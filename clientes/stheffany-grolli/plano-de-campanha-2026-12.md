# Plano de campanha — Stheffany Grolli — Agendamentos de avaliação capilar (dez/2026)

Modo de atuação: **Estrategista + Gestor de tráfego + Copywriter**.
Versão 2, de 30/11/2026, revisada com as respostas da cliente (verba, preços, capacidade, formação e recesso). Status: **proposta, aguardando aprovação**. Nada foi publicado em conta de anúncio.

> Legenda: **[FATO]** informado pela cliente · **[HIPÓTESE]** suposição a confirmar · **[ESTIMATIVA]** número calculado a partir de hipóteses · **[RECOMENDAÇÃO]** decisão proposta.

## Resumo em 5 linhas

1. **Uma campanha no Meta Ads (Instagram + Facebook) levando direto ao WhatsApp**, com **R$ 500,00 no mês [FATO]**. Ela roda só nos dias em que a Stheffany atende: **R$ 25,00/dia de 01/12 até o recesso**, e volta em janeiro com a verba nova.
2. **1 conjunto amplo em Cascavel com 4 anúncios**: 2 femininos, 1 masculino e 1 depoimento real. Com essa verba, mais anúncios só dividiriam o pouco volume que existe.
3. **A oferta é a avaliação capilar com tricoscopia [FATO]**, comunicada pela autoridade da Stheffany como tricologista. Não há promessa de resultado, antes/depois nem palavras de ato médico ("diagnóstico", "doença", "prescrição").
4. **A agenda é o teto, não a verba**: são **5 avaliações por semana [FATO]**. O plano mira de 6 a 8 agendamentos no mês e a resposta em até 5 minutos já é um ponto forte.
5. **Cenário realista [ESTIMATIVA]: ~60 conversas, ~7 agendamentos e ~2 pacotes fechados**, com cerca de R$ 70,00 por agendamento. Um único pacote de 4 sessões já paga mais do que o triplo da verba do mês. Isso não é garantia.

---

## 1. Diagnóstico inicial

| Item | Situação |
|---|---|
| Profissional | [FATO] Tricologista e terapeuta capilar, com biomedicina em andamento. Atende mulheres e homens em Cascavel-PR. |
| Objetivo | [FATO] Gerar agendamentos. |
| Verba | [FATO] **R$ 500,00/mês.** |
| Preços | [FATO] Ver tabela abaixo (proposta comercial de 2025/2026). |
| Capacidade | [FATO] **5 avaliações por semana.** |
| Atendimento | [FATO] A clínica ou a própria Stheffany responde **em até 5 minutos**. |
| Taxa de fechamento | [FATO] Não é medida hoje. |
| Presença digital | [FATO] Tem Instagram, site, Perfil da Empresa no Google e conta de anúncios. |
| Região | [FATO] Atende cidades vizinhas, mas o foco agora é **Cascavel**. |
| Diferenciais | [FATO] **Faz tricoscopia.** Tem **depoimentos reais autorizados.** |
| Agenda de fim de ano | [FATO] Entra em recesso no fim de dezembro e volta na primeira semana de janeiro. Data exata [PENDENTE]. |
| Margem | [PENDENTE] Usamos **60% [HIPÓTESE]**. |
| Valor da primeira avaliação | [PENDENTE] Não aparece na tabela. Pode ter vindo no áudio, que não conseguimos transcrever (ver seção 12). |

**Tabela de preços [FATO]**

| Pacote | Feminino (pix/espécie) | Feminino (cartão) | Masculino (pix/espécie) | Masculino (cartão) |
|---|---|---|---|---|
| Sessão avulsa | R$ 520,00 | R$ 520,00 | R$ 420,00 | R$ 420,00 |
| 4 sessões | R$ 1.872,00 | R$ 1.976,00 (2x) | R$ 1.512,00 | R$ 1.596,00 (2x) |
| 8 sessões | R$ 3.536,00 | R$ 3.832,00 (2x) | R$ 2.856,00 | R$ 3.091,20 (2x) |
| 12 sessões | R$ 5.184,00 | R$ 5.748,00 (3x) | R$ 4.183,20 | R$ 4.636,80 (3x) |
| Home care | Shampoo e tônico, de R$ 130,00 a R$ 190,00 | | | |

**Principais riscos**

- **Limites de comunicação da profissão.** Como tricologista, sem formação médica concluída, a Stheffany não pode anunciar "diagnóstico", "tratamento de doença" nem "prescrição". As copies usam "avaliação capilar", "tricoscopia", "terapia capilar" e "plano de sessões". Quando ela concluir biomedicina e tiver o CRBM, revisamos de acordo com as regras do conselho.
- **Políticas de anúncios de saúde do Meta.** Sem afirmar atributos pessoais ("você está ficando careca?"), sem antes/depois e sem promessa de resultado. Os depoimentos falam da experiência (atendimento, explicação, confiança) e não de resultado capilar.
- **Verba muito baixa.** Com R$ 25,00/dia, o Meta entrega cerca de 2 a 4 conversas por dia. A fase de aprendizado praticamente não termina no mês, então a estrutura precisa ser a mais simples possível e as decisões são tomadas por semana, não por dia.
- **Recesso.** Pausar no recesso e religar em janeiro reinicia parte do aprendizado. Mesmo assim vale a pena, porque pagar por conversas que ninguém vai atender é desperdício.
- **Nome da marca.** O papel timbrado diz "**Sthefany** Grolli" e o briefing diz "Stheffany". [PENDENTE] confirmar a grafia antes de criar os anúncios.

## 2. Objetivo e metas

- **Objetivo de negócio:** avaliações agendadas, realizadas e convertidas em pacote.
- **Evento otimizado na plataforma:** conversa iniciada no WhatsApp.
- **Ticket usado no cálculo:** pacote de 4 sessões no pix, com a média entre feminino (R$ 1.872,00) e masculino (R$ 1.512,00), ou seja, **R$ 1.692,00**. É o pacote de entrada, então é a base mais conservadora.

| Base | Entradas | CPA máximo de equilíbrio por pacote vendido | Custo máx. por conversa (a 12% de agendamento) | ROAS de equilíbrio |
|---|---|---|---|---|
| Pacote de 4 sessões | ticket R$ 1.692,00 · margem 60% [HIPÓTESE] | R$ 1.015,20 | R$ 121,82 | 1,67 |

```
python3 ferramentas/metricas.py metas --ticket 1692 --margem 0.6 --fechamento 12
```

**[RECOMENDAÇÃO] Metas operacionais**
- Custo por conversa **abaixo de R$ 15,00**.
- Custo por agendamento **abaixo de R$ 100,00**.
- **6 a 8 agendamentos no mês**, o que preenche entre um terço e metade das vagas de dezembro antes do recesso.
- **1 pacote fechado já paga a campanha do mês** com sobra. O teto aceitável é de R$ 1.015,20 em mídia por pacote, então há bastante margem para errar no primeiro mês.

## 3. Plataformas e papel de cada uma

| Plataforma | Papel | % da verba | Por quê |
|---|---|---|---|
| **Meta Ads → WhatsApp** | gerar conversas e agendar | **100%** | Alcança o público local com pouca verba, permite usar o rosto da Stheffany e os depoimentos e não precisa de página de destino. |
| Google Ads Pesquisa | quem já busca "tricologista Cascavel" | **0% por enquanto** | Com R$ 500,00, dividir entre duas plataformas deixaria as duas sem volume. Reavaliar se a verba subir para R$ 1.500,00 ou mais, aproveitando o site que já existe. |
| Perfil da Empresa no Google | busca local orgânica | R$ 0,00 | Já existe. Pedir avaliações reais às pacientes satisfeitas, incluir "Tricologista" na categoria e no texto e colocar fotos do consultório e da tricoscopia. Custa zero e ajuda em "tricologista perto de mim". |
| Instagram orgânico | prova social e aquecimento | R$ 0,00 | Fixar 3 posts no perfil (como é a avaliação, depoimento e quem é a Stheffany), porque quem clica no anúncio vai olhar o perfil antes de chamar. |

## 4. Estrutura (Meta Ads)

| Campanha | Objetivo / tipo | Conjunto | Público | Posicionamentos | Lance | Verba |
|---|---|---|---|---|---|---|
| `stheffany-grolli_agendamentos_202612` | **Engajamento → Mensagens**, destino **WhatsApp**, maximizar conversas | **CJ01 – Amplo Cascavel** | Cascavel-PR, raio de ~12 a 15 km do consultório · 25 a 60 anos · todos os gêneros · sem interesses (Advantage+ público) | Advantage+ | Maior volume | **R$ 25,00/dia** |

**Calendário de verba**

| Período | Verba diária | Total | Observação |
|---|---|---|---|
| 01/12 até a véspera do recesso (~20 dias) [HIPÓTESE sobre a data] | R$ 25,00 | ~R$ 500,00 | Na última semana, trocar o CTA para "agenda de janeiro aberta". |
| Recesso | R$ 0,00 | — | Campanha pausada. A saudação automática do WhatsApp avisa a data de retorno. |
| A partir da 1ª semana de janeiro | verba de janeiro | — | Religar os 2 melhores anúncios de dezembro e 1 novo. |

Se o recesso começar antes de 20/12, a diária sobe na mesma proporção (por exemplo, 15 dias ativos dão R$ 33,00/dia), sempre dentro dos R$ 500,00.

**Anúncios no CJ01 (4)**: FEM1, FEM2, MAS1 e DEP1 (seção 5). MAS2, MAS3 e FEM3 ficam guardados para renovar os criativos em janeiro.

**Por que assim**
- **1 conjunto e 4 anúncios:** com 2 a 4 conversas por dia, qualquer divisão a mais deixa cada parte sem dados para decidir.
- **Mais anúncios femininos do que masculinos:** o ticket feminino é cerca de 24% maior (R$ 1.872,00 contra R$ 1.512,00 no pacote de 4). Mesmo assim mantemos 1 anúncio masculino para testar o custo desse público.
- **Raio de 15 km:** a cliente pediu foco em Cascavel. Cidades vizinhas entram depois, se a agenda tiver sobra.
- **Sem remarketing:** com R$ 25,00/dia não há verba nem público para isso.

## 5. Criativos e copy

### Regras de conformidade

- Nada de "você tem / você está" ligado a queda, calvície ou condição de saúde.
- Nada de antes/depois, close de couro cabeludo com falhas ou promessa ("recupere", "acabe", "garantido").
- Nada de "diagnóstico", "doença", "tratamento médico" ou "prescrição". Usar "avaliação", "tricoscopia", "terapia capilar" e "plano de sessões".
- Sem preço no anúncio e sem escassez inventada. A frase "agenda de janeiro aberta" é verdadeira e pode ser usada.
- Depoimentos só os autorizados por escrito, falando da experiência e não de resultado.

### Mapa de criativos

| ID | Formato | Foco | Gancho | Mensagem central | Uso |
|---|---|---|---|---|---|
| FEM1 | Reels 9:16, 30–40 s, Stheffany falando | Feminino | "Cabelo caindo mais do que o normal tem um motivo, e dá para investigar." | Na avaliação com tricoscopia ela olha o couro cabeludo de perto e monta um plano de sessões. | **Dezembro** |
| FEM2 | Carrossel com 5 cards | Feminino | "4 sinais de que vale avaliar o couro cabeludo" | Educativo, sem afirmar nada sobre quem lê. | **Dezembro** |
| MAS1 | Reels 9:16, Stheffany falando | Masculino | "Entradas ou coroa mudando? Quanto antes avaliar, mais opções existem." | Linguagem direta e sem vergonha. Avaliação com tricoscopia. | **Dezembro** |
| DEP1 | Reels ou vídeo curto com depoimento autorizado | Misto | Frase real da paciente sobre a experiência | Acolhimento, explicação clara, confiança. Sem citar resultado no cabelo. | **Dezembro** |
| FEM3 | Reels de bastidores | Feminino | "Como é uma avaliação capilar com tricoscopia" | Mostra o equipamento e o passo a passo. | Janeiro |
| MAS2 | Estático | Masculino | "Shampoo da farmácia não substitui avaliação." | Avaliação com especialista em saúde capilar. | Janeiro |
| MAS3 | Reels de perguntas | Masculino | "3 perguntas que todo homem faz sobre queda de cabelo" | Mitos e respostas curtas. | Janeiro |

### Copies prontas

**FEM1** · Título: **Avaliação capilar em Cascavel**

> Queda de cabelo acima do normal não é frescura, e também não é igual para todo mundo.
>
> Na avaliação capilar com tricoscopia, a Stheffany olha o couro cabeludo e os fios de perto, entende sua rotina e monta um plano de sessões feito para você. Atendimento individual em Cascavel.
>
> Toque em "Enviar mensagem" e veja os horários disponíveis.

**FEM2 (carrossel)** · Título: **Avaliação capilar com tricoscopia**

> Alguns sinais mostram que vale a pena avaliar a saúde do couro cabeludo com uma tricologista. Arraste para ver os 4 mais comuns 👉
>
> Agende sua avaliação em Cascavel pelo WhatsApp.

Cards: 1) "4 sinais de que vale avaliar o couro cabeludo" 2) "Fios mais finos e sem volume" 3) "Rabo de cavalo mais fino que antes" 4) "Couro cabeludo mais aparente" 5) "Coceira, oleosidade ou descamação que não passam · Agende pelo WhatsApp".

**MAS1** · Título: **Saúde capilar masculina em Cascavel**

> Mudanças nas entradas ou na coroa costumam aparecer devagar. Quanto antes você avalia, mais caminhos existem.
>
> A Stheffany é tricologista e atende homens em Cascavel com avaliação por tricoscopia. Ela explica, sem rodeio, o que está acontecendo com seus fios e quais são as opções.
>
> Toque em "Enviar mensagem" para agendar.

**DEP1** · Título: **Quem já passou pela avaliação**

> "[frase real da paciente, autorizada por escrito, sobre como foi ser atendida]" — [primeiro nome da paciente, se ela autorizar]
>
> Avaliação capilar individual com tricoscopia, em Cascavel. Chame no WhatsApp e agende a sua.

Exemplo do tipo de frase que serve: falar de acolhimento, de ter entendido o que acontecia ou de se sentir à vontade. Exemplo do que não serve: "meu cabelo parou de cair" ou "recuperei os fios".

**Variação da última semana antes do recesso** (trocar a última linha de FEM1, FEM2 e MAS1):

> A agenda de janeiro já está aberta. Chame no WhatsApp e garanta seu horário para a volta do recesso.

**Copies de janeiro (FEM3, MAS2, MAS3):** iguais às da versão 1, trocando "consulta" por "avaliação capilar com tricoscopia".

### Roteiro base dos Reels (FEM1 / MAS1)

| Tempo | Cena | Fala / texto na tela |
|---|---|---|
| 0–3 s | Stheffany olhando para a câmera, no consultório | Gancho do anúncio, também em texto grande na tela |
| 3–15 s | Plano médio | "Queda pode ter vários motivos: rotina, alimentação, estresse, hormônios, o próprio couro cabeludo…" |
| 15–30 s | Tricoscópio em uso, com imagem da tela sem identificar paciente | "Na avaliação eu uso a tricoscopia para olhar seus fios de perto e montar um plano só seu." |
| 30–40 s | Volta para a câmera | "Me chama no WhatsApp pelo botão aqui embaixo." |

Gravar no celular, na vertical, com luz natural e legenda na tela. A tricoscopia é o diferencial visual: mostrar o aparelho e a imagem na tela.

### Mensagem pré-preenchida do WhatsApp (código por anúncio)

- FEM1: `Olá! Vi o vídeo e quero agendar uma avaliação capilar. (F1)`
- FEM2: `Olá! Vi os 4 sinais e quero agendar uma avaliação. (F2)`
- MAS1: `Olá! Vi o vídeo sobre saúde capilar masculina e quero agendar. (M1)`
- DEP1: `Olá! Vi o depoimento e quero agendar minha avaliação. (D1)`

## 6. Atendimento no WhatsApp

O atendimento já é rápido (até 5 minutos), o que é uma vantagem grande. O que falta é **registrar** e **conduzir para o horário**.

1. **Saudação automática fora do horário:** "Oi! Aqui é a equipe da Stheffany Grolli, tricologista 😊 Recebemos sua mensagem e respondemos assim que abrirmos. Para adiantar: o que você tem notado no seu cabelo e qual período fica melhor para você (manhã, tarde ou noite)?"
2. **Durante o recesso:** "Estamos em recesso e voltamos dia [DD/01]. Já estamos agendando as avaliações de janeiro, quer que eu reserve um horário para você?"
3. **Roteiro:** acolher pelo nome · perguntar o que a pessoa tem notado e há quanto tempo · explicar a avaliação com tricoscopia em 2 linhas · **oferecer 2 horários concretos** · informar o valor da avaliação quando perguntarem · confirmar por escrito com endereço e localização.
4. **Pacotes:** apresentar só depois da avaliação, presencialmente, com a tabela.
5. **Lembretes:** confirmação 24 h antes e mensagem no dia.
6. **Follow-up de quem não agendou:** uma mensagem depois de 24 h e outra depois de 3 dias. Não insistir além disso.
7. **Etiquetas:** `Anúncio`, `Agendou`, `Compareceu`, `Fechou pacote`, `Não agendou`.

## 7. Rastreamento

A taxa de fechamento não é medida hoje [FATO], então **este é o ponto mais importante do primeiro mês**. Sem esse registro não dá para saber se a campanha se paga.

- O código no texto pré-preenchido (F1, F2, M1, D1) mostra de qual anúncio veio cada conversa.
- Usar as etiquetas no WhatsApp Business.
- **Planilha de leads** (Google Sheets), com uma linha por contato: data · nome · código do anúncio · queixa · agendou · data da avaliação · compareceu · pacote fechado (4/8/12 ou avulsa) · valor · forma de pagamento.
- Toda segunda-feira a F7 cruza a planilha com o Gerenciador de Anúncios.
- Links externos (bio, site) com UTM: `utm_source=meta`, `utm_medium=paid-social`, `utm_campaign=stheffany-grolli_agendamentos_202612`, `utm_content=<código>`.
- Como já existe site, instalar o **Pixel do Meta** nele para formar público para o futuro. Não é pré-requisito para começar.
- LGPD: avisar no primeiro contato que os dados servem só para agendamento e atendimento.

## 8. Orçamento

| Item | Valor |
|---|---|
| Verba mensal | **R$ 500,00 [FATO]** |
| Verba diária | **R$ 25,00** durante ~20 dias ativos em dezembro |
| Verba de teste | Embutida: 4 anúncios no mesmo conjunto |
| Limite máximo | R$ 500,00 no mês. Configurar o **limite de gastos da campanha** em R$ 500,00 como trava. |

**Regras**
- Não mexer em nada nos primeiros 7 dias.
- Depois de 7 dias, o anúncio com custo por conversa mais de 50% acima da média e sem nenhum agendamento é pausado. Nunca ficam menos de 2 anúncios ativos.
- Se a agenda de dezembro lotar antes do recesso, trocar a mensagem para "agenda de janeiro" em vez de aumentar a verba.

## 9. Testes

Com R$ 500,00 não há volume para testes estatísticos. Tratamos as diferenças como **sinal**, não como prova.

| ID | Hipótese | Variável | Métrica | Volume | Decisão |
|---|---|---|---|---|---|
| T1 | O depoimento (DEP1) gera agendamento mais barato que os vídeos educativos | DEP1 × FEM1/MAS1 | custo por agendamento | o mês todo | O vencedor ganha 2 variações em janeiro |
| T2 | O público masculino tem conversa mais barata | MAS1 × FEM1/FEM2 | custo por conversa e taxa de agendamento | o mês todo | Define o mix de janeiro |
| T3 | Medir a taxa real avaliação → pacote | — | planilha | todas as avaliações | Substitui a hipótese de 35% na projeção |

## 10. KPIs e cadência

| KPI | Fonte | Cadência | Referência |
|---|---|---|---|
| Investimento, frequência | Gerenciador | 2x por semana | frequência < 3 |
| Custo por conversa | Gerenciador | semanal | < R$ 15,00 |
| Conversa → agendamento | Planilha | semanal | > 12% |
| **Custo por agendamento** | Gerenciador ÷ planilha | semanal | **< R$ 100,00** |
| Comparecimento | Planilha | mensal | > 70% |
| Avaliação → pacote | Planilha | mensal | medir (hoje desconhecida) |
| Receita de pacotes ÷ verba (ROAS real) | Planilha | mensal | > 1,67 |

**Escala:** quando houver **2 semanas com custo por agendamento abaixo de R$ 100,00 e a agenda cheia**, o próximo passo é conversar com a cliente sobre aumentar a capacidade ou a verba. Não faz sentido escalar sem vaga na agenda.

## 11. Projeção em três cenários (R$ 500,00)

```
python3 ferramentas/metricas.py projecao --orcamento 500 --ticket 1692 --margem 0.6 \
  --cpm 38 30 24 --ctr 0.6 0.9 1.2 --conv-lp 30 40 50 --fechamento 8 12 15
```

**Premissas [HIPÓTESE]**

| Premissa | Conservador | Realista | Otimista |
|---|---|---|---|
| CPM | R$ 38,00 | R$ 30,00 | R$ 24,00 |
| CTR do link | 0,6% | 0,9% | 1,2% |
| Clique → conversa | 30% | 40% | 50% |
| Conversa → agendamento | 8% | 12% | 15% |
| Comparecimento | 60% | 70% | 80% |
| Avaliação → pacote de 4 | 25% | 35% | 45% |
| Ticket do pacote / margem | R$ 1.692,00 / 60% | igual | igual |

**Resultado [ESTIMATIVA]**

| Indicador | Conservador | Realista | Otimista |
|---|---|---|---|
| Impressões | 13.158 | 16.667 | 20.833 |
| Cliques no link | 79 | 150 | 250 |
| Conversas | 24 | 60 | 125 |
| Custo por conversa | R$ 21,11 | R$ 8,33 | R$ 4,00 |
| **Agendamentos** | **1,9** | **7,2** | **18,8** |
| **Custo por agendamento** | **R$ 263,89** | **R$ 69,44** | **R$ 26,67** |
| Avaliações realizadas | 1,1 | 5,0 | 15,0 |
| Pacotes de 4 sessões | 0,3 | 1,8 | 6,8 |
| Receita em pacotes | R$ 480,88 | R$ 2.984,69 | R$ 11.421,00 |
| ROAS real | 0,96 | 5,97 | 22,84 |
| Contribuição após mídia | −R$ 211,47 | R$ 1.290,81 | R$ 6.352,60 |

As linhas de avaliações, pacotes e receita foram calculadas em Python sobre a saída da ferramenta. Elas **não incluem** o valor da primeira avaliação (que não sabemos) nem as vendas de home care, então a receita real tende a ser maior.

**Leitura**
- **Conservador:** 1 ou 2 agendamentos e nenhum pacote garantido. Em geral é sinal de criativo fraco. Trocamos criativos antes de pensar em verba.
- **Realista:** cerca de 7 agendamentos, que cabem na agenda de dezembro (~15 vagas até o recesso), e 1 a 2 pacotes. A campanha se paga com folga.
- **Otimista:** cerca de 19 agendamentos passam da capacidade de dezembro. O excedente vai para a agenda de janeiro.

**Limitações:** sem histórico de campanhas, todas as taxas são hipóteses. A verba é pequena e um único pacote a mais ou a menos muda muito o resultado. O recesso corta o mês e a margem ainda não foi informada. **Projeção não é garantia de resultado.**

## 12. Pendências e aprovações

**Ainda falta**
1. **Valor da primeira avaliação.** É cobrada à parte? É abatida no pacote? Não aparece nas imagens. Se foi explicado no áudio, preciso que mande em texto, porque não consegui transcrever o arquivo.
2. **Data exata do início do recesso e do retorno.**
3. **Margem aproximada** dos pacotes (custos de produtos e sala).
4. **Grafia do nome:** "Sthefany" (como no papel timbrado) ou "Stheffany"?
5. As **5 avaliações** são por semana?

**Checklist antes de ir ao ar (precisa de "sim" explícito da cliente)**
- [ ] Respostas 1, 2 e 4.
- [ ] Aprovação das 4 copies de dezembro.
- [ ] Gravação de FEM1 e MAS1 e escolha do depoimento para DEP1, com autorização por escrito.
- [ ] Saudação automática, mensagem de recesso e etiquetas no WhatsApp Business.
- [ ] Planilha de leads criada.
- [ ] Limite de gastos de R$ 500,00 configurado na campanha.
- [ ] Campanha criada **pausada**, revisada e publicada só depois do "sim", com registro em `historico-de-alteracoes.md`.
