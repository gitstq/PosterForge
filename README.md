<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License" />
  <img src="https://img.shields.io/badge/dependencies-Pillow_only-purple.svg" alt="Dependencies" />
</p>

<h1 align="center">🎨 PosterForge</h1>

<p align="center">
  <strong>Lightweight AI-Powered Poster & Card Design CLI Engine</strong><br/>
  Template system · Smart color schemes · Batch generation · Multi-format output
</p>

<p align="center">
  <a href="#-quick-start">Quick Start</a> ·
  <a href="#-features">Features</a> ·
  <a href="#-templates">Templates</a> ·
  <a href="#-color-palettes">Palettes</a> ·
  <a href="#-ai-integration">AI</a>
</p>

<p align="center">
  <a href="README_zh.md">简体中文</a> ·
  <a href="README_zh_tw.md">繁體中文</a> ·
  <strong>English</strong>
</p>

---

## 🎉 About

**PosterForge** is a lightweight, zero-dependency CLI tool that empowers developers to create stunning posters, social media cards, event announcements, and more — directly from the terminal.

Inspired by the growing demand for accessible design tools, PosterForge bridges the gap between developers and visual content creation. No GUI needed, no design skills required — just a terminal and your creativity.

### ✨ What Makes It Different

- 🚀 **Pure CLI** — Everything runs in your terminal, no browser or GUI required
- 🪶 **Zero Runtime Dependencies** — Only Pillow for image generation, everything else is pure Python
- 🎨 **10 Professional Color Palettes** — Built-in color theory engine with 6 harmony schemes
- 📐 **8 Built-in Templates** — Instagram posts, stories, YouTube thumbnails, event posters, and more
- 🔄 **Batch Generation** — CSV-driven batch poster creation for campaigns
- 🤖 **AI Integration** — Optional LLM-powered copywriting and color suggestions
- 📦 **Multi-format Output** — PNG, JPEG, WebP support
- 🧩 **Template Engine** — YAML/JSON templates with variables, conditions, and expressions

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🎨 **Template Engine** | YAML/JSON-based templates with `{{variable}}` substitution, conditional rendering |
| 🌈 **Color System** | 10 curated palettes + 6 color harmony algorithms (complementary, triadic, etc.) |
| 📐 **13 Size Presets** | Instagram, Twitter, YouTube, A4, business cards, and more |
| 🖼️ **Rich Elements** | Text, rectangles, circles, lines, images, QR codes with shadows & opacity |
| 🔄 **Batch Mode** | CSV data-driven mass generation with customizable filename patterns |
| 🤖 **AI Copywriting** | Generate headlines, body copy, and CTAs via OpenAI/DeepSeek/Ollama |
| 🎭 **Gradient Backgrounds** | Linear, diagonal, radial gradient support |
| 📊 **Smart Text Layout** | Auto-wrapping, alignment, line spacing, font management |

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/PosterForge.git
cd PosterForge

# Install dependencies
pip install Pillow

# (Optional) Install extras
pip install pyyaml    # YAML template support
pip install openai    # AI features
pip install qrcode    # QR code elements
```

### Create Your First Poster

```bash
# Using a built-in template
python -m posterforge.cli create minimal_card \
  --headline "Hello World" \
  --subheadline "Welcome to PosterForge" \
  --body "Create stunning visuals from your terminal" \
  --cta "Get Started" \
  -o my_poster.png

# Using a gradient template
python -m posterforge.cli create gradient_hero \
  --headline "AI-Powered Design" \
  --tagline "INTRODUCING POSTERFORGE" \
  --subheadline "Create stunning visuals in seconds" \
  --cta "Learn More" \
  -o hero.png

# Using a JSON variables file
python -m posterforge.cli create minimal_card \
  --variables examples/sample_data.json \
  -o poster.png
```

### Batch Generation

```bash
# Generate posters from CSV data
python -m posterforge.cli batch event_poster \
  examples/events.csv \
  --output-dir ./posters \
  --filename-pattern "{{headline}}.png"
```

---

## 📖 Detailed Usage Guide

### Commands Overview

```bash
# Show system info
python -m posterforge.cli info

# Create a poster
python -m posterforge.cli create <template> [options]

# Batch generate
python -m posterforge.cli batch <template> <data.csv> [options]

# Color palette tools
python -m posterforge.cli palette --list
python -m posterforge.cli palette --generate "#FF6B6B" --scheme triadic
python -m posterforge.cli palette --blend "#FF0000" "#0000FF" --ratio 0.5

# AI text generation
python -m posterforge.cli ai --copy --topic "Summer Sale" --style bold --save copy.json

# List/export templates
python -m posterforge.cli templates
python -m posterforge.cli templates --export minimal_card -o my_template.json
```

### Template Variables

Templates support `{{variable}}` syntax for dynamic content:

```json
{
  "headline": "Summer Conference 2025",
  "subheadline": "Join 500+ developers",
  "body": "3 days of talks and workshops",
  "cta": "Register Now"
}
```

### Position & Size Syntax

| Syntax | Meaning | Example |
|--------|---------|---------|
| `100px` | Pixels | `"100px, 200px"` |
| `50%` | Percentage of canvas | `"50%, 50%"` |
| `center` | Center of canvas | `"center, top"` |
| `left`/`right`/`top`/`bottom` | Edge alignment | `"left, bottom"` |

### Color References

```yaml
# Direct hex
color: "#FF6B6B"

# Palette reference
color: "palette:sunset[0]"    # First color from sunset palette
bg_color: "palette:sunset:bg" # Background from sunset palette

# Variable
color: "{{brand_color}}"
```

---

## 📐 Built-in Templates

| Template | Size | Elements | Best For |
|----------|------|----------|----------|
| `minimal_card` | 1080×1080 | 8 | Clean social media cards |
| `gradient_hero` | 1280×720 | 8 | YouTube thumbnails, banners |
| `event_poster` | 1080×1080 | 9 | Event announcements |
| `quote_card` | 1080×1080 | 4 | Inspirational quotes |
| `social_story` | 1080×1920 | 5 | Instagram/Snapchat stories |
| `product_showcase` | 1080×1080 | 5 | Product listings |
| `announcement` | 1500×500 | 4 | Twitter headers, announcements |
| `tech_banner` | 1920×1080 | 7 | Tech presentations, code-themed |

Export any template for customization:
```bash
python -m posterforge.cli templates --export minimal_card -o custom.json
```

---

## 🌈 Color Palettes

### Built-in Palettes

```
🎨 sunset      — Warm orange-red tones
🌊 ocean       — Deep blue aquatic
🌿 forest      — Natural green shades
💜 lavender    — Purple dream
⬜ minimal     — Clean grayscale
⚡ neon        — Vibrant neon nights
🌸 pastel      — Soft pastel tones
🏢 corporate  — Professional blue
🌾 warm        — Earth tones
🤖 cyberpunk  — Futuristic neon
```

### Color Harmony Schemes

```bash
# Generate harmonious colors from any base color
python -m posterforge.cli palette --generate "#FF6B6B" --scheme complementary
python -m posterforge.cli palette --generate "#FF6B6B" --scheme analogous
python -m posterforge.cli palette --generate "#FF6B6B" --scheme triadic
python -m posterforge.cli palette --generate "#FF6B6B" --scheme split_complementary
python -m posterforge.cli palette --generate "#FF6B6B" --scheme monochromatic
python -m posterforge.cli palette --generate "#FF6B6B" --scheme tetradic
```

---

## 🤖 AI Integration

PosterForge can optionally integrate with LLMs to generate poster copy and suggest colors.

```bash
# Generate complete poster copy
python -m posterforge.cli ai --copy \
  --topic "Summer Tech Conference 2025" \
  --style professional \
  --language en \
  --save copy.json

# Generate headline options
python -m posterforge.cli ai --headlines \
  --topic "Product Launch" \
  --count 5

# Get color suggestions
python -m posterforge.cli ai --colors \
  --topic "Beach Party"

# Use with environment variable
export OPENAI_API_KEY="your-key"
python -m posterforge.cli ai --copy --topic "AI Workshop"

# Custom provider (DeepSeek, Ollama, etc.)
python -m posterforge.cli ai --copy \
  --topic "Design Summit" \
  --provider openai \
  --base-url "https://api.deepseek.com/v1" \
  --api-key "your-key" \
  --model "deepseek-chat"
```

---

## 💡 Design Philosophy & Roadmap

### Design Principles

1. **Developer-First** — CLI-native, scriptable, CI/CD friendly
2. **Minimal Dependencies** — Core functionality works with just Pillow
3. **Extensible** — Template engine supports custom elements and layouts
4. **Practical** — Real-world sizes and templates for common use cases

### Roadmap

- [ ] SVG output support
- [ ] PDF export with multi-page layouts
- [ ] Web UI for template preview
- [ ] Template gallery/community sharing
- [ ] Font embedding and custom font support
- [ ] Animation/GIF output for social stories
- [ ] Plugin system for custom element renderers

---

## 📦 Project Structure

```
PosterForge/
├── src/posterforge/
│   ├── __init__.py          # Package metadata
│   ├── cli.py               # CLI entry point
│   ├── colors.py            # Color engine & palettes
│   ├── template.py          # Template parser & renderer
│   ├── renderer.py          # Image rendering engine
│   ├── ai.py                # AI text generation
│   └── templates/
│       └── builtin.py       # Built-in templates
├── tests/
│   ├── test_colors.py       # Color module tests
│   ├── test_template.py     # Template engine tests
│   └── test_renderer.py     # Renderer tests
├── examples/
│   ├── events.csv           # Sample CSV data
│   └── sample_data.json     # Sample JSON variables
├── pyproject.toml           # Project configuration
├── LICENSE                  # MIT License
└── README.md                # This file
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. 🍴 Fork the repository
2. 🌿 Create a feature branch: `git checkout -b feat/my-feature`
3. ✅ Write tests for your changes
4. 📝 Commit with conventional messages: `feat: add new template`
5. 🚀 Push and open a Pull Request

### Commit Convention

```
feat: new feature
fix: bug fix
docs: documentation update
refactor: code refactoring
test: test additions/changes
chore: maintenance tasks
```

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">PosterForge Team</a>
</p>
