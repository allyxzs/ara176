#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (960x540) com PIL.

Cena: tabela densa azul-cinza do fluxo de caixa da padaria, DRE ao
lado; na animação os meses entram um a um e o saldo se desenha.
"""
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(__file__), "..")
L, A = 960, 540
FUNDO = (11, 18, 32)
VIDRO = (22, 34, 54)
BORDA = (51, 80, 122)
TEXTO = (232, 241, 255)
SUAVE = (147, 180, 216)
AZUL = (56, 189, 248)
VERMELHO = (248, 113, 113)

MESES = [("2026-01", "18.200", "18.550", "-350", "4.650"),
         ("2026-02", "16.900", "22.050", "-5.150", "-500"),
         ("2026-03", "19.800", "19.050", "750", "250"),
         ("2026-04", "21.400", "19.650", "1.750", "2.000"),
         ("2026-05", "22.600", "20.050", "2.550", "4.550"),
         ("2026-06", "24.100", "20.550", "3.550", "8.100")]


def fonte(tamanho, negrito=False):
    nome = "DejaVuSans-Bold.ttf" if negrito else "DejaVuSans.ttf"
    caminho = "/usr/share/fonts/truetype/dejavu/" + nome
    if os.path.exists(caminho):
        return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def cena(t):
    """t em 0..1: quantos meses já entraram na tabela."""
    img = Image.new("RGB", (L, A), FUNDO)
    dr = ImageDraw.Draw(img)
    dr.ellipse([620, -240, 1180, 220], fill=(16, 44, 82))
    dr.rounded_rectangle([30, 24, 82, 76], 12, fill=(14, 165, 233))
    dr.text((56, 38), "176", font=fonte(18, True), fill=TEXTO, anchor="ma")
    dr.text((98, 26), "Contabilidade Básica", font=fonte(26, True), fill=TEXTO)
    dr.text((98, 58), "receitas, custos e fluxo de caixa explicados", font=fonte(14), fill=SUAVE)
    for i, rotulo in enumerate(["Fluxo", "DRE", "Glossário"]):
        x = 660 + i * 92
        cor = AZUL if i == 0 else VIDRO
        dr.rounded_rectangle([x, 30, x + 84, 66], 18, fill=cor, outline=BORDA, width=2)
        dr.text((x + 42, 40), rotulo, font=fonte(13, i == 0),
                fill=(4, 18, 31) if i == 0 else TEXTO, anchor="ma")

    dr.rounded_rectangle([30, 100, 640, 500], 18, fill=VIDRO, outline=BORDA, width=2)
    dr.text((52, 118), "FLUXO DE CAIXA MENSAL (R$)", font=fonte(14, True), fill=AZUL)
    colunas = [(52, "Mês"), (250, "Receitas"), (360, "Custos"),
               (460, "Resultado"), (620, "Saldo")]
    for x, nome in colunas:
        ancora = "la" if x == 52 else "ra"
        dr.text((x, 150), nome.upper(), font=fonte(12, True), fill=SUAVE, anchor=ancora)
    visiveis = max(1, int(round(t * 6)))
    y = 182
    for i, (mes, rec, cus, res, saldo) in enumerate(MESES):
        if i >= visiveis:
            break
        negativo = res.startswith("-")
        dr.line([(52, y + 34), (618, y + 34)], fill=(38, 58, 88), width=1)
        dr.text((52, y), mes, font=fonte(16), fill=TEXTO)
        dr.text((250, y), rec, font=fonte(16), fill=TEXTO, anchor="ra")
        dr.text((360, y), cus, font=fonte(16), fill=TEXTO, anchor="ra")
        dr.text((460, y), res, font=fonte(16, True),
                fill=VERMELHO if negativo else AZUL, anchor="ra")
        dr.text((620, y), saldo, font=fonte(16, True),
                fill=VERMELHO if saldo.startswith("-") else TEXTO, anchor="ra")
        y += 48

    dr.rounded_rectangle([660, 100, 930, 500], 18, fill=VIDRO, outline=BORDA, width=2)
    dr.text((682, 118), "DRE SIMPLIFICADO", font=fonte(14, True), fill=AZUL)
    linhas = [("Receita bruta", "123.000"), ("Custos variáveis", "-51.200"),
              ("Margem", "71.800"), ("Custos fixos", "-68.700")]
    y = 158
    for nome, valor in linhas:
        dr.text((682, y), nome, font=fonte(15), fill=SUAVE)
        dr.text((908, y), valor, font=fonte(15, True), fill=TEXTO, anchor="ra")
        y += 44
    dr.line([(682, y), (908, y)], fill=BORDA, width=2)
    dr.text((682, y + 16), "Resultado", font=fonte(17, True), fill=TEXTO)
    dr.text((908, y + 10), "3.100", font=fonte(26, True), fill=AZUL, anchor="ra")
    dr.text((682, y + 58), "margem líquida 2,52%", font=fonte(14), fill=SUAVE)
    dr.rounded_rectangle([682, y + 96, 908, y + 150], 12,
                         fill=(60, 24, 28), outline=VERMELHO, width=2)
    dr.text((694, y + 106), "⚠ fev no vermelho:", font=fonte(13, True), fill=VERMELHO)
    dr.text((694, y + 126), "conserto do forno", font=fonte(13), fill=TEXTO)
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena(1.0).save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(i / 19) for i in range(20)] + [cena(1.0)] * 6
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=110, loop=0)
    print("assets gerados: print.png, demo.gif")


if __name__ == "__main__":
    main()
