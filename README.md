# Taha Amin portfolio (static, GitHub Pages)

Fast multi-page portfolio built with semantic HTML, CSS and vanilla JavaScript.
The original floating navbar and hero are preserved exactly; every other page and section follows the V2 structure with 7 project case studies, responsive WebP images, prefetch-on-hover navigation and `content-visibility` for instant scrolling.

Edit content in `tools/build.py`, then run `python3 tools/build.py` to rebuild all pages and `sitemap.xml`.
To rebuild the stylesheet after changing navbar/hero rules, run `python3 tools/migrate_css.py` (merges the preserved navbar/hero CSS with the scoped V2 layout CSS).
Styles: `assets/site.css`. Script: `assets/site.js`. Do not hand-edit the `.html` files; a rebuild overwrites them.

New project: add an entry to `PROJECTS`, put `name.webp` and `name-640.webp` in `images/projects/`, and add its size to `tools/dims.json`.
Validation: `python3 tools/validate.py`.
Publish: upload the contents of this folder to the repository root.
