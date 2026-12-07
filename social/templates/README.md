# Social post templates

Branded 1080x1440 Instagram posts, rendered from a small JSON file. No design-tool credits needed.

    python3 render.py examples/sqe-launch.json out.png

- `brand: "stack"` - dark STACK look: logo, headline lines, blue accent line, slash bullets, optional QR, CTA bar.
- `brand: "sqe"` - bright SQE1 Made Simple look: headline (last line in blue), pink tagline,
  a block (`"subjects"` = all FLK1/FLK2 subjects, or `"points"` = numbered tips), tick list, optional QR, price bar.

The script warns if text overflows and checks any QR code actually scans.
See `examples/` for one spec of each kind.
