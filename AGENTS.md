# AGENTS.md

Hugo site for forrt.org. Setup, contribution workflow and staging are in `CONTRIBUTING.md`; CI workflows in `.github/workflows/README.md`.

## Generated content: fix the source, then re-run the generator

Much of the site is generated from Google Sheets and Docs, and the generated files carry no marker. Before editing a file under `content/`, `data/` or `static/`, look for its generator with `git grep -l -F <name> -- '*.py' '*.js' '*.R' '*.Rmd' .github/workflows/`, searching the file name and then the folder name (folder first for `index.md`). If a generator writes the file, edit the source its docstring names and re-run it (or let its workflow run), and commit only what it writes. The next run overwrites a hand edit.

`deploy.yaml` unpacks `data-artifact` over the checkout before Hugo builds, and replaces every `content/post/` bundle with the announcements artifact. A commit to any path in the `Upload data artifact` step of `data-processing.yml`, generated or not, therefore reaches forrt.org only after the next data-processing run on `main`. Local builds use the committed copies, which can lag forrt.org.

## Site conventions

- Styles: edit `assets/css/`; `layouts/partials/assets.html` bundles them. No page loads the old theme's SCSS (`assets/scss/`).
- Design principles for pages and components are in `DESIGN.md`; follow them when changing layouts or styles.
- Images shown on pages are WebP. Share images are PNG or JPEG, because X and LinkedIn show no preview for WebP: the build converts a WebP share image, and the site's default one is a PNG. The PR image check flags other PNG and JPG files and references, outside generated files; exceptions go in `scripts/webp_conversion/image_ignore_list.txt`.
- Staging: staging.forrt.org shows all open, conflict-free, non-draft PRs merged together. To stage a single PR, dispatch `staging-aggregate.yaml` with `single_pr`.

## Checks

Run both against a production build (`HUGO_ENV=production hugo --gc --minify --cleanDestinationDir -d <dir>`), as `deploy.yaml` does (minifying drops unneeded attribute quotes such as `class=crumbs`, so HTML checks must parse attributes or accept unquoted values):

- `python3 scripts/check_seo_html.py <dir>` (modules in `scripts/seo_checks/`). Reserve new checks for site-wide invariants or recurring silent failures (e.g., invisible metadata, accessibility, daily generated data); verify one-off copy, styling and layout fixes directly in the build instead.
- `python3 scripts/check_sitemap_lastmod.py <dir>/sitemap.xml [--compare-source]` (needs full Git history).

Unit tests: `python3 -m unittest discover -s scripts/tests` (`script-tests.yaml` runs it on every PR). Add unit tests only for non-trivial parsing, matching or deploy logic where silent regressions are costly, keeping cases brief.
