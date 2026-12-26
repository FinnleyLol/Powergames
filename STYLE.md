# The look: what Simplicissimus and fern do

Studied on 1,404 public still frames from about 450 videos of both channels (three per video, chosen by YouTube, which prefers faces). 448 frames without a detected face were looked at one by one. Style only: never rebuild one of their shots.

Cannot be read from stills: cutting rhythm, camera moves, transitions, sound.

## Measured

- Widescreen bars in 55 % of all frames; typical bar about 6 % of the height at the top and at the bottom.
- Medium-dark overall. Every fifth frame is more than half black.
- Little colour: 62 % of frames have at most one hue, 86 % at most two. Only 9 % of the picture area is clearly coloured (median).

## Rules

1. **One subject per frame**, a lot of empty space, readable at a glance. The picture shows the thing the sentence names.
2. **Grey world, one accent colour.** The accent marks the thing that matters (one person, one object, one line). The accent changes from chapter to chapter.
3. **People are grey tailor's dummies** with real clothes and correct proportions, often faceless. Never cartoon figures.
4. **Hard, directed light**: a lamp, a screen, a spot from above. The rest falls into black. Rim light separates figure and background.
5. **Glowing contours** (X-ray look) for invisible, digital or marked things.
6. **Sets**: dark rooms with few objects, buildings cut open, small layouts seen from above, one object on a seamless backdrop.
7. **Tactile 2D**: black paper with texture, torn clippings, graph paper, pins and red string, marker strokes, halftone.
8. **Flat 2D**: one full colour (deep red, green, yellow) with solid black or white pictograms.
9. **Infographics are built from the thing they count** or stay extremely plain: two bars, one map, one line, one number.
10. **Type**: few words. Bold grotesque for numbers, typewriter for names and dates, yellow marker on headlines. Tiny source in a dark box at the bottom left.

## Building blocks here

- `ai-work-film/tools/figure.py`: posed, dressed figures from MakeHuman data (CC0) -> `assets/people/`
- `ai-work-film/src/style.js`: test frames `sA` … `sI`, `xray()` contour material, `put()` for figures, `bars()`
- Preview: `node dev.mjs <folder> sA@1 sB@1` (page `style.html`)
