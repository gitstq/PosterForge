<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="版本" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="许可证" />
  <img src="https://img.shields.io/badge/dependencies-Pillow_only-purple.svg" alt="依赖" />
</p>

<h1 align="center">🎨 PosterForge</h1>

<p align="center">
  <strong>轻量级 AI 驱动海报/卡片设计 CLI 引擎</strong><br/>
  模板系统 · 智能配色 · 批量生成 · 多格式输出
</p>

<p align="center">
  <a href="#-快速开始">快速开始</a> ·
  <a href="#-核心特性">核心特性</a> ·
  <a href="#-内置模板">内置模板</a> ·
  <a href="#-配色方案">配色方案</a> ·
  <a href="#-ai-集成">AI 集成</a>
</p>

<p align="center">
  <strong>简体中文</strong> ·
  <a href="README_zh_tw.md">繁體中文</a> ·
  <a href="README.md">English</a>
</p>

---

## 🎉 项目介绍

**PosterForge** 是一款轻量级、零依赖的命令行工具，让开发者能够直接在终端中创建精美的海报、社交媒体卡片、活动公告等视觉内容。

灵感来源于日益增长的轻量化设计工具需求，PosterForge 打通了开发者与视觉内容创作之间的壁垒。无需 GUI，无需设计技能 —— 只需一个终端和你的创意。

### ✨ 差异化亮点

- 🚀 **纯终端操作** — 所有操作在命令行中完成，无需浏览器或图形界面
- 🪶 **零运行时依赖** — 仅需 Pillow 进行图像生成，其余全部为纯 Python 实现
- 🎨 **10 套专业配色方案** — 内置色彩理论引擎，支持 6 种色彩和谐算法
- 📐 **8 个内置模板** — 覆盖 Instagram 帖子、故事、YouTube 缩略图、活动海报等场景
- 🔄 **批量生成** — CSV 数据驱动的批量海报创建，适用于营销活动
- 🤖 **AI 集成** — 可选接入大语言模型，自动生成文案和配色建议
- 📦 **多格式输出** — 支持 PNG、JPEG、WebP 格式
- 🧩 **模板引擎** — 支持 YAML/JSON 模板，变量替换、条件渲染、表达式计算

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🎨 **模板引擎** | 基于 YAML/JSON 的模板系统，支持 `{{变量}}` 替换、条件渲染 |
| 🌈 **配色系统** | 10 套精选调色板 + 6 种色彩和谐算法（互补色、三色组等） |
| 📐 **13 种尺寸预设** | Instagram、Twitter、YouTube、A4、名片等多种规格 |
| 🖼️ **丰富元素** | 文字、矩形、圆形、线条、图片、二维码，支持阴影和透明度 |
| 🔄 **批量模式** | CSV 数据驱动批量生成，支持自定义文件名模式 |
| 🤖 **AI 文案生成** | 通过 OpenAI/DeepSeek/Ollama 生成标题、正文和行动号召 |
| 🎭 **渐变背景** | 支持线性、对角线、径向渐变 |
| 📊 **智能排版** | 自动换行、对齐、行距、字体管理 |

---

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/PosterForge.git
cd PosterForge

# 安装依赖
pip install Pillow

# （可选）安装额外功能
pip install pyyaml    # YAML 模板支持
pip install openai    # AI 功能
pip install qrcode    # 二维码元素
```

### 创建你的第一张海报

```bash
# 使用内置模板
python -m posterforge.cli create minimal_card \
  --headline "你好世界" \
  --subheadline "欢迎使用 PosterForge" \
  --body "在终端中创建精美视觉内容" \
  --cta "立即开始" \
  -o my_poster.png

# 使用渐变模板
python -m posterforge.cli create gradient_hero \
  --headline "AI 驱动设计" \
  --tagline "POSTERFORGE" \
  --subheadline "几秒钟内创建精美视觉内容" \
  --cta "了解更多" \
  -o hero.png

# 使用 JSON 变量文件
python -m posterforge.cli create minimal_card \
  --variables examples/sample_data.json \
  -o poster.png
```

### 批量生成

```bash
# 从 CSV 数据批量生成海报
python -m posterforge.cli batch event_poster \
  examples/events.csv \
  --output-dir ./posters \
  --filename-pattern "{{headline}}.png"
```

---

## 📖 详细使用指南

### 命令概览

```bash
# 查看系统信息
python -m posterforge.cli info

# 创建海报
python -m posterforge.cli create <模板> [选项]

# 批量生成
python -m posterforge.cli batch <模板> <数据.csv> [选项]

# 配色工具
python -m posterforge.cli palette --list
python -m posterforge.cli palette --generate "#FF6B6B" --scheme triadic
python -m posterforge.cli palette --blend "#FF0000" "#0000FF" --ratio 0.5

# AI 文案生成
python -m posterforge.cli ai --copy --topic "夏季促销" --style bold --save copy.json

# 列出/导出模板
python -m posterforge.cli templates
python -m posterforge.cli templates --export minimal_card -o my_template.json
```

### 模板变量

模板支持 `{{变量}}` 语法进行动态内容替换：

```json
{
  "headline": "2025 夏季技术大会",
  "subheadline": "汇聚 500+ 开发者",
  "body": "3 天精彩演讲与工作坊",
  "cta": "立即报名"
}
```

### 位置与尺寸语法

| 语法 | 含义 | 示例 |
|------|------|------|
| `100px` | 像素值 | `"100px, 200px"` |
| `50%` | 画布百分比 | `"50%, 50%"` |
| `center` | 画布中心 | `"center, top"` |
| `left`/`right`/`top`/`bottom` | 边缘对齐 | `"left, bottom"` |

### 颜色引用

```yaml
# 直接使用十六进制
color: "#FF6B6B"

# 调色板引用
color: "palette:sunset[0]"    # sunset 调色板的第一个颜色
bg_color: "palette:sunset:bg" # sunset 调色板的背景色

# 变量引用
color: "{{brand_color}}"
```

---

## 📐 内置模板

| 模板 | 尺寸 | 元素数 | 适用场景 |
|------|------|--------|----------|
| `minimal_card` | 1080×1080 | 8 | 简约社交媒体卡片 |
| `gradient_hero` | 1280×720 | 8 | YouTube 缩略图、横幅 |
| `event_poster` | 1080×1080 | 9 | 活动公告海报 |
| `quote_card` | 1080×1080 | 4 | 励志语录卡片 |
| `social_story` | 1080×1920 | 5 | Instagram/快拍故事 |
| `product_showcase` | 1080×1080 | 5 | 产品展示卡片 |
| `announcement` | 1500×500 | 4 | Twitter 头图、公告 |
| `tech_banner` | 1920×1080 | 7 | 技术演示、代码主题 |

导出模板进行自定义：
```bash
python -m posterforge.cli templates --export minimal_card -o custom.json
```

---

## 🌈 配色方案

### 内置调色板

```
🎨 sunset      — 暖色橙红调
🌊 ocean       — 深蓝海洋风
🌿 forest      — 自然绿色系
💜 lavender    — 紫色梦幻
⬜ minimal     — 简约灰度
⚡ neon        — 霓虹夜光
🌸 pastel      — 柔和粉彩
🏢 corporate  — 商务蓝调
🌾 warm        — 大地暖色
🤖 cyberpunk  — 赛博朋克
```

### 色彩和谐方案

```bash
# 从任意基色生成和谐配色
python -m posterforge.cli palette --generate "#FF6B6B" --scheme complementary
python -m posterforge.cli palette --generate "#FF6B6B" --scheme analogous
python -m posterforge.cli palette --generate "#FF6B6B" --scheme triadic
python -m posterforge.cli palette --generate "#FF6B6B" --scheme split_complementary
python -m posterforge.cli palette --generate "#FF6B6B" --scheme monochromatic
python -m posterforge.cli palette --generate "#FF6B6B" --scheme tetradic
```

---

## 🤖 AI 集成

PosterForge 可选接入大语言模型，自动生成海报文案和配色建议。

```bash
# 生成完整海报文案
python -m posterforge.cli ai --copy \
  --topic "2025 夏季技术大会" \
  --style professional \
  --language zh \
  --save copy.json

# 生成标题选项
python -m posterforge.cli ai --headlines \
  --topic "产品发布" \
  --count 5

# 获取配色建议
python -m posterforge.cli ai --colors \
  --topic "海滩派对"

# 使用环境变量
export OPENAI_API_KEY="your-key"
python -m posterforge.cli ai --copy --topic "AI 工作坊"

# 自定义服务商（DeepSeek、Ollama 等）
python -m posterforge.cli ai --copy \
  --topic "设计峰会" \
  --provider openai \
  --base-url "https://api.deepseek.com/v1" \
  --api-key "your-key" \
  --model "deepseek-chat"
```

---

## 💡 设计思路与迭代规划

### 设计理念

1. **开发者优先** — CLI 原生、可脚本化、CI/CD 友好
2. **最小依赖** — 核心功能仅需 Pillow 即可运行
3. **可扩展** — 模板引擎支持自定义元素和布局
4. **实用性** — 真实场景尺寸和模板，覆盖常见用例

### 迭代规划

- [ ] SVG 格式输出
- [ ] PDF 多页导出
- [ ] Web UI 模板预览
- [ ] 模板社区共享
- [ ] 字体嵌入与自定义字体
- [ ] 动画/GIF 社交故事输出
- [ ] 插件系统支持自定义元素渲染器

---

## 📦 项目结构

```
PosterForge/
├── src/posterforge/
│   ├── __init__.py          # 包元数据
│   ├── cli.py               # CLI 入口
│   ├── colors.py            # 配色引擎与调色板
│   ├── template.py          # 模板解析与渲染
│   ├── renderer.py          # 图像渲染引擎
│   ├── ai.py                # AI 文案生成
│   └── templates/
│       └── builtin.py       # 内置模板
├── tests/
│   ├── test_colors.py       # 配色模块测试
│   ├── test_template.py     # 模板引擎测试
│   └── test_renderer.py     # 渲染器测试
├── examples/
│   ├── events.csv           # CSV 示例数据
│   └── sample_data.json     # JSON 变量示例
├── pyproject.toml           # 项目配置
├── LICENSE                  # MIT 许可证
└── README.md                # 说明文档
```

---

## 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. 🍴 Fork 本仓库
2. 🌿 创建功能分支：`git checkout -b feat/my-feature`
3. ✅ 为你的更改编写测试
4. 📝 使用规范提交信息：`feat: 新增模板`
5. 🚀 推送并创建 Pull Request

### 提交规范

```
feat: 新功能
fix: 修复问题
docs: 文档更新
refactor: 代码重构
test: 测试新增/修改
chore: 维护任务
```

---

## 📄 开源协议

本项目基于 **MIT 许可证** 开源 — 详见 [LICENSE](LICENSE) 文件。

---

<p align="center">
  用 ❤️ 打造 · <a href="https://github.com/gitstq">PosterForge Team</a>
</p>
