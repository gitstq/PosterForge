"""
Built-in poster templates for quick generation.
"""

from typing import Dict, Any, List


def get_builtin_templates() -> Dict[str, Dict[str, Any]]:
    """Get all built-in template definitions."""
    return {
        "minimal_card": _minimal_card(),
        "gradient_hero": _gradient_hero(),
        "event_poster": _event_poster(),
        "quote_card": _quote_card(),
        "social_story": _social_story(),
        "product_showcase": _product_showcase(),
        "announcement": _announcement(),
        "tech_banner": _tech_banner(),
    }


def _minimal_card() -> Dict[str, Any]:
    """Clean minimal card template."""
    return {
        "canvas": {
            "preset": "instagram_post",
            "background": "#FFFFFF",
        },
        "elements": [
            {
                "type": "rect",
                "position": "60px, 60px",
                "size": "960px, 960px",
                "color": "#F8F9FA",
                "radius": 20,
            },
            {
                "type": "rect",
                "position": "80px, 80px",
                "size": "920px, 6px",
                "color": "#FF6B6B",
                "radius": 3,
            },
            {
                "type": "text",
                "text": "{{headline}}",
                "position": "80px, 140px",
                "font_size": 64,
                "font": "bold",
                "color": "#1A1A2E",
                "max_width": 880,
                "line_spacing": 1.1,
            },
            {
                "type": "text",
                "text": "{{subheadline}}",
                "position": "80px, 340px",
                "font_size": 28,
                "font": "sans",
                "color": "#666666",
                "max_width": 880,
                "line_spacing": 1.4,
            },
            {
                "type": "line",
                "position": "80px, 500px",
                "end": "400px, 500px",
                "color": "#E0E0E0",
                "width": 2,
            },
            {
                "type": "text",
                "text": "{{body}}",
                "position": "80px, 540px",
                "font_size": 22,
                "font": "sans",
                "color": "#888888",
                "max_width": 880,
                "line_spacing": 1.6,
            },
            {
                "type": "rect",
                "position": "80px, 860px",
                "size": "200px, 56px",
                "color": "#FF6B6B",
                "radius": 28,
            },
            {
                "type": "text",
                "text": "{{cta}}",
                "position": "180px, 872px",
                "font_size": 20,
                "font": "bold",
                "color": "#FFFFFF",
                "align": "center",
            },
        ],
    }


def _gradient_hero() -> Dict[str, Any]:
    """Gradient hero banner template."""
    return {
        "canvas": {
            "preset": "youtube_thumbnail",
            "background": "#1A1A2E",
            "gradient": {
                "direction": "diagonal",
                "colors": ["#667EEA", "#764BA2"],
            },
        },
        "elements": [
            {
                "type": "rect",
                "position": "60px, 60px",
                "size": "1160px, 900px",
                "color": "#000000",
                "radius": 24,
                "opacity": 0.15,
            },
            {
                "type": "circle",
                "position": "900px, 100px",
                "size": "400px, 400px",
                "color": "#FFFFFF",
                "opacity": 0.05,
            },
            {
                "type": "circle",
                "position": "-50px, 600px",
                "size": "300px, 300px",
                "color": "#FFFFFF",
                "opacity": 0.05,
            },
            {
                "type": "text",
                "text": "{{tagline}}",
                "position": "100px, 200px",
                "font_size": 18,
                "font": "bold",
                "color": "#FFFFFF",
                "opacity": 0.7,
            },
            {
                "type": "text",
                "text": "{{headline}}",
                "position": "100px, 280px",
                "font_size": 72,
                "font": "bold",
                "color": "#FFFFFF",
                "max_width": 1000,
                "line_spacing": 1.1,
                "shadow": {"offset": 4, "color": "#000000", "blur": 8},
            },
            {
                "type": "text",
                "text": "{{subheadline}}",
                "position": "100px", "font_size": 28,
                "font": "sans",
                "color": "#FFFFFF",
                "opacity": 0.85,
                "max_width": 900,
                "line_spacing": 1.4,
            },
            {
                "type": "rect",
                "position": "100px, 750px",
                "size": "240px, 60px",
                "color": "#FFFFFF",
                "radius": 30,
            },
            {
                "type": "text",
                "text": "{{cta}}",
                "position": "220px, 762px",
                "font_size": 22,
                "font": "bold",
                "color": "#764BA2",
                "align": "center",
            },
        ],
    }


def _event_poster() -> Dict[str, Any]:
    """Event announcement poster template."""
    return {
        "canvas": {
            "preset": "instagram_post",
            "background": "#0D1B2A",
            "gradient": {
                "direction": "vertical",
                "colors": ["#0D1B2A", "#1B263B", "#415A77"],
            },
        },
        "elements": [
            {
                "type": "rect",
                "position": "0px, 0px",
                "size": "1080px, 200px",
                "color": "#E63946",
                "radius": 0,
            },
            {
                "type": "text",
                "text": "{{event_type}}",
                "position": "540px, 60px",
                "font_size": 20,
                "font": "bold",
                "color": "#FFFFFF",
                "align": "center",
            },
            {
                "type": "text",
                "text": "{{headline}}",
                "position": "540px, 300px",
                "font_size": 56,
                "font": "bold",
                "color": "#FFFFFF",
                "align": "center",
                "max_width": 900,
                "line_spacing": 1.1,
            },
            {
                "type": "line",
                "position": "340px, 460px",
                "end": "740px, 460px",
                "color": "#E63946",
                "width": 3,
            },
            {
                "type": "text",
                "text": "{{date}}",
                "position": "540px, 520px",
                "font_size": 36,
                "font": "bold",
                "color": "#E63946",
                "align": "center",
            },
            {
                "type": "text",
                "text": "{{location}}",
                "position": "540px, 580px",
                "font_size": 24,
                "font": "sans",
                "color": "#A8DADC",
                "align": "center",
            },
            {
                "type": "text",
                "text": "{{body}}",
                "position": "540px, 660px",
                "font_size": 20,
                "font": "sans",
                "color": "#FFFFFF",
                "opacity": 0.8,
                "align": "center",
                "max_width": 800,
                "line_spacing": 1.5,
            },
            {
                "type": "rect",
                "position": "340px, 880px",
                "size": "400px, 60px",
                "color": "#E63946",
                "radius": 30,
            },
            {
                "type": "text",
                "text": "{{cta}}",
                "position": "540px, 892px",
                "font_size": 22,
                "font": "bold",
                "color": "#FFFFFF",
                "align": "center",
            },
        ],
    }


def _quote_card() -> Dict[str, Any]:
    """Inspirational quote card template."""
    return {
        "canvas": {
            "preset": "instagram_post",
            "background": "#2D3436",
            "gradient": {
                "direction": "radial",
                "colors": ["#636E72", "#2D3436"],
            },
        },
        "elements": [
            {
                "type": "text",
                "text": "\u201C",
                "position": "100px, 100px",
                "font_size": 160,
                "font": "serif",
                "color": "#FFFFFF",
                "opacity": 0.15,
            },
            {
                "type": "text",
                "text": "{{quote}}",
                "position": "140px, 300px",
                "font_size": 40,
                "font": "serif",
                "color": "#FFFFFF",
                "max_width": 800,
                "line_spacing": 1.5,
                "align": "center",
            },
            {
                "type": "line",
                "position": "380px, 700px",
                "end": "700px, 700px",
                "color": "#DFE6E9",
                "width": 2,
            },
            {
                "type": "text",
                "text": "\u2014 {{author}}",
                "position": "540px, 740px",
                "font_size": 24,
                "font": "sans",
                "color": "#DFE6E9",
                "align": "center",
            },
        ],
    }


def _social_story() -> Dict[str, Any]:
    """Social media story template."""
    return {
        "canvas": {
            "preset": "instagram_story",
            "background": "#6C5CE7",
            "gradient": {
                "direction": "vertical",
                "colors": ["#A29BFE", "#6C5CE7", "#2D3436"],
            },
        },
        "elements": [
            {
                "type": "circle",
                "position": "390px, 300px",
                "size": "300px, 300px",
                "color": "#FFFFFF",
                "opacity": 0.1,
            },
            {
                "type": "text",
                "text": "{{headline}}",
                "position": "540px, 700px",
                "font_size": 48,
                "font": "bold",
                "color": "#FFFFFF",
                "align": "center",
                "max_width": 900,
                "line_spacing": 1.2,
                "shadow": {"offset": 3, "color": "#000000", "blur": 6},
            },
            {
                "type": "text",
                "text": "{{subheadline}}",
                "position": "540px, 820px",
                "font_size": 24,
                "font": "sans",
                "color": "#FFFFFF",
                "opacity": 0.85,
                "align": "center",
                "max_width": 800,
            },
            {
                "type": "rect",
                "position": "340px, 1600px",
                "size": "400px, 60px",
                "color": "#FFFFFF",
                "radius": 30,
                "opacity": 0.2,
            },
            {
                "type": "text",
                "text": "{{cta}}",
                "position": "540px, 1612px",
                "font_size": 22,
                "font": "bold",
                "color": "#FFFFFF",
                "align": "center",
            },
        ],
    }


def _product_showcase() -> Dict[str, Any]:
    """Product showcase template."""
    return {
        "canvas": {
            "preset": "instagram_post",
            "background": "#FAFAFA",
        },
        "elements": [
            {
                "type": "rect",
                "position": "40px, 40px",
                "size": "1000px, 1000px",
                "color": "#FFFFFF",
                "radius": 16,
                "border": {"width": 1, "color": "#EEEEEE"},
            },
            {
                "type": "rect",
                "position": "80px, 80px",
                "size": "920px, 500px",
                "color": "#F0F0F0",
                "radius": 12,
            },
            {
                "type": "text",
                "text": "{{product_name}}",
                "position": "540px, 640px",
                "font_size": 40,
                "font": "bold",
                "color": "#1A1A1A",
                "align": "center",
            },
            {
                "type": "text",
                "text": "{{description}}",
                "position": "540px, 720px",
                "font_size": 22,
                "font": "sans",
                "color": "#888888",
                "align": "center",
                "max_width": 800,
                "line_spacing": 1.4,
            },
            {
                "type": "text",
                "text": "{{price}}",
                "position": "540px, 840px",
                "font_size": 36,
                "font": "bold",
                "color": "#E63946",
                "align": "center",
            },
        ],
    }


def _announcement() -> Dict[str, Any]:
    """Announcement banner template."""
    return {
        "canvas": {
            "preset": "twitter_header",
            "background": "#1A1A2E",
            "gradient": {
                "direction": "horizontal",
                "colors": ["#0F3460", "#16213E", "#1A1A2E"],
            },
        },
        "elements": [
            {
                "type": "text",
                "text": "{{headline}}",
                "position": "60px, 120px",
                "font_size": 48,
                "font": "bold",
                "color": "#FFFFFF",
                "max_width": 1200,
                "shadow": {"offset": 2, "color": "#000000", "blur": 4},
            },
            {
                "type": "text",
                "text": "{{subheadline}}",
                "position": "60px, 220px",
                "font_size": 22,
                "font": "sans",
                "color": "#A8DADC",
                "max_width": 1100,
            },
            {
                "type": "rect",
                "position": "60px, 300px",
                "size": "180px, 44px",
                "color": "#E94560",
                "radius": 22,
            },
            {
                "type": "text",
                "text": "{{cta}}",
                "position": "150px, 310px",
                "font_size": 18,
                "font": "bold",
                "color": "#FFFFFF",
                "align": "center",
            },
        ],
    }


def _tech_banner() -> Dict[str, Any]:
    """Tech/coding themed banner template."""
    return {
        "canvas": {
            "preset": "presentation_16_9",
            "background": "#0B0C10",
            "gradient": {
                "direction": "diagonal",
                "colors": ["#0B0C10", "#1F2833", "#0B0C10"],
            },
        },
        "elements": [
            {
                "type": "rect",
                "position": "0px, 0px",
                "size": "1920px, 4px",
                "color": "#66FCF1",
            },
            {
                "type": "rect",
                "position": "0px, 1076px",
                "size": "1920px, 4px",
                "color": "#66FCF1",
            },
            {
                "type": "text",
                "text": "{{tagline}}",
                "position": "100px, 200px",
                "font_size": 16,
                "font": "mono",
                "color": "#66FCF1",
            },
            {
                "type": "text",
                "text": "{{headline}}",
                "position": "100px, 300px",
                "font_size": 72,
                "font": "bold",
                "color": "#C5C6C7",
                "max_width": 1600,
                "line_spacing": 1.1,
            },
            {
                "type": "text",
                "text": "{{subheadline}}",
                "position": "100px, 500px",
                "font_size": 28,
                "font": "sans",
                "color": "#66FCF1",
                "max_width": 1400,
                "line_spacing": 1.4,
            },
            {
                "type": "line",
                "position": "100px, 620px",
                "end": "500px, 620px",
                "color": "#45A29E",
                "width": 2,
            },
            {
                "type": "text",
                "text": "{{body}}",
                "position": "100px, 660px",
                "font_size": 20,
                "font": "mono",
                "color": "#C5C6C7",
                "opacity": 0.7,
                "max_width": 1400,
                "line_spacing": 1.6,
            },
        ],
    }
