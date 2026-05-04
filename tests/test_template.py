"""Tests for the template module."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from posterforge.template import (
    TemplateRenderer, TemplateVariable, TemplateError
)


class TestTemplateVariable:
    def test_substitute_simple(self):
        result = TemplateVariable.substitute("Hello {{name}}!", {"name": "World"})
        assert result == "Hello World!"

    def test_substitute_multiple(self):
        result = TemplateVariable.substitute(
            "{{greeting}} {{name}}!",
            {"greeting": "Hi", "name": "Alice"}
        )
        assert result == "Hi Alice!"

    def test_substitute_nested(self):
        result = TemplateVariable.substitute(
            "{{user.name}}",
            {"user": {"name": "Bob"}}
        )
        assert result == "Bob"

    def test_substitute_missing(self):
        result = TemplateVariable.substitute(
            "Hello {{missing}}!",
            {"name": "World"}
        )
        assert result == "Hello {{missing}}!"

    def test_substitute_empty(self):
        result = TemplateVariable.substitute("No variables", {})
        assert result == "No variables"

    def test_substitute_none_text(self):
        result = TemplateVariable.substitute(None, {"key": "value"})
        assert result == ""

    def test_evaluate_condition_equality(self):
        assert TemplateVariable.evaluate_condition("{{status}} == active", {"status": "active"})
        assert not TemplateVariable.evaluate_condition("{{status}} == active", {"status": "inactive"})

    def test_evaluate_condition_inequality(self):
        assert TemplateVariable.evaluate_condition("{{status}} != inactive", {"status": "active"})

    def test_evaluate_condition_truthy(self):
        assert TemplateVariable.evaluate_condition("{{enabled}}", {"enabled": "true"})
        assert not TemplateVariable.evaluate_condition("{{enabled}}", {"enabled": "false"})


class TestTemplateRenderer:
    def setup_method(self):
        self.renderer = TemplateRenderer()

    def test_get_canvas_size_preset(self):
        template = {"canvas": {"preset": "instagram_post"}}
        size = self.renderer.get_canvas_size(template)
        assert size == (1080, 1080)

    def test_get_canvas_size_custom(self):
        template = {"canvas": {"width": 800, "height": 600}}
        size = self.renderer.get_canvas_size(template)
        assert size == (800, 600)

    def test_get_canvas_size_default(self):
        template = {"canvas": {}}
        size = self.renderer.get_canvas_size(template)
        assert size == (800, 800)

    def test_resolve_color_hex(self):
        result = self.renderer.resolve_color("#FF6B6B")
        assert result == (255, 107, 107)

    def test_resolve_color_palette(self):
        result = self.renderer.resolve_color("palette:sunset[0]")
        assert result == (255, 107, 107)

    def test_resolve_color_palette_bg(self):
        result = self.renderer.resolve_color("palette:sunset:bg")
        assert result == (26, 26, 46)

    def test_resolve_color_variable(self):
        self.renderer.set_variables({"my_color": "#FF0000"})
        result = self.renderer.resolve_color("{{my_color}}")
        assert result == (255, 0, 0)

    def test_resolve_position_pixels(self):
        result = self.renderer.resolve_position("100px, 200px", (1080, 1080))
        assert result == (100, 200)

    def test_resolve_position_percent(self):
        result = self.renderer.resolve_position("50%, 50%", (1000, 1000))
        assert result == (500, 500)

    def test_resolve_position_keywords(self):
        result = self.renderer.resolve_position("center, top", (1000, 1000))
        assert result == (500, 0)

    def test_resolve_font_size_px(self):
        assert self.renderer.resolve_font_size("48px") == 48
        assert self.renderer.resolve_font_size(32) == 32

    def test_render_element_text(self):
        element = {
            "type": "text",
            "text": "Hello {{name}}",
            "position": "100px, 200px",
            "font_size": "32px",
            "color": "#FF0000",
        }
        result = self.renderer.render_element(element, (1080, 1080), {"name": "World"})
        assert result["type"] == "text"
        assert result["text"] == "Hello World"
        assert result["position"] == (100, 200)
        assert result["font_size"] == 32
        assert result["color"] == (255, 0, 0)

    def test_render_element_condition_skip(self):
        element = {
            "type": "text",
            "text": "Hidden",
            "condition": "{{show}} == true",
        }
        result = self.renderer.render_element(element, (1080, 1080), {"show": "false"})
        assert result.get("_skip") is True

    def test_render_element_condition_show(self):
        element = {
            "type": "text",
            "text": "Visible",
            "condition": "{{show}} == true",
        }
        result = self.renderer.render_element(element, (1080, 1080), {"show": "true"})
        assert result.get("_skip") is not True

    def test_render_template(self):
        template = {
            "canvas": {
                "preset": "instagram_post",
                "background": "#FFFFFF",
            },
            "elements": [
                {"type": "text", "text": "{{title}}", "position": "100px, 100px"},
            ],
        }
        result = self.renderer.render_template(template, {"title": "Test"})
        assert result["canvas"]["size"] == (1080, 1080)
        assert len(result["elements"]) == 1
        assert result["elements"][0]["text"] == "Test"

    def test_validate_template(self):
        try:
            self.renderer._validate_template("not a dict")
            assert False
        except TemplateError:
            pass

        try:
            self.renderer._validate_template({})
            assert False
        except TemplateError:
            pass


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
