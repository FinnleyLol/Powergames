"""Lektion 10: Wohnen – Räume, Möbel, Lokativ (-de/-da), wo? (nerede), Positionen (auf, unter …)."""
from lektionen import de, fill, mc, tr

ROOMS = [
    ("das Haus", "ev", "🏠"), ("die Wohnung", "daire", "🏢", "auch: «apartman dairesi»"),
    ("das Zimmer", "oda", "🚪"), ("das Wohnzimmer", "salon", "🛋", "auch: «oturma odası»"),
    ("das Schlafzimmer", "yatak odası", "🛏"), ("das Kinderzimmer", "çocuk odası", "🧸"),
    ("die Küche", "mutfak", "🍳"), ("das Bad", "banyo", "🛁"), ("die Toilette", "tuvalet", "🚽"),
    ("der Balkon", "balkon", "🌇"), ("der Garten", "bahçe", "🌳"), ("die Tür", "kapı", "🚪"),
    ("das Fenster", "pencere", "🪟"), ("die Wand", "duvar", "🧱"), ("die Treppe", "merdiven", "🪜"),
    ("das Stockwerk", "kat", "🏬", "«ikinci kat» = zweiter Stock"), ("der Aufzug", "asansör", "🛗"),
    ("der Flur", "koridor", "🚶"),
]
FURNITURE = [
    ("der Tisch", "masa", "🪑"), ("der Stuhl", "sandalye", "🪑"), ("der Sessel", "koltuk", "🛋"),
    ("das Sofa", "kanepe", "🛋"), ("das Bett", "yatak", "🛏"), ("der Schrank", "dolap", "🗄"),
    ("das Regal", "raf", "📚"), ("die Lampe", "lamba", "💡"), ("der Teppich", "halı", "🟥"),
    ("der Spiegel", "ayna", "🪞"), ("der Kühlschrank", "buzdolabı", "🧊", "wörtlich: Eis-Schrank"),
    ("der Herd, der Ofen", "fırın", "🔥", "auch: «ocak» = Herd"), ("die Waschmaschine", "çamaşır makinesi", "🧺"),
    ("der Fernseher", "televizyon", "📺"), ("der Vorhang", "perde", "🎭"), ("das Kissen", "yastık", "🛌"),
]
POSITIONS = [
    ("auf", "üstünde", "⬆", None, "Kitap masanın üstünde.", "Das Buch ist auf dem Tisch."),
    ("unter", "altında", "⬇", None, "Kedi masanın altında.", "Die Katze ist unter dem Tisch."),
    ("in, drinnen", "içinde", "📦", None, "Anahtar çantanın içinde.", "Der Schlüssel ist in der Tasche."),
    ("vor", "önünde", "🚗", None, "Araba evin önünde.", "Das Auto steht vor dem Haus."),
    ("hinter", "arkasında", "🌳", None, "Bahçe evin arkasında.", "Der Garten ist hinter dem Haus."),
    ("neben", "yanında", "💡", None, "Lamba yatağın yanında.", "Die Lampe steht neben dem Bett."),
    ("zwischen", "arasında", "↔", None, "Banka, okul ile hastane arasında.",
     "Die Bank ist zwischen der Schule und dem Krankenhaus."),
    ("gegenüber", "karşısında", "🔄", None, "Eczane bankanın karşısında.", "Die Apotheke ist gegenüber der Bank."),
]


def build(K, num):
    L = K.lesson(num, "Ev", "Wohnen – wo ist was?", "🏠", short="Wohnen")
    L.title(["Räume und Möbel",
             "der Lokativ: in, an, bei = -de / -da",
             "„Ich bin zu Hause.“ – «Evdeyim.»",
             "auf, unter, neben, vor, hinter …"])
    L.sec("Wortschatz", "Wortschatz: Haus und Wohnung")
    L.vocab("Haus und Wohnung", ROOMS)
    L.sec("Wortschatz", "Wortschatz: Möbel")
    L.vocab("Möbel und Geräte", FURNITURE, per_page=8)
    L.sec("Grammatik", "Grammatik: der Lokativ -de / -da")
    L.explain("Wo? – nerede?", [
        ("t", "«nerede?» = wo? → Antwort mit der Endung **-de / -da**", "«nerede» heißt wo. Die Antwort "
                                                                          "bekommt die Endung «de» oder «da»."),
        ("big", "ev[de]  ·  oda[da]", "«evde», im Haus, zu Hause. «odada», im Zimmer."),
        ("t", "Kleine Vokalharmonie: **e, i, ö, ü → -de** · **a, ı, o, u → -da**",
         "Kleine Vokalharmonie: nach e, i, ö, ü kommt «de». Nach a, ı, o, u kommt «da»."),
        ("t", "Nach **f, s, t, k, ç, ş, h, p** („Fıstıkçı Şahap“) wird d zu **t**: «mutfak[ta]»",
         "Nach f, s, t, k, ç, ş, h, p, du kennst «Fıstıkçı Şahap», wird das d zu t: «mutfakta»."),
        ("t", "Bei Namen steht ein Apostroph: «Berlin'[de]», «İstanbul'[da]»",
         "Bei Namen steht ein Apostroph: «Berlin'de», «İstanbul'da»."),
    ], status=True)
    L.table("Der Lokativ: -de / -da / -te / -ta",
            [("Wort", "tr"), ("+ Lokativ", "tr"), ("Deutsch", "de")],
            [["ev", "ev[de]", "zu Hause, im Haus"], ["oda", "oda[da]", "im Zimmer"],
             ["okul", "okul[da]", "in der Schule"], ["mutfak", "mutfak[ta]", "in der Küche"],
             ["otobüs", "otobüs[te]", "im Bus"], ["Berlin", "Berlin'[de]", "in Berlin"],
             ["İstanbul", "İstanbul'[da]", "in Istanbul"]],
            says=["«ev, evde».", "«oda, odada».", "«okul, okulda».", "«mutfak, mutfakta».",
                  "«otobüs, otobüste».", "«Berlin, Berlin'de».", "«İstanbul, İstanbul'da»."],
            repeat=True)
    L.table("„Ich bin zu Hause“ – Lokativ + sein",
            [("", "b"), ("zu Hause", "tr"), ("in der Schule", "tr"), ("bei der Arbeit", "tr")],
            [["ben", "evde[yim]", "okulda[yım]", "işte[yim]"],
             ["sen", "evde[sin]", "okulda[sın]", "işte[sin]"],
             ["o", "evde", "okulda", "işte"],
             ["biz", "evde[yiz]", "okulda[yız]", "işte[yiz]"],
             ["siz", "evde[siniz]", "okulda[sınız]", "işte[siniz]"],
             ["onlar", "evde[ler]", "okulda[lar]", "işte[ler]"]],
            says=["«evdeyim, okuldayım, işteyim».", "«evdesin, okuldasın, iştesin».", "«evde, okulda, işte».",
                  "«evdeyiz, okuldayız, işteyiz».", "«evdesiniz, okuldasınız, iştesiniz».",
                  "«evdeler, okuldalar, işteler»."],
            note=("Frage: «Neredesin?» = Wo bist du? – «Evdeyim.» = Ich bin zu Hause.",
                  "Die Frage: «Neredesin?» Wo bist du? Antwort: «Evdeyim». Ich bin zu Hause."),
            repeat=True)
    L.explain("Bei mir, bei dir …", [
        ("t", "Pronomen + Lokativ: «bende, sende, onda, bizde, sizde, onlarda»",
         "Die Pronomen mit Lokativ: «bende, sende, onda, bizde, sizde, onlarda»."),
        ("ex", "Kalem sende mi? – Evet, bende.", "Hast du den Stift? – Ja, ich habe ihn."),
        ("ex", "Bu akşam bizdesiniz!", "Heute Abend seid ihr bei uns!"),
        ("t", "«burada» = hier · «şurada» = da · «orada» = dort",
         "Und noch einmal: «burada», hier. «şurada», da. «orada», dort."),
    ], status=True)
    L.sentences("Beispielsätze: wo?", [
        ("Annem mutfakta.", "Meine Mutter ist in der Küche."),
        ("Çocuklar bahçede oynuyor.", "Die Kinder spielen im Garten."),
        ("Neredesin? – Otobüsteyim.", "Wo bist du? – Ich bin im Bus."),
        ("Babam bugün evde değil, işte.", "Mein Vater ist heute nicht zu Hause, er ist bei der Arbeit."),
        ("Üçüncü katta oturuyoruz.", "Wir wohnen im dritten Stock."),
        ("Ankara'da mısın? – Hayır, İzmir'deyim.", "Bist du in Ankara? – Nein, ich bin in Izmir."),
    ])
    L.sec("Grammatik", "Grammatik: auf, unter, neben …")
    L.explain("Wo genau? – Positionen", [
        "Positionen bildet man mit **drei Teilen**:",
        ("big", "masa[nın] üst[ü][nde]", "«masanın üstünde». Auf dem Tisch."),
        ("t", "1. das Wort im **Genitiv**: «masanın» (des Tisches)", "Erstens: das Wort im Genitiv: «masanın»."),
        ("t", "2. die Position: «üst» (Oberseite), «alt» (Unterseite), «yan» (Seite) …",
         "Zweitens: die Position, zum Beispiel «üst», die Oberseite. «alt», die Unterseite. «yan», die Seite."),
        ("t", "3. Possessiv + Lokativ: «-ü-nde», «-ı-nda»", "Drittens: Possessivendung und Lokativ: «ünde», «ında»."),
    ], status=True)
    L.vocab("Positionen", POSITIONS, review=False)
    L.sentences("Beispielsätze: Wo ist …?", [
        ("Telefonum nerede? – Kanepenin üstünde.", "Wo ist mein Handy? – Auf dem Sofa."),
        ("Ayakkabılar kapının önünde.", "Die Schuhe stehen vor der Tür."),
        ("Banyo, yatak odasının yanında.", "Das Bad ist neben dem Schlafzimmer."),
        ("Market evimizin karşısında.", "Der Supermarkt ist gegenüber von unserem Haus."),
        ("Dolabın içinde ne var?", "Was ist im Schrank?"),
        ("Salonda büyük bir halı var.", "Im Wohnzimmer liegt ein großer Teppich."),
    ])
    L.explain("Wie viele Zimmer? – „3+1“", [
        ("t", "In Wohnungsanzeigen liest man oft «3+1» = **drei Zimmer + ein Wohnzimmer**.",
         "In Wohnungsanzeigen liest man oft «üç artı bir». Das heißt drei Zimmer und ein Wohnzimmer."),
        ("ex", "Evimiz üç artı bir.", "Unsere Wohnung hat drei Zimmer und ein Wohnzimmer."),
        ("t", "«kiralık» = zu vermieten · «satılık» = zu verkaufen", "«kiralık» heißt zu vermieten. "
                                                                    "«satılık» heißt zu verkaufen."),
        ("t", "«kira» = die Miete · «oturmak» = wohnen (auch: sitzen) · «taşınmak» = umziehen",
         "«kira» ist die Miete. «oturmak» heißt wohnen oder sitzen. «taşınmak» heißt umziehen."),
    ], status=True)
    L.sec("Dialog", "Dialog: Die neue Wohnung")
    L.dialog("Dialog: Die neue Wohnung", {"A": ("Burak", "🧔", "tr2"), "B": ("Tim", "👱", "tr")}, [
        ("A", "Hoş geldin Tim! Gel, içeri gel.", "Willkommen, Tim! Komm, komm herein."),
        ("B", "Hoş bulduk! Vay, evin çok güzel!", "Danke! Wow, deine Wohnung ist sehr schön!"),
        ("A", "Teşekkürler. Ev üç artı bir. Burası salon.", "Danke. Die Wohnung hat drei Zimmer und ein "
                                                           "Wohnzimmer. Das hier ist das Wohnzimmer."),
        ("B", "Salon çok büyük ve aydınlık. Mutfak nerede?", "Das Wohnzimmer ist sehr groß und hell. Wo ist "
                                                               "die Küche?"),
        ("A", "Mutfak salonun yanında. Banyo da koridorun sonunda.",
         "Die Küche ist neben dem Wohnzimmer. Und das Bad ist am Ende des Flurs."),
        ("B", "Balkon da var mı?", "Gibt es auch einen Balkon?"),
        ("A", "Evet, yatak odasında küçük bir balkon var.", "Ja, im Schlafzimmer gibt es einen kleinen Balkon."),
        ("B", "Kira pahalı mı?", "Ist die Miete teuer?"),
        ("A", "Biraz pahalı ama ev metroya çok yakın.", "Ein bisschen teuer, aber die Wohnung ist sehr nah "
                                                       "an der U-Bahn."),
        ("B", "Güle güle otur!", "Viel Freude mit der neuen Wohnung!"),
    ])
    L.explain("Gut zu wissen: Güle güle otur!", [
        ("t", "Zu einer neuen Wohnung sagt man: «Güle güle otur!» (du) / «Güle güle oturun!» (Sie)",
         "Zu einer neuen Wohnung sagt man: «Güle güle otur!» oder höflich: «Güle güle oturun!»"),
        "Wörtlich: „Wohne lachend!“ – also: Viel Glück in der neuen Wohnung!",
        ("t", "Gäste begrüßt man mit «Hoş geldin!» – Antwort: «Hoş bulduk!»",
         "Gäste begrüßt man mit «Hoş geldin!» Die Antwort ist «Hoş bulduk!»"),
    ])
    L.sec("Übung", "Übungen: Wohnen")
    L.quiz([
        fill("Annem mutfak___. (in der Küche)", "Annem mutfak[ta].", explain="k ist hart → -ta"),
        fill("Çocuklar bahçe___. (im Garten)", "Çocuklar bahçe[de]."),
        fill("Ben ev___. (Ich bin zu Hause.)", "Ben ev[deyim]."),
        fill("Biz İstanbul'___. (Wir sind in Istanbul.)", "Biz İstanbul'[dayız]."),
        tr("Wo bist du?", "Neredesin?"),
        tr("im Schlafzimmer", "yatak odasında"),
        tr("Das Buch ist auf dem Tisch.", "Kitap masanın üstünde."),
        tr("die Waschmaschine", "çamaşır makinesi"),
        de("Kedi yatağın altında.", "Die Katze ist unter dem Bett."),
        de("Eczane bankanın karşısında.", "Die Apotheke ist gegenüber der Bank."),
        mc("Was heißt «kiralık»?", "", ["zu verkaufen", "zu vermieten", "geschlossen"], 1, answer="zu vermieten",
           answer_say="«kiralık» heißt zu vermieten."),
        mc("Was sagt man zu einer neuen Wohnung?", "", ["«Güle güle otur!»", "«Hoş bulduk!»", "«Afiyet olsun!»"],
           0),
    ])
    L.summary([
        ("t", "Räume: «salon, yatak odası, mutfak, banyo, balkon»",
         "Die Räume: «salon, yatak odası, mutfak, banyo, balkon»."),
        ("t", "Lokativ: «ev[de], oda[da], mutfak[ta], Berlin'[de]»",
         "Der Lokativ: «evde, odada, mutfakta, Berlin'de»."),
        ("t", "mit „sein“: «Evdeyim. Neredesin?»", "Mit sein: «Evdeyim». «Neredesin?»"),
        ("t", "Positionen: «masanın üstünde / altında / yanında / önünde / arkasında»",
         "Positionen: «masanın üstünde, altında, yanında, önünde, arkasında»."),
    ])
    return L
