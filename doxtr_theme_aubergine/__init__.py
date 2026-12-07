"""Aubergine brand theme specification and multi-layout orchestrator for Doxtr."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from doxtr_theme_core import (
    BrandConfig,
    ColorPalette,
    FontSpec,
    ThemeSpec,
    register_brand_theme,
    setup_brand_theme,
)

__version__ = "0.2.0"

PACKAGE_DIR = Path(__file__).resolve().parent
FONTS_DIR = PACKAGE_DIR / "fonts"

# Canonical Aubergine brand color constants (black / blue / orange / violet)
BLACK = "#111318"
BLUE = "#1D4ED8"
ORANGE = "#C2410C"
ORANGE_VIBRANT = "#EA580C"
VIOLET = "#5B21B6"
AUBERGINE = "#772953"
DARK_AUBERGINE = "#2C001E"
LIGHT_AUBERGINE = "#77216F"
WARM_GREY = "#AEA79F"

AUBERGINE_LIGHT_PALETTE = ColorPalette(
    primary=VIOLET,
    secondary=BLUE,
    accent=ORANGE,
    info=BLUE,
    success="#15803D",
    warning="#B45309",
    danger="#B91C1C",
    page="#FFFFFF",
    text=BLACK,
    text_muted="#3F3A4D",
    surface="#FAF8FC",
    surface_alt="#F2ECF9",
    border="#D5CBE3",
    extra={
        "black": BLACK,
        "blue": BLUE,
        "orange": ORANGE_VIBRANT,
        "violet": VIOLET,
        "aubergine": AUBERGINE,
        "dark_aubergine": DARK_AUBERGINE,
        "light_aubergine": LIGHT_AUBERGINE,
        "warm_grey": WARM_GREY,
    },
)

AUBERGINE_DARK_PALETTE = ColorPalette(
    primary="#C4B5FD",
    secondary="#60A5FA",
    accent="#FB923C",
    info="#60A5FA",
    success="#4ADE80",
    warning="#FBBF24",
    danger="#F87171",
    page="#111015",
    text="#F3F1F8",
    text_muted="#B6AFC7",
    surface="#1A1721",
    surface_alt="#241F2E",
    border="#362F45",
    extra={
        "black": "#111015",
        "blue": "#60A5FA",
        "orange": "#FB923C",
        "violet": "#C4B5FD",
        "aubergine": "#C084FC",
        "dark_aubergine": "#1A1120",
        "light_aubergine": "#D8B4FE",
        "warm_grey": "#A8A0B2",
    },
)

AUBERGINE_FONTS = FontSpec(
    main_font="Ubuntu",
    main_font_options=(
        "UprightFont=Ubuntu-Light.ttf, "
        "BoldFont=Ubuntu-Medium.ttf, "
        "ItalicFont=Ubuntu-LightItalic.ttf, "
        "BoldItalicFont=Ubuntu-MediumItalic.ttf"
    ),
    sans_font="Ubuntu",
    sans_font_options="",
    mono_font="Ubuntu Mono",
    mono_font_options="Scale=1.08",
    main_font_size="11pt",
    css_body_stack="'Ubuntu', 'Ubuntu Sans', system-ui, -apple-system, 'Segoe UI', sans-serif",
    css_heading_stack="'Ubuntu', 'Ubuntu Sans', system-ui, -apple-system, 'Segoe UI', sans-serif",
    css_mono_stack="'Ubuntu Mono', 'Ubuntu Sans Mono', ui-monospace, 'Cascadia Mono', monospace",
    fonts_dirs=(str(FONTS_DIR),),
    registered_families={
        "Ubuntu": {
            "dir": str(FONTS_DIR),
            "upright": "Ubuntu-Regular.ttf",
            "bold": "Ubuntu-Bold.ttf",
            "italic": "Ubuntu-Italic.ttf",
            "bold_italic": "Ubuntu-BoldItalic.ttf",
            "extra_faces": [
                {"file": "Ubuntu-Light.ttf", "weight": 300, "style": "normal"},
                {"file": "Ubuntu-LightItalic.ttf", "weight": 300, "style": "italic"},
                {"file": "Ubuntu-Medium.ttf", "weight": 500, "style": "normal"},
                {"file": "Ubuntu-MediumItalic.ttf", "weight": 500, "style": "italic"},
            ],
        },
        "Ubuntu Mono": {
            "dir": str(FONTS_DIR),
            "upright": "UbuntuMono-Regular.ttf",
            "bold": "UbuntuMono-Bold.ttf",
            "italic": "UbuntuMono-Italic.ttf",
            "bold_italic": "UbuntuMono-BoldItalic.ttf",
            "options": "Scale=1.08",
        },
    },
)

AUBERGINE_PDF_DEFAULTS: dict[str, Any] = {
    "title_page": {
        "page_color": "dd:dark_aubergine",
        "title_color": "dd:#FFFFFF",
        "subtitle_color": "dd:orange",
        "author_color": "dd:#FFFFFF",
        "date_color": "dd:warm_grey",
        "release_version_color": "dd:orange",
    },
    "draft": {
        "color": "#77295350",
    },
}

AUBERGINE_EPUB_OPTIONS: dict[str, Any] = {
    "embed_fonts": True,
    "cover_style": {
        "light": {
            "background_color": DARK_AUBERGINE,
            "surface_color": LIGHT_AUBERGINE,
            "accent_color": ORANGE_VIBRANT,
            "title_color": "#FFFFFF",
            "muted_color": WARM_GREY,
            "subtitle": "Aubergine Edition",
        },
        "dark": {
            "background_color": "#1A1120",
            "surface_color": AUBERGINE,
            "accent_color": "#FB923C",
            "title_color": "#F3F1F8",
            "muted_color": "#B6AFC7",
            "subtitle": "Aubergine Edition",
        },
    },
}

AUBERGINE_BRANDING = BrandConfig(
    name="aubergine",
    display_name="Doxtr Aubergine",
    tagline="Modern technical documentation in black, cobalt blue, warm orange, and aubergine violet.",
    footer_text="Styled with Doxtr Aubergine",
)

AUBERGINE_AI_GUIDANCE = """- **Aubergine Hierarchy**: Reserve **violet** (`dd:primary`) for primary structural headers and active navigation, **cobalt blue** (`dd:secondary` / `dd:info`) for links and informational callouts, **orange** (`dd:accent`) sparingly for highlights/badges, and **deep black** (`dd:text`) on light pages (or `#F3F1F8` on dark `#111015`) for comfortable reading.
- **Typography**: Pair Ubuntu Sans headings with crisp Ubuntu body copy and Ubuntu Mono code blocks; avoid overriding font families inline unless illustrating a monospace token.
- **Dark Mode Consistency**: Always author custom diagrams in both light (`name.drawio`) and dark (`name_dark.drawio`) variants so dark HTML & dark PDF builds remain crisp against `#111015` / `#1A1721` surfaces.
"""

AUBERGINE_THEME_SPEC = ThemeSpec(
    name="aubergine",
    default_layout="atlas",
    light=AUBERGINE_LIGHT_PALETTE,
    dark=AUBERGINE_DARK_PALETTE,
    dark_strategy="auto",
    fonts=AUBERGINE_FONTS,
    pdf_defaults=AUBERGINE_PDF_DEFAULTS,
    branding=AUBERGINE_BRANDING,
    ai_guidance=AUBERGINE_AI_GUIDANCE,
    epub_options=AUBERGINE_EPUB_OPTIONS,
)

register_brand_theme(AUBERGINE_THEME_SPEC)


def setup(app: Any) -> dict[str, Any]:
    """Sphinx entry point: load Aubergine brand spec + configured HTML/PDF/EPUB layouts."""
    register_brand_theme(AUBERGINE_THEME_SPEC)
    resolved = setup_brand_theme(app, "aubergine")
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
        "resolved_layouts": resolved,
    }


__all__ = [
    "__version__",
    "PACKAGE_DIR",
    "FONTS_DIR",
    "BLACK",
    "BLUE",
    "ORANGE",
    "ORANGE_VIBRANT",
    "VIOLET",
    "AUBERGINE",
    "DARK_AUBERGINE",
    "LIGHT_AUBERGINE",
    "WARM_GREY",
    "AUBERGINE_LIGHT_PALETTE",
    "AUBERGINE_DARK_PALETTE",
    "AUBERGINE_FONTS",
    "AUBERGINE_PDF_DEFAULTS",
    "AUBERGINE_EPUB_OPTIONS",
    "AUBERGINE_BRANDING",
    "AUBERGINE_AI_GUIDANCE",
    "AUBERGINE_THEME_SPEC",
    "setup",
]
