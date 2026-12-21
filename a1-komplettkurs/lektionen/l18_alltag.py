"""Lektion 18: Alltag, Berufe & Freizeit – Tagesablauf, Häufigkeit, Berufe, Hobbys, -meyi seviyorum."""
from lektionen import de, fill, mc, tr

ROUTINE = [
    ("Ich wache auf.", "Uyanıyorum.", "⏰"), ("Ich stehe auf.", "Kalkıyorum.", "🛏"),
    ("Ich dusche.", "Duş alıyorum.", "🚿"), ("Ich putze mir die Zähne.", "Dişlerimi fırçalıyorum.", "🪥"),
    ("Ich ziehe mich an.", "Giyiniyorum.", "👕"), ("Ich frühstücke.", "Kahvaltı yapıyorum.", "🍳"),
    ("Ich gehe zur Arbeit.", "İşe gidiyorum.", "🏢"), ("Ich arbeite.", "Çalışıyorum.", "💻"),
    ("Ich esse zu Mittag.", "Öğle yemeği yiyorum.", "🥙"), ("Ich komme nach Hause zurück.", "Eve dönüyorum.", "🏠"),
    ("Ich koche Abendessen.", "Akşam yemeği yapıyorum.", "🍲"), ("Ich sehe fern.", "Televizyon izliyorum.", "📺"),
    ("Ich gehe ins Bett.", "Yatıyorum.", "🛌"), ("Ich schlafe.", "Uyuyorum.", "😴"),
]
FREQ = [
    ("immer", "her zaman", "♾", "auch: «hep»"), ("normalerweise", "genellikle", "📊"), ("oft", "sık sık", "🔁"),
    ("manchmal", "bazen", "🎲"), ("selten", "nadiren", "🐢"), ("nie (mit Verneinung)", "hiç", "🚫",
                                                                 "«Hiç gitmiyorum.» = Ich gehe nie."),
    ("jeden Tag", "her gün", "📅"), ("jeden Morgen", "her sabah", "🌅"),
    ("einmal pro Woche", "haftada bir", "1️⃣"), ("zweimal im Monat", "ayda iki kez", "2️⃣"),
    ("zuerst", "önce", "▶"), ("dann, danach", "sonra", "⏩"), ("zum Schluss", "en son", "🏁"),
]
JOBS = [
    ("der Beruf", "meslek", "💼"), ("die Arbeit", "iş", "🏢"), ("der Lehrer", "öğretmen", "🧑‍🏫"),
    ("der Arzt", "doktor", "🧑‍⚕️"), ("die Krankenpflegerin", "hemşire", "👩‍⚕️"), ("der Ingenieur", "mühendis", "👷"),
    ("der Anwalt", "avukat", "⚖"), ("der Polizist", "polis", "👮"), ("der Koch", "aşçı", "🧑‍🍳"),
    ("der Kellner", "garson", "🤵"), ("der Fahrer", "şoför", "🚖"), ("der Verkäufer", "satıcı", "🛍"),
    ("der Arbeiter", "işçi", "👷"), ("der Beamte", "memur", "🗂"), ("der Programmierer", "yazılımcı", "💻"),
    ("der Architekt", "mimar", "📐"), ("der Apotheker", "eczacı", "💊"), ("der Bauer", "çiftçi", "🚜"),
    ("der Friseur", "kuaför", "💇", "Herrenfriseur: «berber»"), ("der Rentner", "emekli", "👴"),
    ("die Hausfrau", "ev hanımı", "🏠"), ("arbeitslos", "işsiz", "🔍"),
]
HOBBIES = [
    ("das Hobby", "hobi", "🎯"), ("die Freizeit", "boş zaman", "🕹"), ("Fußball spielen", "futbol oynamak", "⚽"),
    ("schwimmen", "yüzmek", "🏊"), ("joggen", "koşmak", "🏃"), ("Fahrrad fahren", "bisiklete binmek", "🚴"),
    ("wandern, spazieren gehen", "yürüyüş yapmak", "🥾"), ("Sport machen", "spor yapmak", "🏋"),
    ("Bücher lesen", "kitap okumak", "📚"), ("Musik hören", "müzik dinlemek", "🎧"),
    ("Filme schauen", "film izlemek", "🎬"), ("tanzen", "dans etmek", "💃"), ("malen", "resim yapmak", "🎨"),
    ("Gitarre spielen", "gitar çalmak", "🎸", "Instrumente: «çalmak»"), ("singen", "şarkı söylemek", "🎤"),
    ("kochen", "yemek yapmak", "🍳"), ("fotografieren", "fotoğraf çekmek", "📷"), ("reisen", "seyahat etmek", "✈"),
    ("Freunde treffen", "arkadaşlarla buluşmak", "🧑‍🤝‍🧑"), ("Spiele spielen", "oyun oynamak", "🎮"),
]


def build(K, num):
    L = K.lesson(num, "Günlük hayat", "Alltag, Berufe & Freizeit", "⏰", short="Alltag & Freizeit")
    L.title(["mein Tagesablauf",
             "wie oft? – immer, oft, manchmal, nie",
             "Berufe: Was machst du beruflich?",
             "Hobbys: «Yüzmeyi seviyorum.»"])
    L.sec("Wortschatz", "Wortschatz: Tagesablauf")
    L.vocab("Mein Tagesablauf", ROUTINE)
    L.sec("Wortschatz", "Wortschatz: Wie oft?")
    L.vocab("Wie oft?", FREQ)
    L.explain("Satzbau: Zeit – Ort – Verb", [
        ("t", "Die Reihenfolge im Satz: **Wer – Wann – Wo – Was – Verb**. Das Verb steht **am Ende**.",
         "Die Reihenfolge im türkischen Satz ist: wer, wann, wo, was, und das Verb ganz am Ende."),
        ("ex", "Ben her sabah mutfakta kahve içiyorum.", "Ich trinke jeden Morgen in der Küche Kaffee."),
        ("t", "Häufigkeitswörter stehen meist **vor** dem Verb oder am Satzanfang.",
         "Häufigkeitswörter stehen meistens vor dem Verb oder am Satzanfang."),
        ("ex", "Bazen sinemaya gidiyorum.", "Manchmal gehe ich ins Kino."),
        ("ex", "Hiç sigara içmiyorum.", "Ich rauche nie."),
    ], status=True)
    L.sentences("Mein Tag", [
        ("Hafta içi her sabah saat altı buçukta kalkıyorum.", "Unter der Woche stehe ich jeden Morgen um halb "
                                                               "sieben auf."),
        ("Önce duş alıyorum, sonra kahvaltı yapıyorum.", "Zuerst dusche ich, dann frühstücke ich."),
        ("Saat sekizde metroyla işe gidiyorum.", "Um acht fahre ich mit der U-Bahn zur Arbeit."),
        ("Dokuzdan beşe kadar çalışıyorum.", "Ich arbeite von neun bis fünf."),
        ("Akşam eve dönüyorum ve yemek yapıyorum.", "Abends komme ich nach Hause und koche."),
        ("Genellikle saat on birde yatıyorum.", "Normalerweise gehe ich um elf ins Bett."),
    ])
    L.sec("Wortschatz", "Wortschatz: Berufe")
    L.vocab("Berufe", JOBS, per_page=8)
    L.explain("Berufe mit -ci", [
        ("t", "Mit **-ci / -cı / -cu / -cü** (hart: **-çi**) wird aus einer Sache ein Beruf:",
         "Mit der Endung «ci», nach harten Konsonanten «çi», wird aus einer Sache ein Beruf."),
        ("ex", "eczane → eczacı · kitap → kitapçı", "Apotheke → Apotheker · Buch → Buchhändler"),
        ("ex", "balık → balıkçı · diş → dişçi", "Fisch → Fischer · Zahn → Zahnarzt"),
        ("t", "Fragen: «Ne iş yapıyorsun?» = Was machst du beruflich? · «Nerede çalışıyorsun?» = Wo arbeitest du?",
         "Die Fragen: «Ne iş yapıyorsun?» Was machst du beruflich? «Nerede çalışıyorsun?» Wo arbeitest du?"),
        ("ex", "Hastanede çalışıyorum, hemşireyim.", "Ich arbeite im Krankenhaus, ich bin Krankenpflegerin."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Hobbys")
    L.vocab("Hobbys und Freizeit", HOBBIES, per_page=8)
    L.sec("Grammatik", "Grammatik: Ich … gern – -meyi seviyorum")
    L.explain("Etwas gern tun: -meyi / -mayı seviyorum", [
        ("t", "„Ich schwimme gern“ = „Ich liebe das Schwimmen“: Infinitiv + **Akkusativ -i** + «seviyorum»",
         "Ich schwimme gern heißt: Ich liebe das Schwimmen. Also: Infinitiv plus Akkusativ «i» plus «seviyorum»."),
        ("big", "yüzme[yi] seviyorum  ·  okuma[yı] seviyorum", "«yüzmeyi seviyorum», ich schwimme gern. "
                                                               "«okumayı seviyorum», ich lese gern."),
        ("t", "Nicht gern: «… sevmiyorum» · Frage: «… seviyor musun?»",
         "Nicht gern: «sevmiyorum». Die Frage: «seviyor musun?»"),
        ("t", "Bei Nomen genügt der Akkusativ: «Müziği seviyorum.» = Ich mag Musik.",
         "Bei Nomen genügt der Akkusativ: «Müziği seviyorum». Ich mag Musik."),
    ], status=True)
    L.table("Was machst du gern?",
            [("Infinitiv", "tr"), ("+ -i", "tr"), ("Satz", "tr"), ("Deutsch", "de")],
            [["yüzmek", "yüzme[yi]", "Yüzmeyi seviyorum.", "Ich schwimme gern."],
             ["okumak", "okuma[yı]", "Okumayı seviyorum.", "Ich lese gern."],
             ["dans etmek", "dans etme[yi]", "Dans etmeyi seviyorum.", "Ich tanze gern."],
             ["futbol oynamak", "futbol oynama[yı]", "Futbol oynamayı seviyorum.", "Ich spiele gern Fußball."],
             ["erken kalkmak", "erken kalkma[yı]", "Erken kalkmayı sevmiyorum.", "Ich stehe nicht gern früh auf."]],
            says=["«Yüzmeyi seviyorum».", "«Okumayı seviyorum».", "«Dans etmeyi seviyorum».",
                  "«Futbol oynamayı seviyorum».", "«Erken kalkmayı sevmiyorum»."],
            repeat=True)
    L.sentences("Beispielsätze: Freizeit", [
        ("Boş zamanlarında ne yapıyorsun?", "Was machst du in deiner Freizeit?"),
        ("Kitap okumayı ve müzik dinlemeyi seviyorum.", "Ich lese gern Bücher und höre gern Musik."),
        ("Hafta sonları arkadaşlarımla futbol oynuyorum.", "Am Wochenende spiele ich mit meinen Freunden Fußball."),
        ("Haftada iki kez spor salonuna gidiyorum.", "Ich gehe zweimal pro Woche ins Fitnessstudio."),
        ("Gitar çalıyor musun? – Hayır, ama piyano çalıyorum.", "Spielst du Gitarre? – Nein, aber ich spiele "
                                                                 "Klavier."),
        ("Seyahat etmeyi çok seviyorum.", "Ich reise sehr gern."),
    ])
    L.sec("Dialog", "Dialog: Arbeit und Freizeit")
    L.dialog("Dialog: Arbeit und Freizeit", {"A": ("Onur", "🧑", "tr2"), "B": ("Felix", "👱", "tr")}, [
        ("A", "Felix, ne iş yapıyorsun?", "Felix, was machst du beruflich?"),
        ("B", "Yazılımcıyım. Bir şirkette çalışıyorum. Sen?", "Ich bin Programmierer. Ich arbeite in einer "
                                                               "Firma. Und du?"),
        ("A", "Ben aşçıyım. Bir restoranda çalışıyorum.", "Ich bin Koch. Ich arbeite in einem Restaurant."),
        ("B", "Ne güzel! Her gün çalışıyor musun?", "Wie schön! Arbeitest du jeden Tag?"),
        ("A", "Hayır, Pazartesi boşum. Sen hafta sonları ne yapıyorsun?",
         "Nein, montags habe ich frei. Was machst du am Wochenende?"),
        ("B", "Genellikle bisiklete biniyorum ya da arkadaşlarımla buluşuyorum.",
         "Normalerweise fahre ich Fahrrad oder ich treffe mich mit Freunden."),
        ("A", "Yüzmeyi seviyor musun?", "Schwimmst du gern?"),
        ("B", "Evet, çok seviyorum! Ama sık sık gitmiyorum.", "Ja, sehr gern! Aber ich gehe nicht oft."),
        ("A", "Pazartesi akşam havuza gidiyorum. Gel, beraber gidelim!",
         "Am Montagabend gehe ich ins Schwimmbad. Komm, lass uns zusammen gehen!"),
        ("B", "Tamam, harika fikir!", "Okay, tolle Idee!"),
    ])
    L.sec("Übung", "Übungen: Alltag & Freizeit")
    L.quiz([
        tr("Ich stehe um sieben auf.", "Saat yedide kalkıyorum."),
        tr("manchmal", "bazen"),
        tr("Was machst du beruflich?", "Ne iş yapıyorsun?"),
        tr("Ich bin Ingenieur.", "Mühendisim."),
        tr("Ich lese gern.", "Okumayı seviyorum."),
        tr("Fahrrad fahren", "bisiklete binmek"),
        fill("Yüzme___ seviyorum. (ich schwimme gern)", "Yüzme[yi] seviyorum."),
        fill("Önce duş alıyorum, ___ kahvaltı yapıyorum. (dann)", "Önce duş alıyorum, [sonra] kahvaltı yapıyorum."),
        fill("Hiç sigara iç___. (ich rauche nie)", "Hiç sigara iç[miyorum]."),
        de("Haftada bir sinemaya gidiyorum.", "Ich gehe einmal pro Woche ins Kino."),
        de("Babam emekli.", "Mein Vater ist Rentner."),
        mc("Gitarre spielen heißt:", "", ["«gitar oynamak»", "«gitar çalmak»", "«gitar yapmak»"], 1,
           explain="Instrumente: «çalmak»"),
        mc("Was ist ein «kitapçı»?", "", ["eine Bibliothek", "ein Buchhändler / eine Buchhandlung", "ein Lehrer"],
           1, answer="ein Buchhändler / eine Buchhandlung",
           answer_say="Ein «kitapçı» ist ein Buchhändler oder eine Buchhandlung."),
    ])
    L.summary([
        ("t", "Tag: «kalkıyorum, duş alıyorum, kahvaltı yapıyorum, işe gidiyorum, yatıyorum»",
         "Der Tag: «kalkıyorum, duş alıyorum, kahvaltı yapıyorum, işe gidiyorum, yatıyorum»."),
        ("t", "Wie oft: «her zaman, genellikle, sık sık, bazen, nadiren, hiç»",
         "Wie oft: «her zaman, genellikle, sık sık, bazen, nadiren, hiç»."),
        ("t", "Beruf: «Ne iş yapıyorsun?» – «Öğretmenim.» · «-ci»: «eczacı, kitapçı»",
         "Beruf: «Ne iş yapıyorsun?» «Öğretmenim». Mit «ci»: «eczacı, kitapçı»."),
        ("t", "gern: «yüzme[yi] seviyorum», «okuma[yı] seviyorum»",
         "Gern tun: «yüzmeyi seviyorum», «okumayı seviyorum»."),
    ])
    return L
