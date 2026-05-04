"""
Color scheme engine with color theory support.
Provides harmonious color palettes for poster designs.
"""

import colorsys
import random
import math
from typing import List, Tuple, Dict, Optional


class Color:
    """Represents a color with conversion utilities."""

    def __init__(self, r: int, g: int, b: int, a: int = 255):
        self.r = max(0, min(255, r))
        self.g = max(0, min(255, g))
        self.b = max(0, min(255, b))
        self.a = max(0, min(255, a))

    @classmethod
    def from_hex(cls, hex_str: str) -> "Color":
        """Parse hex color string (#RGB or #RRGGBB)."""
        hex_str = hex_str.lstrip("#")
        if len(hex_str) == 3:
            hex_str = "".join(c * 2 for c in hex_str)
        return cls(int(hex_str[0:2], 16), int(hex_str[2:4], 16), int(hex_str[4:6], 16))

    @classmethod
    def from_hsl(cls, h: float, s: float, l: float) -> "Color":
        """Create color from HSL values (0-1 range)."""
        r, g, b = colorsys.hls_to_rgb(h, l, s)
        return cls(int(r * 255), int(g * 255), int(b * 255))

    @classmethod
    def random(cls) -> "Color":
        """Generate a random vibrant color."""
        h = random.random()
        s = random.uniform(0.5, 0.9)
        l = random.uniform(0.3, 0.7)
        return cls.from_hsl(h, s, l)

    def to_hex(self) -> str:
        """Convert to hex string."""
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}"

    def to_rgb(self) -> Tuple[int, int, int]:
        """Return RGB tuple."""
        return (self.r, self.g, self.b)

    def to_rgba(self) -> Tuple[int, int, int, int]:
        """Return RGBA tuple."""
        return (self.r, self.g, self.b, self.a)

    def to_hsl(self) -> Tuple[float, float, float]:
        """Convert to HSL (0-1 range)."""
        h, l, s = colorsys.rgb_to_hls(self.r / 255, self.g / 255, self.b / 255)
        return (h, s, l)

    def lighten(self, amount: float = 0.2) -> "Color":
        """Lighten the color by the given amount (0-1)."""
        h, s, l = self.to_hsl()
        l = min(1.0, l + amount)
        return Color.from_hsl(h, s, l)

    def darken(self, amount: float = 0.2) -> "Color":
        """Darken the color by the given amount (0-1)."""
        h, s, l = self.to_hsl()
        l = max(0.0, l - amount)
        return Color.from_hsl(h, s, l)

    def saturate(self, amount: float = 0.2) -> "Color":
        """Increase saturation by the given amount (0-1)."""
        h, s, l = self.to_hsl()
        s = min(1.0, s + amount)
        return Color.from_hsl(h, s, l)

    def desaturate(self, amount: float = 0.2) -> "Color":
        """Decrease saturation by the given amount (0-1)."""
        h, s, l = self.to_hsl()
        s = max(0.0, s - amount)
        return Color.from_hsl(h, s, l)

    def contrast_color(self) -> "Color":
        """Return black or white depending on luminance."""
        luminance = (0.299 * self.r + 0.587 * self.g + 0.114 * self.b) / 255
        return Color(0, 0, 0) if luminance > 0.5 else Color(255, 255, 255)

    def __repr__(self) -> str:
        return f"Color({self.to_hex()})"


class ColorScheme:
    """Generates harmonious color schemes based on color theory."""

    @staticmethod
    def complementary(base: Color) -> List[Color]:
        """Generate complementary color scheme."""
        h, s, l = base.to_hsl()
        comp_h = (h + 0.5) % 1.0
        return [base, Color.from_hsl(comp_h, s, l)]

    @staticmethod
    def analogous(base: Color, angle: float = 30) -> List[Color]:
        """Generate analogous color scheme."""
        h, s, l = base.to_hsl()
        angle_rad = angle / 360.0
        return [
            Color.from_hsl((h - angle_rad) % 1.0, s, l),
            base,
            Color.from_hsl((h + angle_rad) % 1.0, s, l),
        ]

    @staticmethod
    def triadic(base: Color) -> List[Color]:
        """Generate triadic color scheme."""
        h, s, l = base.to_hsl()
        return [
            base,
            Color.from_hsl((h + 1 / 3) % 1.0, s, l),
            Color.from_hsl((h + 2 / 3) % 1.0, s, l),
        ]

    @staticmethod
    def split_complementary(base: Color) -> List[Color]:
        """Generate split-complementary color scheme."""
        h, s, l = base.to_hsl()
        return [
            base,
            Color.from_hsl((h + 0.333) % 1.0, s, l),
            Color.from_hsl((h + 0.667) % 1.0, s, l),
        ]

    @staticmethod
    def monochromatic(base: Color, steps: int = 5) -> List[Color]:
        """Generate monochromatic color scheme with varying lightness."""
        h, s, l = base.to_hsl()
        colors = []
        for i in range(steps):
            new_l = 0.2 + (0.6 * i / (steps - 1)) if steps > 1 else l
            colors.append(Color.from_hsl(h, s, new_l))
        return colors

    @staticmethod
    def tetradic(base: Color) -> List[Color]:
        """Generate tetradic (rectangle) color scheme."""
        h, s, l = base.to_hsl()
        return [
            base,
            Color.from_hsl((h + 0.25) % 1.0, s, l),
            Color.from_hsl((h + 0.5) % 1.0, s, l),
            Color.from_hsl((h + 0.75) % 1.0, s, l),
        ]


# Predefined professional color palettes
PALETTES: Dict[str, Dict[str, List[str]]] = {
    "sunset": {
        "name": "Sunset Glow",
        "colors": ["#FF6B6B", "#FFA07A", "#FFD93D", "#FF8E53", "#FF5252"],
        "bg": "#1A1A2E",
        "text": "#FFFFFF",
    },
    "ocean": {
        "name": "Deep Ocean",
        "colors": ["#0077B6", "#00B4D8", "#90E0EF", "#CAF0F8", "#023E8A"],
        "bg": "#03045E",
        "text": "#FFFFFF",
    },
    "forest": {
        "name": "Forest Green",
        "colors": ["#2D6A4F", "#40916C", "#52B788", "#74C69D", "#95D5B2"],
        "bg": "#1B4332",
        "text": "#FFFFFF",
    },
    "lavender": {
        "name": "Lavender Dream",
        "colors": ["#7B2CBF", "#9D4EDD", "#C77DFF", "#E0AAFF", "#3C096C"],
        "bg": "#10002B",
        "text": "#FFFFFF",
    },
    "minimal": {
        "name": "Clean Minimal",
        "colors": ["#333333", "#666666", "#999999", "#CCCCCC", "#F5F5F5"],
        "bg": "#FFFFFF",
        "text": "#333333",
    },
    "neon": {
        "name": "Neon Nights",
        "colors": ["#FF006E", "#8338EC", "#3A86FF", "#FFBE0B", "#FB5607"],
        "bg": "#0D0D0D",
        "text": "#FFFFFF",
    },
    "pastel": {
        "name": "Soft Pastel",
        "colors": ["#FFB5A7", "#FCD5CE", "#F8EDEB", "#F9DCC4", "#FEC89A"],
        "bg": "#FFF8F0",
        "text": "#5C4033",
    },
    "corporate": {
        "name": "Corporate Blue",
        "colors": ["#1E3A5F", "#2E5090", "#4A7AB5", "#7BA7CC", "#A8C8E8"],
        "bg": "#FFFFFF",
        "text": "#1E3A5F",
    },
    "warm": {
        "name": "Warm Earth",
        "colors": ["#D4A373", "#CCD5AE", "#E9EDC9", "#FEFAE0", "#FAEDCD"],
        "bg": "#606C38",
        "text": "#FEFAE0",
    },
    "cyberpunk": {
        "name": "Cyberpunk",
        "colors": ["#F72585", "#7209B7", "#3A0CA3", "#4361EE", "#4CC9F0"],
        "bg": "#0B0C10",
        "text": "#66FCF1",
    },
}


def get_palette(name: str) -> Optional[Dict]:
    """Get a predefined palette by name."""
    return PALETTES.get(name.lower())


def list_palettes() -> List[str]:
    """List all available palette names."""
    return list(PALETTES.keys())


def generate_scheme(base_color: str, scheme_type: str = "complementary") -> List[str]:
    """Generate a color scheme from a base color hex string."""
    base = Color.from_hex(base_color)
    generators = {
        "complementary": ColorScheme.complementary,
        "analogous": ColorScheme.analogous,
        "triadic": ColorScheme.triadic,
        "split_complementary": ColorScheme.split_complementary,
        "monochromatic": lambda c: ColorScheme.monochromatic(c, 5),
        "tetradic": ColorScheme.tetradic,
    }
    gen = generators.get(scheme_type.lower())
    if not gen:
        raise ValueError(
            f"Unknown scheme type: {scheme_type}. "
            f"Available: {', '.join(generators.keys())}"
        )
    return [c.to_hex() for c in gen(base)]


def blend_colors(color1: str, color2: str, ratio: float = 0.5) -> str:
    """Blend two hex colors together."""
    c1 = Color.from_hex(color1)
    c2 = Color.from_hex(color2)
    r = int(c1.r * (1 - ratio) + c2.r * ratio)
    g = int(c1.g * (1 - ratio) + c2.g * ratio)
    b = int(c1.b * (1 - ratio) + c2.b * ratio)
    return Color(r, g, b).to_hex()


def hex_to_rgb_tuple(hex_str: str) -> Tuple[int, int, int]:
    """Convert hex string to RGB tuple for Pillow."""
    return Color.from_hex(hex_str).to_rgb()


def hex_to_rgba_tuple(hex_str: str, alpha: int = 255) -> Tuple[int, int, int, int]:
    """Convert hex string to RGBA tuple for Pillow."""
    c = Color.from_hex(hex_str)
    c.a = alpha
    return c.to_rgba()
