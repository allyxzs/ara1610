# ARA 1610 · Optics Bench

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> One rail, one lens, one honest image.

## What it does

Solves the thin-lens equation, magnification, Snell refraction, critical angle and lens power in diopters. Thin-lens and paraxial approximations; thick lenses and aberrations are ignored.

Interface: optical rail bench · accent `#4ade80` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (deterministic, offline)

Input: `focal_mm=100`, `object_mm=300`, `n1=1`, `n2=1.5`, `angle_deg=30`

| | |
|---|---|
| Image distance (mm) | 150 |
| Magnification (×, negative = inverted) | -0.5 |
| Refracted angle (°) | 19.4712 |
| Critical angle n2→n1 (°) | 41.8103 |
| Lens power (diopters) | 10 |

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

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

## Tests

`make check` runs the full test suite (including trilingual checks), regenerates the chart and diffs it, and runs the demo and the main command on the example.

## Privacy

Local and private: the server binds only to `127.0.0.1:16100`, no external network, no CDN, no telemetry, zero dependencies (standard library only).

## Honest limits

Educational simulator with the simplifications stated in the interface. It does not replace a teacher, laboratory manual or professional judgement. Thin-lens and paraxial approximations; thick lenses and aberrations are ignored.

## License

MIT © 2026 allyxzs
