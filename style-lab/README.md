# Style lab

Three test frames built by the rules in [`STYLE.md`](../STYLE.md), section "The look today". Own compositions, no copies of existing shots.

- `frames/close_up.jpg`: hero with a blank face, clay extras in the blur, lamps in the picture
- `frames/diagram.jpg`: org chart on a tilted board
- `frames/model.jpg`: white office model with one coloured person
- `frames/before_after.jpg`: left our earlier films, right the new look

`lab.js` and `figure.py` were made on top of `ai-office-film/` (same `src/` and `tools/`). To use them, copy both into a film folder, add `import * as LB from './lab.js'` to `src/main.js`, and raise the blur samples in `src/kit.js` from 34 to 110.

Figures: MakeHuman (CC0). Icons: Health Icons (CC0) and own drawings.
