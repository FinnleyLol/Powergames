# Notes for Claude

## Delivering videos (owner's wish)

- **Always give the owner a download.** Send every finished video in the chat as a downloadable file (`SendUserFile` with `display: "attach"`), not only as a preview and not only as a path in the repo. Send the subtitles and the soundtrack without music as downloads too, if they exist.
- If the best-quality version is too large for GitHub (100 MB per file), send it in the chat as a download and commit a smaller version.

## Look (owner's wish)

- **No film grain** in any video. `Lens.render` in `src/engine.js` switches it off for every shot. Keep it that way when you copy the engine.

- **Very little text on screen.** The visuals tell the story: professional 2D/3D infographic motion design. Only the few numbers and labels a chart needs, plus a small source line. No headlines or words popping up along with the narration.
- After delivering a film, post the narration script as text in the chat too.

## Essay films (`ai-essay-film/`, `ai-bills-film/`): the owner's feedback

- Calm pace: one shot holds a whole thought. Do not make every word its own scene.
- About 60 % varied motion graphics and 3D, about 40 % cinematic 2D/2.5D editorial design (lit cloth, glowing frames, hand-drawn arrows, camera with depth). Reference pictures show the style only, never copy them.
- Change setting, palette and idea often.
- Only public-domain or self-made media. List every source in the film's README.
