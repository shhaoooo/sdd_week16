"""Gradio 啟動入口。執行 python app.py --demo 可使用離線替身。"""
import argparse

import gradio as gr

from ai_service import ask_groq, fake_ai
from config import MAX_CHARS, MIN_CHARS, TONES
from service import count_chars, rewrite

EXAMPLE = (
    "我目前就讀資訊管理學系，我覺得我在專題裡學到很多。"
    "小組一開始常常重複做一樣的事，後來我整理了分工表，"
    "也和同學一起用 GitHub 追蹤進度。我希望在研究所繼續學習軟體開發。"
)
CSS = """
.gradio-container {width:100% !important; max-width:1060px !important; margin:auto}
#heading {padding:24px 26px; background:#163e39; border-radius:18px}
#heading h1 {color:#fffcf2; font-size:27px; margin:5px 0 8px}
#heading p {color:#c9ece1; margin:0; font-size:14px}
#run {background:#13634f; border:none; color:white}
#counter {text-align:right}
footer {display:none !important}
"""


def create_app(demo=False):
    ai = fake_ai if demo else ask_groq
    mode = "離線示範 · 使用假的 AI，僅做詞句替換" if demo else "Groq · 原文會送往 AI 服務，請先移除敏感個資"

    def submit(text, tone):
        return rewrite(text, tone, ai)

    def counter(text):
        return f"{count_chars(text or '')} / {MAX_CHARS} 字（不計空白與換行）"

    with gr.Blocks(title="拾句｜AI 自傳修飾小幫手", css=CSS, analytics_enabled=False,
                   theme=gr.themes.Soft(primary_hue="emerald", font=["system-ui", "sans-serif"])) as page:
        gr.Markdown(f"貼上 {MIN_CHARS}–{MAX_CHARS} 字的自傳或申請動機，選擇語氣，再按「開始改寫」。")
        gr.HTML(f"<p>拾句　/　個人寫作室</p><h1>AI 自傳修飾小幫手</h1><p>{mode}</p>", elem_id="heading")
        with gr.Row():
            with gr.Column():
                source = gr.Textbox(label="原文", lines=10, placeholder="從一段具體的經歷開始……")
                count = gr.Markdown(counter(""), elem_id="counter")
                style = gr.Dropdown(choices=TONES, value=TONES[0], label="語氣", filterable=False)
                with gr.Row():
                    example = gr.Button("載入範例")
                    clear = gr.Button("清除")
                run = gr.Button("開始改寫", variant="primary", elem_id="run")
            with gr.Column():
                status = gr.Textbox(label="改寫狀態", interactive=False, placeholder="等待送出")
                result = gr.Textbox(label="改寫結果", lines=8, interactive=False, show_copy_button=True)
                advice = gr.Textbox(label="修改建議", lines=4, interactive=False)
        source.change(counter, source, count, queue=False, show_progress="hidden")
        example.click(lambda: (EXAMPLE, "", "", ""), outputs=[source, status, result, advice])
        clear.click(lambda: ("", TONES[0], "", "", ""), outputs=[source, style, status, result, advice])
        run.click(submit, [source, style], [status, result, advice])
    return page


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true", help="使用離線替身")
    create_app(parser.parse_args().demo).launch(share=False, inbrowser=True)
