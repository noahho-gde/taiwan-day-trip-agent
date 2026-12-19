# Taiwan Day Trip Agent

大家好，我是 Noah Ho，目標是成為 Google Developer Experts（GDE）AI 專家。
定位：用 Gemini + ADK 把 Agent 做上 production 的人。

台灣一日行程 Agent：使用者說「週六帶爸媽去宜蘭，不想走太多路，中午吃海鮮，下午四點前回台北」，Agent 查天氣、搜地點、算路線、處理衝突，輸出地圖 + 時間軸，每個推薦附理由和來源。

## 架構
Router / Weather / Places / Routes / Planner / Critic（ADK multi-agent + Maps MCP）

## 90 天
1-30 MVP single agent+2 tools；31-60 multi-agent+MCP+memory；61-90 Cloud Run+eval 30-50題+tracing成本

## 狀態
骨架建立中，尚未實際呼叫 API 驗證。
