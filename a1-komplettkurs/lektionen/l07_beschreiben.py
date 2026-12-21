"""Lektion 7: Dinge beschreiben – bu/şu/o, bir, Mehrzahl, Adjektive, Farben."""
from lektionen import fill, mc, tr

THINGS = [
    ("das Buch", "kitap", "📕"), ("der Stift", "kalem", "✏"), ("das Heft", "defter", "📓"),
    ("die Tasche", "çanta", "👜"), ("das Handy, das Telefon", "telefon", "📱"), ("der Computer", "bilgisayar", "💻"),
    ("der Schlüssel", "anahtar", "🔑"), ("die Uhr", "saat", "⌚", "saat heißt auch: Stunde"),
    ("die Brille", "gözlük", "👓"), ("der Regenschirm", "şemsiye", "☂"), ("die Geldbörse", "cüzdan", "👛"),
    ("das Papier", "kâğıt", "📄"), ("das Foto", "fotoğraf", "🖼"), ("die Karte, der Stadtplan", "harita", "🗺"),
    ("die Sache, das Ding", "şey", "📦"),
]
ADJ = [
    ("groß", "büyük", "🐘", "Gegenteil: küçük"), ("klein", "küçük", "🐭"),
    ("lang, groß (Person)", "uzun", "📏", "Gegenteil: kısa"), ("kurz, klein (Person)", "kısa", "✂"),
    ("neu", "yeni", "✨", "Gegenteil: eski"), ("alt (Sache)", "eski", "🏚"),
    ("jung", "genç", "🧑", "Gegenteil: yaşlı"), ("alt (Person)", "yaşlı", "👴"),
    ("gut", "iyi", "👍", "Gegenteil: kötü"), ("schlecht", "kötü", "👎"),
    ("schön", "güzel", "🌸", "Gegenteil: çirkin"), ("hässlich", "çirkin", "👹"),
    ("warm, heiß", "sıcak", "🔥", "Gegenteil: soğuk"), ("kalt", "soğuk", "🧊"),
    ("billig", "ucuz", "🏷", "Gegenteil: pahalı"), ("teuer", "pahalı", "💎"),
    ("leicht, einfach", "kolay", "😌", "Gegenteil: zor"), ("schwer, schwierig", "zor", "😓"),
    ("schnell", "hızlı", "🐇", "Gegenteil: yavaş"), ("langsam", "yavaş", "🐢"),
    ("sauber", "temiz", "🧼", "Gegenteil: kirli"), ("schmutzig", "kirli", "💩"),
    ("offen, geöffnet", "açık", "🔓", "açık heißt auch: hell (Farbe)"), ("geschlossen", "kapalı", "🔒"),
    ("voll", "dolu", "🥛", "Gegenteil: boş"), ("leer", "boş", "🫙"),
    ("reich", "zengin", "💰", "Gegenteil: fakir"), ("arm", "fakir", "🪙"),
    ("nah", "yakın", "📍", "Gegenteil: uzak"), ("weit, fern", "uzak", "🔭"),
    ("schwer (Gewicht)", "ağır", "🏋", "Gegenteil: hafif"), ("leicht (Gewicht)", "hafif", "🪶"),
    ("richtig", "doğru", "✅", "Gegenteil: yanlış"), ("falsch", "yanlış", "❌"),
    ("glücklich", "mutlu", "😊", "Gegenteil: üzgün"), ("traurig", "üzgün", "😢"),
    ("interessant", "ilginç", "🤩", "Gegenteil: sıkıcı"), ("langweilig", "sıkıcı", "🥱"),
    ("sehr, viel", "çok", "➕"), ("ein bisschen", "biraz", "🤏"),
]
COLORS = [
    ("weiß", "beyaz", "⚪"), ("schwarz", "siyah", "⚫"), ("rot", "kırmızı", "🔴"), ("blau", "mavi", "🔵"),
    ("grün", "yeşil", "🟢"), ("gelb", "sarı", "🟡"), ("orange", "turuncu", "🟠"), ("lila", "mor", "🟣"),
    ("rosa", "pembe", "🌸"), ("braun", "kahverengi", "🟤", "wörtlich: kaffeefarben"),
    ("grau", "gri", "🩶"), ("dunkelblau", "lacivert", "🫐"),
    ("die Farbe", "renk", "🎨"), ("Welche Farbe?", "Ne renk?", "❓"),
    ("hell… (z. B. hellblau)", "açık mavi", "🩵", "açık = hell"), ("dunkel… (z. B. dunkelgrün)", "koyu yeşil", "🌲",
                                                                  "koyu = dunkel"),
]


def build(K, num):
    L = K.lesson(num, "Sıfatlar ve renkler", "Dinge beschreiben & Farben", "🎨", short="Beschreiben & Farben")
    L.title(["dies und das: bu, şu, o",
             "„ein“ = bir – und warum es keinen Artikel gibt",
             "Mehrzahl und Adjektive",
             "die Farben"])
    L.sec("Grammatik", "Grammatik: bu, şu, o")
    L.explain("Dies und das: bu, şu, o", [
        ("t", "«bu» = dies (hier, nah bei mir)", "«bu» heißt dies: hier, nah bei mir."),
        ("t", "«şu» = das da (etwas weiter weg, oft mit Zeigen)", "«şu» heißt das da: etwas weiter weg."),
        ("t", "«o» = jenes (weit weg) – «o» heißt auch er, sie, es", "«o» heißt jenes, weit weg. Und «o» heißt "
                                                                       "auch er, sie, es."),
        ("ex", "Bu ne? – Bu bir kitap.", "Was ist das? – Das ist ein Buch."),
        ("ex", "Şu ne? – Şu bir kalem.", "Was ist das da? – Das ist ein Stift."),
        ("ex", "O ne? – O bir kuş.", "Was ist das dort? – Das ist ein Vogel."),
    ], status=True)
    L.explain("Kein Artikel – nur bir", [
        ("t", "Es gibt **keinen Artikel** wie der, die, das: «kitap» = das Buch / ein Buch / Buch.",
         "Es gibt keinen Artikel wie der, die, das. «kitap» heißt das Buch, ein Buch oder einfach Buch."),
        ("t", "«bir» heißt „eins“ und auch „ein / eine“: «bir kitap» = ein Buch.",
         "«bir» heißt eins und auch ein oder eine: «bir kitap», ein Buch."),
        ("t", "Mehrzahl: «bunlar» (diese), «şunlar» (die da), «onlar» (jene / sie)",
         "In der Mehrzahl: «bunlar», diese. «şunlar», die da. «onlar», jene oder sie."),
        ("ex", "Bunlar ne? – Bunlar elma.", "Was ist das? – Das sind Äpfel."),
        ("t", "Orte: «burada» = hier · «şurada» = da · «orada» = dort",
         "Für Orte: «burada», hier. «şurada», da. «orada», dort."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Dinge im Alltag")
    L.vocab("Dinge im Alltag", THINGS)
    L.sec("Wortschatz", "Wortschatz: Adjektive")
    L.vocab("Adjektive – Gegensätze", ADJ, per_page=8)
    L.sec("Grammatik", "Grammatik: Adjektive benutzen")
    L.explain("Adjektive benutzen", [
        ("t", "Das Adjektiv steht **vor** dem Nomen und ändert sich **nie**:", "Das Adjektiv steht vor dem Nomen "
                                                                                 "und ändert sich nie."),
        ("ex", "büyük ev  ·  büyük evler", "das große Haus  ·  die großen Häuser"),
        ("t", "Mit „ein“: Adjektiv + **bir** + Nomen", "Mit ein: erst das Adjektiv, dann «bir», dann das Nomen."),
        ("ex", "büyük bir ev", "ein großes Haus"),
        ("t", "Als Aussage steht das Adjektiv am **Ende**:", "Als Aussage steht das Adjektiv am Ende."),
        ("ex", "Ev büyük.", "Das Haus ist groß."),
    ], status=True)
    L.explain("Steigern: daha und en", [
        ("t", "«daha» = mehr → Komparativ: «daha büyük» = größer", "«daha» heißt mehr: «daha büyük», größer."),
        ("t", "«en» = am meisten → Superlativ: «en büyük» = am größten", "«en» heißt am meisten: «en büyük», "
                                                                          "am größten."),
        ("t", "„als“ = Endung **-den / -dan**: «Ankara'dan daha büyük» = größer als Ankara",
         "Als ist die Endung «den» oder «dan»: «Ankara'dan daha büyük», größer als Ankara."),
        ("ex", "İstanbul, Ankara'dan daha büyük.", "Istanbul ist größer als Ankara."),
        ("ex", "Bu, en güzel şehir.", "Das ist die schönste Stadt."),
        ("ex", "Çay kahveden daha ucuz.", "Tee ist billiger als Kaffee."),
        ("t", "«çok» = sehr: «çok güzel» · «biraz» = ein bisschen: «biraz soğuk»",
         "«çok» heißt sehr: «çok güzel». «biraz» heißt ein bisschen: «biraz soğuk»."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Farben")
    L.vocab("Farben", COLORS, per_page=8)
    L.sentences("Beispielsätze: beschreiben", [
        ("Araba kırmızı.", "Das Auto ist rot."),
        ("Kırmızı bir araba.", "Ein rotes Auto."),
        ("Bu çanta çok pahalı.", "Diese Tasche ist sehr teuer."),
        ("Şu ev yeni mi? – Hayır, eski.", "Ist das Haus da neu? – Nein, es ist alt."),
        ("Telefonum siyah, bilgisayarım gri.", "Mein Handy ist schwarz, mein Computer ist grau."),
        ("Bu kitap ilginç ama çok uzun.", "Dieses Buch ist interessant, aber sehr lang."),
        ("Türkçe zor mu? – Hayır, çok zor değil.", "Ist Türkisch schwer? – Nein, nicht sehr schwer."),
        ("Gökyüzü mavi, ağaçlar yeşil.", "Der Himmel ist blau, die Bäume sind grün."),
    ])
    L.sec("Übung", "Übungen: Beschreiben & Farben")
    L.quiz([
        tr("teuer", "pahalı"),
        tr("ein großes Haus", "büyük bir ev"),
        tr("Das Haus ist neu.", "Ev yeni."),
        tr("rot", "kırmızı"),
        tr("Welche Farbe?", "Ne renk?"),
        tr("größer", "daha büyük"),
        tr("«sıcak» (warm)", "soğuk", instr="Was ist das Gegenteil?", prompt_say="«sıcak»"),
        tr("«kolay» (leicht)", "zor", instr="Was ist das Gegenteil?", prompt_say="«kolay»"),
        tr("«yeni» (neu)", "eski", instr="Was ist das Gegenteil?", prompt_say="«yeni»"),
        fill("Bu ___? (Was ist das?)", "Bu [ne]?"),
        mc("„Das ist ein Buch.“ heißt:", "", ["«Bu bir kitap.»", "«Bir bu kitap.»", "«Kitap bir bu.»"], 0),
        mc("Was bedeutet «kahverengi»?", "", ["grau", "braun", "lila"], 1, answer="braun",
           answer_say="«kahverengi» heißt braun."),
    ])
    L.summary([
        ("t", "«bu» dies · «şu» das da · «o» jenes", "«bu», dies. «şu», das da. «o», jenes."),
        ("t", "Kein Artikel · «bir» = ein: «bir kitap»", "Kein Artikel. «bir» heißt ein: «bir kitap»."),
        ("t", "Adjektiv vor dem Nomen: «güzel bir şehir» · als Aussage am Ende: «Şehir güzel.»",
         "Das Adjektiv steht vor dem Nomen: «güzel bir şehir». Als Aussage am Ende: «Şehir güzel»."),
        ("t", "«daha» = -er · «en» = am -sten", "«daha» bildet den Komparativ, «en» den Superlativ."),
        ("t", "Farben: «beyaz, siyah, kırmızı, mavi, yeşil, sarı …»",
         "Die Farben: «beyaz, siyah, kırmızı, mavi, yeşil, sarı»."),
    ])
    return L
