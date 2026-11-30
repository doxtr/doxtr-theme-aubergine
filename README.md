# doxtr-theme-aubergine

Central Aubergine corporate identity & theme specification built on `doxtr-theme-core`:

- **Palette (Light & Dark)**: Deep black ink, cobalt blue, burnt orange, and rich violet/aubergine with WCAG AA verified contrast.
- **Typography**: Ubuntu / Ubuntu Sans / Ubuntu Mono across HTML, LaTeX/PDF, and EPUB renderers.
- **Auto-loading & Fallback**: Automatically loads `doxtr-html-theme-aubergine`, `doxtr-pdf-theme-aubergine`, and `doxtr-epub-theme-aubergine` when installed (configurable via `doxtr_autoload_renderers = False` to fall back to `-core`), while letting custom `-user` HTML/PDF/EPUB renderers inherit Aubergine tokens seamlessly.

## Loading Options

- **HTML-only (no `extensions` needed, like `pydata_sphinx_theme`)**:
  ```python
  html_theme = "doxtr_aubergine"  # aliases: "doxtr_html_theme_aubergine", "aubergine"
  ```
- **EPUB-only (no `extensions` needed)**:
  ```python
  epub_theme = "doxtr_epub_aubergine"
  ```
- **Full Multi-Format Suite (HTML + PDF + EPUB)**:
  ```python
  extensions = ["doxtr_theme_aubergine"]
  ```

## Mixing & Matching Layout Themes per Format

Override individual formats while keeping `doxtr_theme_aubergine`, or pair standalone packages per output format:

```python
# Aubergine palette everywhere; Core HTML layout + Aubergine PDF + Core EPUB
extensions = ["doxtr_theme_aubergine"]
html_theme = "doxtr_core"
epub_theme = "doxtr_epub_core"
```

```python
# PyData HTML + Aubergine PDF (third-party HTML stays completely untouched)
extensions = ["doxtr_pdf_theme_aubergine"]
html_theme = "pydata_sphinx_theme"
```
