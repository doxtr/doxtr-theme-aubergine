# doxtr-theme-aubergine

Central Aubergine corporate identity & color/typography specification built on `doxtr-theme-core`:

- **Palette (Light & Dark)**: Deep black ink, cobalt blue, burnt orange, and rich violet/aubergine with WCAG AA verified contrast.
- **Typography**: Ubuntu / Ubuntu Sans / Ubuntu Mono across HTML, LaTeX/PDF, and EPUB layouts.
- **Two-Axis Layout Selection**: Defaults to the **Atlas** layouts (`doxtr-html-layout-atlas`, `doxtr-pdf-layout-atlas`, `doxtr-epub-layout-atlas`) when installed (configurable via `doxtr_layout = "core"` or `doxtr_autoload_layouts = False` to fall back to `layout-core`), while letting custom `-user` HTML/PDF/EPUB layouts inherit Aubergine tokens seamlessly.

## Loading Options

- **Recommended Suite (HTML + PDF + EPUB)**:
  ```python
  extensions = ["doxtr_theme_aubergine"]
  ```
- **Aubergine Colors with Core Minimalist Layout**:
  ```python
  extensions = ["doxtr_theme_aubergine"]
  doxtr_layout = "core"
  ```
- **Per-Format Layout Pairing**:
  ```python
  extensions = ["doxtr_theme_aubergine"]
  html_theme = "doxtr_core"         # Core HTML layout styled with Aubergine colors
  epub_theme = "doxtr_epub_core"    # Core EPUB layout styled with Aubergine colors
  doxtr_pdf_layout = "atlas"        # Atlas PDF layout styled with Aubergine colors & cover
  ```
- **Third-Party HTML + Aubergine PDF (`pydata_sphinx_theme`)**:
  ```python
  extensions = ["doxtr_theme_aubergine"]
  html_theme = "pydata_sphinx_theme"
  ```

## Preview

Rendered from [doxamples](https://github.com/doxtr/doxamples) with its default Atlas layouts across HTML, EPUB3, and light/dark PDFs.

- **Live Browseable Showcase (HTML + Downloads):** https://doxtr.github.io/doxtr-theme-aubergine/
  - Direct Downloads: [PDF Light](https://doxtr.github.io/doxtr-theme-aubergine/_static/downloads/doxamples-light.pdf) · [PDF Dark](https://doxtr.github.io/doxtr-theme-aubergine/_static/downloads/doxamples-dark.pdf) · [EPUB3 Adaptive](https://doxtr.github.io/doxtr-theme-aubergine/_static/downloads/doxamples.epub) · [EPUB3 Light](https://doxtr.github.io/doxtr-theme-aubergine/_static/downloads/doxamples-light.epub) · [EPUB3 Dark](https://doxtr.github.io/doxtr-theme-aubergine/_static/downloads/doxamples-dark.epub)

| Light Mode | Dark Mode |
| --- | --- |
| ![Aubergine HTML Light](previews/doxamples-aubergine-html-light.png) | ![Aubergine HTML Dark](previews/doxamples-aubergine-html-dark.png) |
| ![Aubergine EPUB Light](previews/doxamples-aubergine-epub-light.png) | ![Aubergine EPUB Dark](previews/doxamples-aubergine-epub-dark.png) |

- **PDF (Light):** [`previews/doxamples-aubergine-light.pdf`](previews/doxamples-aubergine-light.pdf)
- **PDF (Dark):** [`previews/doxamples-aubergine-dark.pdf`](previews/doxamples-aubergine-dark.pdf)
- **EPUB3 (Auto light/dark):** [`previews/doxamples-aubergine.epub`](previews/doxamples-aubergine.epub)

