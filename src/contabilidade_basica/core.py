"""Núcleo do ARA 176: lançamentos → fluxo de caixa mensal + DRE simplificado.

Cada lançamento: {"mes": "2026-01", "tipo": "receita"|"custo",
"categoria": str, "valor": float, "natureza": "fixo"|"variavel" (custos)}.
Só biblioteca padrão. Conteúdo educacional, não é aconselhamento contábil.
"""

from __future__ import annotations

import re
from collections import defaultdict

_MES = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def _r2(v: float) -> float:
    return round(v + 0.0, 2)


def analisar(lancamentos: list[dict], saldo_inicial: float = 0.0) -> dict:
    if not lancamentos:
        raise ValueError("informe pelo menos um lançamento")
    por_mes: dict[str, dict] = {}
    categorias_custo: dict[str, float] = defaultdict(float)
    receita_total = custo_variavel = custo_fixo = 0.0

    for item in lancamentos:
        mes = str(item.get("mes", ""))
        tipo = str(item.get("tipo", ""))
        categoria = str(item.get("categoria", "")).strip()
        valor = float(item.get("valor", 0))
        natureza = str(item.get("natureza", "variavel"))
        if not _MES.match(mes):
            raise ValueError(f"mês inválido: {mes!r} (use AAAA-MM)")
        if tipo not in ("receita", "custo"):
            raise ValueError(f"tipo inválido: {tipo!r} (receita ou custo)")
        if not categoria:
            raise ValueError("todo lançamento precisa de categoria")
        if valor <= 0:
            raise ValueError("o valor do lançamento precisa ser maior que zero")
        if tipo == "custo" and natureza not in ("fixo", "variavel"):
            raise ValueError("natureza do custo é 'fixo' ou 'variavel'")

        registro = por_mes.setdefault(
            mes, {"mes": mes, "receitas": 0.0, "custos": 0.0})
        if tipo == "receita":
            registro["receitas"] += valor
            receita_total += valor
        else:
            registro["custos"] += valor
            categorias_custo[categoria] += valor
            if natureza == "fixo":
                custo_fixo += valor
            else:
                custo_variavel += valor

    meses = []
    saldo = float(saldo_inicial)
    for mes in sorted(por_mes):
        registro = por_mes[mes]
        resultado = registro["receitas"] - registro["custos"]
        saldo += resultado
        meses.append({
            "mes": mes,
            "receitas": _r2(registro["receitas"]),
            "custos": _r2(registro["custos"]),
            "resultado": _r2(resultado),
            "saldo_acumulado": _r2(saldo),
        })

    margem_contribuicao = receita_total - custo_variavel
    resultado_total = receita_total - custo_variavel - custo_fixo
    dre = {
        "receita_bruta": _r2(receita_total),
        "custos_variaveis": _r2(custo_variavel),
        "margem_contribuicao": _r2(margem_contribuicao),
        "custos_fixos": _r2(custo_fixo),
        "resultado": _r2(resultado_total),
        "margem_liquida_pct": _r2(resultado_total / receita_total * 100)
        if receita_total else 0.0,
    }

    top_custos = [
        {"categoria": nome, "valor": _r2(valor),
         "pct_dos_custos": _r2(valor / (custo_variavel + custo_fixo) * 100)
         if (custo_variavel + custo_fixo) else 0.0}
        for nome, valor in sorted(categorias_custo.items(),
                                  key=lambda kv: -kv[1])[:5]
    ]
    melhor = max(meses, key=lambda m: m["resultado"])
    pior = min(meses, key=lambda m: m["resultado"])

    alertas = []
    negativos = [m["mes"] for m in meses if m["resultado"] < 0]
    if negativos:
        alertas.append(
            "meses no vermelho: " + ", ".join(negativos)
            + " — o caixa acumulado precisa cobrir esses buracos")
    if any(m["saldo_acumulado"] < 0 for m in meses):
        alertas.append(
            "o saldo acumulado ficou negativo: sem reserva ou crédito, "
            "faltaria dinheiro para pagar as contas")
    if receita_total and custo_fixo > margem_contribuicao:
        alertas.append(
            "os custos fixos superam a margem de contribuição: mesmo "
            "vendendo, o resultado fica negativo")
    if top_custos and top_custos[0]["pct_dos_custos"] >= 50:
        alertas.append(
            f"uma categoria domina os custos: {top_custos[0]['categoria']} "
            f"({top_custos[0]['pct_dos_custos']:.0f}%) — é onde renegociar primeiro")

    return {
        "meses": meses,
        "dre": dre,
        "top_custos": top_custos,
        "melhor_mes": melhor["mes"],
        "pior_mes": pior["mes"],
        "saldo_final": meses[-1]["saldo_acumulado"],
        "alertas": alertas,
        "glossario": {
            "receita": "tudo que entrou de vendas/serviços no período",
            "custo variavel": "custo que cresce com as vendas (insumos, taxas por venda)",
            "custo fixo": "custo que existe vendendo ou não (aluguel, salário base)",
            "margem de contribuicao": "receita menos custos variáveis: o que sobra para pagar os fixos",
            "fluxo de caixa": "o entra-e-sai mês a mês; lucro no papel não paga conta se o caixa estiver vazio",
            "dre": "demonstrativo do resultado: receita − custos = resultado do período",
        },
    }


def lancamentos_demo() -> list[dict]:
    """Padaria fictícia, jan–jun/2026 (determinístico)."""
    vendas = [18200, 16900, 19800, 21400, 22600, 24100]
    insumos = [7100, 6700, 7600, 8200, 8600, 9100]
    lancamentos: list[dict] = []
    for i in range(6):
        mes = f"2026-{i + 1:02d}"
        lancamentos += [
            {"mes": mes, "tipo": "receita", "categoria": "vendas no balcão",
             "valor": vendas[i]},
            {"mes": mes, "tipo": "custo", "categoria": "insumos",
             "valor": insumos[i], "natureza": "variavel"},
            {"mes": mes, "tipo": "custo", "categoria": "aluguel",
             "valor": 3200, "natureza": "fixo"},
            {"mes": mes, "tipo": "custo", "categoria": "equipe",
             "valor": 6800, "natureza": "fixo"},
            {"mes": mes, "tipo": "custo", "categoria": "energia e gás",
             "valor": 1450, "natureza": "fixo"},
        ]
    # Fevereiro teve conserto do forno: mês atípico para enxergar o alerta.
    lancamentos.append({"mes": "2026-02", "tipo": "custo",
                        "categoria": "conserto do forno", "valor": 3900,
                        "natureza": "variavel"})
    return lancamentos


def resultado_demo() -> dict:
    return analisar(lancamentos_demo(), saldo_inicial=5000)


def formata_reais(v: float) -> str:
    sinal = "-" if v < 0 else ""
    inteiro, _, centavos = f"{abs(v):.2f}".partition(".")
    partes = []
    while len(inteiro) > 3:
        partes.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    partes.insert(0, inteiro)
    return f"{sinal}R$ {'.'.join(partes)},{centavos}"
