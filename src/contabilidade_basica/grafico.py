"""SVG determinístico: resultado mensal (barras) da demo."""

from .core import resultado_demo


def grafico_svg() -> str:
    r = resultado_demo()
    meses = r["meses"]
    maior = max(abs(m["resultado"]) for m in meses) or 1
    linhas = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="820" height="360" viewBox="0 0 820 360">',
        '<rect width="820" height="360" fill="#0b1220"/>',
        '<text x="40" y="52" font-family="sans-serif" font-size="26" font-weight="bold" fill="#e8f1ff">Fluxo de caixa — padaria da demonstração</text>',
        f'<text x="40" y="84" font-family="sans-serif" font-size="16" fill="#93b4d8">resultado por mês (R$) · saldo final {r["saldo_final"]:.2f}</text>',
        '<line x1="40" y1="230" x2="780" y2="230" stroke="#33507a" stroke-width="2"/>',
    ]
    for i, m in enumerate(meses):
        x = 70 + i * 118
        altura = abs(m["resultado"]) / maior * 110
        cor = "#38bdf8" if m["resultado"] >= 0 else "#f87171"
        y = 230 - altura if m["resultado"] >= 0 else 230
        linhas.append(f'<rect x="{x}" y="{y:.1f}" width="72" height="{altura:.1f}" rx="8" fill="{cor}"/>')
        linhas.append(f'<text x="{x + 36}" y="258" font-family="sans-serif" font-size="14" fill="#e8f1ff" text-anchor="middle">{m["mes"]}</text>')
        rotulo_y = y - 8 if m["resultado"] >= 0 else y + altura + 20
        linhas.append(f'<text x="{x + 36}" y="{rotulo_y:.1f}" font-family="sans-serif" font-size="13" fill="#93b4d8" text-anchor="middle">{m["resultado"]:.0f}</text>')
    linhas.append('<text x="40" y="348" font-family="sans-serif" font-size="13" fill="#5f7ea6">ARA 176 · Contabilidade Básica — gerado pelo comando grafico</text>')
    linhas.append("</svg>")
    return "\n".join(linhas) + "\n"
