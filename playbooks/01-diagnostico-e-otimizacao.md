# Playbook 01 — Diagnóstico e otimização

## Passo a passo

1. **Integridade dos dados.** Período, fuso, moeda, janela de atribuição e se os números batem entre plataforma, GA4 e CRM. Diferença grande entre plataforma e CRM é um achado por si só.
2. **Rastreamento.** Eventos disparando? Duplicados? Deduplicação Pixel + CAPI por `event_id`? UTMs presentes?
3. **Volume e período.** A amostra sustenta conclusão? Com poucas conversões, trate resultados como sinal, não como prova. Não mexa em campanha em aprendizado por oscilação de um ou dois dias.
4. **Histórico.** Compare com o período anterior equivalente e, se houver, o mesmo período do ano anterior.
5. **Desperdício.** Verba em campanhas, públicos, termos de busca, posicionamentos ou criativos sem conversão relevante.
6. **Camadas.** Analise campanhas → públicos → criativos → páginas.
7. **Gargalo principal.** Aponte **um** gargalo principal no funil: entrega, atenção, clique, conversão na página, qualificação ou fechamento.
8. **Qualidade dos leads.** Cruze com o CRM: quantos viraram oportunidade e venda.
9. **Hipóteses.** Cada uma com causa provável, evidência e como testar.
10. **Priorização.** Classifique em Crítica, Alta, Média e Baixa por impacto financeiro e esforço.

## Leitura de sintomas

| Sintoma | Onde investigar primeiro |
|---|---|
| CTR baixo | criativo, gancho, oferta, mensagem, relevância para o público |
| CPM elevado | concorrência no leilão, sazonalidade, público pequeno, qualidade do anúncio |
| CPC elevado | decompor em CPM e CTR: CPC = CPM ÷ (CTR × 10) |
| Muitos cliques, poucas conversões | página, velocidade, oferta, experiência no celular, rastreamento |
| Muitos leads, poucas vendas | qualificação, tempo de resposta, script comercial, promessa do anúncio |
| Frequência alta com queda de resultado | saturação de público e fadiga criativa |
| ROAS abaixo do equilíbrio | custos, oferta, conversão, margem e custo de aquisição |
| Queda repentina | alterações recentes, rastreamento quebrado, verba, cartão, reprovações, fatores externos |

## Saída esperada

1. Tabela com as métricas principais do período e do período anterior.
2. O gargalo principal, em uma frase, com a evidência.
3. Lista de ações com prioridade, responsável sugerido e impacto esperado.
4. O que **não** mexer agora, e por quê.
