.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara176 demo

grafico:
	./bin/ara176 grafico assets/grafico.svg

serve:
	./bin/ara176 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara176 grafico /tmp/ara176-grafico-check.svg
	diff assets/grafico.svg /tmp/ara176-grafico-check.svg
	./bin/ara176 demo > /dev/null
	./bin/ara176 analisar exemplo/lancamentos-exemplo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
