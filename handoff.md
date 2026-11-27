# 交接檔（handoff.md）

> 任何 Agent、任何電腦接手前**必讀**；收工時**必更新**。本檔只放交接必需的精簡資訊，詳細脈絡放 Obsidian（若有 L3）。

## ⏯️ 目前做到哪
**2026-11-27 新增兩份互動式 HTML 使用說明手冊簡報並發布至 GitHub Pages**：
1. **BNI 會員專屬版**：`bni-referral-matrix/index.html`（網址：`https://garfiwang.github.io/bni-slide/bni-referral-matrix/`）
   - 依據《BNI 品牌使用指南 2020》六色規範與 `scripts/super_graphic.py` 官方超級圖形 SVG 製作。
   - 以使用說明手冊方式呈現「BNI 引薦野心矩陣（70-20-10）」，內建保險／家族辦公室／財管標竿範例、一鍵複製 Prompt、簡報翻頁／全文手冊模式切換。
2. **一般商業通用版**：`business-referral-matrix/index.html`（網址：`https://garfiwang.github.io/bni-slide/business-referral-matrix/`）
   - 專為非 BNI 讀者（業務代表、中小企業老闆、創業者）設計，完全去除 BNI 專有術語與品牌標記，改採商學院策略手冊排版與一般商業口碑引薦語言，同樣支援一鍵複製 Prompt 與雙閱讀模式。

**2026-11-15 全面升級：BNI 官方品牌視覺規範 2020 版正式就位，舊紀錄全數清空**：
1. **全面廢除過去舊紀錄**：過去所有非官方紀錄、自訂色票（如 `#d12031`、金色 `#b67b12`、炭灰深藍 `#1a2530` 等）與舊技能（`make-bni-slide`）已徹底刪除廢止。
2. **導入最新官方外掛**：已解壓並安裝使用者提供之最新權威外掛 `bni-brand-visual`（依據《BNI 品牌使用指南 2020》繁體中文版）。
3. **完成三層級與全域配置**：
   - 全域外掛目錄：`/Users/garfiwang/.gemini/config/plugins/bni-brand-visual/`（含完整 `plugin.json`、`README.md`、各 reference 與 script）。
   - 全域技能目錄：`/Users/garfiwang/.gemini/config/skills/` 已掛載 `bni-visual-core`、`bni-large-format`、`bni-member-collateral`，徹底移除舊 `make-bni-slide`。
   - 專案腳本庫：建立 `scripts/super_graphic.py`，支援依 1.75:1 精確幾何自動輸出超級圖形 SVG。
   - 專案藍圖：`AGENTS.md` 已全面更新為以 2020 規範為唯一權威基準。
   - 網頁版簡報：`index.html` 已將色票與邊框全面校準至 BNI 紅 `#C8102E`、花崗岩灰 `#63666A`、標準淺灰 `#F5F7F7`。

## 🚦 目前狀態
- **單一視覺基準**：《BNI 品牌使用指南 2020》（繁體中文版）。
- **官方六色**：
  - BNI 紅：`#C8102E`（唯一主色、商標、超級圖形紅三角）
  - 標準灰色：`#C8C9C7`（超級圖形灰楔形、次要底色）
  - 花崗岩灰：`#63666A`（分會名稱、內文文字、輔助元素）
  - 標準淺灰色：`#F5F7F7`（卡片底色、表格底色）
  - 正白色：`#FFFFFF`（主底色、反白商標）
  - 電源黑：`#000000`（黑白印刷之商標）
  - **嚴格禁用第四色**。
- **商標規範**：單一造型、三種顏色（紅、反白、黑）、安全區域 $a = 0.155 W$ 四周淨空、分會名稱花崗岩灰置於安全區外並左右對齊。
- **超級圖形**：永遠由左下往右上，主要（45度紅三角 + 17.5度灰楔形）、次要（45度等腰直角三角）。
- **字型規範**：Helvetica Neue / Arial ＋ Noto Sans TC（思源黑體）。

## ➡️ 下一步
1. 後續所有簡報、大尺寸輸出（背板、橫幅、易拉展）或會員社群物料製作，一律嚴格遵循 `bni-visual-core`、`bni-large-format`、`bni-member-collateral` 規範。
2. 既有生成腳本若有需重新生成簡報者，可依照 2020 色系與版型逐一輸出。

## ⚠️ 注意事項
- 嚴禁使用 AI 直接生成包含 BNI 商標的圖片（會生出假商標），一律採「無商標底圖 ＋ 疊加官方向量商標」流程。
- 商標安全區域 $a$ 內嚴禁壓上任何文字、人臉或裝飾線條。

## 🕐 最後更新
- 時間：2026-11-27 22:32
- 更新者：Antigravity @ Mac
- 更新內容：
  1. 結合《哈佛商業評論》創新野心矩陣（70-20-10）與 BNI 引薦系統，設計「BNI 會員專屬版」與「一般商業通用版」兩套互動引導 Prompt。
  2. 新增兩份獨立互動式 HTML 使用說明手冊簡報：`bni-referral-matrix/index.html` 與 `business-referral-matrix/index.html`（支援手機滑動翻頁、全文手冊模式與一鍵複製 Prompt）。
  3. 推送至 GitHub `main` 分支並發布至兩個獨立 GitHub Pages 網址。
- Git push：✅ 已推
