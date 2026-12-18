# ARA 1610 · Banco de Óptica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Un riel, una lente, una imagen honesta.

## Qué hace

Resuelve la ecuación de la lente delgada, el aumento, la refracción de Snell, el ángulo crítico y la potencia en dioptrías. Aproximaciones de lente delgada y paraxial; se ignoran lentes gruesas y aberraciones.

Interface: optical rail bench · accent `#4ade80` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (determinista, sin conexión)

Input: `focal_mm=100`, `object_mm=300`, `n1=1`, `n2=1.5`, `angle_deg=30`

| | |
|---|---|
| Distancia de la imagen (mm) | 150 |
| Aumento (×, negativo = invertida) | -0.5 |
| Ángulo refractado (°) | 19.4712 |
| Ángulo crítico n2→n1 (°) | 41.8103 |
| Potencia de la lente (dioptrías) | 10 |

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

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

## Pruebas

`make check` ejecuta la suite completa (incluidas comprobaciones trilingües), regenera el gráfico y lo compara, y ejecuta la demo y el comando principal con el ejemplo.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:16100`, sin red externa, sin CDN, sin telemetría, cero dependencias (solo biblioteca estándar).

## Límites honestos

Simulador educativo con las simplificaciones declaradas en la interfaz. No sustituye a un docente, un manual de laboratorio ni el juicio profesional. Aproximaciones de lente delgada y paraxial; se ignoran lentes gruesas y aberraciones.

## Licencia

MIT © 2026 allyxzs
