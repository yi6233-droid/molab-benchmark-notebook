# Small-model Japanese routing benchmark (marimo notebook)

A reproducible [marimo](https://marimo.io) notebook that benchmarks how well
a small open LLM (Qwen/Qwen3-0.6B, CPU only) routes short Japanese messages
into four categories （ネット / Wi-Fi / サーバー / 請求書）.

- Model: public open weights (Apache-2.0)
- Data: 8 example sentences written for this notebook — no private data
- Purpose: baseline for evaluating small open models for local automation on
  low-power hardware (Raspberry Pi class, 8 GB VRAM PCs). The next step is
  repeating the same benchmark with 7B–32B models, which need more VRAM than
  a local 8 GB GPU provides.

## Run it

In molab: open this repository's notebook
`qwen3-japanese-routing-benchmark.py`, or locally:

```bash
pip install marimo
marimo edit qwen3-japanese-routing-benchmark.py
```
