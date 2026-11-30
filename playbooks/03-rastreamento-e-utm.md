# Playbook 03 — Rastreamento e UTMs

## Checklist mínimo antes de escalar verba

- [ ] Pixel / tag de cada plataforma instalado e disparando nos eventos certos.
- [ ] API de Conversões (Meta) ou conversões aprimoradas (Google) ativas, com deduplicação por `event_id`.
- [ ] GA4 com eventos-chave marcados como conversão e vinculado ao Google Ads.
- [ ] GTM organizado: nomes padronizados, sem tags duplicadas, versões publicadas com descrição.
- [ ] UTMs em todos os anúncios, no padrão abaixo.
- [ ] Origem do lead gravada no CRM (UTMs e IDs de clique como `gclid` e `fbclid`).
- [ ] Conversões offline ou importação do CRM configuradas quando a venda acontece fora do site.
- [ ] Banner de consentimento e base legal de tratamento conforme a LGPD.
- [ ] Teste ponta a ponta feito e registrado em `historico-de-alteracoes.md`.
- [ ] Alerta para queda brusca de conversões (possível quebra de rastreamento).

## Padrão de UTM da agência

Tudo minúsculo, sem acento, palavras separadas por hífen.

| Parâmetro | Regra | Exemplo |
|---|---|---|
| `utm_source` | plataforma | `meta`, `google`, `tiktok`, `linkedin`, `youtube` |
| `utm_medium` | tipo de mídia | `cpc`, `paid-social`, `display`, `video` |
| `utm_campaign` | `<cliente>_<objetivo>_<aaaamm>` | `padaria-central_vendas_202612` |
| `utm_content` | identificador do anúncio ou criativo | `{{ad.id}}` ou `reels-gancho-preco-v2` |
| `utm_term` | público ou palavra-chave | `{{adset.name}}` ou `{keyword}` |

## Plataforma × negócio

Sempre mostre lado a lado o que a plataforma atribui e o que o negócio registrou (CRM, ERP, caixa). Quando os dois divergirem muito, investigue antes de otimizar pela métrica da plataforma.
