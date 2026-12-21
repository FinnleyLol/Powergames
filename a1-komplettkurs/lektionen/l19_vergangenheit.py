"""Lektion 19: Vergangenheit -di – Bejahung, Verneinung, Frage, „war“ (-ydi), vardı/yoktu, Zeitangaben."""
from lektionen import de, fill, mc, tr

PAST_TIME = [
    ("gestern", "dün", "⬅"), ("gestern Abend", "dün akşam", "🌆"), ("vorgestern", "evvelsi gün", "⏪",
                                                                   "auch: «önceki gün»"),
    ("letzte Woche", "geçen hafta", "📅"), ("letzten Monat", "geçen ay", "🗓"),
    ("letztes Jahr", "geçen yıl", "📆", "auch: «geçen sene»"), ("vor zwei Tagen", "iki gün önce", "⏮"),
    ("vor einer Stunde", "bir saat önce", "🕐"), ("vor kurzem", "az önce", "⏱"), ("früher", "eskiden", "📜"),
    ("schon, sowieso", "zaten", "✔"), ("noch (nicht)", "henüz", "⏳", "«Henüz yemedim.» = Ich habe noch nicht "
                                                                  "gegessen."),
]


def build(K, num):
    L = K.lesson(num, "Geçmiş zaman", "Die Vergangenheit: -di", "📜", short="Vergangenheit -di")
    L.title(["die Vergangenheit: «geldim» = ich kam / bin gekommen",
             "Verneinung und Frage",
             "„war“: «evdeydim», «hastaydım»",
             "gestern, letzte Woche, vor zwei Tagen"])
    L.sec("Grammatik", "Grammatik: die Vergangenheit -di")
    L.explain("Die Vergangenheit: -di", [
        ("t", "Für Dinge, die man **selbst erlebt** hat – „ich kam, ich bin gekommen“:",
         "Die Endung «di» benutzt man für Dinge, die man selbst erlebt hat. Ich kam, oder: ich bin gekommen."),
        ("big", "Stamm + [di] + Endung: gel[dim]", "Stamm, plus «di», plus Endung: «geldim». Ich bin gekommen."),
        ("t", "Große Vokalharmonie: **-di, -dı, -du, -dü**", "Große Vokalharmonie: «di, dı, du, dü»."),
        ("t", "Nach **f, s, t, k, ç, ş, h, p** wird d zu **t**: «yap[tım]», «git[tim]»",
         "Nach f, s, t, k, ç, ş, h, p wird das d zu t: «yaptım», «gittim»."),
        ("t", "Die Endungen sind kurz: **-m, -n, –, -k, -niz, -ler**", "Die Personalendungen sind hier kurz: "
                                                                        "m, n, nichts, k, niz, ler."),
    ], status=True)
    L.table("Vergangenheit: ich kam, ich machte …",
            [("", "b"), ("gel-", "tr"), ("yap-", "tr"), ("otur-", "tr"), ("gör-", "tr")],
            [["ben", "gel[dim]", "yap[tım]", "otur[dum]", "gör[düm]"],
             ["sen", "gel[din]", "yap[tın]", "otur[dun]", "gör[dün]"],
             ["o", "gel[di]", "yap[tı]", "otur[du]", "gör[dü]"],
             ["biz", "gel[dik]", "yap[tık]", "otur[duk]", "gör[dük]"],
             ["siz", "gel[diniz]", "yap[tınız]", "otur[dunuz]", "gör[dünüz]"],
             ["onlar", "gel[diler]", "yap[tılar]", "otur[dular]", "gör[düler]"]],
            says=["«geldim, yaptım, oturdum, gördüm».", "«geldin, yaptın, oturdun, gördün».",
                  "«geldi, yaptı, oturdu, gördü».", "«geldik, yaptık, oturduk, gördük».",
                  "«geldiniz, yaptınız, oturdunuz, gördünüz».", "«geldiler, yaptılar, oturdular, gördüler»."],
            sub="gelmek = kommen · yapmak = machen · oturmak = sitzen · görmek = sehen",
            repeat=True)
    L.table("Wichtige Verben in der Vergangenheit",
            [("Infinitiv", "tr"), ("ich …", "tr"), ("er / sie …", "tr"), ("Deutsch", "de")],
            [["gitmek", "git[tim]", "git[ti]", "gehen"], ["içmek", "iç[tim]", "iç[ti]", "trinken"],
             ["yemek", "ye[dim]", "ye[di]", "essen"], ["almak", "al[dım]", "al[dı]", "nehmen, kaufen"],
             ["okumak", "oku[dum]", "oku[du]", "lesen"], ["konuşmak", "konuş[tum]", "konuş[tu]", "sprechen"],
             ["başlamak", "başla[dım]", "başla[dı]", "beginnen"]],
            says=["«gitmek: gittim, gitti».", "«içmek: içtim, içti».", "«yemek: yedim, yedi».",
                  "«almak: aldım, aldı».", "«okumak: okudum, okudu».", "«konuşmak: konuştum, konuştu».",
                  "«başlamak: başladım, başladı»."],
            note=("Gut: In der Vergangenheit gibt es **keine** Stammänderung: «gittim», «yedim».",
                  "Gut zu wissen: In der Vergangenheit ändert sich der Stamm nicht: «gittim», «yedim»."),
            repeat=True)
    L.sec("Wortschatz", "Wortschatz: Zeitangaben für die Vergangenheit")
    L.vocab("Wann war das?", PAST_TIME)
    L.sentences("Beispielsätze: Vergangenheit", [
        ("Dün sinemaya gittim.", "Gestern bin ich ins Kino gegangen."),
        ("Geçen yıl Türkiye'ye gittik.", "Letztes Jahr sind wir in die Türkei gefahren."),
        ("Sabah kahvaltıda yumurta yedim.", "Am Morgen habe ich zum Frühstück ein Ei gegessen."),
        ("Ali iki saat önce aradı.", "Ali hat vor zwei Stunden angerufen."),
        ("Türkçe öğrenmeye geçen ay başladım.", "Ich habe letzten Monat angefangen, Türkisch zu lernen."),
        ("Çok güzel bir film gördük.", "Wir haben einen sehr schönen Film gesehen."),
    ])
    L.sec("Grammatik", "Grammatik: Verneinung und Frage")
    L.explain("Verneinung und Frage in der Vergangenheit", [
        ("t", "Verneinung: Stamm + **-me / -ma** + di: «gel[me]dim» = ich kam nicht",
         "Verneinung: Stamm plus «me» oder «ma», dann «di»: «gelmedim». Ich bin nicht gekommen."),
        ("t", "Frage: «mi» kommt **ganz ans Ende**: «Geldin [mi]?» = Bist du gekommen?",
         "Die Frage: «mi» kommt ganz ans Ende: «Geldin mi?» Bist du gekommen?"),
        ("ex", "Yemek yedin mi? – Hayır, henüz yemedim.", "Hast du gegessen? – Nein, noch nicht."),
        ("ex", "Filmi beğendiniz mi? – Evet, çok beğendik.", "Hat Ihnen der Film gefallen? – Ja, sehr."),
    ], status=True)
    L.table("Verneinung und Frage",
            [("", "b"), ("Verneinung", "tr"), ("Frage", "tr"), ("verneinte Frage", "tr")],
            [["ben", "gel[medim]", "geldim [mi]?", "gelmedim [mi]?"],
             ["sen", "gel[medin]", "geldin [mi]?", "gelmedin [mi]?"],
             ["o", "gel[medi]", "geldi [mi]?", "gelmedi [mi]?"],
             ["biz", "gel[medik]", "geldik [mi]?", "gelmedik [mi]?"],
             ["siz", "gel[mediniz]", "geldiniz [mi]?", "gelmediniz [mi]?"],
             ["onlar", "gel[mediler]", "geldiler [mi]?", "gelmediler [mi]?"]],
            says=["«gelmedim. geldim mi? gelmedim mi?»", "«gelmedin. geldin mi? gelmedin mi?»",
                  "«gelmedi. geldi mi? gelmedi mi?»", "«gelmedik. geldik mi? gelmedik mi?»",
                  "«gelmediniz. geldiniz mi? gelmediniz mi?»", "«gelmediler. geldiler mi? gelmediler mi?»"],
            repeat=True)
    L.sec("Grammatik", "Grammatik: „war“ – -ydi")
    L.explain("„Ich war …“ – -(y)di bei Nomen und Adjektiven", [
        ("t", "Auch Nomen, Adjektive und Ortsangaben bekommen **-di**: nach Vokal **-ydi**.",
         "Auch Nomen, Adjektive und Ortsangaben bekommen «di». Nach einem Vokal «ydi»."),
        ("big", "hasta[ydım] = ich war krank  ·  yorgun[dum] = ich war müde",
         "«hastaydım», ich war krank. «yorgundum», ich war müde."),
        ("ex", "Dün evdeydim.", "Gestern war ich zu Hause."),
        ("ex", "Film nasıldı? – Çok güzeldi!", "Wie war der Film? – Sehr schön!"),
        ("t", "«var» → «vardı» (es gab) · «yok» → «yoktu» (es gab nicht)",
         "«var» wird «vardı», es gab. «yok» wird «yoktu», es gab nicht."),
        ("ex", "Eskiden arabam vardı.", "Früher hatte ich ein Auto."),
    ], status=True)
    L.table("„war“: ich war …",
            [("", "b"), ("zu Hause", "tr"), ("krank", "tr"), ("müde", "tr")],
            [["ben", "evde[ydim]", "hasta[ydım]", "yorgun[dum]"],
             ["sen", "evde[ydin]", "hasta[ydın]", "yorgun[dun]"],
             ["o", "evde[ydi]", "hasta[ydı]", "yorgun[du]"],
             ["biz", "evde[ydik]", "hasta[ydık]", "yorgun[duk]"],
             ["siz", "evde[ydiniz]", "hasta[ydınız]", "yorgun[dunuz]"],
             ["onlar", "evde[ydiler]", "hasta[ydılar]", "yorgun[dular]"]],
            says=["«evdeydim, hastaydım, yorgundum».", "«evdeydin, hastaydın, yorgundun».",
                  "«evdeydi, hastaydı, yorgundu».", "«evdeydik, hastaydık, yorgunduk».",
                  "«evdeydiniz, hastaydınız, yorgundunuz».", "«evdeydiler, hastaydılar, yorgundular»."],
            note=("Verneinung: «değildi» – «Hasta değildim.» = Ich war nicht krank.",
                  "Die Verneinung: «değildi». «Hasta değildim». Ich war nicht krank."),
            repeat=True)
    L.sec("Hörverstehen", "Hörverstehen: Mein Urlaub")
    L.listen("Hörverstehen: Ayşes Urlaub", [
        "Merhaba, benim adım Ayşe.",
        "Geçen yaz ailemle Antalya'ya gittim.",
        "Uçakla gittik, yolculuk bir saat sürdü.",
        "Otelimiz denize çok yakındı.",
        "Her gün denizde yüzdük ve plajda kitap okudum.",
        "Akşamları restoranda balık yedik.",
        "Hava çok sıcaktı, otuz beş derece.",
        "Bir gün eski şehri gezdik. Çok güzeldi!",
        "Tatil bir hafta sürdü. Çok mutluydum.",
    ], intro="Hör gut zu: «Ayşe» erzählt von ihrem Urlaub. Danach siehst du den Text.")
    L.sentences("Der Text: Ayşes Urlaub", [
        ("Geçen yaz ailemle Antalya'ya gittim.", "Letzten Sommer bin ich mit meiner Familie nach Antalya gefahren."),
        ("Uçakla gittik, yolculuk bir saat sürdü.", "Wir sind geflogen, die Reise hat eine Stunde gedauert."),
        ("Otelimiz denize çok yakındı.", "Unser Hotel war ganz nah am Meer."),
        ("Her gün denizde yüzdük ve plajda kitap okudum.", "Jeden Tag sind wir im Meer geschwommen, und ich habe "
                                                            "am Strand gelesen."),
        ("Akşamları restoranda balık yedik.", "Abends haben wir im Restaurant Fisch gegessen."),
        ("Hava çok sıcaktı, otuz beş derece.", "Es war sehr heiß, fünfunddreißig Grad."),
        ("Bir gün eski şehri gezdik. Çok güzeldi!", "Eines Tages haben wir die Altstadt besichtigt. Sie war sehr "
                                                    "schön!"),
        ("Tatil bir hafta sürdü. Çok mutluydum.", "Der Urlaub hat eine Woche gedauert. Ich war sehr glücklich."),
    ])
    L.sec("Dialog", "Dialog: Wie war dein Wochenende?")
    L.dialog("Dialog: Wie war dein Wochenende?", {"A": ("Can", "🧑", "tr2"), "B": ("Nina", "👩", "tr")}, [
        ("A", "Günaydın Nina! Hafta sonun nasıldı?", "Guten Morgen, Nina! Wie war dein Wochenende?"),
        ("B", "Çok güzeldi! Cumartesi arkadaşlarımla Kapadokya'ya gittik.",
         "Sehr schön! Am Samstag bin ich mit Freunden nach Kappadokien gefahren."),
        ("A", "Vay! Balona bindiniz mi?", "Wow! Seid ihr Ballon gefahren?"),
        ("B", "Evet, bindik! Sabah saat beşte kalktık. Manzara harikaydı.",
         "Ja! Wir sind um fünf Uhr morgens aufgestanden. Die Aussicht war fantastisch."),
        ("A", "Fotoğraf çektin mi?", "Hast du Fotos gemacht?"),
        ("B", "Tabii, çok fotoğraf çektim. Sen ne yaptın?", "Klar, ich habe viele Fotos gemacht. Was hast du "
                                                             "gemacht?"),
        ("A", "Ben hiçbir şey yapmadım. Hastaydım, evdeydim.", "Ich habe gar nichts gemacht. Ich war krank und "
                                                               "zu Hause."),
        ("B", "Geçmiş olsun! Şimdi nasılsın?", "Gute Besserung! Wie geht es dir jetzt?"),
        ("A", "Sağ ol, şimdi iyiyim.", "Danke, jetzt geht es mir gut."),
    ])
    L.sec("Übung", "Übungen: Vergangenheit")
    L.quiz([
        fill("Dün sinemaya git___. (ich ging)", "Dün sinemaya git[tim]."),
        fill("Biz çok güzel bir film gör___. (wir sahen)", "Biz çok güzel bir film gör[dük]."),
        fill("Sen kahve iç___ mi? (hast du getrunken?)", "Sen kahve iç[tin] mi?"),
        fill("Ali bugün okula gel___. (kam nicht)", "Ali bugün okula gel[medi]."),
        fill("Dün çok yorgun___. (ich war müde)", "Dün çok yorgun[dum]."),
        tr("Gestern war ich zu Hause.", "Dün evdeydim."),
        tr("Was hast du gemacht?", "Ne yaptın?"),
        tr("Ich habe noch nicht gegessen.", "Henüz yemedim."),
        tr("Wie war der Film?", "Film nasıldı?"),
        tr("Früher hatte ich einen Hund.", "Eskiden köpeğim vardı."),
        de("Geçen yıl Türkiye'ye gittik.", "Letztes Jahr sind wir in die Türkei gefahren."),
        de("Hastaydım.", "Ich war krank."),
        mc("„Sie haben gesprochen“ (onlar) heißt:", "", ["«konuştular»", "«konuşdular»", "«konuşuyorlar»"], 0,
           explain="nach ş: -tu"),
        mc("„vor zwei Tagen“ heißt:", "", ["«iki gün sonra»", "«iki gün önce»", "«iki günden beri»"], 1),
    ])
    L.summary([
        ("t", "Vergangenheit: «gel[dim], gel[din], gel[di], gel[dik], gel[diniz], gel[diler]»",
         "Die Vergangenheit: «geldim, geldin, geldi, geldik, geldiniz, geldiler»."),
        ("t", "hart → t: «yap[tım], git[tim], iç[tim]»", "Nach harten Konsonanten: «yaptım, gittim, içtim»."),
        ("t", "Verneinung «gel[me]dim» · Frage «Geldin [mi]?»", "Verneinung: «gelmedim». Frage: «Geldin mi?»"),
        ("t", "„war“: «evde[ydim], hasta[ydım]» · «vardı / yoktu»",
         "War: «evdeydim, hastaydım». Und: «vardı», «yoktu»."),
        ("t", "«dün, geçen hafta, geçen yıl, iki gün önce»", "«dün, geçen hafta, geçen yıl, iki gün önce»."),
    ])
    return L
