# MVP Week 1：先讓行程邏輯跑起來（不用 API 金鑰）

代表作已定案：台灣一日行程 Agent（2026-12-19 使用者確認，repo 已公開並同步各平台）。
這一步先做「不用金鑰也能驗證」的核心，之後把 mock 工具換成 Maps MCP / 天氣工具即可，
不用改 planner 邏輯。這正是 production 寫法：tool 介面固定，實作可換。

## 這週交付（已備好，待核准推上 GitHub）
- `app/schemas.py`：TripRequest / Place / TimelineItem 資料格式（對應 Day 4 Structured Output 的契約概念）
- `app/tools_mock.py`：mock 地點搜尋（模擬 Places 回傳：評分、營業、無障礙、來源）
- `app/planner.py`：依條件過濾地點、排時間軸、檢查「回程期限」衝突，衝突時自動縮短停留或換點並說明理由
- `eval/cases.json`：10 個 eval 案例種子（之後擴到 30–50 題）
- `tests/test_planner.py`：stdlib unittest，無外部相依

## 驗收標準
1. 每個推薦都有理由 + 來源欄位，沒有來源不輸出（防幻覺）
2. 公休 / 評分不足 / 不符合無障礙需求的地點會被過濾，並記錄淘汰原因
3. 時間排不下時，planner 明確回報衝突與調整方式，不硬塞
4. 全部測試通過才算完成；mock 階段不宣稱已接真實 API

## 下一步（需要你決定）
- A. 把這批推上 GitHub repo（公開可見）
- B. 先接真實工具：需要 Google Maps Platform 金鑰（Places / Routes）與 Gemini API 金鑰，
  一律用安全輸入 / 環境變數，不貼在聊天、不進 repo
