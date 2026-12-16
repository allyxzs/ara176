"""Servidor local do ARA 176 (só 127.0.0.1:1760)."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analisar, lancamentos_demo, resultado_demo
from .web import PAGINA

PORTA = 1760


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silêncio no terminal
        pass

    def _json(self, status: int, valor) -> None:
        corpo = json.dumps(valor, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):  # noqa: N802 (nome da biblioteca padrão)
        if self.path == "/":
            corpo = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara176", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, resultado_demo())
        elif self.path == "/api/demo-lancamentos":
            self._json(200, {"saldo_inicial": 5000,
                             "lancamentos": lancamentos_demo()})
        else:
            self._json(404, {"erro": "não encontrado"})

    def do_POST(self):  # noqa: N802
        if self.path != "/api/analisar":
            self._json(404, {"erro": "não encontrado"})
            return
        tamanho = int(self.headers.get("Content-Length", 0))
        try:
            dados = json.loads(self.rfile.read(tamanho) or b"{}")
            resultado = analisar(dados.get("lancamentos", []),
                                 float(dados.get("saldo_inicial", 0)))
        except (ValueError, TypeError) as erro:
            corpo = str(erro).encode("utf-8")
            self.send_response(400)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
            return
        self._json(200, resultado)


def criar_servidor(porta: int = PORTA) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta: int = PORTA) -> None:
    servidor = criar_servidor(porta)
    print(f"ARA 176 em http://127.0.0.1:{porta} (só nesta máquina)")
    servidor.serve_forever()
