"""介面層：Gradio 畫面與結果顯示。"""
import sys
import gradio as gr
from config import APP_TITLE, TONES
from ai_client import make_fake_ask, make_groq_ask
from service import rewrite

FAKE_REPLY = (
    "改寫：我重視學習與實作，期盼透過持續探索累積能力，"
    "並在團隊合作中提升溝通與解決問題的經驗。\n"
    "建議：補充具體的學習成果。\n"
    "建議：讓申請動機更加明確。\n"
    "建議：精簡重複的句子。"
)

def on_click(text, tone):
    ask = make_fake_ask(FAKE_REPLY) if "--fake" in sys.argv else make_groq_ask()
    result = rewrite(text, tone, ask)
    suggestions = "\n".join(f"{i}. {item}" for i, item in enumerate(result["suggestions"], 1))
    return result["message"], result["rewritten"], suggestions

with gr.Blocks(title=APP_TITLE) as demo:
    gr.Markdown(f"# {APP_TITLE}")
    gr.Markdown("請輸入 50–800 字的自傳或申請動機，選擇想要的語氣後，點擊開始改寫。")
    text = gr.Textbox(label="自傳或申請動機", lines=8)
    tone = gr.Dropdown(choices=TONES, value=TONES[0], label="語氣")
    button = gr.Button("開始改寫")
    message = gr.Textbox(label="處理結果", interactive=False)
    rewritten = gr.Textbox(label="改寫結果", lines=8, interactive=False)
    suggestions = gr.Textbox(label="修改建議", lines=5, interactive=False)
    button.click(on_click, inputs=[text, tone], outputs=[message, rewritten, suggestions])

if __name__ == "__main__":
    demo.launch()
