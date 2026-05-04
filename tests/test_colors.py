"""Tests for the color module."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from posterforge.colors import (
    Color, ColorScheme, get_palette, list_palettes,
    generate_scheme, blend_colors, hex_to_rgb_tuple, hex_to_rgba_tuple, PALETTES
)


class TestColor:
    def test_from_hex(self):
        c = Color.from_hex("#FF6B6B")
        assert c.r == 255
        assert c.g == 107
        assert c.b == 107

    def test_from_hex_short(self):
        c = Color.from_hex("#F00")
        assert c.r == 255
        assert c.g == 0
        assert c.b == 0

    def test_from_hsl(self):
        c = Color.from_hsl(0, 1.0, 0.5)
        assert c.r == 255
        assert c.g == 0
        assert c.b == 0

    def test_to_hex(self):
        c = Color(255, 107, 107)
        assert c.to_hex() == "#ff6b6b"

    def test_to_rgb(self):
        c = Color(10, 20, 30)
        assert c.to_rgb() == (10, 20, 30)

    def test_to_rgba(self):
        c = Color(10, 20, 30, 200)
        assert c.to_rgba() == (10, 20, 30, 200)

    def test_lighten(self):
        c = Color(100, 100, 100)
        lighter = c.lighten(0.3)
        assert lighter.r > c.r

    def test_darken(self):
        c = Color(100, 100, 100)
        darker = c.darken(0.3)
        assert darker.r < c.r

    def test_contrast_color_light(self):
        c = Color(240, 240, 240)
        contrast = c.contrast_color()
        assert contrast.to_rgb() == (0, 0, 0)

    def test_contrast_color_dark(self):
        c = Color(30, 30, 30)
        contrast = c.contrast_color()
        assert contrast.to_rgb() == (255, 255, 255)

    def test_random(self):
        c = Color.random()
        assert 0 <= c.r <= 255
        assert 0 <= c.g <= 255
        assert 0 <= c.b <= 255


class TestColorScheme:
    def test_complementary(self):
        base = Color.from_hex("#FF0000")
        colors = ColorScheme.complementary(base)
        assert len(colors) == 2
        assert colors[0].to_hex() == "#ff0000"

    def test_analogous(self):
        base = Color.from_hex("#FF0000")
        colors = ColorScheme.analogous(base)
        assert len(colors) == 3

    def test_triadic(self):
        base = Color.from_hex("#FF0000")
        colors = ColorScheme.triadic(base)
        assert len(colors) == 3

    def test_monochromatic(self):
        base = Color.from_hex("#FF0000")
        colors = ColorScheme.monochromatic(base, 5)
        assert len(colors) == 5

    def test_tetradic(self):
        base = Color.from_hex("#FF0000")
        colors = ColorScheme.tetradic(base)
        assert len(colors) == 4


class TestPalettes:
    def test_list_palettes(self):
        palettes = list_palettes()
        assert len(palettes) > 0
        assert "sunset" in palettes
        assert "ocean" in palettes

    def test_get_palette(self):
        p = get_palette("sunset")
        assert p is not None
        assert "colors" in p
        assert "bg" in p
        assert "text" in p
        assert len(p["colors"]) == 5

    def test_get_palette_nonexistent(self):
        p = get_palette("nonexistent_palette_xyz")
        assert p is None


class TestGenerateScheme:
    def test_complementary(self):
        colors = generate_scheme("#FF0000", "complementary")
        assert len(colors) == 2
        assert colors[0] == "#ff0000"

    def test_triadic(self):
        colors = generate_scheme("#FF0000", "triadic")
        assert len(colors) == 3

    def test_invalid_scheme(self):
        try:
            generate_scheme("#FF0000", "invalid")
            assert False, "Should have raised ValueError"
        except ValueError:
            pass


class TestBlendColors:
    def test_blend_equal(self):
        result = blend_colors("#000000", "#FFFFFF", 0.5)
        c = Color.from_hex(result)
        assert 120 <= c.r <= 135

    def test_blend_first(self):
        result = blend_colors("#FF0000", "#0000FF", 0.0)
        assert result == "#ff0000"

    def test_blend_second(self):
        result = blend_colors("#FF0000", "#0000FF", 1.0)
        assert result == "#0000ff"


class TestUtilityFunctions:
    def test_hex_to_rgb_tuple(self):
        assert hex_to_rgb_tuple("#FF6B6B") == (255, 107, 107)

    def test_hex_to_rgba_tuple(self):
        assert hex_to_rgba_tuple("#FF6B6B", 128) == (255, 107, 107, 128)


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
