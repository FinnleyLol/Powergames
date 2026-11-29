# TikTok-Video: Der erste Computer-Bug war eine echte Motte

**Video:** [`output/computer_bug_tiktok.mp4`](output/computer_bug_tiktok.mp4) · 9:16 · 1080×1920 · 30 fps · 30 s · Deutsch · Story/Technik · Stimme: Thorsten (high), gemastert auf etwa −8 LUFS · keine Musik

| Zeit | Sprecher | Bild | Host |
|---|---|---|---|
| 0–3,8 s | 1947 streikt an einer Uni in den USA | Universitätsgebäude bei Nacht mit Säulen und hellen Fenstern, Sterne, Mond, eine Motte umkreist die Laterne; 1947, UNI IN DEN USA | läuft rein, schaut zur Laterne, „?“ |
| 3,8–5,5 s | ein riesiger Computer. | Rechnersaal in Creme/Grün: lange Reihe Schränke mit blinkenden Relais, Zeigern und Lämpchen, zwei Mitarbeiter; RIESIG, MARK II | – |
| 5,5–8,8 s | Er füllt einen ganzen Raum und arbeitet mit tausenden Schaltern. | Wand voller klickender Relais | steht davor, schaut sich um, „!“; TAUSENDE SCHALTER |
| 8,8–10,2 s | Das Team sucht den Fehler | Dunkler Saal, drei Leute suchen mit Taschenlampen-Kegeln; FEHLERSUCHE | – |
| 10,2–12,4 s | und findet ihn in Schalter Nummer 70. | Relais-Tafel F-66 bis F-74, eine Lupe fährt zu F-70, das leuchtet; SCHALTER 70 | – |
| 12,4–14,1 s | Dort klemmt eine echte Motte. | Makro: Motte zwischen den Kontakten, Pinzette zieht sie heraus; EINE ECHTE MOTTE! | – |
| 14,1–16,9 s | Sie kleben die Motte ins Logbuch und schreiben dazu: | Logbuchseite vom 9.9.1947, 15:45, die Motte wird mit Klebestreifen eingeklebt, ein Stift schreibt; LOGBUCH | – |
| 16,9–19,2 s | Erster echter Fall eines gefundenen Bugs. | Die Worte erscheinen auf der Seite, gelber Sticker BUG | liest mit der Lupe, „!“ |
| 19,2–22,7 s | Bug heißt auf Englisch Käfer und war schon vorher ein Wort für Fehler. | Wörterbuch-Karte BUG [ENGLISCH] = KÄFER mit krabbelndem Käfer, altes Zahnrad mit Käfern; SCHON VORHER: FEHLER | – |
| 22,7–24,6 s | Aber das hier war der erste echte. | Spotlight: die Motte auf dem Siegertreppchen, Medaille, Konfetti; DER ERSTE ECHTE BUG | Daumen hoch, Funkeln |
| 24,6–30 s | Die Seite mit der Motte liegt heute im Museum. | Helles Museum, Vitrine mit der Logbuchseite, ein Besucher zeigt darauf; HEUTE, IM MUSEUM | schaut in die Vitrine, „!“, Daumen hoch |

Fakten: Am 9. September 1947 fand das Team am Harvard Mark II (Harvard University, USA) eine Motte in Relais Nr. 70 von Tafel F. Sie wurde ins Logbuch geklebt mit dem Vermerk „First actual case of bug being found“ (15:45 Uhr). „Bug“ war im Englischen schon vorher ein Wort für technische Fehler (u. a. bei Edison). Die Logbuchseite liegt heute im Smithsonian National Museum of American History. Im Video ist die Uni nur als „Uni in den USA“ genannt, ohne Logos.

Aussprache: „Harvard“ war für Whisper undeutlich, daher „an einer Uni in den USA“. Das englische „Bug“ spricht die Stimme als „Back“ (Untertitel: BUG). Der Funken-Effekt liegt in der Pause vor „Dort klemmt“.

Technik wie bei [`../tiktok-napoleon/`](../tiktok-napoleon/). Neu sind `moth()`, `cabinet()` (Rechnerschrank mit blinkenden Relais), `relay()`, `logPage()`, `scribble()` (Handschrift), `beetle()`, und in `audio.py` Brummen (`hum`), Relais-Klicken (`relays`), Flattern (`flutter`), Taschenlampen-Klick (`click`) und Klebestreifen (`rip`).
