// Rendert die Folien-Schritte mit Playwright (Chromium) zu PNG-Bildern.
// Aufruf: node render.js jobs.json   (jobs.json: {template, outdir, jobs: [{key, slide, state}]})
// Schreibt <outdir>/<key>.png und <outdir>/<key>.json (Timer-Position, Überlauf). Vorhandene Bilder werden übersprungen.
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

(async () => {
  const cfg = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const todo = cfg.jobs.filter(j => !fs.existsSync(path.join(cfg.outdir, j.key + ".png")));
  console.log(`${cfg.jobs.length} Bilder, davon neu zu rendern: ${todo.length}`);
  if (!todo.length) return;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on("console", m => { if (m.type() === "error") console.log("console:", m.text()); });
  page.on("pageerror", e => console.log("pageerror:", e.message));
  await page.goto("file://" + cfg.template);
  let n = 0;
  for (const j of todo) {
    const res = await page.evaluate(([s, st]) => window.render(s, st), [j.slide, j.state]);
    await page.screenshot({ path: path.join(cfg.outdir, j.key + ".png") });
    fs.writeFileSync(path.join(cfg.outdir, j.key + ".json"), JSON.stringify(res));
    if (++n % 50 === 0) console.log(`  ${n}/${todo.length}`);
  }
  await browser.close();
})();
