"""Página do ARA 176: escuro azul-cinza denso, vidro, neon azul,
fluxo de caixa mensal em tabela densa como herói."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 176 — Contabilidade Básica</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#e8f1ff;
background:radial-gradient(900px 500px at 90% -10%,#123a66 0,transparent 60%),
linear-gradient(160deg,#0b1220,#0a0f18);min-height:100vh;font-size:14px}
header{display:flex;align-items:center;gap:14px;padding:18px 26px;flex-wrap:wrap}
.logo{width:44px;height:44px;border-radius:10px;background:linear-gradient(135deg,#0ea5e9,#2563eb);
display:grid;place-items:center;font-weight:900;font-size:17px;box-shadow:0 0 26px #0ea5e966}
h1{font-size:24px;margin:0}h1 small{display:block;font-size:13px;color:#93b4d8;font-weight:500}
nav{margin-left:auto;display:flex;gap:8px}
nav span{padding:7px 15px;border-radius:999px;border:1px solid #ffffff22;background:#ffffff0d;backdrop-filter:blur(8px);font-size:13px}
nav span.ativo{background:#0ea5e9;color:#04121f;font-weight:700;border-color:#0ea5e9}
main{padding:4px 26px 30px;display:grid;grid-template-columns:1fr 340px;gap:16px}
@media(max-width:900px){main{grid-template-columns:1fr}}
.col{background:#ffffff0a;border:1px solid #ffffff1c;border-radius:18px;padding:18px;backdrop-filter:blur(12px)}
.col h2{margin:0 0 4px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#38bdf8}
.col p.sub{margin:0 0 12px;color:#93b4d8;font-size:13px}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{padding:8px 10px;text-align:right;border-bottom:1px solid #ffffff14}
th:first-child,td:first-child{text-align:left}
th{color:#93b4d8;font-size:11px;text-transform:uppercase;letter-spacing:.08em}
.neg{color:#f87171;font-weight:700}.pos{color:#38bdf8;font-weight:700}
.barra{height:8px;border-radius:99px;background:#ffffff14;overflow:hidden;min-width:90px}
.barra i{display:block;height:100%;background:linear-gradient(90deg,#2563eb,#38bdf8)}
.dre div{display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px dashed #ffffff1c}
.dre .total{font-size:19px;font-weight:900;color:#38bdf8;border-bottom:0}
label{display:block;font-size:12px;color:#93b4d8;margin:10px 0 4px}
input,select{width:100%;background:#00000055;border:1px solid #ffffff24;border-radius:10px;color:#e8f1ff;padding:9px 11px;font:inherit}
input:focus,select:focus{outline:2px solid #0ea5e9;border-color:transparent}
.grade{display:grid;grid-template-columns:1fr 1fr;gap:10px}
button{margin-top:14px;width:100%;padding:12px;border:0;border-radius:12px;font:inherit;font-weight:800;
background:linear-gradient(90deg,#0ea5e9,#2563eb);color:#fff;cursor:pointer;box-shadow:0 6px 22px #0ea5e955}
button.secundario{background:#ffffff14;box-shadow:none;border:1px solid #ffffff2a}
.alerta{background:#f871711c;border:1px solid #f8717166;border-radius:12px;padding:9px 13px;margin-top:10px}
.gloss{color:#b9d2ee;font-size:13px}.gloss b{color:#e8f1ff}
footer{padding:0 26px 24px;color:#5f7ea6;font-size:13px}
</style></head><body>
<header><div class="logo">176</div>
<h1>Contabilidade Básica<small>receitas, custos e fluxo de caixa explicados — tudo nesta máquina</small></h1>
<nav><span class="ativo">Fluxo de caixa</span><span>DRE</span><span>Glossário</span></nav></header>
<main>
<section class="col"><h2>Fluxo de caixa mensal</h2>
<p class="sub">O entra-e-sai mês a mês e o saldo acumulado (começando da reserva inicial).</p>
<table><thead><tr><th>Mês</th><th>Receitas</th><th>Custos</th><th>Resultado</th><th>Saldo acumulado</th><th></th></tr></thead>
<tbody id="meses"></tbody></table>
<div id="alertas"></div>
<h2 style="margin-top:20px">Lançar receita ou custo</h2>
<div class="grade">
<div><label>Mês (AAAA-MM)</label><input id="mes" value="2026-07"></div>
<div><label>Tipo</label><select id="tipo"><option value="receita">receita</option><option value="custo">custo</option></select></div>
<div><label>Categoria</label><input id="categoria" value="vendas no balcão"></div>
<div><label>Valor (R$)</label><input id="valor" type="number" value="25000"></div>
<div><label>Natureza (custo)</label><select id="natureza"><option value="variavel">variável</option><option value="fixo">fixo</option></select></div>
<div><label>Saldo inicial (R$)</label><input id="saldo" type="number" value="5000"></div>
</div>
<button id="adicionar">Adicionar lançamento e recalcular</button>
<button class="secundario" id="reiniciar">Voltar à padaria da demonstração</button>
</section>
<aside class="col"><h2>DRE simplificado</h2><p class="sub">O resultado do período inteiro, linha a linha.</p>
<div class="dre" id="dre"></div>
<h2 style="margin-top:20px">Maiores custos</h2><div id="top"></div>
<h2 style="margin-top:20px">Glossário rápido</h2><div class="gloss" id="glossario"></div>
</aside>
</main>
<footer>ARA 176 · local e privado em 127.0.0.1:1760 · conteúdo educacional: não substitui um contador nem é aconselhamento contábil.</footer>
<script>
const $=id=>document.getElementById(id);
const reais=v=>v.toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
let lancamentos=[];
async function carregarDemo(){
  const r=await fetch('/api/demo-lancamentos');const d=await r.json();
  lancamentos=d.lancamentos;$('saldo').value=d.saldo_inicial;recalcular();
}
async function recalcular(){
  const r=await fetch('/api/analisar',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({lancamentos,saldo_inicial:parseFloat($('saldo').value)||0})});
  if(!r.ok){$('alertas').innerHTML='<div class="alerta">'+await r.text()+'</div>';return;}
  const d=await r.json();
  const maxSaldo=Math.max(...d.meses.map(m=>Math.abs(m.saldo_acumulado)),1);
  $('meses').innerHTML=d.meses.map(m=>'<tr><td>'+m.mes+'</td><td>'+reais(m.receitas)+'</td><td>'+reais(m.custos)+
    '</td><td class="'+(m.resultado<0?'neg':'pos')+'">'+reais(m.resultado)+'</td><td>'+reais(m.saldo_acumulado)+
    '</td><td><div class="barra"><i style="width:'+Math.abs(m.saldo_acumulado)/maxSaldo*100+'%"></i></div></td></tr>').join('');
  const dre=d.dre;
  $('dre').innerHTML=[['Receita bruta',dre.receita_bruta],['(−) Custos variáveis',-dre.custos_variaveis],
    ['Margem de contribuição',dre.margem_contribuicao],['(−) Custos fixos',-dre.custos_fixos]]
    .map(([n,v])=>'<div><span>'+n+'</span><b>'+reais(v)+'</b></div>').join('')+
    '<div class="total"><span>Resultado ('+dre.margem_liquida_pct.toFixed(1)+'%)</span><span>'+reais(dre.resultado)+'</span></div>';
  $('top').innerHTML=d.top_custos.map(c=>'<div class="gloss"><b>'+c.categoria+'</b> — '+reais(c.valor)+
    ' ('+c.pct_dos_custos.toFixed(0)+'% dos custos)</div>').join('');
  $('glossario').innerHTML=Object.entries(d.glossario).map(([n,v])=>'<p><b>'+n+':</b> '+v+'</p>').join('');
  $('alertas').innerHTML=d.alertas.map(a=>'<div class="alerta">⚠ '+a+'</div>').join('');
}
$('adicionar').addEventListener('click',()=>{
  lancamentos.push({mes:$('mes').value,tipo:$('tipo').value,categoria:$('categoria').value,
    valor:parseFloat($('valor').value)||0,natureza:$('natureza').value});
  recalcular();
});
$('reiniciar').addEventListener('click',carregarDemo);
carregarDemo();
</script></body></html>
"""
