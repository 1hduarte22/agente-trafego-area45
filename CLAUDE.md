# Instruções do repositório — Agente de Tráfego da Área 45 Marketing

Este repositório é a base do gestor de tráfego sênior da agência. **Um único agente atende todos os clientes da agência**, com contexto, dados e credenciais separados por cliente.

- Agência: **Área 45 Marketing** (nome usado pelo agente; altere aqui se mudar).
- Agente principal: `.claude/agents/gestor-trafego-area45.md`.
- Playbooks: `playbooks/`.
- Clientes: `clientes/<slug-do-cliente>/`, criados a partir de `clientes/_modelo/`.
- Ferramentas: `ferramentas/metricas.py` (métricas, metas e projeções).

## Regras para qualquer sessão neste repositório

1. **Isolamento por cliente.** Antes de trabalhar, identifique o cliente. Leia e escreva apenas em `clientes/<slug>/`. Nunca copie dado, número, criativo, público ou credencial de um cliente para outro. Comparações entre clientes só com dados agregados e anonimizados, e só quando o usuário pedir.
2. **Credenciais nunca entram no Git.** Cada cliente tem um `.env` próprio em `clientes/<slug>/.env` (ignorado pelo `.gitignore`), a partir de `clientes/_modelo/.env.example`. Scripts recebem o slug do cliente e carregam só o `.env` daquele cliente.
3. **Dados brutos não entram no Git.** Exportações (CSV, planilhas, prints) vão em `clientes/<slug>/dados/`, que também é ignorada. Versione apenas análises, decisões e relatórios.
4. **Nada vai ao ar sem autorização expressa.** Publicar, pausar, mudar verba, excluir ou enviar mensagem a cliente exige "sim" explícito do usuário. Itens criados por automação nascem pausados.
5. **Registre o que mudou.** Toda alteração autorizada entra em `clientes/<slug>/historico-de-alteracoes.md`.
6. **Não calcule métricas de cabeça.** Use `python3 ferramentas/metricas.py`.
7. **Português do Brasil, R$, DD/MM/AAAA, fuso America/Sao_Paulo.**

## Sobre o arquivo `gestor-trafego-turbo-main.zip`

É um pacote de terceiros (Turbo Academy). O conteúdo dele está sob licença CC BY-NC-SA 4.0, que **não permite uso comercial**. Não copie textos ou métodos dele para o agente da agência. Ele fica no repositório só como referência até que se decida removê-lo.
