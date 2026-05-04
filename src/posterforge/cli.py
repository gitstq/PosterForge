"""
PosterForge CLI - Main command-line interface.
"""

import argparse
import json
import os
import sys
import csv
from typing import Dict, Any, Optional

from . import __version__
from .template import TemplateRenderer, TemplateError
from .renderer import ImageRenderer, RenderError
from .colors import (
    list_palettes, get_palette, generate_scheme,
    blend_colors, Color, ColorScheme
)
from .templates.builtin import get_builtin_templates
from .ai import AIGenerator


def cmd_create(args):
    """Create a poster from a template."""
    renderer = TemplateRenderer()

    # Load template
    if args.template in get_builtin_templates():
        template = get_builtin_templates()[args.template]
    elif args.template.endswith((".yaml", ".yml")):
        template = renderer.load_yaml(args.template)
    elif os.path.exists(args.template):
        with open(args.template, "r", encoding="utf-8") as f:
            template = renderer.load_json(f.read())
    else:
        print(f"❌ Template not found: {args.template}")
        print(f"   Available built-in: {', '.join(get_builtin_templates().keys())}")
        sys.exit(1)

    # Load variables
    variables = {}
    if args.variables:
        if args.variables.endswith(".json"):
            with open(args.variables, "r", encoding="utf-8") as f:
                variables = json.load(f)
        else:
            # Parse key=value pairs
            for pair in args.variables.split(","):
                if "=" in pair:
                    k, v = pair.split("=", 1)
                    variables[k.strip()] = v.strip()

    # Override with individual args
    if args.headline:
        variables["headline"] = args.headline
    if args.subheadline:
        variables["subheadline"] = args.subheadline
    if args.body:
        variables["body"] = args.body
    if args.cta:
        variables["cta"] = args.cta

    # Render template
    rendered = renderer.render_template(template, variables)

    # Generate image
    try:
        img_renderer = ImageRenderer()
        output = args.output or "output.png"
        img_renderer.render(rendered, output, format=args.format, quality=args.quality)
        print(f"✅ Poster created: {output}")
        print(f"   Size: {rendered['canvas']['size'][0]}x{rendered['canvas']['size'][1]}")
        print(f"   Format: {args.format}")
    except RenderError as e:
        print(f"❌ Render failed: {e}")
        sys.exit(1)


def cmd_batch(args):
    """Batch generate posters from CSV data."""
    renderer = TemplateRenderer()

    # Load template
    if args.template in get_builtin_templates():
        template = get_builtin_templates()[args.template]
    elif args.template.endswith((".yaml", ".yml")):
        template = renderer.load_yaml(args.template)
    else:
        print(f"❌ Template not found: {args.template}")
        sys.exit(1)

    # Load CSV data
    data_rows = renderer.load_csv_data(args.data)
    if not data_rows:
        print(f"❌ No data found in: {args.data}")
        sys.exit(1)

    print(f"📊 Loaded {len(data_rows)} rows from {args.data}")

    # Ensure output directory exists
    output_dir = args.output_dir or "output"
    os.makedirs(output_dir, exist_ok=True)

    # Generate posters
    img_renderer = ImageRenderer()
    success = 0
    for i, row in enumerate(data_rows):
        try:
            rendered = renderer.render_template(template, row)
            filename = args.filename_pattern or "poster_{{index}}.png"
            filename = filename.replace("{{index}}", str(i + 1))
            for key, value in row.items():
                filename = filename.replace(f"{{{{{key}}}}}", str(value))

            output_path = os.path.join(output_dir, filename)
            img_renderer.render(rendered, output_path, format=args.format, quality=args.quality)
            print(f"  ✅ [{i + 1}/{len(data_rows)}] {output_path}")
            success += 1
        except Exception as e:
            print(f"  ❌ [{i + 1}/{len(data_rows)}] Failed: {e}")

    print(f"\n🎉 Batch complete: {success}/{len(data_rows)} posters generated")


def cmd_palette(args):
    """Show or generate color palettes."""
    if args.list:
        print("🎨 Available Palettes:")
        print("=" * 50)
        for name in list_palettes():
            p = get_palette(name)
            if p:
                colors_str = " ".join(f"[{c}]" for c in p["colors"])
                print(f"  {name:15s} - {p['name']}")
                print(f"    Colors: {colors_str}")
                print(f"    BG: {p['bg']} | Text: {p['text']}")
                print()
    elif args.generate:
        try:
            colors = generate_scheme(args.generate, args.scheme)
            print(f"🎨 Color Scheme ({args.scheme}) from {args.generate}:")
            for i, c in enumerate(colors):
                print(f"  [{i + 1}] {c}")
        except ValueError as e:
            print(f"❌ {e}")
    elif args.blend:
        try:
            result = blend_colors(args.blend[0], args.blend[1], args.ratio)
            print(f"🎨 Blend {args.blend[0]} + {args.blend[1]} (ratio: {args.ratio}):")
            print(f"  Result: {result}")
        except Exception as e:
            print(f"❌ {e}")


def cmd_ai(args):
    """Generate poster copy using AI."""
    if not args.api_key and not os.environ.get("OPENAI_API_KEY"):
        print("❌ API key required. Set OPENAI_API_KEY or use --api-key")
        sys.exit(1)

    generator = AIGenerator(
        api_key=args.api_key,
        provider=args.provider,
        model=args.model,
        base_url=args.base_url,
    )

    if args.copy:
        print(f"🤖 Generating poster copy for: {args.topic}")
        try:
            copy = generator.generate_poster_copy(
                args.topic, style=args.style, language=args.language
            )
            print(f"\n📝 Generated Copy:")
            print(f"  Headline:    {copy.get('headline', '')}")
            print(f"  Subheadline: {copy.get('subheadline', '')}")
            print(f"  Body:        {copy.get('body', '')}")
            print(f"  CTA:         {copy.get('cta', '')}")

            if args.save:
                with open(args.save, "w", encoding="utf-8") as f:
                    json.dump(copy, f, indent=2, ensure_ascii=False)
                print(f"\n💾 Saved to: {args.save}")
        except RuntimeError as e:
            print(f"❌ {e}")

    elif args.headlines:
        print(f"🤖 Generating headlines for: {args.topic}")
        try:
            headlines = generator.generate_headline(args.topic, count=args.count)
            print(f"\n💡 Headline Options:")
            for i, h in enumerate(headlines, 1):
                print(f"  [{i}] {h}")
        except RuntimeError as e:
            print(f"❌ {e}")

    elif args.colors:
        print(f"🤖 Generating color suggestions for: {args.topic}")
        try:
            colors = generator.generate_color_suggestion(args.topic)
            print(f"\n🎨 Suggested Colors:")
            for key, value in colors.items():
                print(f"  {key:12s}: {value}")
        except RuntimeError as e:
            print(f"❌ {e}")


def cmd_templates(args):
    """List or export built-in templates."""
    templates = get_builtin_templates()

    if args.export:
        name = args.export
        if name not in templates:
            print(f"❌ Template not found: {name}")
            print(f"   Available: {', '.join(templates.keys())}")
            sys.exit(1)

        output = args.output or f"{name}.json"
        with open(output, "w", encoding="utf-8") as f:
            json.dump(templates[name], f, indent=2, ensure_ascii=False)
        print(f"✅ Template exported: {output}")
    else:
        print("📋 Built-in Templates:")
        print("=" * 50)
        for name, tmpl in templates.items():
            canvas = tmpl.get("canvas", {})
            preset = canvas.get("preset", "custom")
            size_desc = f"{preset}"
            if "width" in canvas and "height" in canvas:
                size_desc = f"{canvas['width']}x{canvas['height']}"
            elem_count = len(tmpl.get("elements", []))
            print(f"  {name:20s} - {size_desc:25s} ({elem_count} elements)")


def cmd_info(args):
    """Show system information."""
    print("🎨 PosterForge - AI-Powered Poster Design CLI")
    print("=" * 50)
    print(f"  Version:     {__version__}")
    print(f"  Python:      {sys.version.split()[0]}")

    # Check dependencies
    try:
        from PIL import Image
        print(f"  Pillow:      ✅ {Image.__version__}")
    except ImportError:
        print(f"  Pillow:      ❌ Not installed")

    try:
        import yaml
        print(f"  PyYAML:      ✅ {yaml.__version__}")
    except ImportError:
        print(f"  PyYAML:      ⚠️  Optional (for YAML templates)")

    try:
        import qrcode
        print(f"  qrcode:      ✅ {qrcode.__version__}")
    except ImportError:
        print(f"  qrcode:      ⚠️  Optional (for QR code elements)")

    try:
        import openai
        print(f"  openai:      ✅ {openai.__version__}")
    except ImportError:
        print(f"  openai:      ⚠️  Optional (for AI features)")

    print(f"\n  Templates:    {len(get_builtin_templates())} built-in")
    print(f"  Palettes:     {len(list_palettes())} built-in")
    print(f"  Sizes:        {len(TemplateRenderer.SIZES)} presets")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="posterforge",
        description="🎨 PosterForge - Lightweight AI-Powered Poster & Card Design CLI Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  posterforge create minimal_card --headline "Hello World" --subheadline "Welcome to the future" -o poster.png
  posterforge create gradient_hero --variables data.json -o hero.jpg --format JPEG
  posterforge batch event_poster --data events.csv --output-dir ./posters
  posterforge palette --list
  posterforge palette --generate "#FF6B6B" --scheme triadic
  posterforge ai --copy --topic "Summer Sale 2025" --style bold --save copy.json
  posterforge templates --export minimal_card -o my_template.json
        """,
    )
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # create command
    p_create = subparsers.add_parser("create", help="Create a poster from template")
    p_create.add_argument("template", help="Template name or file path")
    p_create.add_argument("-o", "--output", help="Output file path")
    p_create.add_argument("--format", default="PNG", choices=["PNG", "JPEG", "JPG", "WEBP"],
                          help="Output format (default: PNG)")
    p_create.add_argument("--quality", type=int, default=95, help="Output quality (1-100)")
    p_create.add_argument("--variables", help="Variables as JSON file or key=value pairs")
    p_create.add_argument("--headline", help="Headline text")
    p_create.add_argument("--subheadline", help="Subheadline text")
    p_create.add_argument("--body", help="Body text")
    p_create.add_argument("--cta", help="Call-to-action text")

    # batch command
    p_batch = subparsers.add_parser("batch", help="Batch generate from CSV data")
    p_batch.add_argument("template", help="Template name or file path")
    p_batch.add_argument("data", help="CSV data file path")
    p_batch.add_argument("--output-dir", default="output", help="Output directory")
    p_batch.add_argument("--filename-pattern", default="poster_{{index}}.png",
                         help="Output filename pattern")
    p_batch.add_argument("--format", default="PNG", choices=["PNG", "JPEG", "JPG", "WEBP"])
    p_batch.add_argument("--quality", type=int, default=95)

    # palette command
    p_palette = subparsers.add_parser("palette", help="Color palette tools")
    p_palette.add_argument("--list", action="store_true", help="List all palettes")
    p_palette.add_argument("--generate", metavar="COLOR", help="Generate scheme from base color")
    p_palette.add_argument("--scheme", default="complementary",
                           choices=["complementary", "analogous", "triadic",
                                    "split_complementary", "monochromatic", "tetradic"],
                           help="Color scheme type")
    p_palette.add_argument("--blend", nargs=2, metavar=("COLOR1", "COLOR2"),
                           help="Blend two colors")
    p_palette.add_argument("--ratio", type=float, default=0.5, help="Blend ratio (0-1)")

    # ai command
    p_ai = subparsers.add_parser("ai", help="AI text generation")
    p_ai.add_argument("--copy", action="store_true", help="Generate poster copy")
    p_ai.add_argument("--headlines", action="store_true", help="Generate headline options")
    p_ai.add_argument("--colors", action="store_true", help="Generate color suggestions")
    p_ai.add_argument("--topic", required=True, help="Poster topic")
    p_ai.add_argument("--style", default="professional",
                       choices=["professional", "casual", "playful", "minimal", "bold"])
    p_ai.add_argument("--language", default="en", help="Output language")
    p_ai.add_argument("--save", help="Save results to JSON file")
    p_ai.add_argument("--api-key", help="LLM API key")
    p_ai.add_argument("--provider", default="openai", help="LLM provider")
    p_ai.add_argument("--model", help="Model name")
    p_ai.add_argument("--base-url", help="Custom API base URL")
    p_ai.add_argument("--count", type=int, default=5, help="Number of headlines to generate")

    # templates command
    p_templates = subparsers.add_parser("templates", help="List or export built-in templates")
    p_templates.add_argument("--export", metavar="NAME", help="Export a template to JSON")
    p_templates.add_argument("-o", "--output", help="Export output path")

    # info command
    subparsers.add_parser("info", help="Show system information")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    commands = {
        "create": cmd_create,
        "batch": cmd_batch,
        "palette": cmd_palette,
        "ai": cmd_ai,
        "templates": cmd_templates,
        "info": cmd_info,
    }

    cmd_func = commands.get(args.command)
    if cmd_func:
        cmd_func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
