# Plano de campanha — Stheffany Grolli — Agendamentos de consulta (dez/2026)

Modo de atuação: **Estrategista + Gestor de tráfego + Copywriter**.
Elaborado em 30/11/2026 pela F7 Marketing. Status: **proposta, aguardando aprovação**. Nada foi publicado em conta de anúncio.

> Legenda: **[FATO]** informado pelo cliente · **[HIPÓTESE]** suposição a confirmar · **[ESTIMATIVA]** número calculado a partir de hipóteses · **[RECOMENDAÇÃO]** decisão proposta.

## Resumo em 5 linhas

1. **Uma campanha no Meta Ads (Instagram + Facebook) com destino direto no WhatsApp**, otimizada para conversas, porque é o caminho mais curto e barato até um agendamento para quem tem verba baixa e não tem landing page.
2. **R$ 50,00/dia (R$ 1.500,00/mês) [HIPÓTESE]**, concentrados em 1 conjunto amplo em Cascavel com 6 anúncios (3 femininos, 3 masculinos). Mínimo viável: R$ 30,00/dia.
3. **A oferta é a consulta/avaliação capilar**, comunicada pela autoridade da Stheffany, sem promessa de resultado e sem antes/depois.
4. **O agendamento é medido fora da plataforma**: código no texto pré-preenchido do WhatsApp + etiquetas + planilha. Custo por conversa é sinal; custo por agendamento e por consulta realizada é a meta.
5. **Cenário realista [ESTIMATIVA]: ~180 conversas, ~22 agendamentos e ~15 consultas por mês**, com custo por agendamento perto de R$ 70,00. Conservador: ~6 agendamentos. Nada disso é garantia.

---

## 1. Diagnóstico inicial

| Item | Situação |
|---|---|
| Segmento e oferta | [FATO] Saúde capilar feminina e masculina, atendimento em Cascavel-PR. |
| Objetivo | [FATO] Gerar agendamentos de consultas. |
| Orçamento | [FATO] "baixo". Valor exato [PENDENTE]. Planejado com R$ 1.500,00/mês [HIPÓTESE]. |
| Ticket e margem | [PENDENTE]. Planejado com consulta R$ 250,00, pacote de tratamento R$ 1.200,00 e margem 60% [HIPÓTESE]. |
| Rastreamento | [HIPÓTESE] Não há Pixel, CRM nem registro de origem do paciente. |
| Histórico de mídia | [PENDENTE] |
| Maturidade digital | [HIPÓTESE] Baixa a média: Instagram ativo e atendimento por WhatsApp. |

**Principais riscos**

- **Políticas de anúncios de saúde (Meta e Google).** Não pode afirmar ou insinuar atributos pessoais ("Você está ficando careca?"), não pode usar antes/depois nem prometer resultado ("acabe com a queda em 30 dias"). Anúncio reprovado custa dias de aprendizado. Toda copy deste plano já foi escrita dentro dessas regras.
- **Regras do conselho profissional.** Dependem da formação da Stheffany (CFM, CFF, CFBM etc.). Em geral proíbem promessa de resultado, sensacionalismo e divulgação de preço como chamariz. **Precisamos confirmar a formação antes de publicar.**
- **Velocidade de atendimento no WhatsApp.** Com verba baixa, cada conversa custa caro. Conversa respondida depois de horas vira lead perdido. Esse é o gargalo mais provável do funil.
- **Volume baixo para o algoritmo.** Com R$ 50,00/dia, a fase de aprendizado é lenta. Por isso a estrutura é concentrada (1 campanha, 1 conjunto).
- **Sazonalidade.** Dezembro tem festas (procura por cuidar do cabelo) e o fim do mês e janeiro têm agenda reduzida e férias. Confirmar agenda disponível em 22/12 a 10/01.

## 2. Objetivo e metas

- **Objetivo de negócio:** consultas agendadas e realizadas.
- **Evento otimizado na plataforma:** conversa iniciada no WhatsApp (o Meta não vê o agendamento sem integração).
- **Metas financeiras** (calculadas com `ferramentas/metricas.py metas`):

| Base de cálculo | Entradas | CPA máximo de equilíbrio por agendamento | Custo máx. por conversa (a 12% de agendamento) | ROAS de equilíbrio |
|---|---|---|---|---|
| Só a consulta | ticket R$ 250,00 · margem 60% | **R$ 150,00** | R$ 18,00 | 1,67 |
| Consulta + pacote | ticket R$ 1.450,00 · margem 60% | R$ 870,00 | R$ 104,40 | 1,67 |

```
python3 ferramentas/metricas.py metas --ticket 250 --margem 0.6 --fechamento 12
python3 ferramentas/metricas.py metas --ticket 1450 --margem 0.6 --fechamento 12
```

**[RECOMENDAÇÃO] Meta operacional:** custo por agendamento **abaixo de R$ 100,00** e custo por conversa **abaixo de R$ 15,00**. Ficamos bem abaixo do equilíbrio da consulta sozinha, então a campanha se paga mesmo que poucos pacientes fechem tratamento. Revisar quando o ticket real e a margem forem informados.

## 3. Plataformas e papel de cada uma

| Plataforma | Papel no funil | % da verba | Por quê |
|---|---|---|---|
| **Meta Ads** (Instagram + Facebook) → WhatsApp | topo + fundo: gerar conversa e agendar | **100% (fase 1)** | Público local alcançável com CPM baixo, criativo em vídeo gera confiança e o anúncio leva direto ao WhatsApp, sem precisar de site. |
| Google Ads Pesquisa | fundo: quem já busca "tricologista Cascavel", "tratamento queda de cabelo Cascavel" | 0% agora, **fase 2** | Intenção altíssima, mas exige landing page e rastreamento de conversão. Dividir R$ 50,00/dia em duas plataformas atrasa o aprendizado das duas. Entra quando a verba passar de ~R$ 2.000,00/mês ou quando houver página. |
| Perfil da Empresa no Google | busca local orgânica | R$ 0,00 | Gratuito. Completar fotos, serviços, horário, botão de WhatsApp e pedir avaliações reais de pacientes. Ajuda muito em "perto de mim". |

## 4. Estrutura (Meta Ads)

| Campanha | Objetivo / tipo | Conjunto | Público | Posicionamentos | Lance | Verba diária |
|---|---|---|---|---|---|---|
| `stheffany-grolli_agendamentos_202612` | **Engajamento → Mensagens**, destino **WhatsApp**, meta de desempenho "maximizar conversas" | **CJ01 – Amplo Cascavel** | Cascavel-PR, raio de ~15 km a partir do consultório (ajustar se houver muito pedido de cidades vizinhas) · 25 a 60 anos · todos os gêneros · sem interesses (Advantage+ público ligado, sem sugestões de saúde) | Advantage+ (automáticos). Na prática, Reels, Stories e Feed do Instagram concentram a entrega. | Maior volume, sem limite de custo | **R$ 50,00** (orçamento no conjunto) |

**Anúncios no CJ01:** 6 anúncios, 3 com foco feminino e 3 com foco masculino (seção 5). O próprio criativo direciona a entrega para o público certo, sem precisar de conjuntos separados por gênero.

**Por que assim**

- **1 conjunto só:** com R$ 50,00/dia, separar mulheres e homens em dois conjuntos dividiria um volume que já é baixo e deixaria os dois presos no aprendizado.
- **Sem interesses de saúde:** o Meta removeu a segmentação por condições de saúde, e público amplo local tende a entregar melhor do que interesses frágeis como "cabelo".
- **Raio de 15 km:** cobre Cascavel inteira. Moradores de cidades vizinhas (Toledo, Corbélia, Cafelândia) só entram se a Stheffany confirmar que atendem pacientes que viajam.
- **WhatsApp, não formulário:** em saúde local, quem conversa agenda mais do que quem só preenche um formulário, e não há landing page hoje.

**Remarketing (só se a verba subir para R$ 70,00/dia ou mais):** CJ02 com R$ 15,00/dia para quem interagiu com o Instagram nos últimos 90 dias e viu 50% dos vídeos, com criativos de autoridade e bastidores. Abaixo disso o público de remarketing local é pequeno, a frequência sobe rápido e a verba rende mais no CJ01.

## 5. Criativos e copy

### Regras de conformidade aplicadas em todos os anúncios

- Sem "você tem / você está" ligado a queda, calvície ou doença. Usamos linguagem geral ("queda acima do normal merece avaliação").
- Sem antes/depois, sem fotos de couro cabeludo com falhas em close, sem promessas ("recupere", "acabe", "garantido").
- Sem preço como chamariz e sem escassez inventada.
- Depoimentos só se forem reais, autorizados por escrito, e permitidos pelo conselho da Stheffany.
- A protagonista é a própria Stheffany: rosto, consultório e explicação. Isso gera autoridade e não viola nenhuma política.

### Mapa de criativos

| ID | Formato | Foco | Gancho | Mensagem central | CTA | Destino |
|---|---|---|---|---|---|---|
| FEM1 | Reels 9:16, 30–45 s, Stheffany falando | Feminino | "Cabelo caindo mais do que o normal tem causa, e ela pode ser investigada." | Queda tem várias origens (hormonal, nutricional, estresse, couro cabeludo). A consulta investiga a causa antes de indicar qualquer tratamento. | Enviar mensagem | WhatsApp |
| FEM2 | Carrossel 4–5 cards | Feminino | "4 sinais de que vale avaliar o couro cabeludo" | Educativo: fios mais finos, rabo de cavalo mais fino, couro cabeludo aparente, coceira ou oleosidade persistente. | Enviar mensagem | WhatsApp |
| FEM3 | Estático ou Reels de bastidores | Feminino | "Como é uma consulta capilar, do começo ao fim" | Transparência: conversa, análise do couro cabeludo [CONFIRMAR se faz tricoscopia], plano individual. Tira o medo do desconhecido. | Enviar mensagem | WhatsApp |
| MAS1 | Reels 9:16, Stheffany falando | Masculino | "Entradas ou coroa mudando? Quanto antes avaliar, mais opções existem." | Linguagem direta, sem vergonha. Cuidar do cabelo também é saúde masculina. Avaliação com especialista. | Enviar mensagem | WhatsApp |
| MAS2 | Estático (texto grande) | Masculino | "Shampoo da farmácia não substitui avaliação." | Muitos homens tentam sozinhos. A consulta identifica a causa e indica o caminho certo. | Enviar mensagem | WhatsApp |
| MAS3 | Reels de perguntas e respostas | Masculino | "3 perguntas que todo homem faz sobre queda de cabelo" | Mitos (boné causa queda? lavar todo dia faz cair?) com respostas técnicas curtas. Autoridade. | Enviar mensagem | WhatsApp |

### Copies prontas (texto principal · título)

**FEM1**
> Queda de cabelo acima do normal não é frescura, e também não é igual para todo mundo. Ela pode ter origem hormonal, nutricional, emocional ou no próprio couro cabeludo.
>
> Na consulta capilar, a Stheffany investiga a causa antes de indicar qualquer tratamento. Atendimento individual em Cascavel, para mulheres e homens.
>
> Toque em "Enviar mensagem" e veja os horários disponíveis.

Título: **Consulta capilar em Cascavel**

**FEM2** (carrossel)
> Alguns sinais mostram que vale a pena avaliar a saúde do couro cabeludo com uma especialista. Arraste para ver os 4 mais comuns 👉
>
> Agende sua avaliação capilar em Cascavel pelo WhatsApp.

Cards: 1) "4 sinais de que vale avaliar o couro cabeludo" 2) "Fios mais finos e sem volume" 3) "Rabo de cavalo mais fino que antes" 4) "Couro cabeludo mais aparente" 5) "Coceira, oleosidade ou descamação que não passam" + "Agende pelo WhatsApp".
Título: **Avaliação capilar com especialista**

**FEM3**
> Muita gente adia a consulta porque não sabe como ela funciona. Então mostramos: uma conversa sobre seu histórico, a análise do couro cabeludo e um plano feito para o seu caso, sem pacote pronto.
>
> Atendimento em Cascavel. Chame no WhatsApp para agendar.

Título: **Como é a consulta capilar**

**MAS1**
> Mudanças nas entradas ou na coroa costumam aparecer devagar. Quanto antes a causa é avaliada, mais caminhos existem.
>
> A Stheffany atende homens em Cascavel com consulta capilar individual e explica, sem rodeio, o que está acontecendo e quais são as opções.
>
> Toque em "Enviar mensagem" para agendar.

Título: **Saúde capilar masculina em Cascavel**

**MAS2**
> Trocar de shampoo, tomar vitamina por conta própria, esperar passar… É o caminho que muitos homens tentam primeiro.
>
> Uma avaliação com especialista identifica a causa e indica o que faz sentido para o seu caso. Atendimento individual em Cascavel.

Título: **Avaliação capilar para homens**

**MAS3**
> Boné faz cair cabelo? Lavar todo dia enfraquece os fios? A Stheffany responde as dúvidas mais comuns no vídeo.
>
> Tem outra pergunta? Mande no WhatsApp e agende sua consulta em Cascavel.

Título: **Dúvidas sobre queda de cabelo**

### Roteiro base dos Reels (FEM1 / MAS1)

| Tempo | Cena | Fala / texto na tela |
|---|---|---|
| 0–3 s | Stheffany olhando para a câmera, no consultório | Gancho do anúncio (texto grande na tela também) |
| 3–15 s | Plano médio, gesticulando | 2 ou 3 causas possíveis, linguagem simples |
| 15–30 s | Imagens do consultório e equipamento (sem close em couro cabeludo de paciente) | "Na consulta eu investigo a causa antes de indicar qualquer tratamento." |
| 30–40 s | Volta para a câmera | "Me chama no WhatsApp pelo botão aqui embaixo e a gente agenda." |

Gravar com celular na vertical, luz natural, legenda queimada (a maioria assiste sem som). Não precisa de produção cara: autenticidade converte melhor em saúde local.

### Mensagem pré-preenchida do WhatsApp (por anúncio)

Cada anúncio usa um texto pré-preenchido com código, para sabermos qual anúncio gerou o agendamento:

- FEM1: `Olá! Vi o vídeo sobre queda de cabelo e quero agendar uma consulta. (F1)`
- FEM2: `Olá! Vi os 4 sinais e quero agendar uma avaliação capilar. (F2)`
- FEM3: `Olá! Quero saber como funciona a consulta capilar. (F3)`
- MAS1: `Olá! Vi o vídeo sobre saúde capilar masculina e quero agendar. (M1)`
- MAS2: `Olá! Quero agendar uma avaliação capilar. (M2)`
- MAS3: `Olá! Tenho uma dúvida sobre queda de cabelo e quero agendar. (M3)`

## 6. Destino e conversão: o atendimento no WhatsApp

Com verba baixa, **o atendimento é onde a campanha ganha ou perde**. Recomendações:

1. **WhatsApp Business** (não o pessoal), com perfil completo, endereço, horário e catálogo com a "Consulta capilar".
2. **Mensagem de saudação automática** (fora do horário): "Oi! Aqui é a equipe da Stheffany Grolli 😊 Recebemos sua mensagem e respondemos assim que o consultório abrir. Para adiantar: qual é sua principal queixa com o cabelo e qual o melhor período para você (manhã, tarde ou noite)?"
3. **Meta de resposta: até 15 minutos** em horário comercial. Acima de 1 hora a taxa de agendamento cai muito.
4. **Roteiro de atendimento** (pode ser feito pela secretária):
   - Acolher e chamar pelo nome.
   - Perguntar a queixa principal e há quanto tempo acontece.
   - Explicar em 2 linhas como é a consulta e quanto tempo dura.
   - **Oferecer 2 horários concretos** ("tenho quinta às 14h ou sexta às 9h, qual fica melhor?"), em vez de perguntar "quando você pode?".
   - Informar o valor quando perguntado, de forma direta.
   - Confirmar o agendamento por escrito com endereço e localização.
5. **Lembretes:** confirmação 24 h antes e mensagem no dia. Reduz falta.
6. **Follow-up de quem não agendou:** 1 mensagem em 24 h e 1 em 3 dias, sem insistir além disso.
7. **Etiquetas no WhatsApp Business:** `Anúncio`, `Agendou`, `Compareceu`, `Fechou tratamento`, `Não agendou`.

## 7. Rastreamento

O Meta conta **conversas iniciadas**. Agendamento, comparecimento e tratamento acontecem fora da plataforma, então registramos assim:

**Fase 1 (desde o primeiro dia, custo zero)**
- Código no texto pré-preenchido (F1, F2, F3, M1, M2, M3) identifica o anúncio de origem.
- Etiquetas no WhatsApp Business marcam a etapa de cada contato.
- **Planilha de leads** (Google Sheets) preenchida pela secretária com: data do contato · nome · código do anúncio · queixa · agendou (s/n) · data da consulta · compareceu (s/n) · fechou tratamento (s/n) · valor.
- Toda semana a F7 cruza a planilha com o Gerenciador: **conversas da plataforma × agendamentos registrados pelo negócio**.
- `utm_campaign` padrão para qualquer link externo (bio, página futura): `stheffany-grolli_agendamentos_202612`, `utm_source=meta`, `utm_medium=paid-social`, `utm_content` = código do anúncio.

**Fase 2 (quando houver volume e orçamento)**
- Pixel e API de Conversões no site/landing page, se existir.
- Migrar para um CRM com WhatsApp (ex.: Kommo) e enviar eventos de agendamento e compra ao Meta pela API de Conversões para mensagens. Isso permite otimizar por agendamento, não só por conversa. [Precisa confirmação técnica antes de implementar: requer a plataforma oficial do WhatsApp Business.]
- LGPD: informar no primeiro contato que os dados são usados só para agendamento e atendimento.

## 8. Orçamento

| Item | Hipótese principal | Alternativa mínima |
|---|---|---|
| Verba diária | **R$ 50,00** | R$ 30,00 |
| Verba mensal (30 dias) | **R$ 1.500,00** | R$ 900,00 |
| Verba de teste | Já embutida: 6 anúncios competindo no mesmo conjunto | 4 anúncios (FEM1, FEM2, MAS1, MAS2) |
| Limite máximo | [PENDENTE] aprovação do cliente | — |

Abaixo de R$ 30,00/dia o volume de conversas fica tão baixo que leva semanas para saber o que funciona. Nesse caso, a recomendação é manter a campanha rodando continuamente em vez de ligar e desligar.

**Regras de redistribuição**
- Nenhuma mudança de verba nos primeiros 7 dias (aprendizado).
- Depois, anúncio com custo por conversa 50% acima da média e mais de R$ 60,00 gastos sem agendamento registrado é pausado e substituído por uma variação nova.
- Aumentos de verba de no máximo 20% a cada 3–4 dias, e só com agendamentos dentro da meta e capacidade de agenda sobrando.

## 9. Testes

| ID | Hipótese | Variável | Métrica | Volume mínimo | Critério de decisão |
|---|---|---|---|---|---|
| T1 | Vídeo com a Stheffany falando gera agendamento mais barato que estático | formato (Reels × estático) | custo por agendamento (planilha) | 15 dias ou R$ 600,00 gastos | Diferença ≥ 30% mantém o vencedor |
| T2 | Ângulo masculino tem custo por conversa menor (menos concorrência) | foco do criativo (FEM × MAS) | custo por conversa e taxa de agendamento | 15 dias | Ajustar mix de novos criativos para o lado vencedor |
| T3 | Responder com 2 horários concretos aumenta agendamento | roteiro de atendimento | conversa → agendamento | 50 conversas | Melhora ≥ 5 p.p. vira padrão |
| T4 (fase 2) | Google Pesquisa traz agendamento mais barato que Meta | plataforma | custo por agendamento | 30 dias | Redistribuir verba para o menor custo |

## 10. Otimização e escala

**KPIs e cadência**

| KPI | Fonte | Cadência | Referência inicial |
|---|---|---|---|
| Investimento, CPM, frequência | Gerenciador | diária (só olhar) | frequência < 3 em 7 dias |
| CTR do link | Gerenciador | semanal | > 0,8% |
| Custo por conversa iniciada | Gerenciador | semanal | < R$ 15,00 |
| Tempo de primeira resposta | WhatsApp | semanal | < 15 min |
| Taxa conversa → agendamento | Planilha | semanal | > 12% |
| **Custo por agendamento** | Gerenciador ÷ planilha | semanal | **< R$ 100,00** |
| Taxa de comparecimento | Planilha | mensal | > 70% |
| Consulta → tratamento | Planilha | mensal | [PENDENTE] |
| CAC por paciente de tratamento e ROAS real | Planilha | mensal | ROAS > 1,67 (equilíbrio) |

**Critérios**
- **Pausar anúncio:** custo por conversa 50% acima da média depois de R$ 60,00 gastos, ou frequência > 4 com queda de CTR.
- **Manter:** dentro da meta, mesmo com oscilação de 1 ou 2 dias.
- **Escalar:** 2 semanas seguidas com custo por agendamento < R$ 100,00 **e** agenda com horários sobrando. Escala vertical de +20% a cada 3–4 dias. Escala horizontal com novos criativos no mesmo conjunto.
- **Renovar criativos:** 2 novos a cada 3–4 semanas para evitar fadiga (público local satura rápido).
- **Gargalo a vigiar primeiro:** conversa → agendamento (atendimento). Se o custo por conversa estiver bom e os agendamentos não vierem, o problema é atendimento, não anúncio.

## 11. Projeção em três cenários (30 dias, R$ 1.500,00)

Comando usado (agendamento = "venda" na ferramenta):

```
python3 ferramentas/metricas.py projecao --orcamento 1500 --ticket 250 --margem 0.6 \
  --cpm 38 30 24 --ctr 0.6 0.9 1.2 --conv-lp 30 40 50 --fechamento 8 12 15
```

**Premissas [HIPÓTESE]**

| Premissa | Conservador | Realista | Otimista |
|---|---|---|---|
| CPM | R$ 38,00 | R$ 30,00 | R$ 24,00 |
| CTR do link | 0,6% | 0,9% | 1,2% |
| Clique → conversa iniciada | 30% | 40% | 50% |
| Conversa → agendamento | 8% | 12% | 15% |
| Comparecimento | 60% | 70% | 80% |
| Consulta → tratamento | 25% | 35% | 45% |
| Consulta / pacote / margem | R$ 250,00 / R$ 1.200,00 / 60% | igual | igual |

Essas premissas não são benchmark de mercado: são pontos de partida para validar nas duas primeiras semanas e substituir pelos números reais.

**Resultado [ESTIMATIVA]**

| Indicador | Conservador | Realista | Otimista |
|---|---|---|---|
| Impressões | 39.474 | 50.000 | 62.500 |
| Cliques no link | 237 | 450 | 750 |
| Conversas iniciadas | 71 | 180 | 375 |
| Custo por conversa | R$ 21,11 | R$ 8,33 | R$ 4,00 |
| **Agendamentos** | **5,7** | **21,6** | **56,3** |
| **Custo por agendamento** | **R$ 263,89** | **R$ 69,44** | **R$ 26,67** |
| Consultas realizadas | 3,4 | 15,1 | 45,0 |
| Custo por consulta realizada | R$ 439,81 | R$ 99,21 | R$ 33,33 |
| Pacientes em tratamento | 0,9 | 5,3 | 20,2 |
| Receita (consultas + pacotes) | R$ 1.875,79 | R$ 10.130,40 | R$ 35.550,00 |
| ROAS real | 1,25 | 6,75 | 23,70 |
| Contribuição após mídia | −R$ 374,53 | R$ 4.578,24 | R$ 19.830,00 |

As linhas de consultas, tratamentos e receita foram calculadas em Python sobre a saída da ferramenta, com as taxas de comparecimento e de tratamento da tabela de premissas.

Com R$ 900,00/mês, o volume cai na mesma proporção (realista: ~108 conversas e ~13 agendamentos); os custos unitários ficam iguais.

**Leitura**
- **Conservador:** a campanha não se paga no primeiro mês. Normalmente indica atendimento lento ou criativo fraco. Corrigir antes de colocar mais verba.
- **Realista:** custo por agendamento de ~R$ 70,00, bem abaixo do equilíbrio de R$ 150,00 da consulta sozinha.
- **Otimista:** 56 agendamentos podem passar da capacidade da agenda. Se acontecer, o limite passa a ser a agenda, não a verba.

**Limitações e riscos:** sem histórico, todas as taxas são hipóteses; o primeiro mês tem aprendizado; dezembro tem feriados; reprovação de anúncio por política de saúde pode atrasar a entrega; a receita depende de ticket e conversão em tratamento que ainda não conhecemos. **Projeção não é garantia de resultado.**

## 12. Próximos passos e aprovações necessárias

**Perguntas para a cliente (bloqueiam a versão final)**
1. Qual é a formação e o registro profissional da Stheffany (médica, biomédica, farmacêutica, tricologista, terapeuta capilar)?
2. Qual é a verba mensal exata e o limite máximo aprovado?
3. Qual é o valor da consulta? Ela é abatida no tratamento?
4. Quais tratamentos são oferecidos e qual o ticket médio de um tratamento/pacote? Qual a margem aproximada?
5. Quantas consultas por semana ela consegue atender? Quais horários e dias?
6. Quem responde o WhatsApp e em quanto tempo, hoje?
7. Já anunciou antes? O que funcionou e o que não funcionou?
8. Tem Instagram ativo, site e Perfil da Empresa no Google? Já tem conta de anúncios e Business Portfolio?
9. Atende pacientes de cidades vizinhas (Toledo, Corbélia, Cafelândia)?
10. Faz tricoscopia ou outra análise com equipamento? Tem diferenciais que podemos comunicar?
11. Tem depoimentos reais com autorização por escrito, e o conselho dela permite usá-los?
12. Agenda de fim de ano: atende entre 22/12 e 10/01?

**Checklist antes de ir ao ar (precisa de "sim" explícito do cliente)**
- [ ] Respostas às perguntas 1, 2, 3 e 5.
- [ ] Aprovação das copies e gravação dos 2 Reels (FEM1 e MAS1).
- [ ] WhatsApp Business configurado, saudação automática e etiquetas.
- [ ] Planilha de leads criada e secretária orientada.
- [ ] Acesso à conta de anúncios e forma de pagamento definida pelo cliente.
- [ ] Aprovação da verba diária e do limite máximo.
- [ ] Campanha criada **pausada**, revisada e publicada só após o "sim"; registro em `historico-de-alteracoes.md`.
