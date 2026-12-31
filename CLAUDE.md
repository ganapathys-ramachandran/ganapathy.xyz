# www.ganapathy.xyz — project context

Personal profile site for Ganapathy Subramanian Ramachandran ("Ganu"). Migrated from Google Sites
on 2026-11-29. Snapshot tag: `snapshot-2026-11-29`.

## Stack and layout
- Plain HTML + CSS, no build step, no JavaScript, no dependencies.
- `site/index.html` (all content), `site/styles.css`, `site/photo.jpg` (480px square headshot, 46 KB),
  `site/CNAME`.
- `tests/test_site.py`: stdlib unittest. Run `python3 -m unittest discover tests`.
  Checks: anchors resolve, links are HTTPS, `target=_blank` has `rel="noopener noreferrer"`,
  strict CSP present, no scripts, images are local and < 200 KB.
- `tools/stamp.py`: the deploy workflow writes "Last updated ... UTC" into its copy of the footer (2026-12-30). No time in the repo, no JavaScript.
- Preview: `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`
  (also `ganapathy-site` in `ai-lab/.claude/launch.json`).

## Hosting and deploy
- GitHub repo `ganapathys-ramachandran/ganapathy.xyz` (public). GitHub Pages via Actions
  (`.github/workflows/pages.yml`): tests, then publishes `site/`. Push to `main` = deploy.
- Custom domain `www.ganapathy.xyz`, HTTPS enforced; apex `ganapathy.xyz` redirects to www.
- DNS at GoDaddy, managed with the `godaddy-dns` skill in `ai-lab/.claude/skills/`.
- Git commits use the GitHub no-reply email (repo-local `user.email`); pushes with the
  personal email are rejected by GitHub email privacy.

## Content decisions (keep these)
- Official title: **Senior Manager, Software Engineering**, also plays the architect role.
  Written as "Senior Manager, Software Engineering at Palo Alto Networks, where he also serves as an
  architect, leading a team of engineers that takes products from inception to production."
- Header tagline: "Cybersecurity, Cloud Networking & Distributed Systems" (title is not in the header).
- Facts cross-checked with LinkedIn (2026-11-29): 15+ years (since Huawei, 2010); founding engineer at
  Zycada Networks (acquired by Palo Alto Networks); patents are **pending**; publications on Medium,
  Dev.to, DZone, Dataversity; blog name spelled "Programmer's Insight".
- Judging roles are in the **past tense** ("Served as a judge for"); peer review is current.
- Profile links: LinkedIn, Blog, ORCiD, Google Scholar (`user=-RDp1CgAAAAJ`).
- Never publish the personal email address.
- Footer disclaimer (also on the blog): "Opinions are my own and don't represent my employer."

## Open items
- Two papers still say "Indexing*" with no explanation or link.
- User should remove the custom domain from Google Sites.
- The bio still uses some grand phrasing ("seasoned", "prestigious", "thought leader"); the user
  prefers a humble tone elsewhere, so offer to soften it if they revisit the bio.

## Workflow preferences
- Show changes in the local preview (send phone-sized screenshots; the user often drives from their
  phone via Remote Control) and ask before committing/publishing.
