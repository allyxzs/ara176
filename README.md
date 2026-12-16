<p align="center">
  <img src="assets/demo.gif" width="820" alt="Tabela densa azul-cinza do ARA 176: os meses da padaria entram um a um, fevereiro em vermelho, com o DRE ao lado">
</p>

<p align="center">
  <img src="assets/logo.svg" width="96" alt="Barras azuis crescentes com linha de tendência, símbolo do ARA 176">
</p>

<h1 align="center">ARA 176 — Contabilidade Básica</h1>

<p align="center"><em>Receitas, custos e fluxo de caixa, explicados sem economês.</em></p>

<p align="center">
  <img src="assets/print.png" width="820" alt="Dashboard azul-cinza denso com tabela de fluxo de caixa mensal, DRE simplificado e alerta do mês no vermelho">
</p>

A **Contabilidade Básica** transforma lançamentos simples — mês,
receita ou custo, categoria, valor e natureza (fixo/variável) — em
**fluxo de caixa mensal** com saldo acumulado, **DRE simplificado**
(receita − custos variáveis = margem de contribuição − custos fixos =
resultado), maiores custos, alertas e um glossário em linguagem
simples. Tudo **na sua máquina**.

É o agente **176**, da família ARA **1xx de Fundamentos &
Aprendizado**: Python só com a biblioteca padrão, sem nuvem, sem
conta, sem telemetria.

## A demonstração

`./bin/ara176 demo` analisa a padaria fictícia de jan–jun/2026
([`exemplo/lancamentos-exemplo.json`](exemplo/lancamentos-exemplo.json),
saldo inicial de R$ 5.000) e imprime sempre os mesmos valores:

| Medida | Valor |
|---|---|
| Receita bruta (6 meses) | **R$ 123.000,00** |
| Custos variáveis | **R$ 51.200,00** (insumos + conserto do forno) |
| Margem de contribuição | **R$ 71.800,00** |
| Custos fixos | **R$ 68.700,00** |
| Resultado do período | **R$ 3.100,00** (margem líquida de 2,52%) |
| Saldo final | **R$ 8.100,00** — mas fevereiro ficou **−R$ 500,00** |

A lição da demo: mesmo lucrando no semestre, o caixa ficou negativo
em fevereiro. Lucro no papel não paga conta se o caixa estiver vazio.

<p align="center">
  <img src="assets/grafico.svg" width="820" alt="Gráfico gerado pelo próprio código com o resultado de cada mês, negativos em vermelho">
</p>

## Como rodar

Requer Python 3.12+.

```sh
./bin/ara176 demo
./bin/ara176 analisar exemplo/lancamentos-exemplo.json
./bin/ara176 grafico assets/grafico.svg
./bin/ara176 serve                             # http://127.0.0.1:1760
./bin/ara176 --version
make check                                     # testes + gráfico + demo
```

A página em `127.0.0.1:1760` mostra a tabela mensal, o DRE e o
glossário, e permite lançar novas receitas e custos para recalcular
na hora. Nada sai da sua máquina — o servidor escuta só em
`127.0.0.1`.

## API local

| Rota | O que faz |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara176","porta":1760}` |
| `GET /api/demo` | análise da padaria de demonstração em JSON |
| `POST /api/analisar` | analisa lançamentos (JSON como o do exemplo) |

## Testes

```sh
make test   # python3 -m unittest discover -s tests -v
```

Os testes cobrem a demo conferida, alertas, fluxo simples, erros de
entrada, formatação em reais, gráfico determinístico e o servidor
(health, demo, POST e página).

## Privacidade e ressalva

Local e privado: sem rede externa, sem CDN, sem telemetria, zero
dependências. **Conteúdo educacional**: o DRE aqui é simplificado
para aprender os conceitos — não substitui um contador, não é
aconselhamento contábil e não cobre impostos, folha detalhada nem
obrigações fiscais.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
