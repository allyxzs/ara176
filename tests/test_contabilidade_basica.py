import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from contabilidade_basica.core import analisar, formata_reais, resultado_demo
from contabilidade_basica.grafico import grafico_svg
from contabilidade_basica.server import criar_servidor


class TestNucleo(unittest.TestCase):
    def test_demo_deterministica_e_conferida(self):
        a, b = resultado_demo(), resultado_demo()
        self.assertEqual(a, b)
        self.assertEqual(len(a["meses"]), 6)
        self.assertEqual(a["dre"]["receita_bruta"], 123000)
        self.assertEqual(a["dre"]["custos_variaveis"], 51200)
        self.assertEqual(a["dre"]["custos_fixos"], 68700)
        self.assertEqual(a["dre"]["resultado"], 3100)
        self.assertEqual(a["saldo_final"], 8100)
        self.assertEqual(a["melhor_mes"], "2026-06")
        self.assertEqual(a["pior_mes"], "2026-02")

    def test_alertas_da_demo(self):
        alertas = resultado_demo()["alertas"]
        self.assertTrue(any("vermelho" in a for a in alertas))
        self.assertTrue(any("saldo acumulado" in a for a in alertas))

    def test_fluxo_simples(self):
        r = analisar([
            {"mes": "2026-01", "tipo": "receita", "categoria": "vendas", "valor": 1000},
            {"mes": "2026-01", "tipo": "custo", "categoria": "aluguel",
             "valor": 400, "natureza": "fixo"},
        ], saldo_inicial=100)
        self.assertEqual(r["meses"][0]["resultado"], 600)
        self.assertEqual(r["saldo_final"], 700)
        self.assertEqual(r["dre"]["margem_liquida_pct"], 60)

    def test_erros(self):
        with self.assertRaises(ValueError):
            analisar([])
        with self.assertRaises(ValueError):
            analisar([{"mes": "jan", "tipo": "receita", "categoria": "x", "valor": 1}])
        with self.assertRaises(ValueError):
            analisar([{"mes": "2026-01", "tipo": "outro", "categoria": "x", "valor": 1}])
        with self.assertRaises(ValueError):
            analisar([{"mes": "2026-01", "tipo": "receita", "categoria": "x", "valor": 0}])

    def test_formata_reais(self):
        self.assertEqual(formata_reais(1234.5), "R$ 1.234,50")
        self.assertEqual(formata_reais(-99.9), "-R$ 99,90")

    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Fluxo de caixa", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_pagina(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo),
                         {"ok": True, "agente": "ara176", "porta": 1760})
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["dre"]["resultado"], 3100)
        _, corpo = self._get("/")
        self.assertIn("Contabilidade Básica", corpo)

    def test_post_analisar(self):
        dados = json.dumps({"saldo_inicial": 0, "lancamentos": [
            {"mes": "2026-03", "tipo": "receita", "categoria": "vendas", "valor": 500},
        ]}).encode("utf-8")
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar", data=dados,
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(pedido) as r:
            self.assertEqual(json.loads(r.read())["saldo_final"], 500)


if __name__ == "__main__":
    unittest.main()
