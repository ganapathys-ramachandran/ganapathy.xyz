# ganapathy.xyz

Source for the personal site at https://www.ganapathy.xyz, migrated from Google Sites.

Plain HTML + CSS: no framework, no build step, no JavaScript, no dependencies.

```
site/        # everything that gets deployed
  index.html
  styles.css
  CNAME      # custom domain for GitHub Pages
tests/       # stdlib-only static checks
```

## Edit

Update `site/index.html` directly. Each article / review / position is one `<li>` in its section.

## Preview locally

```bash
python3 -m http.server 8000 --directory site
```

## Test

```bash
python3 -m unittest discover tests
```

Checks: internal anchors resolve, external links are HTTPS, `target="_blank"` links carry
`rel="noopener noreferrer"`, a strict CSP is present, and no scripts are on the page.

## Deploy (not done yet)

The domain currently points at Google Sites (`www` CNAME → `ghs.googlehosted.com`).
To cut over to GitHub Pages / Cloudflare Pages / Netlify, publish `site/` and repoint DNS.
