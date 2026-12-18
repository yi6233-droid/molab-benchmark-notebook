# Can a small model route Japanese support messages? (marimo notebook)

A reproducible [marimo](https://marimo.io) notebook analyzing a measurement
run on 2026-12-18: two quantized Qwen3 models (0.6B and 1.7B, Q4_K_M) were
asked to route 16 Japanese home-network support messages into six categories
and to judge 6 English log lines as normal or abnormal, under zero-shot and
few-shot conditions.

- Models: public open weights (Apache-2.0), run locally
- Data: self-written example sentences and log lines — no private data
- Purpose: evaluating small open models for local automation on low-power
  hardware (Raspberry Pi class, 8 GB VRAM PCs). The next step is repeating
  the same benchmark with 7B–32B models, which need more VRAM than a local
  8 GB GPU provides.

## Run it

In molab: open this repository's notebook
`japanese_small_model_routing.py`, or locally:

```bash
pip install marimo
marimo edit japanese_small_model_routing.py
```
