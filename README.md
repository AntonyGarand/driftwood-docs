# Driftwood user guide (unofficial)

A community-made user guide for **Driftwood**, the launcher (home-screen replacement) from the Ocean Live project for the
centre screen of the **Fisker Ocean**. The guide documents **Driftwood 2.0.0, build 44** (updated 2026-12-22) and is ordered by what a new owner
does first: the Home screen, quick settings, the dock, profiles, the first-start tour, the settings for day one, then every
space, the full Settings reference, the complete feature reference, the developer tools, About this guide and
a What's new page with the changes between builds.

**Read it at <https://antonygarand.github.io/driftwood-docs/>.**

> **Unofficial.** This guide is not affiliated with, endorsed by or supported by Fisker or by the Ocean Live project.
> All screenshots were taken on an Android emulator running Driftwood 2.0.0 build 44, in the app's dark night look, so they show a *Demo car* and
> placeholder texts where a real car shows real values.

## What is in this repository

| Path | What it is |
|---|---|
| `*.html` | The generated pages, served as they are by GitHub Pages. Do not edit them by hand. |
| `content/*.html` | The hand-written text of each page (HTML fragments with placeholders). |
| `data/screenshots.json` | One entry per screenshot: file, note, caption, the sections and the visible text. |
| `data/feature-map.md` | The feature map: every feature of Driftwood with its ID, sorted by menu. |
| `images/*.webp` | The screenshots, 1080 × 1920, WebP quality 80. |
| `assets/` | Style sheet, a small script (image light box and feature filter) and the icon. |
| `build.py` | The generator. |

No framework and no build step is needed to publish: the generated HTML is committed.

## Rebuild the site

Requires Python 3 (and Pillow only when converting images).

```sh
python build.py
```

This regenerates every `*.html` page from `content/`, `data/screenshots.json` and `data/feature-map.md`. It prints how many
screenshots are used and lists any that no page uses. Commit the regenerated HTML together with your change.

The page order, the caption edits and the emulator notes under captions are defined at the top of `build.py`
(`PAGES`, `CAPTION_EDITS`, `EMULATOR_NOTES`).

## Add or replace a screenshot

1. Name the PNG after the screen (for example `tab-charge.png`, `set-18-wi-fi.png`), 1080 × 1920.
2. If it is new, add an entry to `data/screenshots.json`:
   `{"file": "tab-charge.webp", "note": "...", "caption": "One sentence for the guide.", "sections": [], "visible_text": [], "width": 1080, "height": 1920}`.
   To replace a picture, keep its entry and update the caption if needed.
3. Convert and rebuild in one go (this converts only PNG files whose names are listed in `screenshots.json`):

   ```sh
   python build.py --images path/to/folder-with-pngs
   ```

4. If it is new, place it on a page: write `{{shot tab-charge}} ...text beside it... {{/shot}}` or `{{fig tab-charge}}` in
   the right `content/*.html`, then run `python build.py` again.
5. Commit `images/*.webp`, `data/screenshots.json`, `content/` and the regenerated `*.html`. Do not commit the PNG files.

## Where the site lives

GitHub Pages serves the `main` branch root, without a build, at
<https://antonygarand.github.io/driftwood-docs/>. Every push to `main` updates it within a few minutes.

## Corrections

Corrections are welcome as issues or pull requests. Please base facts on what Driftwood itself shows; where something is not
known, say less rather than guess.
