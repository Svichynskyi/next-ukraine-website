# Next Ukraine Foundation — website

Static site for [nextukraine.org](https://nextukraine.org). No build step, no
framework, no third-party requests at runtime.

Built from the `Next Ukraine Mobile` Claude Design file; the design tokens in
`site/assets/css/tokens.css` are a verbatim mirror of the
`next-ukraine-design-system-43f7c738` design system.

## Layout

```
site/
  index.html     Ukrainian, served at /
  en/index.html  English, served at /en/
  assets/        CSS, JS, fonts and images — shared by both pages
content/         source copy (EN), Markdown
design/          Claude Design export, for reference
DEPLOY.md        full deployment guide, incl. Apache/nginx setup
```

## Deploying

Pushing to `main` publishes automatically via
[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml), which uploads
`site/` to GitHub Pages. `site/deploy/` and `site/.htaccess` are stripped from
the published output — they are server config for self-hosting, not content.

**The custom domain lives in Settings → Pages, not in `site/CNAME`.** With the
Pages source set to "GitHub Actions", GitHub ignores a CNAME file in the
uploaded artifact and reads the domain from the repository settings. The file
is kept only for a branch-based or self-hosted deploy; editing it changes
nothing on Pages.

To host it somewhere other than Pages, see [DEPLOY.md](DEPLOY.md).

## Working locally

```bash
python3 -m http.server 8765 --directory site
```

Then open <http://localhost:8765>.

## Two languages

Ukrainian lives at `/`, English at `/en/`. They are two hand-maintained files
with **the same markup, the same section ids and the same anchors** — only the
copy differs. That is what lets the UA/EN switch in the header jump straight
across without losing the visitor's place, and it is the one invariant to keep
when editing: change a section in one page, change it in the other.

Both pages declare each other through `<link rel="alternate" hreflang>`, and
`sitemap.xml` lists the pair with `x-default` pointing at Ukrainian.

The handful of strings JavaScript writes into the page (menu labels, the
contact-form toast) are not in the markup, so they live in `STRINGS` at the top
of `site/assets/js/site.js` and are picked by `<html lang>`.

A structural check, after editing either page:

```bash
python3 tools/check-parity.py
```

It compares the two skeletons element by element and fails on anything beyond
the language switch.

## Open items

- Footer → "Документи" / "Documents" has no destination page; both link to
  the contact address for now.
- The contact form has no backend: it raises a toast and shows the live email
  address beside the button.
