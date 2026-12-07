"""Tests for doxtr-theme-aubergine palette contrast, guidance, and orchestrator fallback."""

from __future__ import annotations

import sys
from pathlib import Path
from types import ModuleType

from sphinx.application import Sphinx

from doxtr_theme_aubergine import (
    AUBERGINE_DARK_PALETTE,
    AUBERGINE_EPUB_OPTIONS,
    AUBERGINE_LIGHT_PALETTE,
    AUBERGINE_THEME_SPEC,
    FONTS_DIR,
)
from doxtr_theme_core import (
    collect_font_files,
    collect_theme_fonts,
    find_unbundled_css_fonts,
    generate_css_font_faces,
    get_active_theme,
    get_ai_style_guidance,
    get_contrast_ratio,
    validate_font_files,
)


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


def test_aubergine_fallback_to_core_and_custom_user_layout(tmp_path: Path, monkeypatch) -> None:
    core_html = ModuleType("doxtr_html_layout_core")
    core_html.setup = lambda app: {"version": "0.1"}  # type: ignore[attr-defined]
    core_pdf = ModuleType("doxtr_pdf_layout_core")
    core_pdf.setup = lambda app: {"version": "0.1"}  # type: ignore[attr-defined]
    user_html = ModuleType("doxtr_html_layout_user")
    user_html.setup = lambda app: {"version": "0.1"}  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "doxtr_html_layout_core", core_html)
    monkeypatch.setitem(sys.modules, "doxtr_pdf_layout_core", core_pdf)
    monkeypatch.setitem(sys.modules, "doxtr_html_layout_user", user_html)

    assert AUBERGINE_THEME_SPEC.default_layout == "atlas"

    # Fallback to layout-core when autoload disabled
    src1 = tmp_path / "src1"
    src1.mkdir()
    (src1 / "conf.py").write_text(
        "project = 'Aub1'\nextensions = ['doxtr_theme_aubergine']\ndoxtr_autoload_layouts = False\n"
        "html_theme = 'basic'\n",
        encoding="utf-8",
    )
    (src1 / "index.rst").write_text("Aub1\n====\n", encoding="utf-8")
    app1 = Sphinx(str(src1), str(src1), str(tmp_path / "out1"), str(tmp_path / "dt1"), buildername="html")
    assert "doxtr_html_layout_core" in app1.extensions
    assert get_active_theme(app1.config).name == "aubergine"
    assert app1.config.doxtr_resolved_semantic_palette["primary"] == "#5B21B6"

    # Custom -user HTML layout preserves user theme while inheriting Aubergine palette & fonts
    src2 = tmp_path / "src2"
    src2.mkdir()
    (src2 / "conf.py").write_text(
        "project = 'Aub2'\nextensions = ['doxtr_theme_aubergine', 'doxtr_html_layout_user']\nhtml_theme = 'basic'\n",
        encoding="utf-8",
    )
    (src2 / "index.rst").write_text("Aub2\n====\n", encoding="utf-8")
    app2 = Sphinx(str(src2), str(src2), str(tmp_path / "out2"), str(tmp_path / "dt2"), buildername="html")
    assert "doxtr_html_layout_user" in app2.extensions
    assert app2.config.html_theme == "basic"
    assert app2.config.doxtr_resolved_semantic_palette["accent"] == "#C2410C"
    assert app2.config.doxtr_theme_defaults["semantic_palette"]["primary"] == "#5B21B6"
    assert app2.config.doxtr_theme_defaults["globals"]["light"]["mono_font"] == "Ubuntu Mono"
    assert app2.config.doxtr_theme_defaults["title_page"]["page_color"] == "dd:dark_aubergine"
    assert app2.config.doxtr_theme_defaults["draft"]["color"] == "#77295350"


def test_aubergine_bundles_ubuntu_and_ubuntu_mono_fonts(monkeypatch) -> None:
    from types import SimpleNamespace

    assert (FONTS_DIR / "LICENCE.txt").is_file()
    ttf_files = sorted(p.name for p in FONTS_DIR.glob("*.ttf"))
    assert len(ttf_files) == 12
    assert {
        "Ubuntu-Light.ttf",
        "Ubuntu-LightItalic.ttf",
        "Ubuntu-Regular.ttf",
        "Ubuntu-Italic.ttf",
        "Ubuntu-Medium.ttf",
        "Ubuntu-MediumItalic.ttf",
        "Ubuntu-Bold.ttf",
        "Ubuntu-BoldItalic.ttf",
        "UbuntuMono-Regular.ttf",
        "UbuntuMono-Italic.ttf",
        "UbuntuMono-Bold.ttf",
        "UbuntuMono-BoldItalic.ttf",
    } == set(ttf_files)

    # Also verify collection succeeds cleanly even when fonttools is absent (as in lean CI)
    monkeypatch.setitem(sys.modules, "fontTools", None)
    monkeypatch.setitem(sys.modules, "fontTools.ttLib", None)

    cfg = SimpleNamespace(doxtr_fonts={})
    reg = collect_theme_fonts(cfg, spec=AUBERGINE_THEME_SPEC)
    assert [e["name"] for e in reg] == ["Ubuntu", "Ubuntu Mono"]
    files = collect_font_files(reg)
    assert len(files) == 12
    assert all(Path(f).is_file() for f in files)
    validate_font_files(reg)
    assert find_unbundled_css_fonts(AUBERGINE_THEME_SPEC, reg) == []

    font_faces = generate_css_font_faces(reg, url_prefix="fonts/")
    for expected in (
        "font-family: 'Ubuntu';",
        "Ubuntu-Light.ttf",
        "Ubuntu-Medium.ttf",
        "Ubuntu-Regular.ttf",
        "Ubuntu-Bold.ttf",
        "font-weight: 300;",
        "font-weight: 500;",
        "font-family: 'Ubuntu Mono';",
        "UbuntuMono-Regular.ttf",
        "UbuntuMono-Bold.ttf",
    ):
        assert expected in font_faces

    assert AUBERGINE_EPUB_OPTIONS["embed_fonts"] is True
    assert AUBERGINE_THEME_SPEC.epub_options["embed_fonts"] is True
    assert AUBERGINE_THEME_SPEC.epub_options["cover_style"]["light"]["background_color"] == "#2C001E"
    assert AUBERGINE_THEME_SPEC.epub_options["cover_style"]["dark"]["background_color"] == "#1A1120"


def test_aubergine_atlas_layouts_integration_when_installed(tmp_path: Path) -> None:
    import importlib.util

    if importlib.util.find_spec("doxtr_pdf_layout_atlas") is not None:
        src_p = tmp_path / "aub_atlas_pdf"
        out_p = tmp_path / "out_aub_atlas_pdf"
        src_p.mkdir()
        (src_p / "conf.py").write_text(
            "project = 'Aubergine Atlas PDF'\nextensions = ['doxtr_theme_aubergine']\n"
            "latex_documents = [('index', 'aub_atlas.tex', 'Aubergine Atlas PDF', 'Doxtr', 'manual')]\n",
            encoding="utf-8",
        )
        (src_p / "index.rst").write_text("Aubergine Atlas\n===============\n\nBody.\n", encoding="utf-8")
        app_p = Sphinx(str(src_p), str(src_p), str(out_p), str(tmp_path / "dt_p"), buildername="latex")
        assert "doxtr_pdf_layout_atlas" in app_p.extensions
        assert app_p.config.doxtr_theme_defaults["title_page"]["page_color"] == "dd:dark_aubergine"
        assert app_p.config.doxtr_theme_defaults["draft"]["color"] == "#77295350"
        app_p.build()
        tex = (out_p / "aub_atlas.tex").read_text(encoding="utf-8")
        assert len(list(out_p.glob("Ubuntu*.ttf"))) == 12
        assert r"\definecolor{titlepagecolor}" in tex

    if importlib.util.find_spec("doxtr_html_layout_atlas") is not None:
        src_h = tmp_path / "aub_atlas_html"
        out_h = tmp_path / "out_aub_atlas_html"
        src_h.mkdir()
        (src_h / "conf.py").write_text(
            "project = 'Aubergine Atlas HTML'\nextensions = ['doxtr_theme_aubergine']\n",
            encoding="utf-8",
        )
        (src_h / "index.rst").write_text("Aubergine HTML\n==============\n\nBody.\n", encoding="utf-8")
        app_h = Sphinx(str(src_h), str(src_h), str(out_h), str(tmp_path / "dt_h"), buildername="html")
        assert app_h.config.html_theme == "doxtr_atlas"
        assert "doxtr_html_layout_atlas" in app_h.extensions
        app_h.build()
        assert "--dd-primary: #5B21B6;" in (out_h / "_static" / "doxtr-tokens.css").read_text(encoding="utf-8")

    if importlib.util.find_spec("doxtr_epub_layout_atlas") is not None:
        src_e = tmp_path / "aub_atlas_epub"
        out_e = tmp_path / "out_aub_atlas_epub"
        src_e.mkdir()
        (src_e / "conf.py").write_text(
            "project = 'Aubergine Atlas EPUB'\nextensions = ['doxtr_theme_aubergine']\nepub_basename = 'aub_ep'\n",
            encoding="utf-8",
        )
        (src_e / "index.rst").write_text("Aubergine EPUB\n==============\n\nBody.\n", encoding="utf-8")
        app_e = Sphinx(str(src_e), str(src_e), str(out_e), str(tmp_path / "dt_e"), buildername="epub")
        assert app_e.config.epub_theme == "doxtr_epub_atlas"
        assert "doxtr_epub_layout_atlas" in app_e.extensions
        app_e.build()
        import zipfile

        with zipfile.ZipFile(out_e / "aub_ep.epub") as zf:
            tokens = zf.read("_static/doxtr-epub-tokens.css").decode("utf-8")
            assert "#5B21B6" in tokens
            assert any(n.endswith("Ubuntu-Regular.ttf") for n in zf.namelist())
