# Agente de Tráfego — Área 45 Marketing

Gestor de tráfego sênior em forma de agente para o Claude Code. Um único agente atende **todos os clientes da agência**, com contexto, dados e credenciais separados por cliente.

Ele planeja, estrutura, audita, diagnostica e otimiza campanhas em Meta Ads, Google Ads, YouTube, TikTok e LinkedIn, cuida de rastreamento (GA4, GTM, Pixel, CAPI, UTMs), escreve copies, projeta orçamento em três cenários e produz relatórios para clientes. O foco é resultado financeiro mensurável, não métricas de vaidade.

## Estrutura

```
.claude/agents/gestor-trafego-area45.md   o agente
CLAUDE.md                                 regras do repositório (isolamento por cliente, segurança)
playbooks/
  01-diagnostico-e-otimizacao.md
  02-planejamento-de-campanha.md
  03-rastreamento-e-utm.md
  04-modelo-de-relatorio.md
clientes/
  _modelo/                                copie para clientes/<slug-do-cliente>/
    briefing.md
    historico-de-alteracoes.md
    experimentos.md
    .env.example                          credenciais do cliente (o .env real fica fora do Git)
ferramentas/
  metricas.py                             métricas, metas de CPA/ROAS e projeções
  test_metricas.py
```

## Como usar

1. Abra este repositório no Claude Code. O agente em `.claude/agents/` é carregado automaticamente (confira com `/agents`).
2. Para um cliente novo:
   ```bash
   cp -R clientes/_modelo clientes/nome-do-cliente
   cp clientes/nome-do-cliente/.env.example clientes/nome-do-cliente/.env   # preencha só se for usar APIs
   ```
   Depois peça: "Use o gestor-trafego-area45 para preencher o briefing do cliente nome-do-cliente".
3. Exemplos de pedidos:
   - "Monte o plano de campanha de dezembro do cliente padaria-central com R$ 3.000."
   - "Analise este CSV do Gerenciador de Anúncios do cliente clinica-sorriso."
   - "Faça o relatório de novembro do cliente imobiliaria-norte."

## Calculadora de métricas

```bash
python3 ferramentas/metricas.py metricas --investimento 5000 --impressoes 250000 --cliques 3100 \
  --leads 180 --vendas 22 --receita 26400 --margem 0.40
python3 ferramentas/metricas.py metas --ticket 1200 --margem 0.40 --fechamento 12
python3 ferramentas/metricas.py projecao --orcamento 6000 --ticket 1200 --margem 0.40 \
  --cpm 35 30 25 --ctr 0.8 1.2 1.6 --conv-lp 3 5 7 --fechamento 8 12 15
python3 ferramentas/test_metricas.py
```

## Segurança

- Nada vai ao ar, muda de verba, pausa ou é excluído sem autorização expressa.
- Credenciais e dados brutos de clientes nunca entram no Git (veja `.gitignore`).
- Toda alteração autorizada é registrada no histórico do cliente.

## Sobre `gestor-trafego-turbo-main.zip`

Pacote de terceiros (Turbo Academy). O conteúdo está sob CC BY-NC-SA 4.0, que não permite uso comercial, por isso não foi usado como base deste agente.
