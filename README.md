# AI 自傳修飾小幫手

使用 Gradio 與 Groq，協助改寫自傳及申請動機，並提供修改建議。

## 執行方式

1. `python -m pip install -r requirements.txt`
2. 複製 `.env.example` 為 `.env`，填入自己的 Groq API Key，不可提交到 GitHub。
3. 執行 `python app.py`。無 API Key 時可執行 `python app.py --fake`。

## 組員

| 成員編號 | 姓名 | 學號 | GitHub 帳號 |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |

## 系統架構

- `config.py`：設定層，放置語氣清單、字數上下限、建議條數與模型名稱。
- `ai_client.py`：AI 呼叫層，負責讀取 API key、組出給 AI 的指令、呼叫 Groq，並提供假的 AI 供測試使用。
- `service.py`：應用邏輯層，負責輸入檢查與錯誤訊息、字數計算，以及解析 AI 回覆成改寫結果與建議。
- `app.py`：介面層，負責 Gradio 網頁畫面與互動事件。
