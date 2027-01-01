# The look: what Simplicissimus and fern do

**Owner's rule since January 2027: no 3D puppets.** Everything below about faceless figures, clay extras and close-ups of people is out of use. Tell the story with objects, screens, products, type, charts and icons.

**Read "The look today" first.** It comes from the third and largest study and overrules the older parts below where they differ.

## The look today (third study, December 2026)

All 494 videos of Simplicissimus that could be found, three public stills each in 1280 × 720: 1,482 frames, measured by script, and compared with 421 frames from four of our own films. The channel has changed a lot, so the frames were split by age. All 336 frames of the 112 newest videos were looked at one by one, plus about 120 graphics from the last five years. Style only: never rebuild one of their shots.

Limits: YouTube picks the stills and prefers faces, so close-ups are over-counted and graphics under-counted. Stills show no cutting rhythm, no camera moves, no sound. The numbers are medians.

### How the channel changed

| | 6 years and older | 2 to 3 years | newest | our films |
|---|---|---|---|---|
| Widescreen bars | 4 % | 52 % | 82 % | 84 % |
| Extra wide bars (over 10 % of the height each) | 1 % | 9 % | 30 % | 9 % |
| Brightness (0 to 1) | 0.43 | 0.27 | 0.23 | 0.25 |
| Clearly coloured area | 10 % | 9 % | 7 % | 12 % |
| Picture parts out of focus | 21 % | 30 % | 30 % | **8 %** |
| Mint and green-blue among the colours | 2 % | 2 % | 1 % | **18 %** |
| Length of a video | 6 min | 14 min | 27 min | 2 to 3 min |

White grounds with yellow labels are the old look. Today it is dark 3D cinema, graded film stills and dark graphics.

### Where our films fell short, and the rule

1. **Get close.** Half of their newest frames show a head larger than 30 % of the picture height; in our films it was 1 %. Default for people: head and shoulders at eye level, slightly off the middle, little space above the head. Full figures only when the body tells the story.
2. **Blur the room.** One sharp layer, everything else soft, often something dark and blurred in the foreground (a shoulder, a door frame, a monitor). `cine(... ap: 3 to 4, mx: 26)`; needs about 110 blur samples, otherwise streaks appear.
3. **Never pure black, never pure white.** Our 3D scenes were 39 % black, theirs 11 %. Shadows stay a cool dark grey (about `#0c0f11`), only the bars are black. Lights stop just below white.
4. **Neutral light.** Our 3D highlights were clearly yellow, theirs almost neutral. Warm light only as a small pool with a reason.
5. **Accents are red and orange**, then cold blue. No turquoise as the default glow. One accent per scene.
6. **Main character in colour, extras as clay.** The hero has real clothes, real hair and a smooth blank face with a polished surface. Everybody else is one unpainted grey, out of focus.
7. **Show the lamp.** Tube lights, desk lamps, windows and screens are in the picture and explain the light. A rim light separates hair and shoulders from the dark.

### Ways of showing something (seen several times)

- **Blank face, real clothes**: porcelain or chrome mask with a studio reflection, real hair and beard. For people who are not famous or not known.
- **White model on a dark floor**: walls, desks and people in plain white, seen from above at an angle; one coloured person with a warm pool of light.
- **Contours**: glowing outlines on black, cold blue for the others, red for the one who matters. Also reversed: a pale blue room with white lines and one dark figure with burning edges.
- **Portrait row**: black and white busts on black, the main person larger and brighter, eyes covered by a bar.
- **Building cut open** in a dark wall, only one room lit.
- **Colour splash**: grey picture, one thing in full colour.
- **One object on a seamless ground**, three-quarter view, long soft shadow.
- **Statue on one flat red**, the shadow barely visible, fragments in the air.
- **Photo as an object**: a small print with a white edge, tilted, in a lot of dark space, standing on a floor or lying on dark paper; stacks of money drawn next to it.
- **Upright picture in the middle**, the same picture enlarged and darkened on both sides.
- **Over the shoulder** of a blurred person; **from above** onto a table; **from below** into a face.

### Icon diagrams today

- Dark blue-black ground with fine lines, **the board slightly tilted**, so the lines run together at the top. The board is larger than the frame: parts are cut off, the camera travels over it.
- **Icons are small** (about 8 to 12 % of the height). Rank is shown by colour: strong red, lighter red, white.
- **Connectors are thin, dashed and right-angled**, one arrow head at most. Missing or lost people are dashed outlines.
- One element sits in a rounded frame with a thin bright edge; soft glow only there.
- Fills may have a slight gradient (gold, silver). Flat single colours are used for one short scene, not in a row.

### Type today

Name in small wide capitals in a dark translucent box at the lower left; typewriter for dates and files; yellow text on a dark strip for translations. (Ours: numbers and names only, no source lines.)

### Building blocks

`style-lab/`: `lab.js` holds three test frames built by these rules (close-up, tilted diagram, white model) with `grade()` for lifted black and wide bars, `porcelain()`, `clay()` and `dress()`. `figure.py` there can make blank faces (`blank=True`). Pictures: `style-lab/frames/`.

---

# Older notes (first and second study)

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
