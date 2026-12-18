# ARA 1610 · Bancada de Óptica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Um trilho, uma lente, uma imagem honesta.

## O que faz

Resolve a equação da lente fina, ampliação, refração de Snell, ângulo crítico e potência em dioptrias. Aproximações de lente fina e paraxial; lentes espessas e aberrações são ignoradas.

Interface: optical rail bench · accent `#4ade80` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (determinística, offline)

Input: `focal_mm=100`, `object_mm=300`, `n1=1`, `n2=1.5`, `angle_deg=30`

| | |
|---|---|
| Distância da imagem (mm) | 150 |
| Ampliação (×, negativo = invertida) | -0.5 |
| Ângulo refratado (°) | 19.4712 |
| Ângulo crítico n2→n1 (°) | 41.8103 |
| Potência da lente (dioptrias) | 10 |

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1610 demo
./bin/ara1610 bench exemplo/entrada.json
./bin/ara1610 grafico assets/grafico.svg
./bin/ara1610 serve   # http://127.0.0.1:16100
./bin/ara1610 --version
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1610","porta":16100}`
- `GET /api/demo`
- `POST /api/bench` with a JSON body like `exemplo/entrada.json`

## Testes

`make check` roda a suíte completa (incluindo checagens trilíngues), regenera o gráfico e faz diff, e roda a demo e o comando principal no exemplo.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:16100`, sem rede externa, sem CDN, sem telemetria, zero dependências (só biblioteca padrão).

## Limites honestos

Simulador educacional com as simplificações declaradas na interface. Não substitui professor, roteiro de laboratório nem julgamento profissional. Aproximações de lente fina e paraxial; lentes espessas e aberrações são ignoradas.

## Licença

MIT © 2026 allyxzs
