"""Lektion 11: Zeit – Wochentage, Monate, Jahreszeiten, Uhrzeit, Datum, „um … Uhr“."""
from lektionen import CLOCK, de, fill, mc, tr

DAYS = [
    ("Montag", "Pazartesi", "1️⃣", "wörtlich: nach dem Markttag"), ("Dienstag", "Salı", "2️⃣"),
    ("Mittwoch", "Çarşamba", "3️⃣"), ("Donnerstag", "Perşembe", "4️⃣"),
    ("Freitag", "Cuma", "5️⃣", "Tag des Freitagsgebets"), ("Samstag", "Cumartesi", "6️⃣"),
    ("Sonntag", "Pazar", "7️⃣", "«pazar» heißt auch: Markt"),
    ("die Woche", "hafta", "📅"), ("das Wochenende", "hafta sonu", "🎉"),
    ("Welcher Tag ist heute?", "Bugün günlerden ne?", "❓", "auch: «Bugün hangi gün?»"),
]
MONTHS = [
    ("Januar", "Ocak", "❄"), ("Februar", "Şubat", "⛄"), ("März", "Mart", "🌱"), ("April", "Nisan", "🌷"),
    ("Mai", "Mayıs", "🌸"), ("Juni", "Haziran", "☀"), ("Juli", "Temmuz", "🏖"), ("August", "Ağustos", "🍉"),
    ("September", "Eylül", "🍂"), ("Oktober", "Ekim", "🎃"), ("November", "Kasım", "🌧"),
    ("Dezember", "Aralık", "🎄"), ("der Monat", "ay", "🗓", "«ay» heißt auch: der Mond"),
    ("das Jahr", "yıl", "📆", "auch: «sene»"),
]
SEASONS = [
    ("der Frühling", "ilkbahar", "🌷", "auch kurz: «bahar»"), ("der Sommer", "yaz", "☀"),
    ("der Herbst", "sonbahar", "🍂"), ("der Winter", "kış", "❄"), ("die Jahreszeit", "mevsim", "🔄"),
    ("im Sommer", "yazın", "🏖"), ("im Winter", "kışın", "⛷"),
]
TIME = [
    ("heute", "bugün", "📍"), ("morgen", "yarın", "➡"), ("gestern", "dün", "⬅"),
    ("übermorgen", "öbür gün", "⏩"), ("jetzt", "şimdi", "⏱"), ("der Tag", "gün", "🌞"),
    ("der Morgen, morgens", "sabah", "🌅"), ("der Mittag", "öğle", "🕛", "mittags: «öğlen»"),
    ("der Abend, abends", "akşam", "🌆"), ("die Nacht, nachts", "gece", "🌙"),
    ("die Stunde, die Uhr", "saat", "🕐"), ("die Minute", "dakika", "⏲"), ("die Sekunde", "saniye", "⏱"),
    ("früh", "erken", "🐓"), ("spät", "geç", "🦉"), ("immer", "her zaman", "♾"),
    ("jeden Tag", "her gün", "🔁"), ("diese Woche", "bu hafta", "📅"), ("nächste Woche", "gelecek hafta", "⏭"),
    ("letzte Woche", "geçen hafta", "⏮"), ("Wann?", "Ne zaman?", "❓"),
]


def build(K, num):
    L = K.lesson(num, "Zaman", "Zeit – Tage, Monate, Uhrzeit", "🕒", short="Zeit & Uhrzeit")
    L.title(["Wochentage, Monate, Jahreszeiten",
             "heute, morgen, gestern, morgens, abends …",
             "die Uhrzeit: Saat kaç?",
             "Datum und „um … Uhr“"])
    L.sec("Wortschatz", "Wortschatz: Wochentage")
    L.vocab("Die Wochentage", DAYS)
    L.explain("Wochentage benutzen", [
        ("t", "„am Montag“ = einfach «Pazartesi» oder «Pazartesi günü»",
         "Am Montag heißt einfach «Pazartesi» oder «Pazartesi günü»."),
        ("ex", "Cuma günü sinemaya gidiyoruz.", "Am Freitag gehen wir ins Kino."),
        ("t", "„montags / jeden Montag“ = «her Pazartesi» · „am Wochenende“ = «hafta sonu»",
         "Montags, also jeden Montag, heißt «her Pazartesi». Am Wochenende heißt «hafta sonu»."),
        "Wochentage und Monate schreibt man mit einem **großen** Anfangsbuchstaben.",
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Monate und Jahreszeiten")
    L.vocab("Die Monate", MONTHS)
    L.vocab("Die Jahreszeiten", SEASONS, review=False)
    L.sec("Wortschatz", "Wortschatz: Zeitangaben")
    L.vocab("Zeitangaben", TIME)
    L.sec("Grammatik", "Die Uhrzeit")
    L.explain("Wie spät ist es? – Saat kaç?", [
        ("big", "Saat kaç? – Saat üç.", "«Saat kaç?» Wie spät ist es? «Saat üç». Es ist drei Uhr."),
        ("t", "halb = «buçuk», **nach** der Stunde: «Saat üç buçuk.» = 3:30",
         "Halb heißt «buçuk» und steht nach der Stunde: «Saat üç buçuk». Drei Uhr dreißig."),
        ("t", "Achtung: 12:30 und 0:30 = «Saat yarım.»", "Achtung: zwölf Uhr dreißig heißt «Saat yarım»."),
        "Im Alltag zählt man meist nur bis **12** – dazu: sabah, öğleden sonra, akşam, gece.",
        ("ex", "Saat sabah yedi. · Saat akşam sekiz.", "Es ist sieben Uhr morgens. · Es ist acht Uhr abends."),
    ], status=True)
    L.explain("Viertel nach – Viertel vor", [
        ("t", "**nach**: Stunde + Endung **-i** · «geçiyor» (geht vorbei)", "Für nach: Die Stunde bekommt die "
                                                                          "Endung «i», dann kommt «geçiyor»."),
        ("big", "Saat üç[ü] çeyrek geçiyor. = 3:15", "«Saat üçü çeyrek geçiyor». Viertel nach drei."),
        ("t", "**vor**: Stunde + Endung **-e** · «var»", "Für vor: Die Stunde bekommt die Endung «e», dann kommt «var»."),
        ("big", "Saat dörd[e] çeyrek var. = 3:45", "«Saat dörde çeyrek var». Viertel vor vier."),
        ("t", "«çeyrek» = Viertel · Minuten: «Saat beşi on geçiyor.» = 5:10 · «Saat altıya beş var.» = 5:55",
         "«çeyrek» heißt Viertel. Mit Minuten: «Saat beşi on geçiyor», zehn nach fünf. "
         "«Saat altıya beş var», fünf vor sechs."),
    ], status=True)
    L.table("Die Stunden: nach – vor – um (1 bis 6)",
            [("Uhr", "b"), ("nach … (-i)", "tr"), ("vor … (-e)", "tr"), ("um … (-de)", "tr")],
            [["1", "bir[i]", "bir[e]", "bir[de]"], ["2", "iki[yi]", "iki[ye]", "iki[de]"],
             ["3", "üç[ü]", "üç[e]", "üç[te]"], ["4", "dörd[ü]", "dörd[e]", "dört[te]"],
             ["5", "beş[i]", "beş[e]", "beş[te]"], ["6", "altı[yı]", "altı[ya]", "altı[da]"]],
            says=["eins: «biri, bire, birde».", "zwei: «ikiyi, ikiye, ikide».", "drei: «üçü, üçe, üçte».",
                  "vier: «dördü, dörde, dörtte».", "fünf: «beşi, beşe, beşte».", "sechs: «altıyı, altıya, altıda»."],
            note=("Achtung: «dört» wird vor Vokal zu «dörd-»: «dördü», «dörde».",
                  "Achtung: «dört» wird vor einem Vokal zu «dörd»: «dördü», «dörde»."),
            repeat=True)
    L.table("Die Stunden: nach – vor – um (7 bis 12)",
            [("Uhr", "b"), ("nach … (-i)", "tr"), ("vor … (-e)", "tr"), ("um … (-de)", "tr")],
            [["7", "yedi[yi]", "yedi[ye]", "yedi[de]"], ["8", "sekiz[i]", "sekiz[e]", "sekiz[de]"],
             ["9", "dokuz[u]", "dokuz[a]", "dokuz[da]"], ["10", "on[u]", "on[a]", "on[da]"],
             ["11", "on bir[i]", "on bir[e]", "on bir[de]"], ["12", "on iki[yi]", "on iki[ye]", "on iki[de]"]],
            says=["sieben: «yediyi, yediye, yedide».", "acht: «sekizi, sekize, sekizde».",
                  "neun: «dokuzu, dokuza, dokuzda».", "zehn: «onu, ona, onda».",
                  "elf: «on biri, on bire, on birde».", "zwölf: «on ikiyi, on ikiye, on ikide»."],
            repeat=True)
    L.explain("Um wie viel Uhr? – Saat kaçta?", [
        ("t", "„um … Uhr“ = Stunde + **-de / -da / -te / -ta**", "Um soundso viel Uhr: die Stunde mit «de» "
                                                                   "oder «da»."),
        ("ex", "Saat kaçta? – Saat sekizde.", "Um wie viel Uhr? – Um acht Uhr."),
        ("ex", "Film saat dokuz buçukta başlıyor.", "Der Film beginnt um halb zehn."),
        ("t", "Mit Vierteln: «üçü çeyrek **geçe**» = um Viertel nach drei · «dörde çeyrek **kala**» = um "
              "Viertel vor vier",
         "Mit Vierteln sagt man «geçe» und «kala»: «üçü çeyrek geçe», um Viertel nach drei. «dörde çeyrek kala», "
         "um Viertel vor vier."),
        ("ex", "Ders onu çeyrek geçe bitiyor.", "Der Unterricht endet um Viertel nach zehn."),
    ], status=True)
    L.explain("Das Datum", [
        ("t", "Datum: Tag + Monat (+ Jahr): «21 Aralık 2026» = «yirmi bir Aralık iki bin yirmi altı»",
         "Das Datum: Tag, Monat, Jahr. «yirmi bir Aralık iki bin yirmi altı»."),
        ("ex", "Bugün ayın kaçı? – Bugün on beş Mayıs.", "Der Wievielte ist heute? – Heute ist der 15. Mai."),
        ("ex", "Doğum günün ne zaman? – Üç Mart'ta.", "Wann hast du Geburtstag? – Am dritten März."),
        ("t", "„im Mai“ = «Mayıs ayında» · „im Jahr 2020“ = «2020'de» («iki bin yirmide»)",
         "Im Mai heißt «Mayıs ayında». Im Jahr zwanzig zwanzig heißt «iki bin yirmide»."),
    ], status=True)
    L.sentences("Beispielsätze: Zeit", [
        ("Saat kaç? – Saat on bir buçuk.", "Wie spät ist es? – Halb zwölf."),
        ("Her sabah saat yedide kalkıyorum.", "Ich stehe jeden Morgen um sieben auf."),
        ("Bugün Salı, yarın Çarşamba.", "Heute ist Dienstag, morgen ist Mittwoch."),
        ("Hafta sonu ne yapıyorsun?", "Was machst du am Wochenende?"),
        ("Yazın tatile gidiyoruz.", "Im Sommer fahren wir in den Urlaub."),
        ("Doğum günüm Temmuz ayında.", "Mein Geburtstag ist im Juli."),
        ("Banka saat dokuzda açılıyor.", "Die Bank öffnet um neun Uhr."),
        ("Geç kaldım, özür dilerim!", "Ich bin zu spät, entschuldige!"),
    ])
    L.sec("Dialog", "Dialog: Verabredung")
    L.dialog("Dialog: Verabredung", {"A": ("Kerem", "🧑", "tr2"), "B": ("Paul", "👱", "tr")}, [
        ("A", "Paul, Cumartesi boş musun?", "Paul, hast du am Samstag Zeit?"),
        ("B", "Cumartesi sabah çalışıyorum ama öğleden sonra boşum.",
         "Am Samstagmorgen arbeite ich, aber am Nachmittag habe ich Zeit."),
        ("A", "Harika! Sinemaya gidelim mi?", "Super! Wollen wir ins Kino gehen?"),
        ("B", "Olur. Film saat kaçta?", "Gern. Um wie viel Uhr ist der Film?"),
        ("A", "Saat dördü çeyrek geçe ve saat yedide.", "Um Viertel nach vier und um sieben."),
        ("B", "Saat yedi daha iyi.", "Sieben ist besser."),
        ("A", "Tamam. Altı buçukta sinemanın önünde buluşalım.",
         "Okay. Treffen wir uns um halb sieben vor dem Kino."),
        ("B", "Anlaştık! Cumartesi görüşürüz.", "Abgemacht! Bis Samstag."),
    ])
    L.sec("Übung", "Übungen: Zeit und Uhrzeit")
    L.quiz([
        tr("3:00", "Saat üç.", instr=CLOCK, prompt_say=""),
        tr("8:30", "Saat sekiz buçuk.", instr=CLOCK, prompt_say=""),
        tr("12:30", "Saat yarım.", instr=CLOCK, prompt_say=""),
        tr("5:15", "Saat beşi çeyrek geçiyor.", instr=CLOCK, prompt_say=""),
        tr("9:45", "Saat ona çeyrek var.", instr=CLOCK, prompt_say=""),
        tr("2:10", "Saat ikiyi on geçiyor.", instr=CLOCK, prompt_say=""),
        tr("6:55", "Saat yediye beş var.", instr=CLOCK, prompt_say=""),
        tr("Donnerstag", "Perşembe"),
        tr("im Winter", "kışın"),
        tr("Um wie viel Uhr?", "Saat kaçta?"),
        fill("Ders saat dokuz___ başlıyor. (um neun)", "Ders saat dokuz[da] başlıyor."),
        de("Doğum günüm Ekim ayında.", "Mein Geburtstag ist im Oktober."),
        de("öbür gün", "übermorgen"),
        mc("Welcher Monat ist «Ağustos»?", "", ["April", "August", "Oktober"], 1, answer="August",
           answer_say="«Ağustos» ist der August."),
    ])
    L.summary([
        ("t", "Tage: «Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi, Pazar»",
         "Die Tage: «Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi, Pazar»."),
        ("t", "«Saat kaç?» – «Saat üç (buçuk).»", "«Saat kaç?» «Saat üç», oder «Saat üç buçuk»."),
        ("t", "nach: «üç[ü] çeyrek geçiyor» · vor: «dörd[e] çeyrek var»",
         "Nach: «üçü çeyrek geçiyor». Vor: «dörde çeyrek var»."),
        ("t", "um: «Saat kaçta?» – «Saat sekiz[de].»", "Um: «Saat kaçta?» «Saat sekizde»."),
        ("t", "«bugün, yarın, dün · sabah, öğle, akşam, gece»", "«bugün, yarın, dün». «sabah, öğle, akşam, gece»."),
    ])
    return L
