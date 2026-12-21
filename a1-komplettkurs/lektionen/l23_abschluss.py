"""Lektion 23: Wiederholung der Grammatik, Hörverstehen, Abschlusstest (30 Aufgaben), Ausblick auf A2."""
from lektionen import CLOCK, NUM, de, fill, mc, tr

MURAT = [
    "Murat yirmi sekiz yaşında ve İstanbul'da yaşıyor.",
    "Bir bankada çalışıyor.",
    "Her sabah saat yedide kalkıyor ve kahvaltı yapıyor.",
    "İşe vapurla gidiyor, çünkü denizi çok seviyor.",
    "Öğle yemeğini iş arkadaşlarıyla bir lokantada yiyor.",
    "Akşam saat altıda eve dönüyor.",
    "Dün akşam annesini ziyaret etti. Birlikte yemek yediler.",
    "Yarın Cumartesi. Murat sabah futbol oynayacak, akşam sinemaya gidecek.",
]
MURAT_DE = [
    "Murat ist 28 Jahre alt und wohnt in Istanbul.",
    "Er arbeitet bei einer Bank.",
    "Jeden Morgen steht er um sieben auf und frühstückt.",
    "Er fährt mit der Fähre zur Arbeit, weil er das Meer sehr liebt.",
    "Das Mittagessen isst er mit seinen Kollegen in einem Lokal.",
    "Abends um sechs kommt er nach Hause zurück.",
    "Gestern Abend hat er seine Mutter besucht. Sie haben zusammen gegessen.",
    "Morgen ist Samstag. Murat wird morgens Fußball spielen und abends ins Kino gehen.",
]


def build(K, num):
    L = K.lesson(num, "Tekrar ve sınav", "Wiederholung & Abschlusstest", "🏆", short="Abschlusstest")
    L.title(["die ganze A1-Grammatik auf einen Blick",
             "Hörverstehen: ein Tag von Murat",
             "der große Abschlusstest: 30 Aufgaben",
             "wie es nach A1 weitergeht"])
    L.sec("Wiederholung", "Wiederholung: die Grammatik auf einen Blick")
    L.explain("Türkisch ist ein Baukasten", [
        ("t", "Endungen kommen in einer **festen Reihenfolge**: Wort → Mehrzahl → Besitz → Fall → Person",
         "Die Endungen kommen in einer festen Reihenfolge: Wort, Mehrzahl, Besitz, Fall, Person."),
        ("big", "arkadaş[lar][ım][la] = mit meinen Freunden", "«arkadaşlarımla». Mit meinen Freunden."),
        ("big", "ev[imiz][de][yiz] = wir sind in unserem Haus", "«evimizdeyiz». Wir sind in unserem Haus."),
        ("t", "Alle Endungen folgen der **Vokalharmonie** – klein (e/a) oder groß (i/ı/u/ü).",
         "Alle Endungen folgen der Vokalharmonie: der kleinen mit e und a, oder der großen mit i, ı, u, ü."),
    ], label="Wiederholung")
    L.table("Die Fälle",
            [("Fall", "b"), ("Endung", "tr"), ("Frage", "tr"), ("Beispiel", "tr"), ("Deutsch", "de")],
            [["Nominativ", "–", "ne? kim?", "okul", "die Schule"],
             ["Akkusativ", "-(y)[i]", "neyi? kimi?", "okul[u]", "die Schule (bestimmt)"],
             ["Dativ", "-(y)[e]", "nereye? kime?", "okul[a]", "zur Schule"],
             ["Lokativ", "-[de]", "nerede?", "okul[da]", "in der Schule"],
             ["Ablativ", "-[den]", "nereden?", "okul[dan]", "von der Schule"],
             ["Genitiv", "-(n)[in]", "kimin?", "okul[un]", "der Schule"],
             ["mit", "-(y)[le]", "neyle? kiminle?", "okul[la]", "mit der Schule"]],
            says=["Nominativ: «okul».", "Akkusativ: «okulu».", "Dativ: «okula».", "Lokativ: «okulda».",
                  "Ablativ: «okuldan».", "Genitiv: «okulun».", "Mit: «okulla»."],
            label="Wiederholung", repeat=True)
    L.table("Die Verbformen",
            [("Form", "b"), ("ich …", "tr"), ("ich … nicht", "tr"), ("Deutsch", "de")],
            [["Präsens", "gel[iyorum]", "gel[miyorum]", "ich komme"],
             ["Vergangenheit", "gel[dim]", "gel[medim]", "ich kam / bin gekommen"],
             ["Zukunft", "gel[eceğim]", "gel[meyeceğim]", "ich werde kommen"],
             ["sollen", "gel[meliyim]", "gel[memeliyim]", "ich sollte kommen"],
             ["können", "gel[ebilirim]", "gel[emem]", "ich kann kommen"],
             ["wollen", "gel[mek] istiyorum", "gel[mek] istemiyorum", "ich will kommen"],
             ["Imperativ", "Gel!", "Gel[me]!", "Komm! / Komm nicht!"]],
            says=["Präsens: «geliyorum, gelmiyorum».", "Vergangenheit: «geldim, gelmedim».",
                  "Zukunft: «geleceğim, gelmeyeceğim».", "Sollen: «gelmeliyim, gelmemeliyim».",
                  "Können: «gelebilirim, gelemem».", "Wollen: «gelmek istiyorum, gelmek istemiyorum».",
                  "Imperativ: «Gel! Gelme!»"],
            label="Wiederholung", repeat=True)
    L.explain("„sein“, „haben“ und Fragen – kurz und knapp", [
        ("t", "sein: «öğretmen[im]» · war: «öğretmen[dim]» · nicht: «öğretmen değilim»",
         "Sein: «öğretmenim». War: «öğretmendim». Nicht: «öğretmen değilim»."),
        ("t", "haben: «araba[m] var» · nicht haben: «araba[m] yok» · hatte: «araba[m] vardı»",
         "Haben: «arabam var». Nicht haben: «arabam yok». Hatte: «arabam vardı»."),
        ("t", "Fragen mit «mi» (getrennt): «Öğretmen misin? · Geliyor musun? · Geldin mi?»",
         "Fragen mit «mi», getrennt geschrieben: «Öğretmen misin?» «Geliyor musun?» «Geldin mi?»"),
        ("t", "Besitz: «ev[im], ev[in], ev[i]» · Genitiv: «Ali'[nin] ev[i]»",
         "Besitz: «evim, evin, evi». Genitiv: «Ali'nin evi»."),
    ], label="Wiederholung")
    L.sec("Hörverstehen", "Hörverstehen: Ein Tag von Murat")
    L.listen("Hörverstehen: Ein Tag von Murat", MURAT,
             intro="Hör gut zu! Du hörst einen Text über Murat. Danach beantwortest du Fragen dazu.")
    L.quiz([
        de("Murat nerede yaşıyor?", "In Istanbul – «İstanbul'da yaşıyor».", instr="Frage zum Text:"),
        de("Murat nerede çalışıyor?", "Bei einer Bank – «bir bankada».", instr="Frage zum Text:"),
        de("Murat işe neyle gidiyor?", "Mit der Fähre – «vapurla».", instr="Frage zum Text:"),
        de("Murat dün akşam ne yaptı?", "Er hat seine Mutter besucht – «annesini ziyaret etti».",
           instr="Frage zum Text:"),
        de("Yarın akşam ne yapacak?", "Er wird ins Kino gehen – «sinemaya gidecek».", instr="Frage zum Text:"),
    ], heading="Fragen zum Text", intro="Beantworte die Fragen zum Text. Du hörst jede Frage auf Türkisch.",
        label="Hörverstehen")
    L.sentences("Der Text: Ein Tag von Murat", list(zip(MURAT, MURAT_DE)), label="Hörverstehen")
    L.sec("Abschlusstest", "Der große Abschlusstest")
    L.explain("Der große Abschlusstest", [
        "Jetzt kommt der **Abschlusstest**: 30 Aufgaben aus allen Lektionen.",
        "Sag jede Antwort **laut**, bevor die Lösung kommt – und zähl mit, wie viele du richtig hast!",
        ("rule", "Du brauchst mehr Zeit? Pausiere einfach das Video.", "Du brauchst mehr Zeit? Pausiere einfach "
                                                                       "das Video."),
    ], label="Abschlusstest")
    L.quiz([
        tr("Guten Morgen!", "Günaydın!"),
        tr("Wie geht es Ihnen?", "Nasılsınız?"),
        tr("Ich heiße Anna.", "Benim adım Anna."),
        tr("47", "kırk yedi", instr=NUM, prompt_say=""),
        de("Kaç yaşındasın?", "Wie alt bist du?"),
        fill("Sen öğrenci ___? (Bist du Student?)", "Sen öğrenci [misin]?"),
        tr("Das ist nicht teuer.", "Bu pahalı değil."),
        tr("meine Mutter", "annem"),
        tr("Ich habe zwei Geschwister.", "İki kardeşim var."),
        fill("Kitap masa___ üstünde. (auf dem Tisch)", "Kitap masa[nın] üstünde."),
        tr("7:30", "Saat yedi buçuk.", instr=CLOCK, prompt_say=""),
        fill("Her gün Türkçe öğren___. (ich lerne)", "Her gün Türkçe öğren[iyorum]."),
        tr("Ich verstehe nicht.", "Anlamıyorum."),
        fill("Yarın Ankara'___ gidiyorum. (nach Ankara)", "Yarın Ankara'[ya] gidiyorum."),
        fill("Almanya'___ geliyorum. (aus Deutschland)", "Almanya'[dan] geliyorum."),
        tr("Die Rechnung, bitte.", "Hesap lütfen."),
        fill("Çay___ içiyorum. (den Tee)", "Çay[ı] içiyorum."),
        tr("Wie viel kostet das?", "Bu ne kadar?"),
        tr("Ich habe Kopfschmerzen.", "Başım ağrıyor."),
        tr("Es regnet.", "Yağmur yağıyor."),
        tr("Ich schwimme gern.", "Yüzmeyi seviyorum."),
        fill("Dün sinemaya git___. (ich ging)", "Dün sinemaya git[tim]."),
        tr("Gestern war ich zu Hause.", "Dün evdeydim."),
        fill("Yarın gel___. (ich werde kommen)", "Yarın gel[eceğim]."),
        tr("Können Sie mir helfen?", "Bana yardım edebilir misiniz?"),
        tr("Setzen Sie sich, bitte!", "Lütfen oturun!"),
        tr("Ich auch!", "Ben de!"),
        mc("„Kein Problem!“ heißt:", "", ["«Sorun yok!»", "«Sorun var!»", "«Sorun değil mi?»"], 0),
        mc("„im Bus“: Welche Endung passt? «otobüs___»", "", ["«-de»", "«-te»", "«-ta»"], 1,
           explain="s ist hart → t · ü → e"),
        de("Geçmiş olsun!", "Gute Besserung!"),
    ], heading="Abschlusstest", intro="Los geht's! Dreißig Aufgaben. Viel Erfolg! «Başarılar!»",
        label="Abschlusstest")
    L.explain("Wie viele hast du geschafft?", [
        ("t", "**26 – 30** richtig: Ausgezeichnet! «Mükemmel!» Du hast A1 sicher im Griff.",
         "Sechsundzwanzig bis dreißig richtig: ausgezeichnet! «Mükemmel!» Du hast A1 sicher im Griff."),
        ("t", "**18 – 25** richtig: Sehr gut! «Çok iyi!» Wiederhole die Lektionen mit Fehlern.",
         "Achtzehn bis fünfundzwanzig: sehr gut! «Çok iyi!» Wiederhole die Lektionen, in denen du Fehler hattest."),
        ("t", "**unter 18**: Kein Problem! «Sorun yok!» Schau dir die Lektionen noch einmal an – "
              "Wiederholung ist der Schlüssel.",
         "Unter achtzehn: Kein Problem! «Sorun yok!» Schau dir die Lektionen noch einmal an. Wiederholung ist "
         "der Schlüssel."),
    ], label="Abschlusstest")
    L.sec("Ausblick", "Wie geht es weiter?")
    L.explain("Wie geht es nach A1 weiter?", [
        "**Wiederhole** dieses Video – beim zweiten Mal verstehst du viel mehr.",
        ("t", "Auf **A2** lernst du z. B. die allgemeine Gegenwart («gelirim»), die «-miş»-Vergangenheit und "
              "Nebensätze.",
         "Auf A2 lernst du zum Beispiel die allgemeine Gegenwart, «gelirim», die Vergangenheit mit «miş», und "
         "Nebensätze."),
        "Hör jeden Tag ein bisschen Türkisch: Musik, Podcasts, Serien mit Untertiteln.",
        "Sprich so oft wie möglich mit Menschen, die Türkisch sprechen – Fehler sind erlaubt!",
        ("rule", "Jeden Tag 15 Minuten sind besser als einmal pro Woche zwei Stunden.",
         "Jeden Tag fünfzehn Minuten sind besser als einmal pro Woche zwei Stunden."),
    ], label="Ausblick")
    L.outro("Tebrikler!", "Du hast den Türkisch-A1-Kurs geschafft!",
            ["«Tebrikler!» = Herzlichen Glückwunsch!", "«Başarılar!» = Viel Erfolg!",
             "«Görüşmek üzere!» = Bis bald!"],
            ["«Tebrikler!» Herzlichen Glückwunsch! Du hast den kompletten Türkisch-Kurs für das Niveau A eins "
             "geschafft.",
             "Danke, dass du mit mir gelernt hast. «Başarılar!» Viel Erfolg beim Weiterlernen!",
             "«Görüşmek üzere!» Bis bald!"])
    return L
