"""Lektion 9: var & yok – „es gibt“ und „haben“, Zahlen + Nomen, kaç?"""
from lektionen import de, fill, mc, tr

HAVE = [
    ("es gibt / vorhanden", "var", "✅"),
    ("es gibt nicht / nicht da", "yok", "❌"),
    ("die Zeit", "zaman", "⏰", "auch: «vakit» → «vaktim yok»"),
    ("das Geld", "para", "💶"),
    ("die Arbeit, der Job", "iş", "💼"),
    ("die Frage", "soru", "❓"),
    ("das Problem", "sorun", "⚠", "auch: «problem»"),
    ("die Idee", "fikir", "💡", "meine Idee: «fikrim»"),
    ("das Auto", "araba", "🚗"),
    ("das Fahrrad", "bisiklet", "🚲"),
    ("der Garten", "bahçe", "🌳"),
    ("der Hund", "köpek", "🐕"),
    ("die Katze", "kedi", "🐈"),
    ("der Vogel", "kuş", "🐦"),
    ("der Fisch", "balık", "🐟"),
    ("das Haustier", "evcil hayvan", "🐾"),
    ("der Termin", "randevu", "📅"),
    ("der Führerschein", "ehliyet", "🪪"),
    ("Stück (beim Zählen)", "tane", "🔢", "«Kaç tane?» = Wie viele Stück?"),
    ("gar nicht, überhaupt nicht", "hiç", "🚫", "«Hiç param yok.» = Ich habe gar kein Geld."),
]
PLACES = [
    ("die Bank", "banka", "🏦"), ("die Apotheke", "eczane", "💊"), ("der Supermarkt", "market", "🛒"),
    ("das Restaurant", "restoran", "🍽"), ("das Café", "kafe", "☕"), ("die Toilette", "tuvalet", "🚻"),
    ("der Geldautomat", "bankamatik", "🏧", "auch: «ATM»"), ("die Bäckerei", "fırın", "🥖"),
    ("das Hotel", "otel", "🏨"), ("der Park", "park", "🏞"), ("die Haltestelle", "durak", "🚏"),
    ("die Moschee", "cami", "🕌"), ("das Krankenhaus", "hastane", "🏥"), ("das Kino", "sinema", "🎬"),
]


def build(K, num):
    L = K.lesson(num, "Var mı? Yok mu?", "„es gibt“ und „haben“ – var & yok", "🔑", short="var & yok")
    L.title(["«var» und «yok»: es gibt – es gibt nicht",
             "„haben“ auf Türkisch: «Arabam var.»",
             "fragen: «… var mı?»",
             "Wie viele? «kaç» + Zahl + Nomen"])
    L.sec("Grammatik", "Grammatik: var und yok")
    L.explain("Zwei wichtige Wörter: var und yok", [
        ("big", "var = es gibt  ·  yok = es gibt nicht", "«var» heißt es gibt. «yok» heißt es gibt nicht."),
        ("ex", "Burada bir banka var.", "Hier gibt es eine Bank."),
        ("ex", "Burada banka yok.", "Hier gibt es keine Bank."),
        ("ex", "Evde kimse yok.", "Niemand ist zu Hause."),
        ("t", "«var» und «yok» stehen immer am **Satzende**.", "«var» und «yok» stehen immer am Satzende."),
    ], status=True)
    L.explain("„Haben“ auf Türkisch", [
        "Ein Verb „haben“ gibt es **nicht**. Man sagt: „Mein Auto gibt es.“",
        ("big", "araba[m] var = ich habe ein Auto", "«Arabam var». Wörtlich: Mein Auto gibt es. "
                                                   "Also: Ich habe ein Auto."),
        ("ex", "Arabam yok.", "Ich habe kein Auto."),
        ("ex", "Bir kız kardeşim var.", "Ich habe eine Schwester."),
        ("ex", "Bugün zamanım yok.", "Heute habe ich keine Zeit."),
        ("t", "Du brauchst also die **Possessivendung** aus Lektion 8 + «var / yok».",
         "Du brauchst also die Possessivendung aus Lektion acht, und dann «var» oder «yok»."),
    ], status=True)
    L.table("Ich habe … – du hast …",
            [("", "b"), ("ein Auto haben", "tr"), ("Zeit haben", "tr"), ("Deutsch", "de")],
            [["benim", "araba[m] var", "zaman[ım] var", "ich habe"],
             ["senin", "araba[n] var", "zaman[ın] var", "du hast"],
             ["onun", "araba[sı] var", "zaman[ı] var", "er / sie hat"],
             ["bizim", "araba[mız] var", "zaman[ımız] var", "wir haben"],
             ["sizin", "araba[nız] var", "zaman[ınız] var", "ihr habt / Sie haben"],
             ["onların", "araba[ları] var", "zaman[ları] var", "sie haben"]],
            says=["«arabam var, zamanım var».", "«araban var, zamanın var».", "«arabası var, zamanı var».",
                  "«arabamız var, zamanımız var».", "«arabanız var, zamanınız var».",
                  "«arabaları var, zamanları var»."],
            note=("Verneinung: einfach «yok» statt «var»: «Arabam yok.» = Ich habe kein Auto.",
                  "Die Verneinung ist ganz einfach: «yok» statt «var». «Arabam yok». Ich habe kein Auto."),
            repeat=True)
    L.explain("Fragen mit var mı? / yok mu?", [
        ("t", "Frage: «var mı?» = gibt es? / hast du?", "Die Frage: «var mı?» Gibt es? Oder: hast du?"),
        ("ex", "Araban var mı? – Evet, var. / Hayır, yok.", "Hast du ein Auto? – Ja. / Nein."),
        ("ex", "Burada tuvalet var mı?", "Gibt es hier eine Toilette?"),
        ("ex", "Sorunuz var mı? – Evet, bir sorum var.", "Haben Sie eine Frage? – Ja, ich habe eine Frage."),
        ("ex", "Kimse yok mu?", "Ist niemand da?"),
        ("t", "Kurze Antwort: nur «Var.» oder «Yok.»", "Die kurze Antwort ist nur «var» oder «yok»."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Was hast du?")
    L.vocab("Was hast du?", HAVE)
    L.sec("Grammatik", "Grammatik: Wie viele?")
    L.explain("Wie viele? – kaç", [
        ("t", "«kaç?» = wie viele? – danach steht das Nomen in der **Einzahl**!",
         "«kaç» heißt wie viele. Danach steht das Nomen in der Einzahl!"),
        ("big", "iki kardeş – nicht: iki kardeşler", "«iki kardeş», zwei Geschwister. Nicht «iki kardeşler»."),
        ("ex", "Kaç kardeşin var? – İki kardeşim var.", "Wie viele Geschwister hast du? – Ich habe zwei."),
        ("ex", "Kaç tane elma var? – Beş tane.", "Wie viele Äpfel gibt es? – Fünf Stück."),
        ("t", "Auch nach «çok» (viel) und «birkaç» (einige) steht die **Einzahl**: «çok kitap», «birkaç gün».",
         "Auch nach «çok», viel, und «birkaç», einige, steht die Einzahl: «çok kitap», «birkaç gün»."),
        ("t", "«Hiç … yok» = gar kein: «Hiç param yok.»", "«Hiç» und «yok» heißt gar kein: «Hiç param yok»."),
    ], status=True)
    L.sentences("Beispielsätze: var und yok", [
        ("Bir köpeğim ve iki kedim var.", "Ich habe einen Hund und zwei Katzen."),
        ("Kaç çocuğunuz var? – Üç çocuğumuz var.", "Wie viele Kinder haben Sie? – Wir haben drei Kinder."),
        ("Ahmet'in arabası yok, bisikleti var.", "Ahmet hat kein Auto, er hat ein Fahrrad."),
        ("Bugün çok işim var.", "Heute habe ich viel Arbeit."),
        ("Maalesef hiç zamanım yok.", "Leider habe ich gar keine Zeit."),
        ("Evde süt var mı? – Hayır, yok.", "Gibt es Milch zu Hause? – Nein."),
        ("Bir fikrim var!", "Ich habe eine Idee!"),
        ("Sorun yok!", "Kein Problem!"),
    ])
    L.sec("Wortschatz", "Wortschatz: Gibt es hier …?")
    L.vocab("Gibt es hier …?", PLACES, per_page=7)
    L.sentences("Fragen in der Stadt", [
        ("Affedersiniz, yakında bir eczane var mı?", "Entschuldigung, gibt es hier in der Nähe eine Apotheke?"),
        ("Evet, var. Köşede bir eczane var.", "Ja. An der Ecke ist eine Apotheke."),
        ("Burada bankamatik var mı?", "Gibt es hier einen Geldautomaten?"),
        ("Maalesef burada bankamatik yok.", "Leider gibt es hier keinen Geldautomaten."),
        ("Otelde internet var mı?", "Gibt es im Hotel Internet?"),
        ("Bu akşam boş masanız var mı?", "Haben Sie heute Abend einen freien Tisch?"),
    ])
    L.sec("Dialog", "Dialog: Haustiere und Geschwister")
    L.dialog("Dialog: Hast du Geschwister?", {"A": ("Selin", "🧑", "tr2"), "B": ("Max", "👱", "tr")}, [
        ("A", "Max, kardeşin var mı?", "Max, hast du Geschwister?"),
        ("B", "Evet, bir ağabeyim ve bir kız kardeşim var. Senin?",
         "Ja, ich habe einen älteren Bruder und eine jüngere Schwester. Und du?"),
        ("A", "Benim kardeşim yok. Ama bir köpeğim var!", "Ich habe keine Geschwister. Aber ich habe einen Hund!"),
        ("B", "Gerçekten mi? Adı ne?", "Wirklich? Wie heißt er?"),
        ("A", "Adı Karabaş. Çok tatlı. Senin evcil hayvanın var mı?", "Er heißt «Karabaş». Er ist sehr süß. "
                                                                         "Hast du ein Haustier?"),
        ("B", "Hayır, yok. Evimiz çok küçük, bahçemiz de yok.", "Nein. Unser Haus ist sehr klein, und wir "
                                                                  "haben auch keinen Garten."),
        ("A", "Bu akşam zamanın var mı? Karabaş'la parka gidiyoruz.",
         "Hast du heute Abend Zeit? Wir gehen mit «Karabaş» in den Park."),
        ("B", "Evet, var! Harika fikir!", "Ja, habe ich! Tolle Idee!"),
    ])
    L.sec("Übung", "Übungen: var und yok")
    L.quiz([
        tr("Ich habe ein Auto.", "Arabam var."),
        tr("Ich habe keine Zeit.", "Zamanım yok."),
        tr("Haben Sie eine Frage?", "Sorunuz var mı?", explain="«soru» + «nuz» = Ihre Frage"),
        tr("Gibt es hier eine Toilette?", "Burada tuvalet var mı?"),
        tr("Wie viele Geschwister hast du?", "Kaç kardeşin var?"),
        tr("Kein Problem!", "Sorun yok!"),
        fill("İki kardeş___ var. (Ich habe zwei Geschwister.)", "İki kardeş[im] var."),
        fill("Onun köpe___ var. (Er hat einen Hund.)", "Onun köpe[ği] var.", explain="k wird zu ğ"),
        de("Hiç param yok.", "Ich habe gar kein Geld."),
        de("Evde kimse yok.", "Niemand ist zu Hause."),
        mc("Was ist richtig? „drei Bücher“", "", ["«üç kitaplar»", "«üç kitap»", "«kitap üç»"], 1,
           explain="nach Zahlen: Einzahl"),
        mc("„Hast du ein Fahrrad?“ – „Nein.“ Die kurze Antwort ist:", "", ["«Var.»", "«Yok.»", "«Değil.»"], 1),
    ])
    L.summary([
        ("t", "«var» = es gibt · «yok» = es gibt nicht", "«var» heißt es gibt, «yok» es gibt nicht."),
        ("t", "haben: «Araba[m] var.» · nicht haben: «Araba[m] yok.»",
         "Haben: «Arabam var». Nicht haben: «Arabam yok»."),
        ("t", "Frage: «Araban var mı?» – «Var.» / «Yok.»", "Die Frage: «Araban var mı?» Antwort: «Var» oder «Yok»."),
        ("t", "«kaç» + Zahl + Nomen in der **Einzahl**: «iki kardeş»",
         "Nach «kaç» und nach Zahlen steht das Nomen in der Einzahl: «iki kardeş»."),
    ])
    return L
