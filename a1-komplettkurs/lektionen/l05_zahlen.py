"""Lektion 5: Zahlen, Ordnungszahlen, Alter, Preise, Telefonnummern."""
from kurs import E
from lektionen import NUM, de, mc, tr

N = E.tr_number
KEYCAP = {i: f"{i}️⃣" for i in range(10)}
KEYCAP[10] = "🔟"
DE_NUM = ["null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn"]


def build(K, num):
    L = K.lesson(num, "Sayılar", "Zahlen, Alter & Preise", "🔢", short="Zahlen")
    L.title(["die Zahlen von 0 bis 1 000 000",
             "große Zahlen bilden: ganz einfach!",
             "Ordnungszahlen: der erste, zweite …",
             "Alter, Preise und Telefonnummern"])
    L.sec("Wortschatz", "Zahlen 0 bis 10")
    L.vocab("Zahlen 0 – 10", [(f"{i}|{DE_NUM[i]}", N(i), KEYCAP[i]) for i in range(11)], per_page=6)
    L.sec("Wortschatz", "Zahlen 11 bis 19 und die Zehner")
    L.table("11 bis 19: zehn + eins …",
            [("Zahl", "b"), ("Türkisch", "tr"), ("Zahl", "b"), ("Türkisch", "tr")],
            [["11", "on bir", "16", "on altı"], ["12", "on iki", "17", "on yedi"], ["13", "on üç", "18", "on sekiz"],
             ["14", "on dört", "19", "on dokuz"], ["15", "on beş", "", ""]],
            says=["«on bir», «on altı».", "«on iki», «on yedi».", "«on üç», «on sekiz».", "«on dört», «on dokuz».",
                  "«on beş»."],
            intro="Die Zahlen von elf bis neunzehn sind ganz logisch: zehn plus eins, zehn plus zwei und so weiter.",
            note=("Anders als im Deutschen: erst die Zehn, dann die Eins – «on bir» = „zehn eins“.",
                  "Anders als im Deutschen: erst die Zehn, dann die Eins. «on bir», wörtlich: zehn eins."),
            repeat=True)
    L.vocab("Die Zehner", [("20|zwanzig", "yirmi"), ("30|dreißig", "otuz"), ("40|vierzig", "kırk"),
                           ("50|fünfzig", "elli", None, "ll lang sprechen"), ("60|sechzig", "altmış"),
                           ("70|siebzig", "yetmiş"), ("80|achtzig", "seksen"), ("90|neunzig", "doksan")],
            per_page=8)
    L.vocab("Große Zahlen", [("100|hundert", "yüz", "💯", "nicht „bir yüz“!"), ("200|zweihundert", "iki yüz"),
                             ("1000|tausend", "bin", None, "nicht „bir bin“!"), ("2000|zweitausend", "iki bin"),
                             ("10.000|zehntausend", "on bin"), ("100.000|hunderttausend", "yüz bin"),
                             ("1.000.000|eine Million", "bir milyon"), ("1.000.000.000|eine Milliarde", "bir milyar")],
            per_page=8)
    L.sec("Grammatik", "Grammatik: Zahlen zusammensetzen")
    L.explain("Große Zahlen bilden", [
        "Zahlen werden einfach **hintereinander** gesagt – vom Großen zum Kleinen, wie man sie schreibt.",
        ("ex", "yirmi beş", "25 – zwanzig fünf"),
        ("ex", "kırk yedi", "47 – vierzig sieben"),
        ("ex", "yüz on iki", "112 – hundert zehn zwei"),
        ("ex", "bin dokuz yüz seksen dört", "1984"),
        ("ex", "iki bin yirmi altı", "2026"),
        ("rule", "Bei 100 und 1000 sagt man **kein „eins“**: «yüz» = 100, «bin» = 1000. Aber: «bir milyon».",
         "Bei hundert und tausend sagt man kein eins: «yüz», «bin». Aber: «bir milyon»."),
    ], status=True)
    L.explain("Zahlen und Nomen", [
        ("t", "Nach Zahlen steht **keine Mehrzahl**: «iki kedi» = zwei Katzen, «üç kitap» = drei Bücher.",
         "Nach Zahlen steht keine Mehrzahl: «iki kedi», zwei Katzen. «üç kitap», drei Bücher."),
        ("t", "Auch nach «kaç» (wie viele?) steht die Einzahl: «Kaç kardeşin var?» = Wie viele Geschwister hast du?",
         "Auch nach «kaç», wie viele, steht die Einzahl: «Kaç kardeşin var?» Wie viele Geschwister hast du?"),
        ("t", "«buçuk» = einhalb: «iki buçuk» = 2,5 · «yarım» = halb: «yarım kilo» = ein halbes Kilo",
         "«buçuk» heißt einhalb: «iki buçuk», zweieinhalb. «yarım» heißt halb: «yarım kilo», ein halbes Kilo."),
        ("t", "Zahlen mit Komma: «virgül» – «üç virgül beş» = 3,5",
         "Zahlen mit Komma sagt man mit «virgül»: «üç virgül beş»."),
    ])
    L.sec("Grammatik", "Ordnungszahlen")
    L.table("Ordnungszahlen: -inci / -ıncı / -uncu / -üncü",
            [("", "b"), ("Türkisch", "tr"), ("", "b"), ("Türkisch", "tr")],
            [["1.", "bir[inci]", "6.", "altı[ncı]"], ["2.", "iki[nci]", "7.", "yedi[nci]"],
             ["3.", "üç[üncü]", "8.", "sekiz[inci]"], ["4.", "dörd[üncü]", "9.", "dokuz[uncu]"],
             ["5.", "beş[inci]", "10.", "on[uncu]"]],
            says=["«birinci», «altıncı».", "«ikinci», «yedinci».", "«üçüncü», «sekizinci».", "«dördüncü», «dokuzuncu».",
                  "«beşinci», «onuncu»."],
            intro="Ordnungszahlen bekommen die Endung «inci». Das i folgt der großen Vokalharmonie.",
            note=("Beispiele: «birinci kat» = 1. Stock · «ikinci sokak» = 2. Straße · «üçüncü ders» = 3. Lektion",
                  "Beispiele: «birinci kat», der erste Stock. «ikinci sokak», die zweite Straße."),
            repeat=True)
    L.sec("Beispielsätze", "Alter, Preise, Telefonnummern")
    L.vocab("Fragen mit Zahlen", [
        ("Wie viele?", "Kaç?", "🔢"),
        ("Wie alt bist du?", "Kaç yaşındasın?", "🎂"),
        ("Ich bin fünfundzwanzig Jahre alt.", "Yirmi beş yaşındayım.", "2️⃣"),
        ("Wie viel kostet das?", "Bu ne kadar?", "🏷"),
        ("Wie viel Lira?", "Kaç lira?", "💵"),
        ("Fünfzehn Lira.", "On beş lira.", "💶"),
        ("das Geld", "para", "💰"),
        ("die Lira (türkische Währung)", "lira", "🇹🇷", "1 Lira = 100 Kuruş"),
        ("der Euro", "avro", "💶"),
        ("Wie ist deine Telefonnummer?", "Telefon numaran ne?", "📱"),
    ])
    L.sentences("Beispielsätze mit Zahlen", [
        ("Kaç yaşındasın? – Otuz iki yaşındayım.", "Wie alt bist du? – Ich bin 32 Jahre alt."),
        ("Annem altmış bir yaşında.", "Meine Mutter ist 61 Jahre alt."),
        ("Bu çanta ne kadar? – Yüz elli lira.", "Was kostet diese Tasche? – 150 Lira."),
        ("İki çay, lütfen.", "Zwei Tee, bitte."),
        ("Sınıfta on sekiz öğrenci var.", "In der Klasse sind 18 Schüler."),
        ("Telefon numaram: sıfır beş yüz otuz iki, yüz yirmi üç, kırk beş, altmış yedi.",
         "Meine Telefonnummer: 0532 123 45 67"),
        ("Evimiz üçüncü katta.", "Unsere Wohnung ist im dritten Stock."),
        ("Bin dokuz yüz doksan dokuzda doğdum.", "Ich bin 1999 geboren."),
    ])
    L.explain("Telefonnummern", [
        "Türkische Handynummern haben 11 Ziffern und beginnen mit **05**: 0532 123 45 67.",
        ("t", "Man spricht sie in **Gruppen**: «sıfır beş yüz otuz iki – yüz yirmi üç – kırk beş – altmış yedi».",
         "Man spricht sie in Gruppen: «sıfır beş yüz otuz iki, yüz yirmi üç, kırk beş, altmış yedi»."),
    ])
    L.sec("Übung", "Übungen: Zahlen")
    qs = [7, 13, 28, 46, 59, 64, 72, 85, 91, 100, 365, 1453, 2026]
    items = [tr(str(n), N(n), instr=NUM, prompt_say="") for n in qs]
    items[11] = tr("1453", N(1453), instr=NUM, prompt_say="", explain="1453: Eroberung Konstantinopels")
    items += [
        de("seksen sekiz", "88"),
        de("üç yüz kırk", "340"),
        tr("drei Bücher", "üç kitap", explain="nach Zahlen keine Mehrzahl!"),
        tr("Wie viel kostet das?", "Bu ne kadar?"),
        tr("Ich bin 40 Jahre alt.", "Kırk yaşındayım."),
        mc("Wie sagt man „der fünfte“?", "", ["«beşinci»", "«beşüncü»", "«beşıncı»"], 0),
    ]
    L.quiz(items)
    L.summary([
        ("t", "0–10: «sıfır, bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz, on»",
         "Null bis zehn: «sıfır, bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz, on»."),
        ("t", "Zehner: «yirmi, otuz, kırk, elli, altmış, yetmiş, seksen, doksan» · «yüz» · «bin»",
         "Die Zehner: «yirmi, otuz, kırk, elli, altmış, yetmiş, seksen, doksan». Hundert: «yüz». Tausend: «bin»."),
        ("t", "Zusammensetzen vom Großen zum Kleinen: 25 = «yirmi beş»", "Zusammensetzen: 25 ist «yirmi beş»."),
        "Nach Zahlen und «kaç» steht die Einzahl.",
        ("t", "Ordnungszahlen mit «-inci»: «birinci, ikinci, üçüncü»",
         "Ordnungszahlen mit «inci»: «birinci, ikinci, üçüncü»."),
    ])
    return L
