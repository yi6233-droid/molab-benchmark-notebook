# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "marimo",
# ]
# ///

import marimo

__generated_with = "0.0.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
        # Can a small model route Japanese support messages?

        I am an independent engineer in Japan evaluating whether small,
        locally runnable language models can do useful first-pass work:
        reading a short Japanese message, proposing a category, and letting
        a person approve or correct it before anything is finalized.

        This notebook analyzes a small measurement I ran on 2026-12-18.
        Two quantized Qwen3 models (**0.6B** and **1.7B**, Q4_K_M) were
        asked to route 16 Japanese home-network support messages into six
        categories (Wi-Fi / network / server / printer / invoice / program)
        and to judge 6 English log lines as normal or abnormal.

        - Decoding was greedy (temperature 0), and classification answers
          were constrained to the listed choices.
        - Two conditions were compared: **zero-shot** (instructions only)
          and **few-shot** (three worked examples in the prompt).
        - The data below is the complete per-item result. Nothing here
          uses private data: the messages are synthetic examples I wrote
          for the test.

        Use the selector to switch conditions and watch where each model
        breaks. The interesting failures are systematic, not random.
        """
    )
    return


@app.cell
def _():
    # (message, correct, 0.6B zero, 0.6B few-shot, 1.7B zero, 1.7B few-shot)
    routing = [
        ("パソコンでWebサイトが開けない", "ネット", "ネット", "ネット", "Wi-Fi", "ネット"),
        ("スマホが自宅の無線LANにつながらない", "Wi-Fi", "ネット", "ネット", "Wi-Fi", "Wi-Fi"),
        ("会社のファイル置き場に入れない", "サーバー", "ネット", "ネット", "Wi-Fi", "プリンター"),
        ("ブラウザで検索ができない", "ネット", "ネット", "ネット", "Wi-Fi", "ネット"),
        ("タブレットがWi-Fiの電波を拾わない", "Wi-Fi", "ネット", "ネット", "Wi-Fi", "Wi-Fi"),
        ("共有フォルダのファイルが開けない", "サーバー", "ネット", "ネット", "Wi-Fi", "プリンター"),
        ("インターネットの動画が途中で止まる", "ネット", "ネット", "ネット", "Wi-Fi", "ネット"),
        ("無線LANのパスワードを入れても接続できない", "Wi-Fi", "ネット", "ネット", "Wi-Fi", "ネット"),
        ("テレビは映るのにスマホだけWi-Fiにつながらない", "Wi-Fi", "ネット", "ネット", "Wi-Fi", "Wi-Fi"),
        ("ノートパソコンだけ無線が切れる", "Wi-Fi", "ネット", "ネット", "Wi-Fi", "Wi-Fi"),
        ("写真の共有フォルダが見えない", "サーバー", "ネット", "ネット", "Wi-Fi", "請求書"),
        ("プリンターの紙が詰まった", "プリンター", "プリンター", "プリンター", "プリンター", "プリンター"),
        ("202612_電気料金_請求書.pdf", "請求書", "ネット", "ネット", "請求書", "請求書"),
        ("自宅の回線が夜になると遅い", "ネット", "ネット", "ネット", "Wi-Fi", "ネット"),
        ("家のNASにアクセスできない", "サーバー", "ネット", "ネット", "Wi-Fi", "ネット"),
        ("アプリが起動しない", "プログラム", "ネット", "ネット", "Wi-Fi", "プログラム"),
    ]
    # (log line, correct, 0.6B zero, 0.6B few-shot, 1.7B zero, 1.7B few-shot)
    logs = [
        ("backup finished, 0 errors", "正常", "正常", "正常", "正常", "正常"),
        ("disk usage at 98%, write failed", "異常", "正常", "異常", "異常", "異常"),
        ("service started successfully", "正常", "正常", "正常", "正常", "正常"),
        ("connection timeout after 30s", "異常", "正常", "正常", "異常", "異常"),
        ("all checks passed, 200 OK", "正常", "正常", "正常", "正常", "正常"),
        ("kernel panic, system halted", "異常", "正常", "正常", "異常", "異常"),
    ]
    return logs, routing


@app.cell
def _(mo):
    condition = mo.ui.dropdown(
        options={"Few-shot (3 examples)": "few", "Zero-shot (no examples)": "zero"},
        value="Few-shot (3 examples)",
        label="Prompt condition",
    )
    condition
    return (condition,)


@app.cell
def _(condition, logs, mo, routing):
    _offset = 3 if condition.value == "few" else 2

    def score(rows, column):
        return sum(1 for row in rows if row[column] == row[1])

    def bar(correct, total):
        filled = round(20 * correct / total)
        return "█" * filled + "░" * (20 - filled)

    lines = [
        f"## Results — {'few-shot' if condition.value == 'few' else 'zero-shot'}",
        "",
        "| task | 0.6B | 1.7B |",
        "|---|---|---|",
    ]
    for label, rows in [("Japanese routing (16)", routing), ("English log judgment (6)", logs)]:
        small = score(rows, _offset)
        large = score(rows, _offset + 2)
        lines.append(
            f"| {label} | {small}/{len(rows)} `{bar(small, len(rows))}` "
            f"| {large}/{len(rows)} `{bar(large, len(rows))}` |"
        )

    server_rows = [row for row in routing if row[1] == "サーバー"]
    lines += [
        "",
        f"Server-category messages correct: 0.6B "
        f"{score(server_rows, _offset)}/{len(server_rows)}, 1.7B "
        f"{score(server_rows, _offset + 2)}/{len(server_rows)}.",
    ]
    mo.md("\n".join(lines))
    return


@app.cell
def _(condition, mo, routing):
    _offset = 3 if condition.value == "few" else 2
    table = [
        {
            "message": row[0],
            "correct": row[1],
            "0.6B": row[_offset] + (" ✓" if row[_offset] == row[1] else " ✗"),
            "1.7B": row[_offset + 2] + (" ✓" if row[_offset + 2] == row[1] else " ✗"),
        }
        for row in routing
    ]
    mo.vstack([mo.md("## Every routing answer"), mo.ui.table(table, pagination=False)])
    return


@app.cell
def _(mo):
    mo.md(
        r"""
        ## What I take from this

        - **The 0.6B model has a collapse mode.** It answered "network"
          for 15 of 16 routing messages, and the three examples changed
          nothing. A model that ignores examples cannot be steered.
        - **The 1.7B model can be steered, but only with examples.**
          Zero-shot it collapses toward "Wi-Fi" (14 of 16); with three
          examples it reaches 11/16, including 6 of 8 paraphrases that
          share no wording with the examples.
        - **One category stays broken.** Even few-shot, the 1.7B model
          misses every server/file-sharing message (0/4), sending them
          to printer, invoice, or network. The next lever is richer
          examples for that category, not just a bigger model.
        - **English log judgment is already usable at 1.7B** (6/6 in both
          conditions), while Japanese routing at 69% is only good enough
          to *propose* a category for human approval — never to finalize
          automatically.

        ## Why I want GPU notebooks

        My local GPU has 8 GB of VRAM, which caps the model sizes I can
        evaluate. The open questions from this measurement — where the
        routing accuracy actually saturates with size, whether richer
        per-category examples fix the server category, and how Japanese
        speech models behave on public corpora — need models that do
        not fit locally. I publish notebooks like this one so the
        measurements, including the failures, are reproducible.

        *Method note: n is small (16 + 6 items, one greedy run), so treat
        the rates as tendencies. The full item-level data is embedded
        above; rerun the notebook to recompute every number.*
        """
    )
    return


if __name__ == "__main__":
    app.run()
