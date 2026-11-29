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

## Technik

- `lernvideo/engine.py`: gemeinsame Engine mit Stimmen (Piper TTS), optionalem Aussprache-Check (Whisper), Grafik, Szenen und Rendern (ffmpeg)
- `lernvideo/nouns.py`: Bausteine für Wortkarten-Videos (Karte, Kapitel, Quiz, Übersicht …)
- `<video>/make_video.py`: Inhalte und Szenen eines Videos

```bash
pip install -r requirements.txt
cd fiiller-video && python make_video.py
```

## TikTok shorts (English, 9:16)

| Video | Topic | Length |
|---|---|---|
| [Oymyakon](tiktok-oymyakon/) | The coldest inhabited place on Earth (−67.7 °C, colder than Mars, school until −52 °C, cars that never stop) | 25 s |
| [More trees than stars](tiktok-trees/) | 3 trillion trees vs 100–400 billion stars in the Milky Way, 375 trees per human, 15 billion cut per year | 25 s |
| [The messy lab that gave us penicillin](tiktok-penicillin/) | Story/history: Fleming's vacation in 1928, the mold that killed bacteria, the first antibiotic | 25 s |
| [The man who sold the Eiffel Tower](tiktok-eiffel/) | Story/history: Victor Lustig's 1925 con, with illustrated sceneries and the rigged, animated host | 25 s |
| [The ghost ship Mary Celeste](tiktok-mary-celeste/) | Mystery/history in second person (1872), flat illustration style with fast cuts, labels and callouts | 25 s |
| [Der Hauptmann von Köpenick](tiktok-koepenick/) | **Deutsch**: Wilhelm Voigt 1906, flacher Stil mit animierten Menschen und Tieren | 30 s |
| [Flamingos sind nicht rosa](tiktok-flamingos/) | Deutsch, Fun Fact: die Farbe kommt aus dem Futter | 30 s |
| [Der Rattenfänger von Hameln](tiktok-hameln/) | Deutsch, Geschichte/Mystery: 130 Kinder 1284, die Ratten kamen später | 30 s |
| [Du hast dein Gesicht noch nie gesehen](tiktok-spiegel/) | Deutsch, Fun Fact/Psychologie: Spiegelbild vs. Foto, Studie von 1977 | 30 s |
| [Die Mikrowelle](tiktok-mikrowelle/) | Deutsch, Story/Erfindung: geschmolzener Schokoriegel 1945, Popcorn, explodierendes Ei, 2 Dollar Prämie | 30 s |
| [Venus: ein Tag länger als ein Jahr](tiktok-venus/) | Deutsch, Fun Fact/Weltraum: 243 vs. 225 Tage, Sonne im Westen, 465 °C, Sonde 1982 | 30 s |
| [Morgens bist du größer](tiktok-groesse/) | Deutsch, Fun Fact/Körper: Bandscheiben, 1 cm am Tag, Astronauten bis 5 cm | 30 s |
| [Der Emu-Krieg](tiktok-emukrieg/) | Deutsch, Geschichte/kurios: 1932, Militär gegen 20.000 Emus, die Emus gewinnen | 30 s |
| [Zwei Pizzen für 10.000 Bitcoin](tiktok-pizza/) | Deutsch, Story/Geld: 2010, 40 $ damals, später über 1 Milliarde | 30 s |
| [Honig wird nie schlecht](tiktok-honig/) | Deutsch, Fun Fact/Essen: Honig aus Pharaonengräbern, kaum Wasser, Bienen, kristallisiert | 30 s |
| [Ein Oktopus hat drei Herzen](tiktok-oktopus/) | Deutsch, Fun Fact/Tiere: drei Herzen, blaues Blut, Nervenzellen in den Armen | 30 s |
| [Der Kleber, der nicht klebt](tiktok-klebezettel/) | Deutsch, Story/Erfindung: der missglückte Kleber von 1968, Lesezeichen im Kirchenchor, gelbes Restpapier | 30 s |
| [Napoleon war gar nicht klein](tiktok-napoleon/) | Deutsch, Geschichte/Mythos: 168 cm, französische vs. englische Zoll, Karikaturen, große Garde | 30 s |
| [Der erste Computer-Bug](tiktok-bug/) | Deutsch, Story/Technik: 1947, Motte in Schalter 70, eingeklebt ins Logbuch | 30 s |
| [Was auf dem Mond liegt](tiktok-mond/) | Deutsch, Fun Fact/Weltraum: Golfbälle, Familienfoto, 96 Beutel, Fußabdrücke für Millionen Jahre | 30 s |
| [Geld stinkt nicht](tiktok-rom/) | Deutsch, Geschichte/Geld: Urin im alten Rom, Vespasians Steuer, „Pecunia non olet“ | 30 s |
| [Krähen merken sich Gesichter](tiktok-kraehen/) | Deutsch, Story/Tiere: Masken-Experiment, Krähen bringen es sich gegenseitig bei | 30 s |
| [Der Mona-Lisa-Diebstahl](tiktok-monalisa/) | Deutsch, Story/Geschichte: Louvre 1911, zwei Jahre verschwunden, Festnahme in Florenz, erste Doku-Motion-Graphics | 1:30 |
| [Siebenmal vom Blitz getroffen](tiktok-blitz/) | Deutsch, Story/Wissenschaft: Ranger Roy Sullivan, sieben Einschläge 1942–1977, 30.000 Grad, 9 von 10 überleben | 1:30 |

The host of the shorts is the green character in [`character/`](character/) (poses: `serious`, `thinking`, `thumbsup`, with transparent backgrounds).
