"""Lektion 1: Das türkische Alphabet und die Aussprache."""
from kurs import Word
from lektionen import fill, mc

LETTERS = [  # Buchstabe, Name, Beispielwort, Deutsch, Emoji, Tipp
    ("A", "a", "araba", "das Auto", "🚗", "Wie das deutsche **a** in „Mann“ – kurz und offen."),
    ("B", "be", "baba", "der Vater", "👨", "Wie das deutsche **b**."),
    ("C", "ce", "ceket", "die Jacke", "🧥", "Achtung! **c** klingt wie **dsch** in „Dschungel“ – nie wie k oder z."),
    ("Ç", "çe", "çay", "der Tee", "🍵", "**ç** klingt wie **tsch** in „Tschüss“."),
    ("D", "de", "deniz", "das Meer", "🌊", "Wie das deutsche **d**."),
    ("E", "e", "ev", "das Haus", "🏠", "Ein kurzes, offenes **e** wie in „Bett“. Auch am Wortende wird es deutlich "
                                      "gesprochen."),
    ("F", "fe", "fincan", "die Tasse", "☕", "Wie das deutsche **f**."),
    ("G", "ge", "göz", "das Auge", "👁", "Immer ein hartes **g** wie in „gut“ – nie wie in „Garage“."),
    ("Ğ", "yumuşak ge", "dağ", "der Berg", "⛰",
     "Das **weiche g**: Es steht nie am Wortanfang und wird nicht gesprochen. Es macht den Vokal davor **länger**: "
     "«dağ» klingt wie „daa“."),
    ("H", "he", "hava", "das Wetter, die Luft", "🌤", "Das **h** wird immer gehaucht – auch am Wortende: «sabah»."),
    ("I", "ı", "ışık", "das Licht", "💡",
     "Das **ı ohne Punkt** gibt es im Deutschen nicht: ein dumpfes i. Sag „i“ mit breiten Lippen und zieh die "
     "Zunge zurück – ähnlich wie das e in „bitte“.",
     "Das i ohne Punkt gibt es im Deutschen nicht: ein dumpfes i. Sag i mit breiten Lippen und zieh die Zunge "
     "zurück, ähnlich wie das e in bitte."),
    ("İ", "i", "iyi", "gut", "👍", "Wie das deutsche **i**. Achtung: Auch das große **İ** hat einen Punkt: «İstanbul».",
     "Wie das deutsche i. Achtung: Auch das große i mit Punkt hat einen Punkt: «İstanbul»."),
    ("J", "je", "Japonya", "Japan", "🇯🇵", "Wie **j** in „Journal“ – ein weiches, stimmhaftes sch. Selten, fast nur "
                                          "in Fremdwörtern."),
    ("K", "ke", "kedi", "die Katze", "🐈", "Wie das deutsche **k**."),
    ("L", "le", "limon", "die Zitrone", "🍋", "Wie das deutsche **l**."),
    ("M", "me", "muz", "die Banane", "🍌", "Wie das deutsche **m**."),
    ("N", "ne", "nane", "die Minze", "🌿", "Wie das deutsche **n**."),
    ("O", "o", "okul", "die Schule", "🏫", "Wie **o** in „Sonne“ – kurz und offen."),
    ("Ö", "ö", "ördek", "die Ente", "🦆", "Wie das deutsche **ö** in „Löffel“."),
    ("P", "pe", "para", "das Geld", "💶", "Wie das deutsche **p**."),
    ("R", "re", "renk", "die Farbe", "🎨", "Ein **gerolltes r** mit der Zungenspitze. Am Wortende klingt es leise und "
                                         "gehaucht: «bir»."),
    ("S", "se", "su", "das Wasser", "💧", "Immer ein **scharfes s** wie „ß“ in „Straße“ – auch am Wortanfang: "
                                         "«su» klingt wie „ßu“."),
    ("Ş", "şe", "şeker", "der Zucker", "🍬", "**ş** klingt wie **sch** in „Schule“."),
    ("T", "te", "top", "der Ball", "⚽", "Wie das deutsche **t**."),
    ("U", "u", "uçak", "das Flugzeug", "✈", "Wie **u** in „Mutter“ – kurz."),
    ("Ü", "ü", "üzüm", "die Trauben", "🍇", "Wie das deutsche **ü** in „über“."),
    ("V", "ve", "vapur", "die Fähre", "⛴", "**v** klingt wie das deutsche **w** in „Wasser“."),
    ("Y", "ye", "yol", "der Weg, die Straße", "🛣", "**y** klingt wie das deutsche **j** in „ja“."),
    ("Z", "ze", "zaman", "die Zeit", "⏰", "**z** ist ein **weiches s** wie in „Sonne“ – nie wie das deutsche z (ts)."),
]

PRACTICE = [
    ("die Blume", "çiçek", "🌸", "ç = tsch"),
    ("danke", "teşekkürler", "🙏", "ş = sch · kk lang sprechen"),
    ("Türkisch (Sprache)", "Türkçe", "🇹🇷", "ç = tsch"),
    ("schön", "güzel", "✨", "z = weiches s"),
    ("die Brücke", "köprü", "🌉", "ö und ü"),
    ("der Baum", "ağaç", "🌳", "ğ stumm: a-atsch"),
    ("das Mädchen", "kız", "👧", "ı = dumpfes i · z = weiches s"),
    ("der Schuh", "ayakkabı", "👞", "y = j · kk lang"),
    ("der Lehrer, die Lehrerin", "öğretmen", "🧑‍🏫", "ğ macht das ö lang"),
    ("der Regen", "yağmur", "🌧", "ğ macht das a lang: jaa-mur"),
    ("die Mutter", "anne", "👩", "nn lang · e am Ende deutlich"),
    ("fünfzig", "elli", "5️⃣", "ll lang – eli = seine Hand"),
]


def build(K, num):
    L = K.lesson(num, "Alfabe ve telaffuz", "Das Alphabet & die Aussprache", "🔤", short="Alphabet & Aussprache")
    L.title(["die 29 Buchstaben des türkischen Alphabets",
             "Laute, die es im Deutschen nicht gibt: ç, ş, ğ, ı",
             "Vokale, Betonung und lange Konsonanten"])
    L.sec("Alphabet", "Das Alphabet")
    L.explain("Das türkische Alphabet", [
        "Das türkische Alphabet hat **29 Buchstaben**: 8 Vokale und 21 Konsonanten.",
        ("t", "Neu sind **ç, ğ, ı, ö, ş, ü** – dafür fehlen **q, w** und **x**.",
         "Neu sind die Buchstaben mit Häkchen, Bogen und Punkten. Dafür fehlen q, w und x."),
        "Die gute Nachricht: **Jeder Buchstabe hat genau einen Laut.** Wer die Buchstaben kennt, kann jedes Wort "
        "lesen.",
        ("rule", "Wir gehen jetzt alle Buchstaben durch – mit Beispielwort. Sprich jedes Wort laut nach!"),
    ])
    for row in LETTERS:
        L.letter(*row)
    from kurs import ReviewSlide
    ReviewSlide(L, "die Buchstaben", [Word(r[0] + "  " + r[0].replace("I", "ı").replace("İ", "i").lower(), r[1])
                                      for r in LETTERS])

    L.sec("Aussprache", "Besondere Laute, Vokale und Betonung")
    L.explain("Diese Buchstaben musst du dir merken", [
        ("t", "«c» = **dsch** wie in Dschungel: «cadde» (Straße), «cuma» (Freitag)",
         "«c» klingt wie dsch, wie in Dschungel: «cadde», die Straße. «cuma», der Freitag."),
        ("t", "«ç» = **tsch** wie in Tschüss: «çay» (Tee), «çocuk» (Kind)",
         "«ç» klingt wie tsch: «çay», der Tee. «çocuk», das Kind."),
        ("t", "«ş» = **sch** wie in Schule: «şehir» (Stadt), «beş» (fünf)",
         "«ş» klingt wie sch: «şehir», die Stadt. «beş», fünf."),
        ("t", "«ğ» = **stumm**, macht den Vokal davor lang: «dağ» (Berg), «yağmur» (Regen)",
         "«ğ» ist stumm und macht den Vokal davor lang: «dağ», der Berg. «yağmur», der Regen."),
        ("t", "«ı» = **dumpfes i**: «kız» (Mädchen), «ılık» (lauwarm)",
         "«ı» ist ein dumpfes i: «kız», das Mädchen. «ılık», lauwarm."),
        ("t", "«s» = immer **scharf** (ß), «z» = immer **weich** (wie in Sonne), «v» = **w**, «y» = **j**",
         "«s» ist immer scharf, «z» ist immer weich wie in Sonne. «v» klingt wie w, und «y» wie j."),
    ])
    L.table("Die 8 Vokale",
            [("", "b"), ("ohne Lippenrundung", "tr"), ("mit Lippenrundung", "tr")],
            [["**hell** (vorne)", "e  ·  i", "ö  ·  ü"], ["**dunkel** (hinten)", "a  ·  ı", "o  ·  u"]],
            says=["Die hellen Vokale: «e», «i», «ö», «ü».", "Die dunklen Vokale: «a», «ı», «o», «u»."],
            intro="Das Türkische hat acht Vokale. Man teilt sie in helle und dunkle Vokale ein.",
            note=("Diese Einteilung ist der Schlüssel zur **Vokalharmonie** in der nächsten Lektion!",
                  "Diese Einteilung ist der Schlüssel zur Vokalharmonie in der nächsten Lektion!"),
            label="Aussprache")
    L.explain("Betonung und lange Konsonanten", [
        ("t", "Meist wird die **letzte Silbe** betont: «kitap» (Buch) → «kitaplar» (Bücher).",
         "Meist wird die letzte Silbe betont: «kitap», das Buch. «kitaplar», die Bücher."),
        ("t", "Es gibt Ausnahmen, z. B. viele Ortsnamen wie «Ankara». Hör genau hin und sprich nach.",
         "Es gibt Ausnahmen, zum Beispiel viele Ortsnamen wie «Ankara». Hör genau hin und sprich nach."),
        "Doppelte Konsonanten werden **länger** gesprochen – das kann die Bedeutung ändern:",
        ("ex", "elli – eli", "fünfzig – seine Hand"),
        ("t", "Jeder Buchstabe wird gesprochen – auch das **h** und das **e** am Wortende: «sabah», «anne».",
         "Jeder Buchstabe wird gesprochen, auch das h und das e am Wortende: «sabah», «anne»."),
    ], label="Aussprache")
    L.vocab("Ausspracheübung", PRACTICE, per_page=6, label="Ausspracheübung")
    L.explain("Zungenbrecher zum Üben", [
        ("ex", "Kartal kalkar, dal sarkar; dal sarkar, kartal kalkar.",
         "Der Adler fliegt auf, der Ast hängt herab; der Ast hängt herab, der Adler fliegt auf."),
        ("ex", "Şu köşe yaz köşesi, şu köşe kış köşesi.", "Diese Ecke ist die Sommerecke, jene Ecke die Winterecke."),
        ("rule", "Sprich die Zungenbrecher erst langsam, dann immer schneller!"),
    ], label="Aussprache", status=True)
    from kurs import SentencesSlide
    SentencesSlide(L, "Jetzt du: langsam nachsprechen", [
        ("Kartal kalkar, dal sarkar; dal sarkar, kartal kalkar.", "Der Adler fliegt auf, der Ast hängt herab …"),
        ("Şu köşe yaz köşesi, şu köşe kış köşesi.", "Diese Ecke ist die Sommerecke, jene Ecke die Winterecke.")],
                   label="Aussprache")

    L.sec("Übung", "Übungen: Alphabet & Aussprache")
    L.quiz([
        mc("Hör genau hin: Welches Wort hörst du?", "?", ["«su» (Wasser)", "«şu» (das da)"], 1, answer="«şu»",
           prompt_say="«şu»", explain="ş = sch"),
        mc("Hör genau hin: Welches Wort hörst du?", "?", ["«cam» (Glas)", "«çam» (Kiefer)"], 0, answer="«cam»",
           prompt_say="«cam»", explain="c = dsch"),
        mc("Hör genau hin: Welches Wort hörst du?", "?", ["«kır» (Wiese)", "«kir» (Schmutz)"], 0, answer="«kır»",
           prompt_say="«kır»", explain="ı = dumpfes i"),
        mc("Hör genau hin: Welches Wort hörst du?", "?", ["«bal» (Honig)", "«bel» (Taille)"], 1, answer="«bel»",
           prompt_say="«bel»"),
        fill("çiçek", "çiçek", explain="tschi·tschek – die Blume", instr="Lies das Wort laut vor:"),
        fill("teşekkür ederim", "teşekkür ederim", explain="te·schek·kür e·de·rim – danke",
             instr="Lies laut vor:"),
        fill("Türkiye", "Türkiye", explain="tür·ki·je – die Türkei", instr="Lies das Wort laut vor:"),
        fill("yağmur", "yağmur", explain="jaa·mur – der Regen", instr="Lies das Wort laut vor:"),
        fill("ışık", "ışık", explain="ı·schık – das Licht", instr="Lies das Wort laut vor:"),
        mc("Wie klingt das türkische «z»?", "", ["wie ts in „Zeit“", "wie s in „Sonne“", "wie tsch"], 1,
           answer="wie s in „Sonne“: «zaman»", answer_say="Richtig: wie s in Sonne. «zaman»."),
    ])
    L.summary([
        "29 Buchstaben – jeder Buchstabe hat **genau einen Laut**.",
        ("t", "«c» = dsch · «ç» = tsch · «ş» = sch · «ğ» = stumm (Vokal davor lang) · «ı» = dumpfes i",
         "«c» klingt wie dsch, «ç» wie tsch, «ş» wie sch. «ğ» ist stumm, und «ı» ist ein dumpfes i."),
        ("t", "«s» = scharf · «z» = weich · «v» = w · «y» = j", "«s» ist scharf, «z» ist weich, «v» ist w, «y» ist j."),
        "8 Vokale: hell **e, i, ö, ü** – dunkel **a, ı, o, u**.",
        "Meist Betonung auf der letzten Silbe · doppelte Konsonanten lang sprechen.",
    ])
    return L
