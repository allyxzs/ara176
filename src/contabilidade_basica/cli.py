"""CLI do ARA 176: demo, analisar, grafico, serve, --version."""

from __future__ import annotations

import json
import sys

from . import __version__
from .core import analisar, formata_reais, resultado_demo
from .grafico import grafico_svg
from .server import servir


def _imprime(r: dict) -> None:
    print("Fluxo de caixa mensal:")
    for m in r["meses"]:
        print(f"  {m['mes']}  receitas {formata_reais(m['receitas'])}  "
              f"custos {formata_reais(m['custos'])}  "
              f"resultado {formata_reais(m['resultado'])}  "
              f"saldo {formata_reais(m['saldo_acumulado'])}")
    dre = r["dre"]
    print("DRE simplificado:")
    print(f"  receita bruta {formata_reais(dre['receita_bruta'])} − "
          f"custos variáveis {formata_reais(dre['custos_variaveis'])} = "
          f"margem {formata_reais(dre['margem_contribuicao'])}")
    print(f"  − custos fixos {formata_reais(dre['custos_fixos'])} = "
          f"resultado {formata_reais(dre['resultado'])} "
          f"({dre['margem_liquida_pct']:.2f}%)")
    print("Maiores custos: " + ", ".join(
        f"{c['categoria']} {formata_reais(c['valor'])}" for c in r["top_custos"]))
    for alerta in r["alertas"]:
        print(f"⚠ {alerta}")
    print("Conteúdo educacional: não substitui um contador.")


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    comando = args[0] if args else ""
    try:
        if comando in ("--version", "version"):
            print(f"ara176 {__version__}")
        elif comando == "demo":
            print("Demonstração determinística (padaria fictícia, jan–jun/2026):")
            _imprime(resultado_demo())
        elif comando == "analisar":
            if len(args) < 2:
                print("informe o arquivo JSON de lançamentos", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
            _imprime(analisar(dados.get("lancamentos", []),
                              float(dados.get("saldo_inicial", 0))))
        elif comando == "grafico":
            destino = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(destino, "w", encoding="utf-8") as arquivo:
                arquivo.write(grafico_svg())
            print(f"gráfico escrito em {destino}")
        elif comando == "serve":
            servir()
        else:
            print("ARA 176 — Contabilidade Básica")
            print("Uso: ara176 <demo|analisar ARQUIVO.json|grafico [SAIDA.svg]|serve|--version>")
            return 2 if comando else 0
    except (ValueError, OSError) as erro:
        print(erro, file=sys.stderr)
        return 1
    return 0
