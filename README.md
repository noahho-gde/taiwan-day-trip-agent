# 台灣一日行程 Agent（Taiwan Day Trip Agent）

我是 Noah Ho，目標成為 Google Developer Experts（GDE）AI 專家。
定位：**用 Gemini + ADK 把 Agent 做上 production 的人**，不是只會接 API 的人。
這個 repo 是我的代表作：把「週六帶爸媽去宜蘭，不想走太多路，中午吃海鮮，下午四點前回台北」這種一句話，變成附理由、附來源、衝突講清楚的時間軸。

> ⚠️ 目前狀態（v2，mock 核心）：**尚未接真實 API**。地點資料是標明 `source=mock` 的泛稱假資料（宜蘭、基隆、淡水、台中），不是真實店家。核心邏輯（過濾、排序、預算、期限、防幻覺）已可跑、可測；接 Google Maps / Gemini 需要 API 金鑰，見「下一步」。

## 它解決什麼問題

LLM 直接排行程最常見的失敗：編造不存在的店、排進公休日、忽略無障礙與預算、時間對不起來還不講。這個專案的設計原則是反過來：

1. **沒有來源，不輸出** — 每個地點必須帶 `source`，每個推薦必須帶理由。
2. **淘汰要講原因** — 公休、低評分、無停車、含飲食禁忌、超預算，全部記錄，不默默消失。
3. **衝突攤開講** — 排不進期限、累計超預算，明說略過哪個、為什麼。
4. **查不到就說查不到** — 目的地沒有資料時回空行程加說明，不編造地點。
5. **條件是程式規則，不是 prompt 許願** — 雨天室內優先、預算上限、飲食禁忌由 planner 程式強制，模型之後只負責理解需求與解釋結果。

## 架構

```
使用者一句話
    │
    ▼
┌─────────┐   結構化需求    ┌──────────────┐
│ Router  │ ──────────────▶ │ TripRequest  │  天氣/預算/禁忌/無障礙/停車/期限
└─────────┘   (Gemini，未接) └──────┬───────┘
                                   │
              ┌────────────────────┼────────────────────┐
              ▼                    ▼                    ▼
        ┌───────────┐       ┌────────────┐       ┌───────────┐
        │  Weather  │       │   Places   │       │  Routes   │
        │ (未接)     │       │ mock→Maps  │       │ (未接)     │
        └───────────┘       └─────┬──────┘       └───────────┘
                                  ▼
                          ┌──────────────┐
                          │   Planner    │  過濾→排序→時間軸→衝突報告
                          │  (本 repo)   │
                          └──────┬───────┘
                                 ▼
                          ┌──────────────┐
                          │    Critic    │  eval 30 題自動檢查
                          │  (eval/)     │
                          └──────────────┘
```

目前實作的是 Planner + Critic 的確定性核心（純 Python 標準函式庫，零金鑰可跑）。ADK multi-agent 與 Maps MCP 是下一階段，介面已預留：`search_places(destination)` 回傳形狀不變，換成真實工具即可。

## 快速開始

```bash
# 宜蘭範例（帶爸媽：無障礙 + 海鮮午餐 + 四點回程）
python -m app.demo --accessible --lunch 海鮮

# 雨天基隆，室內限定
python -m app.demo --destination 基隆 --rain --indoor-only --return-by 19

# 台中預算 1000、不吃牛
python -m app.demo --destination 台中 --budget 1000 --no-beef

# 測試與 eval
python -m unittest discover
python -m eval.run_eval
```

參數：`--destination`（宜蘭/基隆/淡水/台中）、`--rain`、`--indoor-only`、`--budget`、`--accessible`、`--parking`、`--no-beef`、`--lunch`、`--start`、`--return-by`。

## 範例輸出（實測）

```
$ python -m app.demo --accessible --lunch 海鮮
== 宜蘭 一日行程（mock 資料，非真實地點） ==
10:00-11:30  mock-宜蘭室內博物館  [mock]
           理由：評分 4.6、當天有營業、室內、無障礙友善、有停車位、預估 200 元
11:50-13:20  mock-宜蘭溫泉會館  [mock]
           理由：評分 4.4、當天有營業、室內、無障礙友善、有停車位、預估 800 元
13:45-14:45  mock-礁溪海鮮餐廳  [mock]
           理由：評分 4.5、當天有營業、室內、無障礙友善、有停車位、預估 600 元、符合午餐偏好「海鮮」
15:00-15:45  mock-宜蘭牛肉麵店  [mock]
           理由：評分 4.6、當天有營業、室內、無障礙友善、預估 250 元
預估總花費：1850 元
-- 淘汰 --
  mock-宜蘭週六公休小吃：當天公休
  mock-宜蘭山路觀景台：不符合無障礙需求
  mock-宜蘭低評分紀念品店：評分 3.9 低於 4.3
  mock-宜蘭湖畔步道：不符合無障礙需求
```

## Eval 結果（實測，2026-12-26）

- 單元測試：**13 個全過**（`python -m unittest discover`）
- Eval：30 個繁中情境，**自動檢查 80/80 通過，案例 30/30 全過**
- 另有 **5 項 manual 檢查未計入通過率**：真實營業時間、坡道/電梯資訊、無資料目的地（花蓮、桃園）的真實驗證——這些要接真實資料後人工核對，不灌水。

Eval 檢查的是可自動驗證的條件：全室內、全無障礙、全停車、總價不超預算、無飲食禁忌、期限內結束、每點附來源與理由、淘汰原因存在。情境與檢查定義在 `eval/cases.json`，runner 在 `eval/run_eval.py`。

## 專案結構

```
app/
  schemas.py     資料合約：TripRequest / Place / TimelineItem / PlanResult
  planner.py     過濾、排序（雨天室內優先、午餐不被擠掉）、時間軸、衝突
  tools_mock.py  mock 地點（4 目的地，泛稱、source=mock）
  demo.py        CLI
eval/
  cases.json     30 題情境 + 檢查
  run_eval.py    自動檢查 runner
tests/
  test_planner.py  13 個測試
docs/            架構與 MVP 規格
```

## 狀態與下一步

已完成（v2 mock 核心）：
- 條件過濾：天氣（雨天室內優先/室內限定）、預算（單點+累計）、飲食禁忌、停車、無障礙、步行上限、公休、評分門檻
- mock 資料 4 目的地；CLI demo；eval 30 題自動化；測試 13 個

下一步（需要金鑰，未做不假裝）：
1. 接 Google Places / Routes（Maps MCP）：`search_places` 換真實工具，`source` 改真實來源標記；需 Maps API 金鑰（只放環境變數）。
2. 接 Gemini：自然語言 → `TripRequest` 結構化解析（Structured Output）；需 Gemini API 金鑰。
3. ADK multi-agent：Router / Weather / Places / Routes / Planner / Critic 分工與權限邊界。
4. 部署 Cloud Run + tracing + 成本量測；eval 擴到真實資料情境。

## 防幻覺設計（本專案的核心主張）

Agent 的價值不在生成行程的文筆，在**每個推薦都查得到、每個淘汰都講得出、查不到就承認**。模型可以負責理解與表達，但條件過濾、預算與期限由程式強制執行——這是我在每日學習紀錄裡反覆寫的權限邊界：查資料可自動，有副作用的動作先讓人確認。
