"""Tests for the renderer module."""

import sys
import os
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

try:
    from PIL import Image
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False

from posterforge.template import TemplateRenderer
from posterforge.renderer import ImageRenderer, TextRenderer, RenderError


def requires_pillow(func):
    """Skip test if Pillow is not available."""
    def wrapper(*args, **kwargs):
        if not HAS_PILLOW:
            print("Skipping test - Pillow not installed")
            return
        return func(*args, **kwargs)
    return wrapper


class TestTextRenderer:
    @requires_pillow
    def test_get_font(self):
        tr = TextRenderer()
        font = tr.get_font("sans", 24)
        assert font is not None

    @requires_pillow
    def test_wrap_text(self):
        tr = TextRenderer()
        renderer = ImageRenderer()
        img = Image.new("RGB", (800, 600), "white")
        draw = Image.new("RGB", (800, 600), "white")
        from PIL import ImageDraw
        draw = ImageDraw.Draw(img)
        font = tr.get_font("sans", 24)

        lines = tr.wrap_text("Hello World This Is A Long Text", font, 200, draw)
        assert len(lines) > 1

    @requires_pillow
    def test_wrap_text_short(self):
        tr = TextRenderer()
        img = Image.new("RGB", (800, 600), "white")
        from PIL import ImageDraw
        draw = ImageDraw.Draw(img)
        font = tr.get_font("sans", 24)

        lines = tr.wrap_text("Short", font, 500, draw)
        assert len(lines) == 1
        assert lines[0] == "Short"


class TestImageRenderer:
    @requires_pillow
    def setup_method(self, method=None):
        self.renderer = ImageRenderer()
        self.template_renderer = TemplateRenderer()

    @requires_pillow
    def test_render_simple(self):
        template = {
            "canvas": {
                "preset": "square_medium",
                "background": "#FFFFFF",
            },
            "elements": [
                {
                    "type": "text",
                    "text": "Hello World",
                    "position": "100px, 100px",
                    "font_size": 48,
                    "color": "#333333",
                },
            ],
        }
        rendered = self.template_renderer.render_template(template)

        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            output = f.name

        try:
            self.renderer.render(rendered, output, format="PNG")
            assert os.path.exists(output)
            assert os.path.getsize(output) > 0

            # Verify image dimensions
            img = Image.open(output)
            assert img.size == (800, 800)
        finally:
            os.unlink(output)

    @requires_pillow
    def test_render_with_gradient(self):
        template = {
            "canvas": {
                "preset": "square_medium",
                "background": "#000000",
                "gradient": {
                    "direction": "vertical",
                    "colors": ["#FF0000", "#0000FF"],
                },
            },
            "elements": [],
        }
        rendered = self.template_renderer.render_template(template)

        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            output = f.name

        try:
            self.renderer.render(rendered, output, format="PNG")
            assert os.path.exists(output)

            img = Image.open(output)
            assert img.size == (800, 800)
        finally:
            os.unlink(output)

    @requires_pillow
    def test_render_rect(self):
        template = {
            "canvas": {
                "preset": "square_medium",
                "background": "#FFFFFF",
            },
            "elements": [
                {
                    "type": "rect",
                    "position": "100px, 100px",
                    "size": "200px, 200px",
                    "color": "#FF6B6B",
                    "radius": 10,
                },
            ],
        }
        rendered = self.template_renderer.render_template(template)

        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            output = f.name

        try:
            self.renderer.render(rendered, output)
            assert os.path.exists(output)
        finally:
            os.unlink(output)

    @requires_pillow
    def test_render_jpeg(self):
        template = {
            "canvas": {"preset": "square_medium", "background": "#FFFFFF"},
            "elements": [],
        }
        rendered = self.template_renderer.render_template(template)

        with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
            output = f.name

        try:
            self.renderer.render(rendered, output, format="JPEG", quality=85)
            assert os.path.exists(output)
        finally:
            os.unlink(output)

    @requires_pillow
    def test_render_to_bytes(self):
        template = {
            "canvas": {"preset": "square_medium", "background": "#FF0000"},
            "elements": [],
        }
        rendered = self.template_renderer.render_template(template)
        data = self.renderer.render_to_bytes(rendered, format="PNG")
        assert len(data) > 0

    @requires_pillow
    def test_render_circle(self):
        template = {
            "canvas": {"preset": "square_medium", "background": "#FFFFFF"},
            "elements": [
                {
                    "type": "circle",
                    "position": "300px, 300px",
                    "size": "200px, 200px",
                    "color": "#00FF00",
                },
            ],
        }
        rendered = self.template_renderer.render_template(template)

        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            output = f.name

        try:
            self.renderer.render(rendered, output)
            assert os.path.exists(output)
        finally:
            os.unlink(output)


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
