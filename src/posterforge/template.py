"""
Template engine for poster design.
Supports YAML-based template definitions with variables, conditions, and loops.
"""

import os
import csv
import re
import math
from typing import Any, Dict, List, Optional, Tuple

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

from .colors import Color, hex_to_rgb_tuple, hex_to_rgba_tuple, get_palette


class TemplateError(Exception):
    """Raised when template parsing or rendering fails."""
    pass


class TemplateVariable:
    """Handles variable substitution in template strings."""

    @staticmethod
    def substitute(text: str, variables: Dict[str, Any]) -> str:
        """Replace {{variable}} placeholders with values."""
        if not text or not variables:
            return text or ""

        def replacer(match):
            key = match.group(1).strip()
            # Support nested dict access: {{user.name}}
            keys = key.split(".")
            value = variables
            for k in keys:
                if isinstance(value, dict):
                    value = value.get(k, match.group(0))
                else:
                    return match.group(0)
            return str(value)

        return re.sub(r"\{\{(.+?)\}\}", replacer, str(text))

    @staticmethod
    def evaluate_condition(condition: str, variables: Dict[str, Any]) -> bool:
        """Evaluate a simple condition string."""
        condition = condition.strip()
        # Handle {{var}} in conditions
        condition = TemplateVariable.substitute(condition, variables)

        # Simple equality check
        if "==" in condition:
            left, right = condition.split("==", 1)
            return left.strip() == right.strip()
        elif "!=" in condition:
            left, right = condition.split("!=", 1)
            return left.strip() != right.strip()
        else:
            # Truthy check
            return bool(condition and condition.lower() not in ("false", "0", "none", ""))


class TemplateRenderer:
    """Renders poster designs from template definitions."""

    # Standard poster sizes
    SIZES = {
        "instagram_post": (1080, 1080),
        "instagram_story": (1080, 1920),
        "twitter_header": (1500, 500),
        "facebook_cover": (820, 312),
        "youtube_thumbnail": (1280, 720),
        "a4_portrait": (2480, 3508),
        "a4_landscape": (3508, 2480),
        "presentation_16_9": (1920, 1080),
        "presentation_4_3": (1440, 1080),
        "business_card": (1050, 600),
        "flyer_a5": (1748, 2480),
        "square_medium": (800, 800),
        "banner_wide": (1200, 400),
    }

    def __init__(self):
        self.variables: Dict[str, Any] = {}
        self.data_rows: List[Dict[str, Any]] = []

    def load_yaml(self, yaml_path: str) -> Dict[str, Any]:
        """Load template definition from YAML file."""
        if not HAS_YAML:
            raise TemplateError(
                "PyYAML is required for YAML template loading. "
                "Install it with: pip install pyyaml"
            )
        if not os.path.exists(yaml_path):
            raise TemplateError(f"Template file not found: {yaml_path}")

        with open(yaml_path, "r", encoding="utf-8") as f:
            template = yaml.safe_load(f)

        self._validate_template(template)
        return template

    def load_json(self, json_str: str) -> Dict[str, Any]:
        """Load template definition from JSON string."""
        import json
        template = json.loads(json_str)
        self._validate_template(template)
        return template

    def _validate_template(self, template: Dict[str, Any]) -> None:
        """Validate template structure."""
        if not isinstance(template, dict):
            raise TemplateError("Template must be a dictionary")
        if "canvas" not in template:
            raise TemplateError("Template must have a 'canvas' section")

    def set_variables(self, variables: Dict[str, Any]) -> None:
        """Set template variables for substitution."""
        self.variables.update(variables)

    def load_csv_data(self, csv_path: str) -> List[Dict[str, Any]]:
        """Load data from CSV file for batch generation."""
        self.data_rows = []
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.data_rows.append(dict(row))
        return self.data_rows

    def get_canvas_size(self, template: Dict[str, Any]) -> Tuple[int, int]:
        """Get canvas dimensions from template."""
        canvas = template.get("canvas", {})
        preset = canvas.get("preset", "square_medium")
        width = canvas.get("width")
        height = canvas.get("height")

        if width and height:
            return (int(width), int(height))
        elif preset in self.SIZES:
            return self.SIZES[preset]
        else:
            return self.SIZES["square_medium"]

    def resolve_color(self, color_spec: Any, variables: Dict[str, Any] = None) -> Tuple[int, int, int]:
        """Resolve a color specification to RGB tuple."""
        if variables is None:
            variables = self.variables

        if isinstance(color_spec, str):
            # Check for palette reference: palette:name[index]
            palette_match = re.match(r"palette:(\w+)\[(\d+)\]", color_spec)
            if palette_match:
                palette_name = palette_match.group(1)
                index = int(palette_match.group(2))
                palette = get_palette(palette_name)
                if palette:
                    colors = palette["colors"]
                    if 0 <= index < len(colors):
                        return hex_to_rgb_tuple(colors[index])

            # Check for palette special keys
            if color_spec.startswith("palette:"):
                parts = color_spec.split(":")
                if len(parts) >= 3:
                    palette_name = parts[1]
                    key = parts[2]
                    palette = get_palette(palette_name)
                    if palette and key in palette:
                        return hex_to_rgb_tuple(palette[key])

            # Variable substitution
            resolved = TemplateVariable.substitute(color_spec, variables)
            return hex_to_rgb_tuple(resolved)

        elif isinstance(color_spec, (list, tuple)) and len(color_spec) == 3:
            return tuple(int(c) for c in color_spec)

        return (255, 255, 255)

    def resolve_position(self, pos_spec: Any, canvas_size: Tuple[int, int],
                         variables: Dict[str, Any] = None) -> Tuple[int, int]:
        """Resolve position specification to pixel coordinates."""
        if variables is None:
            variables = self.variables

        if isinstance(pos_spec, str):
            pos_str = TemplateVariable.substitute(pos_spec, variables)
            parts = pos_str.replace(" ", "").split(",")

            x_str, y_str = parts[0], parts[1] if len(parts) > 1 else "0"
            x = self._parse_dimension(x_str, canvas_size[0])
            y = self._parse_dimension(y_str, canvas_size[1])
            return (x, y)

        elif isinstance(pos_spec, (list, tuple)) and len(pos_spec) >= 2:
            return (int(pos_spec[0]), int(pos_spec[1]))

        return (0, 0)

    def _parse_dimension(self, dim_str: str, total: int) -> int:
        """Parse dimension string (px, %, or auto keywords)."""
        dim_str = dim_str.strip().lower()

        if dim_str == "center":
            return total // 2
        elif dim_str == "left" or dim_str == "top":
            return 0
        elif dim_str == "right" or dim_str == "bottom":
            return total
        elif dim_str.endswith("%"):
            return int(float(dim_str[:-1]) / 100 * total)
        elif dim_str.endswith("px"):
            return int(dim_str[:-2])
        else:
            try:
                return int(dim_str)
            except ValueError:
                return 0

    def resolve_font_size(self, size_spec: Any, canvas_size: Tuple[int, int] = None) -> int:
        """Resolve font size specification."""
        if isinstance(size_spec, (int, float)):
            return int(size_spec)
        elif isinstance(size_spec, str):
            size_str = size_spec.strip().lower()
            if size_str.endswith("%") and canvas_size:
                return int(float(size_str[:-1]) / 100 * min(canvas_size))
            elif size_str.endswith("px"):
                return int(size_str[:-2])
            else:
                try:
                    return int(float(size_str))
                except ValueError:
                    return 24
        return 24

    def render_element(self, element: Dict[str, Any], canvas_size: Tuple[int, int],
                       variables: Dict[str, Any] = None) -> Dict[str, Any]:
        """Resolve and render a single template element."""
        if variables is None:
            variables = self.variables

        element_type = element.get("type", "text")
        resolved = {"type": element_type}

        # Resolve common properties
        if "color" in element:
            resolved["color"] = self.resolve_color(element["color"], variables)
        if "bg_color" in element:
            resolved["bg_color"] = self.resolve_color(element["bg_color"], variables)
        if "position" in element:
            resolved["position"] = self.resolve_position(element["position"], canvas_size, variables)
        if "size" in element:
            resolved["size"] = self.resolve_position(element["size"], canvas_size, variables)
        if "font_size" in element:
            resolved["font_size"] = self.resolve_font_size(element["font_size"], canvas_size)

        # Resolve text content
        if "text" in element:
            resolved["text"] = TemplateVariable.substitute(element["text"], variables)
        if "content" in element:
            resolved["content"] = TemplateVariable.substitute(str(element["content"]), variables)

        # Copy through other properties
        for key in ["font", "bold", "italic", "align", "anchor", "radius",
                     "opacity", "border", "border_color", "border_width",
                     "shadow", "line_spacing", "max_width", "gradient"]:
            if key in element:
                resolved[key] = element[key]

        # Handle conditional rendering
        if "condition" in element:
            if not TemplateVariable.evaluate_condition(element["condition"], variables):
                resolved["_skip"] = True

        return resolved

    def render_template(self, template: Dict[str, Any],
                        variables: Dict[str, Any] = None) -> Dict[str, Any]:
        """Fully resolve a template with given variables."""
        if variables:
            self.set_variables(variables)

        canvas_size = self.get_canvas_size(template)
        canvas_config = template.get("canvas", {})

        # Resolve background
        bg_color = (255, 255, 255)
        if "background" in canvas_config:
            bg_color = self.resolve_color(canvas_config["background"])

        # Resolve gradient background
        gradient = None
        if "gradient" in canvas_config:
            gradient = canvas_config["gradient"]

        result = {
            "canvas": {
                "size": canvas_size,
                "background": bg_color,
                "gradient": gradient,
            },
            "elements": [],
        }

        # Render all elements
        for element in template.get("elements", []):
            rendered = self.render_element(element, canvas_size)
            if not rendered.get("_skip"):
                result["elements"].append(rendered)

        return result
