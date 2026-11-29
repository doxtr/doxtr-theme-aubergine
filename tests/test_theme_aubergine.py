"""Tests for doxtr-theme-aubergine palette contrast, guidance, and orchestrator fallback."""

from __future__ import annotations

import sys
from pathlib import Path
from types import ModuleType

from sphinx.application import Sphinx

from doxtr_theme_aubergine import (
    AUBERGINE_DARK_PALETTE,
    AUBERGINE_LIGHT_PALETTE,
    AUBERGINE_THEME_SPEC,
)
from doxtr_theme_core import get_active_theme, get_ai_style_guidance, get_contrast_ratio


def test_aubergine_palettes_meet_wcag_aa_contrast() -> None:
    light = AUBERGINE_LIGHT_PALETTE.to_semantic_dict()
    for key in ("primary", "secondary", "accent", "info", "success", "warning", "danger", "text", "text_muted"):
        ratio = get_contrast_ratio(light[key], light["page"])
        assert ratio >= 4.5, f"Light palette key '{key}' ({light[key]}) failed AA vs {light['page']}: {ratio:.2f}"

    dark = AUBERGINE_DARK_PALETTE.to_semantic_dict()
    for key in ("primary", "secondary", "accent", "info", "success", "warning", "danger", "text", "text_muted"):
        ratio = get_contrast_ratio(dark[key], dark["page"])
        assert ratio >= 4.5, f"Dark palette key '{key}' ({dark[key]}) failed AA vs {dark['page']}: {ratio:.2f}"

    assert AUBERGINE_THEME_SPEC.fonts.sans_font == "Ubuntu"
    guidance = get_ai_style_guidance("aubergine")
    assert "Aubergine Hierarchy" in guidance
    assert "#5B21B6" in guidance


def test_aubergine_fallback_to_core_and_custom_user_renderer(tmp_path: Path, monkeypatch) -> None:
    core_html = ModuleType("doxtr_html_theme_core")
    core_html.setup = lambda app: {"version": "0.1"}  # type: ignore[attr-defined]
    core_pdf = ModuleType("doxtr_pdf_theme_core")
    core_pdf.setup = lambda app: {"version": "0.1"}  # type: ignore[attr-defined]
    user_html = ModuleType("doxtr_html_theme_user")
    user_html.setup = lambda app: {"version": "0.1"}  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "doxtr_html_theme_core", core_html)
    monkeypatch.setitem(sys.modules, "doxtr_pdf_theme_core", core_pdf)
    monkeypatch.setitem(sys.modules, "doxtr_html_theme_user", user_html)

    # Fallback to -core when autoload disabled
    src1 = tmp_path / "src1"
    src1.mkdir()
    (src1 / "conf.py").write_text(
        "project = 'Aub1'\nextensions = ['doxtr_theme_aubergine']\ndoxtr_autoload_renderers = False\n"
        "html_theme = 'basic'\n",
        encoding="utf-8",
    )
    (src1 / "index.rst").write_text("Aub1\n====\n", encoding="utf-8")
    app1 = Sphinx(str(src1), str(src1), str(tmp_path / "out1"), str(tmp_path / "dt1"), buildername="html")
    assert "doxtr_html_theme_core" in app1.extensions
    assert get_active_theme(app1.config).name == "aubergine"
    assert app1.config.doxtr_resolved_semantic_palette["primary"] == "#5B21B6"

    # Custom -user HTML renderer preserves user theme while inheriting Aubergine palette & fonts
    src2 = tmp_path / "src2"
    src2.mkdir()
    (src2 / "conf.py").write_text(
        "project = 'Aub2'\nextensions = ['doxtr_theme_aubergine', 'doxtr_html_theme_user']\nhtml_theme = 'basic'\n",
        encoding="utf-8",
    )
    (src2 / "index.rst").write_text("Aub2\n====\n", encoding="utf-8")
    app2 = Sphinx(str(src2), str(src2), str(tmp_path / "out2"), str(tmp_path / "dt2"), buildername="html")
    assert "doxtr_html_theme_user" in app2.extensions
    assert app2.config.html_theme == "basic"
    assert app2.config.doxtr_resolved_semantic_palette["accent"] == "#C2410C"
    assert app2.config.doxtr_theme_defaults["semantic_palette"]["primary"] == "#5B21B6"
    assert app2.config.doxtr_theme_defaults["globals"]["light"]["mono_font"] == "Ubuntu Mono"
