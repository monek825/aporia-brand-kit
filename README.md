# Aporia Project brand kit

Logo, colours, type and gradients for Aporia Project, a student STEM community. **Read `guidelines/Aporia-Brand-Book.pdf`**: everything in one file (one-page quick reference, full guidelines, and how each part of the team uses the brand). The quick reference alone is `guidelines/Aporia-Brand-Sheet.pdf`. Everything below is what the PDF is built from.

## What is fixed and what is yours

**Fixed** (please use as supplied):
- The mark and the lockup. They are built on exact geometry, so redrawing them by eye breaks it.
- The five colours.
- The two typefaces.

**Open for you to design:** layouts, grids, imagery and photography direction, iconography, illustration, motion, templates (social, slides, posters, merch) and any secondary graphic elements. The guidelines deliberately stop short of these.

## Contents

| Folder | What's in it |
|---|---|
| `guidelines/` | Brand book (all in one, 14 pages), one-page sheet, guidelines alone |
| `video/CLIP-STYLE.md` | Paste-in AI prompt + checklist for 3D/science clips (mono labels, orange = active part) |
| `social/` | **Official profile picture: `aporia-pfp-official.png` (glow-2), use it on every platform.** Other profile pictures, 1080×1080, safe for circle crops: graphite, orange, paper, plus 8 glow-gradient versions (`aporia-pfp-glow-1..8`). Plain glow backgrounds without the logo in `social/glow/` |
| `logo/svg/` | Lockup (graphite, paper) and mark (graphite, paper, orange). The lockup text is outlined. |
| `logo/png/` | The same files as transparent PNGs: lockup 2400 px wide, mark 1600 px wide |
| `colour/` | `tokens.json` and `tokens.css` |
| `gradients/` | Streak (primary) and Glow (secondary), 1500 × 2000 PNG with film grain |
| `source/logo-construction/` | Scripts that generate the mark and lockup, plus the construction drawing (`construction.html`) |
| `source/guidelines/` | HTML template and build script for the PDF |

## Logo

- **Primary lockup:** mark plus "aporia project" in lowercase, Plus Jakarta Sans SemiBold 600, tracking −0.04 em.
- **Spacing rule:** mark height is 0.8 × font size, with the mark's bottom on the baseline. The gap after the mark is 1.5 letter stems (0.17 × font size).
- **Clear space:** ½ mark height on all sides.
- **Minimum size:** lockup 120 px / 30 mm wide, mark 16 px / 6 mm.
- **Mark construction:**
  - The unit is the gap between the two pieces. Strokes are 2 units, and the overall size is 8 × 6 units.
  - Both slants rise 2 for every 1 across (63.4°).
  - Rounded corners are radius 1, except the outer sweep, which is 2. Sharp tips are 0.25. The cut corners are square.

## Colour

| Name | HEX | RGB | Use |
|---|---|---|---|
| Paper white | `#F7F7F4` | 247 247 244 | Ground, ~60% |
| Graphite | `#1F1E1C` | 31 30 28 | Text, logo, dark grounds, ~25% |
| Signal orange | `#F04E14` | 240 78 20 | Figures, rules, large type, ~10% |
| Deep orange | `#C23D0C` | 194 61 12 | Links and small orange text |
| Instrument grey | `#C9CBCC` | 201 203 204 | Dividers, gridlines, ~5% |

Signal orange on paper is 3.4 : 1, so don't use it for body text there. Graphite on orange passes for all text. The CMYK values in the PDF are straight conversions, so confirm them with your printer.

## Type

- **Plus Jakarta Sans:** 800 for headlines, 600 for subheads and the wordmark, 400 for body text. Get it from https://fonts.google.com/specimen/Plus+Jakarta+Sans
- **IBM Plex Mono:** labels, figures, data and captions. Get it from https://fonts.google.com/specimen/IBM+Plex+Mono

Both are free under the SIL Open Font License.

## Gradients

Both are made only from the palette, with film grain on top. Keep the grain, and use one gradient per layout behind paper-white type or the logo. To reproduce them, use the grain-gradients tool with the colours `#F04E14,#1F1E1C,#C23D0C,#C9CBCC`, exact mode, seed 7, aspect 0.75: recipe `leak` tile 1 and recipe `mesh` tile 11.

## Not decided yet

- Voice and tone and the "In use" example in the PDF are drafts. The copy examples are placeholders.
- No photography exists yet.
- The mark has exact geometry but no optical corrections. A designer's eye is welcome here, as long as the construction rules hold.

## About the source scripts

They are kept for reference and rebuilds. Their input paths point to the original working folders, so adjust the paths before running them.
