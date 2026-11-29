# doxtr-theme-aubergine

Central Aubergine corporate identity & theme specification built on `doxtr-theme-core`:

- **Palette (Light & Dark)**: Deep black ink, cobalt blue, burnt orange, and rich violet/aubergine with WCAG AA verified contrast.
- **Typography**: Ubuntu / Ubuntu Sans / Ubuntu Mono across HTML, LaTeX/PDF, and future renderers.
- **Auto-loading & Fallback**: Automatically loads `doxtr-html-theme-aubergine` and `doxtr-pdf-theme-aubergine` when installed (configurable via `doxtr_autoload_renderers = False` to fall back to `-core`), while letting custom `-user` HTML/PDF renderers inherit Aubergine tokens seamlessly.
