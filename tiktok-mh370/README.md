# TikTok-Doku: MH370 (1080×1920, 30 fps, ~75 s)

Hochformat-Video zum Voiceover „Helmut – German Epic Trailer Voice“ (ElevenLabs).
Stil nach Referenzvideo: dunkle „Ermittlungswand“, gerissene Notizzettel mit Schreibmaschinen­schrift,
rote Fäden, Kreide-Schrift, Stempel, dunkle Karten mit leuchtenden Küsten und roten Routen,
dazu echte Fotos und ständige Kamerabewegung. Der Charakter erscheint erst ab Sekunde 6.

## Erzeugen

```bash
pip install pillow numpy cairosvg      # + ffmpeg im PATH
python3 sfx.py                         # Sounddesign + Mix  -> build/mix.wav (-14 LUFS)
python3 make_video.py                  # Video              -> output/mh370_tiktok.mp4
python3 make_video.py --stills 12.0,30.5   # einzelne Standbilder prüfen
python3 make_video.py --range 20 30        # nur einen Ausschnitt rendern
```

| Datei | Inhalt |
|---|---|
| `doku.py` | Render-Engine: Texturen, Papier/Notizen, Fotos, Icons, Karten (Mercator), Kamera, Glow, Grain |
| `make_video.py` | Szenen, Timeline, Übergänge, Charakter-Einblendungen, Untertitel, Render mit 4 Prozessen |
| `sfx.py` | Synthetische Soundeffekte (Whoosh, Boom, Stempel, Sat-Ping, Sonar …), Drone, Mix |
| `assets/audio/transcript.json` | Wort-Zeitstempel des Voiceovers (faster-whisper large-v3, korrigiert) |

## Credits / Lizenzen

**Fotos (Wikimedia Commons)**

| Datei | Motiv | Urheber | Lizenz |
|---|---|---|---|
| `mro_errera.jpg` | 9M-MRO (Boeing 777, MH370) | Laurent ERRERA | CC BY-SA 2.0 |
| `mro_2013.jpg` | 9M-MRO, Oktober 2013 | Paul Rowbotham | CC BY-SA 2.0 |
| `mro_zrh.jpg` | 9M-MRO in Zürich, 2006 | Aero Icarus | CC BY-SA 2.0 |
| `p8_window.jpg` | Suche aus einer P-8A Poseidon | MC2 Eric A. Pastor, U.S. Navy | Public Domain |
| `p8_pilot_scan.jpg` | P-8A-Pilot sucht das Meer ab | MCC Keith DeVinney, U.S. Navy | Public Domain |
| `p3_orion.jpg` | P-3C Orion bei der Suche | U.S. Navy | Public Domain |
| `bluefin_deploy.jpg` | Ocean Shield setzt Bluefin-21 aus | U.S. Navy | Public Domain |
| `bluefin.jpg` | Bluefin-21, April 2014 | MC1 Peter D. Blair, U.S. Navy | Public Domain |

(`mro_aeroprints.jpg`, `mro_approach.jpg`, `p8_radar.jpg` liegen bei, werden aber nicht verwendet.)

**Weitere Quellen**
- Icons: [Tabler Icons](https://tabler.io/icons) – MIT
- Karten: [Natural Earth](https://www.naturalearthdata.com/) – Public Domain
- Schriften (Google Fonts): Anton, Bebas Neue, Montserrat, Oswald, JetBrains Mono, Special Elite, Permanent Marker, Caveat Brush – SIL OFL / Apache 2.0
- Flaperon-Zeichnung, Meeresboden-Flug, Radar, Globus, Abflugtafel und alle Soundeffekte sind selbst erzeugt.

**Vorschlag für die TikTok-Beschreibung** (CC BY-SA verlangt Namensnennung):

> Fotos: Laurent Errera, Paul Rowbotham, Aero Icarus (CC BY-SA 2.0, Wikimedia Commons); U.S. Navy (Public Domain)
