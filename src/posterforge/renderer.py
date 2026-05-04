"""
Image rendering engine using Pillow.
Converts resolved templates to actual image files.
"""

import os
import math
from typing import Dict, Any, List, Optional, Tuple

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False

from .colors import Color, hex_to_rgb_tuple, hex_to_rgba_tuple
from .template import TemplateRenderer


class RenderError(Exception):
    """Raised when image rendering fails."""
    pass


class TextRenderer:
    """Handles text rendering with wrapping, alignment, and styling."""

    def __init__(self):
        self._font_cache: Dict[str, Any] = {}

    def get_font(self, font_spec: str, size: int) -> Any:
        """Get a font object, with caching."""
        if not HAS_PILLOW:
            raise RenderError("Pillow is required. Install with: pip install Pillow")

        cache_key = f"{font_spec}:{size}"
        if cache_key in self._font_cache:
            return self._font_cache[cache_key]

        # Try to load the specified font
        font_paths = self._get_font_paths(font_spec)
        for path in font_paths:
            if os.path.exists(path):
                try:
                    font = ImageFont.truetype(path, size)
                    self._font_cache[cache_key] = font
                    return font
                except (OSError, IOError):
                    continue

        # Fallback to default font
        try:
            font = ImageFont.truetype("DejaVuSans.ttf", size)
        except (OSError, IOError):
            try:
                font = ImageFont.truetype("Arial.ttf", size)
            except (OSError, IOError):
                font = ImageFont.load_default()

        self._font_cache[cache_key] = font
        return font

    def _get_font_paths(self, font_spec: str) -> List[str]:
        """Get possible font file paths for a font specification."""
        # Map common font names to file paths
        font_map = {
            "sans": ["DejaVuSans.ttf", "Arial.ttf", "Helvetica.ttf", "FreeSans.ttf"],
            "serif": ["DejaVuSerif.ttf", "TimesNewRoman.ttf", "Georgia.ttf", "FreeSerif.ttf"],
            "mono": ["DejaVuSansMono.ttf", "CourierNew.ttf", "Courier.ttf", "FreeMono.ttf"],
            "bold": ["DejaVuSans-Bold.ttf", "Arial-Bold.ttf", "Helvetica-Bold.ttf"],
            "light": ["DejaVuSans-ExtraLight.ttf", "Arial-Light.ttf"],
            "cursive": ["ComicSansMS.ttf", "FreeSerif-Italic.ttf"],
        }

        if font_spec.lower() in font_map:
            return font_map[font_spec.lower()]

        # Try as direct filename
        return [font_spec, f"{font_spec}.ttf", f"{font_spec}.otf"]

    def wrap_text(self, text: str, font: Any, max_width: int,
                  draw: Any) -> List[str]:
        """Wrap text to fit within max_width."""
        if not text:
            return []

        words = text.split()
        lines = []
        current_line = ""

        for word in words:
            test_line = f"{current_line} {word}".strip()
            try:
                bbox = draw.textbbox((0, 0), test_line, font=font)
                text_width = bbox[2] - bbox[0]
            except (AttributeError, TypeError):
                text_width = len(test_line) * (font.size or 12)

            if text_width <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word

        if current_line:
            lines.append(current_line)

        return lines if lines else [""]

    def get_text_dimensions(self, text: str, font: Any, draw: Any) -> Tuple[int, int]:
        """Get the dimensions of rendered text."""
        try:
            bbox = draw.textbbox((0, 0), text, font=font)
            return (bbox[2] - bbox[0], bbox[3] - bbox[1])
        except (AttributeError, TypeError):
            return (len(text) * (font.size or 12), font.size or 12)


class ImageRenderer:
    """Main image rendering engine."""

    def __init__(self):
        if not HAS_PILLOW:
            raise RenderError("Pillow is required. Install with: pip install Pillow")
        self.text_renderer = TextRenderer()

    def render(self, template_data: Dict[str, Any], output_path: str,
               format: str = "PNG", quality: int = 95) -> str:
        """Render a resolved template to an image file."""
        canvas = template_data["canvas"]
        width, height = canvas["size"]
        bg_color = canvas["background"]
        gradient = canvas.get("gradient")

        # Create image with background
        if gradient:
            img = self._create_gradient(width, height, gradient, bg_color)
        else:
            img = Image.new("RGBA", (width, height), bg_color + (255,) if len(bg_color) == 3 else bg_color)

        draw = ImageDraw.Draw(img)

        # Render all elements
        for element in template_data.get("elements", []):
            self._render_element(draw, img, element, (width, height))

        # Convert to RGB if saving as JPEG
        if format.upper() == "JPEG" or format.upper() == "JPG":
            img = img.convert("RGB")

        # Ensure output directory exists
        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

        # Save
        save_kwargs = {}
        if format.upper() in ("JPEG", "JPG"):
            save_kwargs["quality"] = quality
        elif format.upper() == "PNG":
            save_kwargs["optimize"] = True
        elif format.upper() == "WEBP":
            save_kwargs["quality"] = quality

        img.save(output_path, format=format.upper(), **save_kwargs)
        return output_path

    def _create_gradient(self, width: int, height: int,
                         gradient: Dict[str, Any],
                         fallback_color: Tuple[int, int, int]) -> Any:
        """Create an image with gradient background."""
        direction = gradient.get("direction", "vertical")
        colors = gradient.get("colors", [fallback_color, fallback_color])

        # Parse colors
        parsed_colors = []
        for c in colors:
            if isinstance(c, str):
                parsed_colors.append(hex_to_rgb_tuple(c))
            elif isinstance(c, (list, tuple)):
                parsed_colors.append(tuple(int(x) for x in c[:3]))
            else:
                parsed_colors.append(fallback_color)

        if len(parsed_colors) == 1:
            parsed_colors.append(parsed_colors[0])

        img = Image.new("RGBA", (width, height))
        pixels = img.load()

        for y in range(height):
            for x in range(width):
                if direction == "vertical":
                    ratio = y / max(height - 1, 1)
                elif direction == "horizontal":
                    ratio = x / max(width - 1, 1)
                elif direction == "diagonal":
                    ratio = (x + y) / max(width + height - 2, 1)
                elif direction == "radial":
                    cx, cy = width / 2, height / 2
                    max_dist = math.sqrt(cx ** 2 + cy ** 2)
                    dist = math.sqrt((x - cx) ** 2 + (y - cy) ** 2)
                    ratio = min(dist / max_dist, 1.0)
                else:
                    ratio = y / max(height - 1, 1)

                # Interpolate between colors
                n = len(parsed_colors) - 1
                segment = min(int(ratio * n), n - 1)
                segment_ratio = (ratio * n) - segment

                c1 = parsed_colors[segment]
                c2 = parsed_colors[min(segment + 1, n)]
                r = int(c1[0] * (1 - segment_ratio) + c2[0] * segment_ratio)
                g = int(c1[1] * (1 - segment_ratio) + c2[1] * segment_ratio)
                b = int(c1[2] * (1 - segment_ratio) + c2[2] * segment_ratio)
                pixels[x, y] = (r, g, b, 255)

        return img

    def _render_element(self, draw: Any, img: Any, element: Dict[str, Any],
                        canvas_size: Tuple[int, int]) -> None:
        """Render a single element onto the image."""
        element_type = element.get("type", "text")

        renderers = {
            "text": self._render_text,
            "rect": self._render_rect,
            "circle": self._render_circle,
            "line": self._render_line,
            "image": self._render_image_element,
            "qr": self._render_qr,
        }

        renderer = renderers.get(element_type)
        if renderer:
            renderer(draw, img, element, canvas_size)

    def _render_text(self, draw: Any, img: Any, element: Dict[str, Any],
                     canvas_size: Tuple[int, int]) -> None:
        """Render a text element."""
        text = element.get("text", "")
        if not text:
            return

        x, y = element.get("position", (0, 0))
        font_size = element.get("font_size", 24)
        font_name = element.get("font", "sans")
        color = element.get("color", (0, 0, 0))
        bold = element.get("bold", False)
        italic = element.get("italic", False)
        align = element.get("align", "left")
        anchor = element.get("anchor", "la")
        max_width = element.get("max_width", canvas_size[0] - x)
        line_spacing = element.get("line_spacing", 1.2)
        shadow = element.get("shadow", None)

        # Get font
        font_spec = font_name
        if bold:
            font_spec = f"{font_name}-bold" if not font_name.endswith("-bold") else font_name
        font = self.text_renderer.get_font(font_spec, font_size)

        # Wrap text
        lines = self.text_renderer.wrap_text(text, font, max_width, draw)

        # Calculate total text height
        total_height = 0
        line_heights = []
        for line in lines:
            _, lh = self.text_renderer.get_text_dimensions(line, font, draw)
            line_heights.append(lh)
            total_height += lh * line_spacing

        # Render each line
        current_y = y
        for i, line in enumerate(lines):
            lw, _ = self.text_renderer.get_text_dimensions(line, font, draw)

            # Calculate x position based on alignment
            if align == "center":
                line_x = x - lw // 2
            elif align == "right":
                line_x = x - lw
            else:
                line_x = x

            # Render shadow
            if shadow:
                shadow_offset = shadow.get("offset", 2)
                shadow_color = shadow.get("color", (0, 0, 0, 128))
                shadow_blur = shadow.get("blur", 0)
                sx, sy = line_x + shadow_offset, current_y + shadow_offset

                if shadow_blur > 0:
                    shadow_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
                    shadow_draw = ImageDraw.Draw(shadow_layer)
                    shadow_draw.text((sx, sy), line, fill=shadow_color, font=font)
                    shadow_layer = shadow_layer.filter(
                        ImageFilter.GaussianBlur(shadow_blur)
                    )
                    img.paste(Image.alpha_composite(img, shadow_layer))
                else:
                    draw.text((sx, sy), line, fill=shadow_color, font=font)

            # Render text
            text_color = color + (255,) if len(color) == 3 else color
            draw.text((line_x, current_y), line, fill=text_color, font=font)

            current_y += line_heights[i] * line_spacing

    def _render_rect(self, draw: Any, img: Any, element: Dict[str, Any],
                     canvas_size: Tuple[int, int]) -> None:
        """Render a rectangle element."""
        x, y = element.get("position", (0, 0))
        w, h = element.get("size", (100, 100))
        color = element.get("color", (200, 200, 200))
        radius = element.get("radius", 0)
        border = element.get("border", None)
        opacity = element.get("opacity", 1.0)

        fill_color = color + (int(255 * opacity),) if len(color) == 3 else color

        if radius > 0:
            self._draw_rounded_rect(draw, (x, y, x + w, y + h), radius, fill_color)
        else:
            draw.rectangle([x, y, x + w, y + h], fill=fill_color)

        # Draw border
        if border:
            border_width = border.get("width", 1)
            border_color = border.get("color", (0, 0, 0))
            bc = border_color + (255,) if len(border_color) == 3 else border_color
            if radius > 0:
                self._draw_rounded_rect(draw, (x, y, x + w, y + h), radius, None, bc, border_width)
            else:
                draw.rectangle([x, y, x + w, y + h], outline=bc, width=border_width)

    def _draw_rounded_rect(self, draw: Any, bbox: Tuple[int, int, int, int],
                           radius: int, fill=None, outline=None, width: int = 1) -> None:
        """Draw a rounded rectangle."""
        x1, y1, x2, y2 = bbox
        r = min(radius, (x2 - x1) // 2, (y2 - y1) // 2)

        # Draw the main rectangle
        draw.rectangle([x1 + r, y1, x2 - r, y2], fill=fill)
        draw.rectangle([x1, y1 + r, x2, y2 - r], fill=fill)

        # Draw corners
        draw.pieslice([x1, y1, x1 + 2 * r, y1 + 2 * r], 180, 270, fill=fill)
        draw.pieslice([x2 - 2 * r, y1, x2, y1 + 2 * r], 270, 360, fill=fill)
        draw.pieslice([x1, y2 - 2 * r, x1 + 2 * r, y2], 90, 180, fill=fill)
        draw.pieslice([x2 - 2 * r, y2 - 2 * r, x2, y2], 0, 90, fill=fill)

        if outline:
            draw.arc([x1, y1, x1 + 2 * r, y1 + 2 * r], 180, 270, fill=outline, width=width)
            draw.arc([x2 - 2 * r, y1, x2, y1 + 2 * r], 270, 360, fill=outline, width=width)
            draw.arc([x1, y2 - 2 * r, x1 + 2 * r, y2], 90, 180, fill=outline, width=width)
            draw.arc([x2 - 2 * r, y2 - 2 * r, x2, y2], 0, 90, fill=outline, width=width)
            draw.line([x1 + r, y1, x2 - r, y1], fill=outline, width=width)
            draw.line([x1 + r, y2, x2 - r, y2], fill=outline, width=width)
            draw.line([x1, y1 + r, x1, y2 - r], fill=outline, width=width)
            draw.line([x2, y1 + r, x2, y2 - r], fill=outline, width=width)

    def _render_circle(self, draw: Any, img: Any, element: Dict[str, Any],
                       canvas_size: Tuple[int, int]) -> None:
        """Render a circle element."""
        x, y = element.get("position", (0, 0))
        size = element.get("size", (100, 100))
        color = element.get("color", (200, 200, 200))
        opacity = element.get("opacity", 1.0)

        fill_color = color + (int(255 * opacity),) if len(color) == 3 else color
        cx, cy = x + size[0] // 2, y + size[1] // 2
        rx, ry = size[0] // 2, size[1] // 2

        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill_color)

    def _render_line(self, draw: Any, img: Any, element: Dict[str, Any],
                     canvas_size: Tuple[int, int]) -> None:
        """Render a line element."""
        x1, y1 = element.get("position", (0, 0))
        x2, y2 = element.get("end", (100, 100))
        color = element.get("color", (0, 0, 0))
        width = element.get("width", 1)

        line_color = color + (255,) if len(color) == 3 else color
        draw.line([(x1, y1), (x2, y2)], fill=line_color, width=width)

    def _render_image_element(self, draw: Any, img: Any, element: Dict[str, Any],
                              canvas_size: Tuple[int, int]) -> None:
        """Render an image element (overlay)."""
        source = element.get("source", "")
        if not source or not os.path.exists(source):
            return

        x, y = element.get("position", (0, 0))
        size = element.get("size", None)
        opacity = element.get("opacity", 1.0)

        try:
            overlay = Image.open(source)
            if size:
                overlay = overlay.resize(size, Image.Resampling.LANCZOS)

            if opacity < 1.0:
                overlay = overlay.convert("RGBA")
                alpha = overlay.split()[3]
                alpha = alpha.point(lambda p: int(p * opacity))
                overlay.putalpha(alpha)

            if overlay.mode == "RGBA":
                img.paste(overlay, (x, y), overlay)
            else:
                img.paste(overlay, (x, y))
        except (OSError, IOError) as e:
            pass  # Skip invalid images silently

    def _render_qr(self, draw: Any, img: Any, element: Dict[str, Any],
                   canvas_size: Tuple[int, int]) -> None:
        """Render a QR code element."""
        data = element.get("data", "")
        if not data:
            return

        try:
            import qrcode
        except ImportError:
            # Fallback: render a placeholder
            x, y = element.get("position", (0, 0))
            size = element.get("size", (100, 100))
            color = element.get("color", (0, 0, 0))
            draw.rectangle([x, y, x + size[0], y + size[1]], fill=(255, 255, 255))
            draw.rectangle([x + 10, y + 10, x + size[0] - 10, y + size[1] - 10],
                          fill=color)
            return

        x, y = element.get("position", (0, 0))
        size = element.get("size", (100, 100))
        qr_color = element.get("color", (0, 0, 0))

        qr = qrcode.QRCode(box_size=10, border=1)
        qr.add_data(data)
        qr.make(fit=True)
        qr_img = qr.make_image(fill_color=qr_color, back_color="white")

        qr_img = qr_img.resize(size, Image.Resampling.NEAREST)
        if qr_img.mode == "RGBA":
            img.paste(qr_img, (x, y), qr_img)
        else:
            img.paste(qr_img, (x, y))

    def render_to_bytes(self, template_data: Dict[str, Any],
                        format: str = "PNG", quality: int = 95) -> bytes:
        """Render template to bytes instead of file."""
        import io
        canvas = template_data["canvas"]
        width, height = canvas["size"]
        bg_color = canvas["background"]
        gradient = canvas.get("gradient")

        if gradient:
            img = self._create_gradient(width, height, gradient, bg_color)
        else:
            img = Image.new("RGBA", (width, height), bg_color + (255,) if len(bg_color) == 3 else bg_color)

        draw = ImageDraw.Draw(img)
        for element in template_data.get("elements", []):
            self._render_element(draw, img, element, (width, height))

        if format.upper() in ("JPEG", "JPG"):
            img = img.convert("RGB")

        buffer = io.BytesIO()
        save_kwargs = {}
        if format.upper() in ("JPEG", "JPG"):
            save_kwargs["quality"] = quality
        img.save(buffer, format=format.upper(), **save_kwargs)
        return buffer.getvalue()
