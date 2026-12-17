import marimo

__generated_with = "0.18.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(
        r"""
        # How well can a small open LLM route Japanese support messages on CPU?

        A small, fully reproducible benchmark that anyone can re-run in molab.

        - **Model:** Qwen/Qwen3-0.6B (public, Apache-2.0), run on CPU only
        - **Task:** route short Japanese messages into one of 4 categories
          （ネット / Wi-Fi / サーバー / 請求書）
        - **Data:** 8 example sentences written for this notebook (no private data)
        - **Why:** I evaluate small open models for local automation on
          low-power hardware (Raspberry Pi class, 8 GB VRAM PCs). Knowing what
          a 0.6B model can and cannot do on CPU is the baseline for that work.
          A 96 GB GPU would let me run the same benchmark on much larger
          Japanese models that do not fit in 8 GB of VRAM.
        """
    )
    return (mo,)


@app.cell
def _():
    import platform
    import sys

    import torch
    import transformers

    env_info = {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "torch": torch.__version__,
        "transformers": transformers.__version__,
        "threads": torch.get_num_threads(),
    }
    env_info
    return (env_info,)


@app.cell
def _():
    from transformers import AutoModelForCausalLM, AutoTokenizer

    MODEL_ID = "Qwen/Qwen3-0.6B"
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype="float32")
    model.eval()
    f"loaded {MODEL_ID}"
    return MODEL_ID, model, tokenizer


@app.cell
def _():
    # 8 self-written example sentences, 2 per category.
    examples = [
        ("家の回線が昨日から全然つながらない", "ネット"),
        ("プロバイダの請求が二重に来ている気がする", "請求書"),
        ("スマホだけWi-Fiにつながらない", "Wi-Fi"),
        ("共有フォルダのファイルが見えなくなった", "サーバー"),
        ("ルーターのランプが赤く点滅している", "ネット"),
        ("NASにアクセスできない", "サーバー"),
        ("電気料金_請求書.pdf を送ってください", "請求書"),
        ("会議室のWi-Fiがとても遅い", "Wi-Fi"),
    ]
    categories = ["ネット", "Wi-Fi", "サーバー", "請求書"]
    return categories, examples


@app.cell
def _(categories, examples, model, tokenizer, torch):
    import re
    import time

    def classify(text: str) -> str:
        prompt = (
            "次の文を分類してください。候補は "
            + "、".join(categories)
            + " の4つです。答えはカテゴリ名だけを書いてください。\n"
            + f"文: {text}\n答え:"
        )
        inputs = tokenizer(prompt, return_tensors="pt")
        start = time.perf_counter()
        with torch.no_grad():
            out = model.generate(
                **inputs, max_new_tokens=8, do_sample=False,
                pad_token_id=tokenizer.eos_token_id,
            )
        elapsed = time.perf_counter() - start
        answer = tokenizer.decode(
            out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True
        )
        for cat in categories:
            if cat in answer:
                return cat, elapsed
        return re.sub(r"\s+", "", answer)[:10] or "(空)", elapsed

    results = []
    for text, expected in examples:
        predicted, secs = classify(text)
        results.append(
            {
                "sentence": text,
                "expected": expected,
                "predicted": predicted,
                "correct": predicted == expected,
                "seconds": round(secs, 2),
            }
        )
    results
    return (results,)


@app.cell
def _(results):
    n = len(results)
    ok = sum(1 for r in results if r["correct"])
    avg = sum(r["seconds"] for r in results) / n
    summary = {
        "accuracy": f"{ok}/{n}",
        "avg_seconds_per_item_cpu": round(avg, 2),
    }
    summary
    return (summary,)


@app.cell
def _(mo):
    mo.md(
        r"""
        ## Notes

        - Small models are unreliable at Japanese paraphrase routing; in my
          local tests the "サーバー" category is the weakest. Treat the model
          as a drafting assistant whose output a human confirms, not as an
          automatic decider.
        - Everything in this notebook is public: the model is open-weight and
          the example sentences were written for this benchmark.
        - Next step (needs more VRAM than my local 8 GB): repeat the same
          benchmark with 7B–32B Japanese-capable models and compare.
        """
    )
    return


if __name__ == "__main__":
    app.run()
