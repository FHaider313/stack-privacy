# Social post templates

Branded 1080x1440 Instagram posts, rendered from a small JSON file. No design-tool credits needed.

    python3 render.py examples/sqe-launch.json out.png

- `brand: "stack"` - dark STACK look: logo, headline lines, blue accent line, slash bullets, optional QR, CTA bar.
- `brand: "sqe"` - bright SQE1 Made Simple look: headline (last line in blue), pink tagline,
  a block (`"subjects"` = all FLK1/FLK2 subjects, or `"points"` = numbered tips), tick list, optional QR, price bar.

The script warns if text overflows and checks any QR code actually scans.
See `examples/` for one spec of each kind.

STACK screenshot posts: add `"screenshot": "stack/screenshots/<file>.png"` (path relative to `social/`) to show a real app screenshot in a phone frame beside the bullets.
Clean solid-colour comparison posts: `clean.py` (see its docstring and `../stack/specs-clean/`).
Use `"logo_size"` (e.g. 260) and `"headline_size"` (e.g. 84) to make room when a screenshot is shown.

TikTok (1080x1920): `tiktok.py` reuses these templates for TikTok slides and short videos. See `../tiktok/README.md`.
SQE `points` block: `"start": 2` numbers the first point 2, for one-point carousel slides.
