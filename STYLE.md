# The look: what Simplicissimus and fern do

Studied on 1,842 public still frames from about 600 videos of both channels (three per video, chosen by YouTube, which prefers faces). 622 frames without a detected face (about 320 in detail) were sorted out. Style only: never rebuild one of their shots.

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
10. **Type**: few words. Bold grotesque for numbers, typewriter for names and dates, yellow marker on headlines. No source lines in the picture (owner's rule): they go into the video description.

## Icon diagrams (very important to the owner)

Give them a third or more of a film. Invent own ones; the owner's pictures are examples.

- **Small, solid icons in a big empty frame**, evenly spaced on one line or one axis. Same size, same weight, one palette per scene.
- **Lines carry the meaning**: dashed lines grow from icon to icon as the sentence names them. Red line = danger, attack, loss.
- **Grounds**: near-black with a faint grid and glowing icons; white or paper with black icons; one bold flat colour (mustard, blue, green, red) with black or white icons and a hard offset shadow.
- **Types seen**: process row (icon > icon > icon), value chain with a box in the middle, hub and spokes, family tree / org chart, network with a glowing centre, icons spread over a pale country on a dark relief map, comparison "A | limit | B", split screen "A vs B", timeline, conveyor belt with gears, ring of icons, many small copies around one big one, crossed-out icon.
- **Tactile version**: the diagram is printed on a sheet of paper that lies on a dark wooden table, filmed at an angle.
- **State changes are the story**: an icon turns red, gets crossed out, is replaced, multiplies or disappears.

## Building blocks here

- `ai-work-film/assets/icons.json`: solid icons from Health Icons (CC0); `src/icons.js` adds own drawings

- `ai-work-film/tools/figure.py`: posed, dressed figures from MakeHuman data (CC0) -> `assets/people/`
- `ai-work-film/src/sets.js`: the 3D scenes, `xray()` contour material, `put()` and `figM()` for figures with several poses
- `ai-work-film/src/flat.js`: the icon diagrams
- Preview: `node dev.mjs <folder> field@5 ring@65`
