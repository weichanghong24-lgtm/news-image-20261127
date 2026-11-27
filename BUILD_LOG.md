# BUILD_LOG — news-image-20261127

## Layout (new "world map + story cards" dashboard, not a newspaper front page)

- Header band (navy): title "THE WORLD IN ONE IMAGE", date "FRIDAY 27 NOVEMBER 2026".
- Lead-story banner (white card, red left bar): "EU SUMMIT ENDS WITHOUT A DEAL" —
  12+ hours in Brussels, no agreement on the 2028–2034 budget or the €45bn
  Ukraine loan; decision delayed to December. Brussels marked with a gold star.
- World-map strip (light blue): simplified hand-drawn continent outlines
  (Pillow polygons from lon/lat points), graticule lines, continent labels
  placed over ocean, and six numbered markers matching the story cards.
- Story cards (2 columns × 3 rows), each with a hand-drawn icon, headline,
  and one-sentence summary:
  1. Gulf tensions flare (derrick + flame)
  2. US Thanksgiving storm (cloud + lightning)
  3. Russia–Ukraine drone war (quadcopter drone)
  4. Gaza strikes kill 10 (damaged building)
  5. Ebola surge in Congo (virus)
  6. NZ election deadlock (ballot box)
- Bottom ticker band (navy, amber text, 3 lines): Cairo tanker fire,
  Karachi collapse, Spain snap election, OpenAI sues Apple, Dan Carney dies.

All code written from scratch for this entry. No earlier day's
build_image.py or main.py was read or copied. Only Python standard library
+ Pillow, system DejaVu fonts, no network, no downloaded images or fonts.

## Changes during build

1. First render: ticker line 2 overflowed both edges; map caption collided
   with the "NORTH AMERICA" label; "BRUSSELS" text ran into marker 3;
   lead banner's red bar had square corners over the rounded card.
   Fix: ticker split into 3 shorter lines; caption moved to bottom-left of
   the map; "BRUSSELS" label moved left of the star with a pill background;
   red bar given rounded left corners.
2. Second render: "SOUTH AMERICA" and "AFRICA" labels partly hidden behind
   continent edges. Fix: moved both labels further into the ocean.
3. Third render: the two labels then collided with each other. Fix: moved
   "AFRICA" further down-right (lon 15, lat -42).
4. Fourth render: verified clean (see below).

## Verification

- `entry.png`: 1024×1024, 108,892 bytes (< 1 MiB).
- sha256: `59e6fc3c9b05a552609c97a6a3dc69d6cf8e6d241e2e82c72f2c2cfc1f4378a6`
- Two consecutive `python3 build_image.py` runs: identical sha256.
- `main.py` in two brand-new empty directories (only `main.py` copied in),
  each with its own `MAKEFUN_OUTPUT_DIR`: both outputs match the entry
  sha256 above.
- `main.py` without `MAKEFUN_OUTPUT_DIR` set: prints an error and exits 1.
- Visual check (muse.read on entry.png, plus zoomed crops of the map strip
  and the NZ marker): no text overflow, truncation, overlap, or line
  collisions; all six cards, icons, markers, and ticker lines are clean.
