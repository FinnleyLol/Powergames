# Türkisch lernen – Lernvideos 🇩🇪 → 🇹🇷

Lernvideos für Deutschsprachige, die Türkisch lernen, mit türkischer Aussprache, Pausen zum Nachsprechen und einem Quiz.

| Video | Thema | Länge |
|---|---|---|
| [Hayvanlar – Tiere](hayvanlar-video/) | 30 Tiere, Aussprache-Regeln, *Bu ne?*, Mehrzahl -lar/-ler | ca. 8 min |
| [Fiiller – Verben](fiiller-video/) | 20 wichtige Verben, -mek/-mak, ich-Form -iyorum, Satzbau, Verneinung | ca. 10 min |
| [Vücut – Körperteile](vucut-video/) | 30 Körperteile, *iki göz*, *başım* (mein Kopf), *… ağrıyor* (tut weh) | ca. 7 min |
| [Hava – Wetter](hava-video/) | 36 Wetter-Wörter (Nomen, Adjektive, Verben), Adjektive benutzen & konjugieren | ca. 11 min |
| [Evde – Einrichtung](evde-video/) | 25 Möbel & Geräte in der Wohnung, *-da/-de* (wo?), auf/unter/neben, *var/yok* | ca. 7 min |
| [Aile – Familie](aile-video/) | 20 Familien-Wörter, Mamas/Papas Seite, *annem* (meine Mutter), *Kaç kardeşin var?* | ca. 7 min |
| [Doğa – Natur](doga-video/) | 40 Natur-Wörter (Land, Pflanzen, Gewässer, Himmel), Gegensätze, Sätze in der Natur | ca. 8 min |
| [Ulaşım – Verkehrsmittel](ulasim-video/) | 25 Wörter für unterwegs, *otobüs durağı*, *otobüsle* (mit dem Bus), Sätze an der Haltestelle | ca. 7 min |
| [Kıyafetler – Kleidung](kiyafet-video/) | 35 Wörter für Kleidung, Schuhe, Accessoires & Schmuck, Farben + Kleidung, *giymek/takmak*, Sätze im Geschäft | ca. 8 min |
| [Mutfak – Küchensachen](mutfak-video/) | 35 Küchenwörter (Kochen, Backen, Tisch, Tee & Kaffee, Geräte, Spülen), Endung *-lık*, Verb → Küchending, Sätze am Esstisch | ca. 9 min |
| [Sayılar – Zahlen](sayilar-video/) | 30 Zahlwörter (0–20, Zehner, hundert, tausend), Regeln für große Zahlen (*yirmi beş*, *iki bin yirmi altı*), Alter & Preise | ca. 8 min |
| [Meslekler – Berufe](meslek-video/) | 40 Berufe, Endung *-cı* (*postacı*), „ich bin …“ (*öğretmenim*), Sätze über die Arbeit | ca. 10 min |
| [Günler ve Aylar – Wochentage & Monate](takvim-video/) | 12 Monate, 7 Wochentage, Kalender-Wörter, Merkhilfen (*Pazartesi*), Jahreszeiten, *pazartesi günü* (am Montag) | ca. 8 min |

Die Videos liegen jeweils im Ordner `output/`. Die Wortlisten stehen in den READMEs der Ordner.

## Essay-Filme

[AI: I came, I saw, I conquered](ai-essay-film/): Doku-Essay auf Englisch, 16:9, 84 s, Motion Graphics, 2.5D-Archivbilder und 3D, komplett im Code erzeugt.

[AI: Someone has to pay the bills](ai-bills-film/): Doku-Essay auf Englisch über die Kosten von KI, 16:9, 4:43 min, 60 % Motion Graphics, 40 % 2.5D-Editorial-Look.

[AI and work](ai-work-film/): Doku-Essay auf Englisch über KI und Arbeitsplätze, 16:9, 2:52 min, Icon-Diagramme, 3D-Infografiken und Kinolicht, fast ohne Text im Bild.

[The night shift](ai-japan-film/): Doku-Essay auf Englisch über KI im Alltag eines japanischen Convenience-Stores, 16:9, 2:36 min, Icon-Diagramme, 3D-Infografiken und Kinolicht.

[Nobody said good morning](ai-japan-day-film/): Doku-Essay auf Englisch über einen Tag in Japan, an dem nur Maschinen helfen, 16:9, 2:24 min.

[One light, then the next](ai-office-film/): Doku-Essay auf Englisch über die Gefahren von KI für Bürojobs weltweit, 16:9, 2:41 min.

## Technik

- `lernvideo/engine.py`: gemeinsame Engine mit Stimmen (Piper TTS), optionalem Aussprache-Check (Whisper), Grafik, Szenen und Rendern (ffmpeg)
- `lernvideo/nouns.py`: Bausteine für Wortkarten-Videos (Karte, Kapitel, Quiz, Übersicht …)
- `<video>/make_video.py`: Inhalte und Szenen eines Videos

```bash
pip install -r requirements.txt
cd fiiller-video && python make_video.py
```
