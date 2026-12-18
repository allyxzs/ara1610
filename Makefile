.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1610 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1610 demo
grafico:
	./bin/ara1610 grafico assets/grafico.svg
serve:
	./bin/ara1610 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1610 grafico /tmp/ara1610-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1610-grafico-check.svg
	./bin/ara1610 demo > /dev/null
	./bin/ara1610 bench exemplo/entrada.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
