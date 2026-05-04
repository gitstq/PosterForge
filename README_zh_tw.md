<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="版本" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="授權" />
  <img src="https://img.shields.io/badge/dependencies-Pillow_only-purple.svg" alt="依賴" />
</p>

<h1 align="center">🎨 PosterForge</h1>

<p align="center">
  <strong>輕量級 AI 驅動海報/卡片設計 CLI 引擎</strong><br/>
  模板系統 · 智慧配色 · 批次生成 · 多格式輸出
</p>

<p align="center">
  <a href="#-快速開始">快速開始</a> ·
  <a href="#-核心特性">核心特性</a> ·
  <a href="#-內建模板">內建模板</a> ·
  <a href="#-配色方案">配色方案</a> ·
  <a href="#-ai-整合">AI 整合</a>
</p>

<p align="center">
  <a href="README_zh.md">简体中文</a> ·
  <strong>繁體中文</strong> ·
  <a href="README.md">English</a>
</p>

---

## 🎉 專案介紹

**PosterForge** 是一款輕量級、零依賴的命令列工具，讓開發者能夠直接在終端中建立精美的海報、社群媒體卡片、活動公告等視覺內容。

靈感來自於日益增長的輕量化設計工具需求，PosterForge 打通了開發者與視覺內容創作之間的壁壘。無需 GUI，無需設計技能 —— 只需一個終端和你的創意。

### ✨ 差異化亮點

- 🚀 **純終端操作** — 所有操作在命令列中完成，無需瀏覽器或圖形介面
- 🪶 **零執行期依賴** — 僅需 Pillow 進行圖像生成，其餘全部為純 Python 實現
- 🎨 **10 套專業配色方案** — 內建色彩理論引擎，支援 6 種色彩和諧演算法
- 📐 **8 個內建模板** — 覆蓋 Instagram 貼文、限時動態、YouTube 縮圖、活動海報等場景
- 🔄 **批次生成** — CSV 資料驅動的批次海報建立，適用於行銷活動
- 🤖 **AI 整合** — 可選接入大型語言模型，自動生成文案和配色建議
- 📦 **多格式輸出** — 支援 PNG、JPEG、WebP 格式
- 🧩 **模板引擎** — 支援 YAML/JSON 模板，變數替換、條件渲染、運算式計算

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🎨 **模板引擎** | 基於 YAML/JSON 的模板系統，支援 `{{變數}}` 替換、條件渲染 |
| 🌈 **配色系統** | 10 套精選調色板 + 6 種色彩和諧演算法（互補色、三色組等） |
| 📐 **13 種尺寸預設** | Instagram、Twitter、YouTube、A4、名片等多種規格 |
| 🖼️ **豐富元素** | 文字、矩形、圓形、線條、圖片、二維碼，支援陰影和透明度 |
| 🔄 **批次模式** | CSV 資料驅動批次生成，支援自訂檔名模式 |
| 🤖 **AI 文案生成** | 透過 OpenAI/DeepSeek/Ollama 生成標題、正文和行動號召 |
| 🎭 **漸層背景** | 支援線性、對角線、徑向漸層 |
| 📊 **智慧排版** | 自動換行、對齊、行距、字型管理 |

---

## 🚀 快速開始

### 安裝

```bash
# 複製倉庫
git clone https://github.com/gitstq/PosterForge.git
cd PosterForge

# 安裝依賴
pip install Pillow

# （可選）安裝額外功能
pip install pyyaml    # YAML 模板支援
pip install openai    # AI 功能
pip install qrcode    # 二維碼元素
```

### 建立你的第一張海報

```bash
# 使用內建模板
python -m posterforge.cli create minimal_card \
  --headline "你好世界" \
  --subheadline "歡迎使用 PosterForge" \
  --body "在終端中建立精美視覺內容" \
  --cta "立即開始" \
  -o my_poster.png

# 使用漸層模板
python -m posterforge.cli create gradient_hero \
  --headline "AI 驅動設計" \
  --tagline "POSTERFORGE" \
  --subheadline "幾秒鐘內建立精美視覺內容" \
  --cta "瞭解更多" \
  -o hero.png

# 使用 JSON 變數檔案
python -m posterforge.cli create minimal_card \
  --variables examples/sample_data.json \
  -o poster.png
```

### 批次生成

```bash
# 從 CSV 資料批次生成海報
python -m posterforge.cli batch event_poster \
  examples/events.csv \
  --output-dir ./posters \
  --filename-pattern "{{headline}}.png"
```

---

## 📖 詳細使用指南

### 指令概覽

```bash
# 查看系統資訊
python -m posterforge.cli info

# 建立海報
python -m posterforge.cli create <模板> [選項]

# 批次生成
python -m posterforge.cli batch <模板> <資料.csv> [選項]

# 配色工具
python -m posterforge.cli palette --list
python -m posterforge.cli palette --generate "#FF6B6B" --scheme triadic
python -m posterforge.cli palette --blend "#FF0000" "#0000FF" --ratio 0.5

# AI 文案生成
python -m posterforge.cli ai --copy --topic "夏季促銷" --style bold --save copy.json

# 列出/匯出模板
python -m posterforge.cli templates
python -m posterforge.cli templates --export minimal_card -o my_template.json
```

### 模板變數

模板支援 `{{變數}}` 語法進行動態內容替換：

```json
{
  "headline": "2025 夏季技術大會",
  "subheadline": "匯聚 500+ 開發者",
  "body": "3 天精彩演講與工作坊",
  "cta": "立即報名"
}
```

### 位置與尺寸語法

| 語法 | 含義 | 範例 |
|------|------|------|
| `100px` | 像素值 | `"100px, 200px"` |
| `50%` | 畫布百分比 | `"50%, 50%"` |
| `center` | 畫布中心 | `"center, top"` |
| `left`/`right`/`top`/`bottom` | 邊緣對齊 | `"left, bottom"` |

### 顏色引用

```yaml
# 直接使用十六進位
color: "#FF6B6B"

# 調色板引用
color: "palette:sunset[0]"    # sunset 調色板的第一個顏色
bg_color: "palette:sunset:bg" # sunset 調色板的背景色

# 變數引用
color: "{{brand_color}}"
```

---

## 📐 內建模板

| 模板 | 尺寸 | 元素數 | 適用場景 |
|------|------|--------|----------|
| `minimal_card` | 1080×1080 | 8 | 簡約社群媒體卡片 |
| `gradient_hero` | 1280×720 | 8 | YouTube 縮圖、橫幅 |
| `event_poster` | 1080×1080 | 9 | 活動公告海報 |
| `quote_card` | 1080×1080 | 4 | 勵志語錄卡片 |
| `social_story` | 1080×1920 | 5 | Instagram/限時動態 |
| `product_showcase` | 1080×1080 | 5 | 產品展示卡片 |
| `announcement` | 1500×500 | 4 | Twitter 頭圖、公告 |
| `tech_banner` | 1920×1080 | 7 | 技術演示、程式碼主題 |

匯出模板進行自訂：
```bash
python -m posterforge.cli templates --export minimal_card -o custom.json
```

---

## 🌈 配色方案

### 內建調色板

```
🎨 sunset      — 暖色橙紅調
🌊 ocean       — 深藍海洋風
🌿 forest      — 自然綠色系
💜 lavender    — 紫色夢幻
⬜ minimal     — 簡約灰度
⚡ neon        — 霓虹夜光
🌸 pastel      — 柔和粉彩
🏢 corporate  — 商務藍調
🌾 warm        — 大地暖色
🤖 cyberpunk  — 賽博龐克
```

### 色彩和諧方案

```bash
# 從任意基色生成和諧配色
python -m posterforge.cli palette --generate "#FF6B6B" --scheme complementary
python -m posterforge.cli palette --generate "#FF6B6B" --scheme analogous
python -m posterforge.cli palette --generate "#FF6B6B" --scheme triadic
python -m posterforge.cli palette --generate "#FF6B6B" --scheme split_complementary
python -m posterforge.cli palette --generate "#FF6B6B" --scheme monochromatic
python -m posterforge.cli palette --generate "#FF6B6B" --scheme tetradic
```

---

## 🤖 AI 整合

PosterForge 可選接入大型語言模型，自動生成海報文案和配色建議。

```bash
# 生成完整海報文案
python -m posterforge.cli ai --copy \
  --topic "2025 夏季技術大會" \
  --style professional \
  --language zh \
  --save copy.json

# 生成標題選項
python -m posterforge.cli ai --headlines \
  --topic "產品發布" \
  --count 5

# 取得配色建議
python -m posterforge.cli ai --colors \
  --topic "海灘派對"

# 使用環境變數
export OPENAI_API_KEY="your-key"
python -m posterforge.cli ai --copy --topic "AI 工作坊"

# 自訂服務商（DeepSeek、Ollama 等）
python -m posterforge.cli ai --copy \
  --topic "設計峰會" \
  --provider openai \
  --base-url "https://api.deepseek.com/v1" \
  --api-key "your-key" \
  --model "deepseek-chat"
```

---

## 💡 設計思路與迭代規劃

### 設計理念

1. **開發者優先** — CLI 原生、可腳本化、CI/CD 友善
2. **最小依賴** — 核心功能僅需 Pillow 即可執行
3. **可擴展** — 模板引擎支援自訂元素和佈局
4. **實用性** — 真實場景尺寸和模板，覆蓋常見用例

### 迭代規劃

- [ ] SVG 格式輸出
- [ ] PDF 多頁匯出
- [ ] Web UI 模板預覽
- [ ] 模板社群共享
- [ ] 字型嵌入與自訂字型
- [ ] 動畫/GIF 社群故事輸出
- [ ] 外掛系統支援自訂元素渲染器

---

## 📦 專案結構

```
PosterForge/
├── src/posterforge/
│   ├── __init__.py          # 套件元資料
│   ├── cli.py               # CLI 入口
│   ├── colors.py            # 配色引擎與調色板
│   ├── template.py          # 模板解析與渲染
│   ├── renderer.py          # 圖像渲染引擎
│   ├── ai.py                # AI 文案生成
│   └── templates/
│       └── builtin.py       # 內建模板
├── tests/
│   ├── test_colors.py       # 配色模組測試
│   ├── test_template.py     # 模板引擎測試
│   └── test_renderer.py     # 渲染器測試
├── examples/
│   ├── events.csv           # CSV 範例資料
│   └── sample_data.json     # JSON 變數範例
├── pyproject.toml           # 專案配置
├── LICENSE                  # MIT 授權
└── README.md                # 說明文件
```

---

## 🤝 貢獻指南

歡迎貢獻！請遵循以下步驟：

1. 🍴 Fork 本倉庫
2. 🌿 建立功能分支：`git checkout -b feat/my-feature`
3. ✅ 為你的變更撰寫測試
4. 📝 使用規範提交資訊：`feat: 新增模板`
5. 🚀 推送並建立 Pull Request

### 提交規範

```
feat: 新功能
fix: 修復問題
docs: 文件更新
refactor: 程式碼重構
test: 測試新增/修改
chore: 維護任務
```

---

## 📄 開源協議

本專案基於 **MIT 授權條款** 開源 — 詳見 [LICENSE](LICENSE) 檔案。

---

<p align="center">
  用 ❤️ 打造 · <a href="https://github.com/gitstq">PosterForge Team</a>
</p>
