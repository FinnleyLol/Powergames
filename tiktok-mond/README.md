# TikTok-Video: Was alles auf dem Mond liegt

**Video:** [`output/mond_tiktok.mp4`](output/mond_tiktok.mp4) · 9:16 · 1080×1920 · 30 fps · 30 s · Deutsch · Fun Fact/Weltraum · Stimme: Thorsten (high), gemastert auf etwa −8 LUFS · keine Musik

| Zeit | Sprecher | Bild | Host |
|---|---|---|---|
| 0–2,5 s | Auf dem Mond liegt ziemlich viel Kram. | Mondlandschaft mit Kratern, schwarzer Himmel, die Erde mit Wolken, Flagge, Landefähre, Mondauto; DER MOND, FLAGGE, LANDEFÄHRE, AUTO | hüpft im Helm mit Mond-Schwerkraft rein, „!“ |
| 2,5–5,8 s | Menschen haben dort fast 200 Tonnen Material gelassen. | Ein Haufen aus Landefähren, Autos und Sonden wächst, Zähler bis ≈ 200 TONNEN; SONDEN, AUTOS, LANDEFÄHREN | – |
| 5,8–7,4 s | Zum Beispiel zwei Golfbälle. | Zwei Golfbälle im Mondstaub; 2 GOLFBÄLLE | – |
| 7,4–11,1 s | Ein Astronaut hat sie 1971 dort weggeschlagen. | Astronaut holt in Zeitlupe aus, der Ball fliegt in hohem Bogen, Retro-Fernseher „1971“; ASTRONAUT | – |
| 11,1–14 s | Ein anderer hat ein Foto seiner Familie hingelegt. | Familienfoto im Mondstaub; FAMILIENFOTO, 1972 | schaut es an, Funkeln |
| 14–18,1 s | Dazu kommen 96 Beutel mit Hinterlassenschaften der Astronauten. | Reihen von weißen Beuteln füllen sich; 96 BEUTEL, KLO-INHALT | wackelt mit dem Kopf, Schweißtropfen |
| 18,1–21,2 s | Und die Fußabdrücke bleiben wohl Millionen Jahre erhalten. | Ein Stiefel drückt sich in den Staub, Staubwolke, Profil des Abdrucks; FUSSABDRUCK, MILLIONEN JAHRE | – |
| 21,2–24 s | Denn dort gibt es keinen Wind und keinen Regen. | Split: oben Strand auf der Erde, Regen und Wind verwischen einen Abdruck; unten Mond, der Abdruck bleibt; ERDE: WIND & REGEN, MOND: NICHTS | – |
| 24–30 s | Deine Spuren dort würden dich also locker überleben. | Mondlandschaft mit großer Erde, er hüpft über den Boden und hinterlässt leuchtende Abdrücke; DEINE SPUREN, ÜBERLEBEN DICH | hüpft, Daumen hoch, Funkeln |

Fakten: Auf dem Mond liegen geschätzt rund 190 Tonnen von Menschen gebrachtes Material (Landestufen, Mondautos, abgestürzte Sonden). Alan Shepard schlug 1971 bei Apollo 14 zwei Golfbälle, Charlie Duke legte 1972 bei Apollo 16 ein Foto seiner Familie ab. Die Apollo-Missionen ließen 96 Beutel mit Fäkalien, Urin und Erbrochenem zurück. Ohne Wind, Regen und Wasser bleiben Fußabdrücke sehr lange erhalten, nur Mikrometeoriten tragen sie über Millionen Jahre langsam ab.

Aussprache: „Beutel“, „Fußabdrücke“ und „bleiben“ kamen in manchen Takes undeutlich; der Take wurde neu erzeugt, bis sie klar waren.

Technik wie bei [`../tiktok-bug/`](../tiktok-bug/). Neu sind `moonSky()`/`moonGround()`, `astronaut()` (Raumanzug mit Visier und Rucksack), `golfBall()`, `lander()`, `rover()`, `bootprint()`, das Hüpfen mit Mond-Schwerkraft `hop()`, und in `audio.py` der Funk-Piepton (`quindar`), dumpfe Mondschritte (`moonstep`), Golfschlag (`tock`) und Wind mit Regen (`rain_wind`).
