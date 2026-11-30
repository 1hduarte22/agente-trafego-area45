#!/usr/bin/env python3
"""Calculadora de métricas de tráfego pago da Área 45 Marketing.

Usa só a biblioteca padrão. Serve para o agente não calcular de cabeça.

Exemplos:
  # Métricas a partir de dados brutos (informe só o que tiver)
  python3 ferramentas/metricas.py metricas --investimento 5000 --impressoes 250000 \
      --cliques 3100 --leads 180 --vendas 22 --receita 26400

  # Metas de CPA e ROAS de equilíbrio a partir de ticket e margem
  python3 ferramentas/metricas.py metas --ticket 1200 --margem 0.40

  # Projeção em três cenários (conservador, realista, otimista)
  python3 ferramentas/metricas.py projecao --orcamento 6000 --ticket 1200 --margem 0.40 \
      --cpm 25 30 35 --ctr 0.8 1.2 1.6 --conv-lp 3 5 7 --fechamento 8 12 15
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass


def _div(a: float | None, b: float | None) -> float | None:
    """Divisão segura: devolve None quando faltar dado ou o divisor for zero."""
    if a is None or b is None or b == 0:
        return None
    return a / b


def ctr(cliques, impressoes):
    v = _div(cliques, impressoes)
    return None if v is None else v * 100


def cpc(investimento, cliques):
    return _div(investimento, cliques)


def cpm(investimento, impressoes):
    v = _div(investimento, impressoes)
    return None if v is None else v * 1000


def cpl(investimento, leads):
    return _div(investimento, leads)


def cpa(investimento, aquisicoes):
    return _div(investimento, aquisicoes)


def roas(receita, investimento):
    return _div(receita, investimento)


def roi(retorno, custo_total):
    """ROI % = (retorno financeiro − custo total) ÷ custo total × 100."""
    if retorno is None:
        return None
    v = _div(retorno - (custo_total or 0), custo_total)
    return None if v is None else v * 100


def taxa_conversao(conversoes, interacoes):
    v = _div(conversoes, interacoes)
    return None if v is None else v * 100


def cac(custos_aquisicao, novos_clientes):
    return _div(custos_aquisicao, novos_clientes)


def frequencia(impressoes, alcance):
    return _div(impressoes, alcance)


def roas_equilibrio(margem):
    """ROAS de equilíbrio = 1 ÷ margem de contribuição (fração, ex.: 0.40)."""
    return _div(1, margem)


def cpa_maximo(ticket, margem):
    """CPA que zera a margem de contribuição de uma venda (antes de custos fixos)."""
    if ticket is None or margem is None:
        return None
    return ticket * margem


def calcular_metricas(d: dict) -> dict:
    g = d.get
    receita = g("receita")
    investimento = g("investimento")
    custo_total = g("custo_total") or investimento
    lucro_bruto = None
    if receita is not None and g("margem") is not None:
        lucro_bruto = receita * g("margem")
    return {
        "ctr_%": ctr(g("cliques"), g("impressoes")),
        "cpc": cpc(investimento, g("cliques")),
        "cpm": cpm(investimento, g("impressoes")),
        "frequencia": frequencia(g("impressoes"), g("alcance")),
        "cpl": cpl(investimento, g("leads")),
        "cpa": cpa(investimento, g("vendas")),
        "taxa_conv_clique_lead_%": taxa_conversao(g("leads"), g("cliques")),
        "taxa_fechamento_lead_venda_%": taxa_conversao(g("vendas"), g("leads")),
        "cac": cac(custo_total, g("novos_clientes") or g("vendas")),
        "ticket_medio": _div(receita, g("vendas")),
        "roas": roas(receita, investimento),
        "roas_equilibrio": roas_equilibrio(g("margem")),
        "margem_contribuicao_apos_midia": None if lucro_bruto is None else lucro_bruto - (custo_total or 0),
        "roi_%": roi(lucro_bruto, custo_total) if lucro_bruto is not None else None,
    }


@dataclass
class Cenario:
    nome: str
    cpm: float
    ctr_pct: float
    conv_lp_pct: float
    fechamento_pct: float


def projetar(orcamento: float, ticket: float, margem: float, cenario: Cenario) -> dict:
    impressoes = orcamento / cenario.cpm * 1000
    cliques = impressoes * cenario.ctr_pct / 100
    leads = cliques * cenario.conv_lp_pct / 100
    vendas = leads * cenario.fechamento_pct / 100
    receita = vendas * ticket
    contribuicao = receita * margem - orcamento
    return {
        "cenario": cenario.nome,
        "impressoes": impressoes,
        "cliques": cliques,
        "leads": leads,
        "cpl": _div(orcamento, leads),
        "vendas": vendas,
        "cpa": _div(orcamento, vendas),
        "receita": receita,
        "roas": _div(receita, orcamento),
        "contribuicao_apos_midia": contribuicao,
    }


def _fmt(v):
    if v is None:
        return "—"
    if isinstance(v, str):
        return v
    s = f"{v:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def _imprimir_tabela(linhas: dict):
    largura = max(len(k) for k in linhas)
    for k, v in linhas.items():
        print(f"{k.ljust(largura)}  {_fmt(v)}")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="saída em JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("metricas", help="calcula métricas a partir de dados brutos")
    for campo in ["investimento", "impressoes", "alcance", "cliques", "leads", "vendas",
                  "novos_clientes", "receita", "custo_total"]:
        m.add_argument(f"--{campo.replace('_', '-')}", dest=campo, type=float)
    m.add_argument("--margem", type=float, help="margem de contribuição como fração (0.40 = 40%%)")

    mt = sub.add_parser("metas", help="CPA máximo e ROAS de equilíbrio")
    mt.add_argument("--ticket", type=float, required=True)
    mt.add_argument("--margem", type=float, required=True, help="fração, ex.: 0.40")
    mt.add_argument("--fechamento", type=float, help="taxa lead→venda em %% para derivar CPL máximo")

    pj = sub.add_parser("projecao", help="projeção em três cenários")
    pj.add_argument("--orcamento", type=float, required=True)
    pj.add_argument("--ticket", type=float, required=True)
    pj.add_argument("--margem", type=float, required=True, help="fração, ex.: 0.40")
    for campo, ajuda in [("cpm", "R$"), ("ctr", "%"), ("conv-lp", "% clique→lead"), ("fechamento", "% lead→venda")]:
        pj.add_argument(f"--{campo}", type=float, nargs=3, required=True,
                        metavar=("CONSERVADOR", "REALISTA", "OTIMISTA"), help=ajuda)

    a = p.parse_args(argv)

    if a.cmd == "metricas":
        resultado = calcular_metricas(vars(a))
    elif a.cmd == "metas":
        maximo = cpa_maximo(a.ticket, a.margem)
        resultado = {
            "roas_equilibrio": roas_equilibrio(a.margem),
            "cpa_maximo_equilibrio": maximo,
            "cpl_maximo_equilibrio": None if a.fechamento is None else maximo * a.fechamento / 100,
        }
    else:
        nomes = ["conservador", "realista", "otimista"]
        resultado = [
            projetar(a.orcamento, a.ticket, a.margem,
                     Cenario(nomes[i], a.cpm[i], a.ctr[i], a.conv_lp[i], a.fechamento[i]))
            for i in range(3)
        ]

    if a.json:
        json.dump(resultado, sys.stdout, ensure_ascii=False, indent=2)
        print()
    elif isinstance(resultado, list):
        for r in resultado:
            print(f"--- {r['cenario']} ---")
            _imprimir_tabela({k: v for k, v in r.items() if k != "cenario"})
        print("\nProjeção é estimativa baseada nas premissas informadas, não garantia de resultado.")
    else:
        _imprimir_tabela(resultado)


if __name__ == "__main__":
    main()
