# Notes for Claude

## Delivering videos (owner's wish)

- **Always give the owner a download.** Send every finished video in the chat as a downloadable file (`SendUserFile` with `display: "attach"`), not only as a preview and not only as a path in the repo. Send the subtitles and the soundtrack without music as downloads too, if they exist.
- If the best-quality version is too large for GitHub (100 MB per file), send it in the chat as a download and commit a smaller version.

## Look (owner's wish)

- **No film grain** in any video. `Lens.render` in `src/engine.js` switches it off for every shot. Keep it that way when you copy the engine.

- **Very little text on screen.** The visuals tell the story: professional 2D/3D infographic motion design. Only the few numbers and labels a chart needs. No headlines or words popping up along with the narration.
- **No source lines in the picture.** No small source, "example" or "schematic" texts on screen. Sources, and what is only an example, go into a ready-to-paste video description (post it in the chat) and into the README.
- After delivering a film, post the narration script as text in the chat too.

## Essay films (`ai-essay-film/`, `ai-bills-film/`): the owner's feedback

- Calm pace: one shot holds a whole thought. Do not make every word its own scene.
- About 60 % varied motion graphics and 3D, about 40 % cinematic 2D/2.5D editorial design (lit cloth, glowing frames, hand-drawn arrows, camera with depth). Reference pictures show the style only, never copy them.
- Change setting, palette and idea often.
- **Concrete, not abstract (after `ai-work-film/`).** Show what the sentence is about, at the moment it is spoken: real places, people at work, machines, screens, products, documents, maps. If the text says "call center agents", show a call center; "translates" shows a text being translated; "young workers" shows young people applying for a job. Test for every shot: with the sound off, can a viewer tell what the sentence says?
- No stand-in metaphors (threads, ropes, balls, cloth, pawn figures) in place of the subject. A metaphor is fine only as a short accent next to the real thing.
- Before building, write a shot list that pairs every sentence with what is literally seen.
- Mix flat 2D and 3D in every film.
- **No 3D puppets any more** (owner's wish after `channel-trailer/`). No human figures at all in 3D: no faceless MakeHuman people, no clay extras, no mannequins. Show people through what they do and use: screens, hands-off objects, chat and comment bubbles, cursors, pictogram icons, empty chairs, products. 3D objects, rooms, machines and devices are still welcome, and so is everything else creative. This overrules every hint about 3D figures below and in `STYLE.md`.
- **No drawn cartoon people** (rejected by the owner). The look to aim for is the YouTube channel Simplicissimus (https://youtube.com/@simplicissimus): style only, never copy a shot.
- `STYLE.md` describes that look in detail. Read "The look today" before designing a film (measured on 1,482 frames and compared with our own films): close-ups with a blurred room, no pure black, neutral light, red or orange accents instead of turquoise, hero in colour and extras as clay. It includes infographic motion design: charts, maps, pictograms.
- **Nothing that is not free of copyright** (owner's wish, said twice). For the 3D people use only pieces that ship with MakeHuman itself (CC0; checked against its own file list): body, `male_elegantsuit01`, `male_casualsuit01-06`, `male_worksuit01`, `female_casualsuit01/02`, `female_elegantsuit01`, `shoes01-06`, `short01-04`, `bob01/02`, `long01`, `ponytail01`, `afro01`. Not `Coat`, `Tightjeans`, `glasses`, `curly`, dresses (CC BY or unclear). Poses are our own (`ai-history-film/tools/figure.py`).
- Only public-domain or self-made media. List every source in the film's README.
