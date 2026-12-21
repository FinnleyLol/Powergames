"""Lektion 17: Wetter & Natur – Wetterwörter, Temperatur, Jahreszeiten, Landschaft, Urlaub."""
from lektionen import de, fill, mc, tr

WEATHER = [
    ("das Wetter", "hava", "🌤", "«hava» heißt auch: Luft"), ("die Sonne", "güneş", "☀"),
    ("der Regen", "yağmur", "🌧"), ("der Schnee", "kar", "❄"), ("der Wind", "rüzgâr", "🌬"),
    ("die Wolke", "bulut", "☁"), ("der Nebel", "sis", "🌫"), ("der Sturm", "fırtına", "🌪"),
    ("das Gewitter", "gök gürültülü fırtına", "⛈", "Donner: «gök gürültüsü»"), ("der Blitz", "şimşek", "⚡"),
    ("der Regenbogen", "gökkuşağı", "🌈"), ("der Himmel", "gökyüzü", "🌌"),
    ("die Temperatur", "sıcaklık", "🌡"), ("das Grad", "derece", "🌡"),
]
WEATHER_ADJ = [
    ("sonnig", "güneşli", "☀"), ("regnerisch", "yağmurlu", "🌧"), ("verschneit", "karlı", "🌨"),
    ("windig", "rüzgârlı", "🌬"), ("bewölkt", "bulutlu", "☁"), ("neblig", "sisli", "🌫"),
    ("heiß, warm", "sıcak", "🥵"), ("kalt", "soğuk", "🥶"), ("lauwarm, mild", "ılık", "🌡"),
    ("kühl", "serin", "🍃"), ("schwül", "nemli", "💦", "«nem» = Feuchtigkeit"), ("trocken", "kuru", "🏜"),
]
WEATHER_PHRASES = [
    ("Wie ist das Wetter?", "Hava nasıl?", "❓"), ("Das Wetter ist schön.", "Hava güzel.", "😎"),
    ("Das Wetter ist schlecht.", "Hava kötü.", "😒"), ("Es regnet.", "Yağmur yağıyor.", "🌧",
                                                       "wörtlich: Regen regnet."),
    ("Es schneit.", "Kar yağıyor.", "🌨"), ("Die Sonne scheint.", "Güneş parlıyor.", "☀"),
    ("Es ist windig.", "Rüzgâr esiyor.", "🌬", "wörtlich: Wind weht."), ("Es ist sehr heiß.", "Hava çok sıcak.",
                                                                          "🥵"),
    ("Wie viel Grad ist es?", "Hava kaç derece?", "🌡"), ("Es ist 25 Grad.|Es ist fünfundzwanzig Grad.",
                                                          "Yirmi beş derece.", "🌡"),
    ("minus fünf Grad", "eksi beş derece", "🥶", "auch: «sıfırın altında beş»"),
    ("Mir ist kalt.", "Üşüyorum.", "🥶"), ("Mir ist heiß.", "Terliyorum.", "🥵", "wörtlich: Ich schwitze."),
]
NATURE = [
    ("die Natur", "doğa", "🌿"), ("das Meer", "deniz", "🌊"), ("der See", "göl", "🏞"), ("der Fluss", "nehir",
                                                                                     "🏞", "auch: «ırmak»"),
    ("der Berg", "dağ", "⛰"), ("der Wald", "orman", "🌲"), ("der Strand", "plaj", "🏖", "auch: «sahil» = Küste"),
    ("die Insel", "ada", "🏝"), ("der Baum", "ağaç", "🌳"), ("die Blume", "çiçek", "🌸"), ("das Gras", "çimen", "🌱"),
    ("die Erde, die Welt", "dünya", "🌍"), ("der Mond", "ay", "🌙"), ("der Stern", "yıldız", "⭐"),
    ("der Urlaub", "tatil", "🏖"),
]


def build(K, num):
    L = K.lesson(num, "Hava durumu", "Wetter & Natur", "🌦", short="Wetter & Natur")
    L.title(["Wetterwörter",
             "„Es regnet.“ – «Yağmur yağıyor.»",
             "Temperatur und Jahreszeiten",
             "Natur und Urlaub"])
    L.sec("Wortschatz", "Wortschatz: Wetter")
    L.vocab("Das Wetter", WEATHER)
    L.explain("Mit -li: sonnig, regnerisch …", [
        ("t", "Aus vielen Wetterwörtern wird mit **-li / -lı / -lu / -lü** ein Adjektiv:",
         "Aus vielen Wetterwörtern wird mit der Endung «li» ein Adjektiv."),
        ("big", "güneş → güneş[li] · bulut → bulut[lu]", "«güneş», «güneşli», sonnig. «bulut», «bulutlu», bewölkt."),
        ("ex", "Bugün hava güneşli.", "Heute ist es sonnig."),
        ("ex", "Yarın hava yağmurlu.", "Morgen ist es regnerisch."),
    ], status=True)
    L.vocab("Wetter beschreiben", WEATHER_ADJ)
    L.sec("Wortschatz", "Wortschatz: Über das Wetter sprechen")
    L.vocab("Über das Wetter sprechen", WEATHER_PHRASES)
    L.explain("Regen regnet, Wind weht", [
        ("t", "Im Türkischen „regnet der Regen“: «Yağmur yağıyor.» · «Kar yağıyor.»",
         "Im Türkischen regnet der Regen: «Yağmur yağıyor». Und der Schnee schneit: «Kar yağıyor»."),
        ("t", "Der Wind „weht“: «Rüzgâr esiyor.» · Die Sonne „glänzt“: «Güneş parlıyor.»",
         "Der Wind weht: «Rüzgâr esiyor». Die Sonne glänzt: «Güneş parlıyor»."),
        ("t", "Mir ist kalt = «Üşüyorum.» – ein eigenes Verb: «üşümek» (frieren)",
         "Mir ist kalt heißt «Üşüyorum». Dafür gibt es ein eigenes Verb: «üşümek», frieren."),
        ("t", "Kalt/warm für Sachen: «Su soğuk.» · für Personen: «Üşüyorum.»",
         "Für Sachen: «Su soğuk», das Wasser ist kalt. Für Personen: «Üşüyorum», mir ist kalt."),
    ], status=True)
    L.sentences("Beispielsätze: Wetter", [
        ("Bugün hava nasıl? – Hava çok güzel, güneşli.", "Wie ist das Wetter heute? – Sehr schön, sonnig."),
        ("İstanbul'da kışın kar yağıyor mu? – Bazen yağıyor.", "Schneit es in Istanbul im Winter? – Manchmal."),
        ("Antalya'da yazın hava çok sıcak, kırk derece!", "In Antalya ist es im Sommer sehr heiß, vierzig Grad!"),
        ("Dışarıda rüzgâr var, ceketini al.", "Draußen ist es windig, nimm deine Jacke."),
        ("Şemsiyen var mı? Yağmur yağıyor.", "Hast du einen Regenschirm? Es regnet."),
        ("En sevdiğim mevsim ilkbahar.", "Meine Lieblingsjahreszeit ist der Frühling."),
    ])
    L.explain("Mein Lieblings…: en sevdiğim", [
        ("t", "„mein Lieblings…“ = «en sevdiğim …» (wörtlich: das, was ich am meisten liebe)",
         "Mein Lieblings heißt «en sevdiğim». Wörtlich: das, was ich am meisten liebe."),
        ("ex", "En sevdiğim renk mavi.", "Meine Lieblingsfarbe ist Blau."),
        ("ex", "En sevdiğin yemek ne?", "Was ist dein Lieblingsessen?"),
        ("t", "Lerne «en sevdiğim» und «en sevdiğin» einfach als feste Wendung.",
         "Lerne «en sevdiğim» und «en sevdiğin» einfach als feste Wendung."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Natur")
    L.vocab("Natur und Landschaft", NATURE)
    L.sentences("Beispielsätze: Natur und Urlaub", [
        ("Türkiye'de çok güzel plajlar var.", "In der Türkei gibt es sehr schöne Strände."),
        ("Yazın denize gidiyoruz, kışın dağa.", "Im Sommer fahren wir ans Meer, im Winter in die Berge."),
        ("Ormanda yürüyüş yapıyorum.", "Ich wandere im Wald."),
        ("Bu gece gökyüzünde çok yıldız var.", "Heute Nacht sind viele Sterne am Himmel."),
        ("Tatilde ne yapıyorsun? – Denizde yüzüyorum.", "Was machst du im Urlaub? – Ich schwimme im Meer."),
    ])
    L.sec("Dialog", "Dialog: Urlaub am Telefon")
    L.dialog("Dialog: Wie ist das Wetter bei dir?", {"A": ("Ahmet", "🧔", "tr2"), "B": ("Lena", "👩", "tr")}, [
        ("A", "Lena, merhaba! Neredesin?", "Hallo Lena! Wo bist du?"),
        ("B", "Merhaba Ahmet! Tatildeyim, Bodrum'dayım.", "Hallo Ahmet! Ich bin im Urlaub, in Bodrum."),
        ("A", "Harika! Orada hava nasıl?", "Toll! Wie ist das Wetter dort?"),
        ("B", "Çok güzel. Güneşli ve sıcak, otuz iki derece.", "Sehr schön. Sonnig und heiß, zweiunddreißig Grad."),
        ("A", "Burada, Berlin'de hava çok kötü. Yağmur yağıyor ve çok soğuk.",
         "Hier in Berlin ist das Wetter sehr schlecht. Es regnet und es ist sehr kalt."),
        ("B", "Kaç derece?", "Wie viel Grad?"),
        ("A", "Sadece sekiz derece. Üşüyorum!", "Nur acht Grad. Mir ist kalt!"),
        ("B", "Gel, Bodrum'a gel! Deniz çok güzel, su ılık.", "Komm nach Bodrum! Das Meer ist herrlich, "
                                                              "das Wasser ist warm."),
        ("A", "Keşke! İyi tatiller!", "Schön wär's! Schönen Urlaub!"),
    ])
    L.sec("Übung", "Übungen: Wetter & Natur")
    L.quiz([
        tr("Wie ist das Wetter?", "Hava nasıl?"),
        tr("Es regnet.", "Yağmur yağıyor."),
        tr("Es schneit.", "Kar yağıyor."),
        tr("Mir ist kalt.", "Üşüyorum."),
        tr("sonnig", "güneşli"),
        tr("das Meer", "deniz"),
        fill("Hava bulut___. (bewölkt)", "Hava bulut[lu]."),
        fill("Hava kaç ___? (Wie viel Grad?)", "Hava kaç [derece]?"),
        de("Rüzgâr esiyor.", "Es ist windig. Der Wind weht."),
        de("En sevdiğim mevsim sonbahar.", "Meine Lieblingsjahreszeit ist der Herbst."),
        mc("Was bedeutet «gökkuşağı»?", "", ["der Regenbogen", "das Gewitter", "der Himmel"], 0,
           answer="der Regenbogen", answer_say="«gökkuşağı» ist der Regenbogen."),
        mc("„Schönen Urlaub!“ heißt:", "", ["«İyi tatiller!»", "«İyi yolculuklar!»", "«İyi geceler!»"], 0),
    ])
    L.summary([
        ("t", "«güneş, yağmur, kar, rüzgâr, bulut» → «güneşli, yağmurlu, karlı, rüzgârlı, bulutlu»",
         "«güneş, yağmur, kar, rüzgâr, bulut». Und: «güneşli, yağmurlu, karlı, rüzgârlı, bulutlu»."),
        ("t", "«Hava nasıl?» · «Yağmur yağıyor.» · «Hava kaç derece?»",
         "«Hava nasıl?» «Yağmur yağıyor». «Hava kaç derece?»"),
        ("t", "«Üşüyorum.» = Mir ist kalt.", "«Üşüyorum». Mir ist kalt."),
        ("t", "Natur: «deniz, göl, dağ, orman, plaj, ada»", "Die Natur: «deniz, göl, dağ, orman, plaj, ada»."),
    ])
    return L
