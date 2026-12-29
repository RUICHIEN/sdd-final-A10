"""AI 呼叫層：建立指令、呼叫 Groq，以及提供假 AI。"""
import os
from config import MODEL, SUGGESTION_COUNT

def build_prompt(text, tone):
    return (
        f"請用{tone}的語氣改寫以下自傳或申請動機，使文字更通順。"
        f"請提供 {SUGGESTION_COUNT} 條修改建議。不要捏造原文沒有的經歷。\n"
        "回覆格式：先寫「改寫：」再接改寫後的全文，可以分段。"
        "全文寫完後，每一行以「建議：」開頭寫一條建議。\n"
        f"原文：\n{text}"
    )

def make_groq_ask():
    def ask(text, tone):
        from dotenv import load_dotenv
        from groq import Groq
        load_dotenv()
        key = os.getenv("GROQ_API_KEY")
        if not key or key == "paste-your-own-key-here":
            raise RuntimeError("找不到有效的 GROQ_API_KEY")
        response = Groq(api_key=key).chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": build_prompt(text, tone)}],
        )
        return response.choices[0].message.content or ""
    return ask

def make_fake_ask(reply):
    def ask(text, tone):
        return reply
    return ask
