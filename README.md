# 拾句｜AI 自傳修飾小幫手

以 Gradio 建置的繁體中文寫作工具。輸入自傳或申請動機，選擇語氣，查看改寫全文和最多三條修改建議。系統不設資料庫，不寫入自傳檔案。

## 在 Windows 啟動

建議使用 Python 3.12。在本目錄開啟 PowerShell，依序執行。也可以雙擊 `demo.bat` 自動安裝並啟動示範。

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py --demo
~~~

程式會開啟本機網頁。如未自動開啟，請使用終端機列出的網址。試按「載入範例」和「開始改寫」。示範使用假的 AI，方便在沒有金鑰時檢查介面。按 Ctrl+C 關閉伺服器。macOS 或 Linux 請將上方的 Python 執行檔改用 `.venv/bin/python`。

## 啟用 Groq

1. 在本機將 `.env.example` 複製成 `.env`，已存在就直接編輯。用文字編輯器在等號後填入自己的金鑰並存檔。勿將真實金鑰填在範例檔、Git 指令、測試、截圖或公開頁面。
2. 執行 `git check-ignore .env` 應顯示 `.env`，執行 `git ls-files -- .env` 應無輸出。
3. 執行 `.\.venv\Scripts\python.exe app.py`，使用 Groq 的 `openai/gpt-oss-20b`。原文會送到 Groq，請使用不含敏感個資的文字。如果無法回應，先確認金鑰、連線與可用額度。

## 驗收方式

- 原文 50–800 字，包含上下限，忽略空白與換行。可先試空白，再按「載入範例」。
- 多段改寫保留換行，建議不足三條就照實顯示。字數超過原文 1.5 倍時，狀態欄會提醒確認篇幅。
- 按「清除」可重置表單。

## 系統架構

| 檔案 | 職責 |
| --- | --- |
| `config.py` | 設定語氣、模型、字數和建議上限 |
| `ai_service.py` | 讀取本機金鑰、組合提示、呼叫 Groq，提供離線替身 |
| `service.py` | 驗證輸入、計算字數、拆解改寫與建議、組合訊息 |
| `app.py` | Gradio 介面與事件綁定，選擇正式或示範模式 |
| `requirements.txt`、`demo.bat` | 相依套件與 Windows 示範啟動 |
| `.gitignore`、`.env.example`、`.gitattributes` | 排除敏感檔案、空白設定範本、換行格式 |

## 測試與持續整合

`tests/` 的 pytest 測試以假的 AI 執行，不需金鑰。執行 `.\.venv\Scripts\python.exe -m pytest -q`。工作流程 `.github/workflows/ci.yml` 在對 main 提出 PR 和更新 main 時執行測試並建立離線介面。將 `test` 設為 main 必須通過的狀態檢查。
