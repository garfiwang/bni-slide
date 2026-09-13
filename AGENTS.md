# BNI 簡報與視覺專案（專案藍圖）

> 本檔為跨 Agent 通用的專案藍圖（AGENTS.md 開放標準）。任何 Agent 的每個 session 都應先讀本檔＋`handoff.md`。

## 專案簡介
本專案專注於 BNI 商業簡報（含 PPTX 投影片與 HTML 網頁版互動簡報）的自動化生成、版面排版、品牌視覺規範設計，以及「Richman 金融男神」角色 IP 視覺與提示詞管理。

## 關鍵時程
- 2026-09-13：專案初始化完成，建立三層級同步系統（本地 + GitHub + Obsidian）。

## 目標與路線圖
- [x] 建立 BNI 簡報生成腳本庫（支援 DNA 區域標竿、團隊介紹、前後對比等多種模組）
- [x] 建立 Richman 角色 IP 視覺規範與 Prompt 指南手冊
- [x] 建立 HTML 網頁版簡報展示版型
- [ ] 持續優化 BNI 簡報版型與自動化腳本
- [ ] 整合最新 BNI 演講內容與多媒體視覺素材

## 資料夾結構
```text
BNI 簡報ppt檔/
├── .gitignore                           # Git 忽略設定
├── AGENTS.md                            # 專案藍圖（跨 Agent 標準）
├── handoff.md                           # 交接檔（收發工記錄）
├── README.md                            # Richman 角色 IP 視覺手冊與提示詞指南
├── index.html                           # BNI 網頁版互動簡報
├── bnilogo.png                          # BNI 官方 Logo
├── generate_bni_pptx.py                 # BNI 團隊簡報生成腳本
├── generate_bni_ppt.py                  # BNI 基礎簡報生成腳本
├── generate_bni_dna_ppt.py              # BNI 標竿區域關鍵 DnA 簡報生成腳本
├── generate_single_slide_dna.py         # 單頁版 DnA 簡報生成腳本
├── generate_strict_user_text_ppt.py     # 嚴格內文版簡報生成腳本
├── richman.png ~ richman_s7.png         # Richman 角色各角度與場景插圖
├── BNI_Team_Presentation.pptx           # BNI 團隊簡報成品
├── 家族辦公室團隊介紹簡報.pptx              # 家族辦公室簡報成品
├── 軍師聯盟BOD簡報.pptx                   # BOD 簡報成品
└── venv/                                # Python 虛擬環境
```

## 同步層級（本專案初始化至第 3 層級）

| 層級 | 平台 | 位置 | 讀取時機 |
|------|------|------|---------|
| L1 | 本地 | `AGENTS.md`＋`handoff.md` | 每個 session |
| L2 | GitHub | [garfiwang/bni-slide](https://github.com/garfiwang/bni-slide) | 指定時 |
| L3 | Obsidian | `[Project] BNI簡報與視覺/專案工作流程.md` | 有需要時 |

## 工作約定與數據驗證鐵律
- 任何 Agent、任何電腦：**開工先讀 `handoff.md`，收工必更新 `handoff.md`**
- **數據計算與權威驗證鐵律（強制遵守）**：
  1. **嚴禁使用任何靜態預估值、擬合數值或硬編碼估算**！
  2. 所有數值、指標、淨值、配息率、單位數、資產總值與 ROI 必須**基於官方權威資料來源公布之真實數據進行動態精確計算**。
  3. 跨頁面、跨卡片、跨組件的數據必須保持 100% 絕對數學加總對齊。
- 修改共用檔案前先讀最新內容，避免覆蓋其他 Agent 的變更
- 所有回應與文件使用繁體中文
- 修改前先確認計畫，優先保留原有資料結構
