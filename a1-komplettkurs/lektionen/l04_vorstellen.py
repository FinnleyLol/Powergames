"""Lektion 4: Sich vorstellen – Personalpronomen, „sein“ (Personalendungen), Länder & Sprachen."""
from lektionen import fill, mc, tr

PRONOUNS = [
    ("ich", "ben", "🙋"), ("du", "sen", "👉"), ("er, sie, es", "o", "🧍"),
    ("wir", "biz", "👨‍👩‍👦"), ("ihr / Sie (höflich)", "siz", "👥"), ("sie (Mehrzahl)", "onlar", "👨‍👩‍👧‍👦"),
]
INTRO = [
    ("Wie heißt du?", "Adın ne?", "❓", "wörtlich: Dein Name was?"),
    ("Wie heißen Sie?", "Adınız ne?", "❓"),
    ("Ich heiße Anna. (Mein Name ist Anna.)", "Benim adım Anna.", "🙋"),
    ("Ich bin Tom.", "Ben Tom.", "👋"),
    ("Woher kommst du?", "Nerelisin?", "🌍"),
    ("Woher kommen Sie?", "Nerelisiniz?", "🌍"),
    ("Ich komme aus Deutschland.", "Almanyalıyım.", "🇩🇪"),
    ("Wo wohnst du?", "Nerede yaşıyorsun?", "🏠"),
    ("Ich wohne in Berlin.", "Berlin'de yaşıyorum.", "🏙"),
    ("Wie alt bist du?", "Kaç yaşındasın?", "🎂"),
    ("Ich bin dreißig Jahre alt.", "Otuz yaşındayım.", "3️⃣"),
    ("Was machst du beruflich?", "Ne iş yapıyorsun?", "💼"),
    ("Ich bin Lehrer / Lehrerin.", "Öğretmenim.", "🧑‍🏫"),
    ("Bist du verheiratet?", "Evli misin?", "💍"),
    ("Ich bin verheiratet.", "Evliyim.", "💑"),
    ("Ich bin ledig.", "Bekârım.", "🙂"),
    ("Welche Sprachen sprichst du?", "Hangi dilleri konuşuyorsun?", "🗣"),
    ("Ich spreche ein bisschen Türkisch.", "Biraz Türkçe konuşuyorum.", "🇹🇷"),
]
COUNTRIES = [
    ("Deutschland", "Almanya", "🇩🇪", "Person: «Alman» · Sprache: «Almanca»"),
    ("die Türkei", "Türkiye", "🇹🇷", "Person: «Türk» · Sprache: «Türkçe»"),
    ("Österreich", "Avusturya", "🇦🇹", "Person: «Avusturyalı» · Sprache: «Almanca»"),
    ("die Schweiz", "İsviçre", "🇨🇭", "Person: «İsviçreli»"),
    ("England", "İngiltere", "🇬🇧", "Person: «İngiliz» · Sprache: «İngilizce»"),
    ("Amerika", "Amerika", "🇺🇸", "Person: «Amerikalı» · Sprache: «İngilizce»"),
    ("Frankreich", "Fransa", "🇫🇷", "Person: «Fransız» · Sprache: «Fransızca»"),
    ("Italien", "İtalya", "🇮🇹", "Person: «İtalyan» · Sprache: «İtalyanca»"),
    ("Spanien", "İspanya", "🇪🇸", "Person: «İspanyol» · Sprache: «İspanyolca»"),
    ("Griechenland", "Yunanistan", "🇬🇷", "Person: «Yunan» · Sprache: «Yunanca»"),
    ("Russland", "Rusya", "🇷🇺", "Person: «Rus» · Sprache: «Rusça»"),
    ("die Niederlande", "Hollanda", "🇳🇱", "Person: «Hollandalı»"),
    ("Polen", "Polonya", "🇵🇱", "Person: «Polonyalı» · Sprache: «Lehçe»"),
    ("Japan", "Japonya", "🇯🇵", "Person: «Japon» · Sprache: «Japonca»"),
    ("China", "Çin", "🇨🇳", "Person: «Çinli» · Sprache: «Çince»"),
    ("das Land", "ülke", "🗺"),
    ("die Sprache", "dil", "💬", "dil heißt auch: die Zunge"),
]


def build(K, num):
    L = K.lesson(num, "Tanışma", "Sich vorstellen – „sein“ auf Türkisch", "🤝", short="Sich vorstellen")
    L.title(["Personalpronomen: ich, du, er …",
             "„sein“: ich bin, du bist … als Endung",
             "Name, Herkunft, Wohnort, Alter, Beruf",
             "Länder, Nationalitäten und Sprachen"])
    L.sec("Wortschatz", "Personalpronomen")
    L.vocab("Personalpronomen", PRONOUNS)
    L.explain("Gut zu wissen", [
        ("t", "«o» heißt **er, sie und es** – Türkisch unterscheidet nicht nach Geschlecht.",
         "«o» heißt er, sie und es. Türkisch unterscheidet nicht nach Geschlecht."),
        ("t", "«siz» ist die höfliche Form (Sie) und die Mehrzahl (ihr).",
         "«siz» ist die höfliche Form, also Sie, und die Mehrzahl, also ihr."),
        "Die Pronomen lässt man oft **weg** – die Endung am Wort zeigt schon die Person.",
    ])
    L.sec("Grammatik", "Grammatik: „sein“ – die Personalendungen")
    L.explain("Wie sagt man „ich bin“?", [
        "Im Türkischen gibt es **kein eigenes Wort** für „sein“. Man hängt eine **Endung** an das Nomen oder "
        "Adjektiv.",
        ("big", "öğretmen + [im] = öğretmen[im]", "«öğretmen» plus «im» ergibt «öğretmenim». Ich bin Lehrer."),
        ("t", "Bei „er, sie, es“ gibt es **keine** Endung: «O doktor.» = Er ist Arzt.",
         "Bei er, sie, es gibt es keine Endung: «O doktor». Er ist Arzt."),
        ("t", "Die Endung folgt der **großen Vokalharmonie** (i, ı, u, ü).",
         "Die Endung folgt der großen Vokalharmonie."),
    ], status=True)
    L.table("„sein“: die Personalendungen",
            [("", "b"), ("nach e, i", "tr"), ("nach a, ı", "tr"), ("nach o, u", "tr"), ("nach ö, ü", "tr")],
            [["ben", "öğretmen[im]", "hasta[yım]", "doktor[um]", "üzgün[üm]"],
             ["sen", "öğretmen[sin]", "hasta[sın]", "doktor[sun]", "üzgün[sün]"],
             ["o", "öğretmen", "hasta", "doktor", "üzgün"],
             ["biz", "öğretmen[iz]", "hasta[yız]", "doktor[uz]", "üzgün[üz]"],
             ["siz", "öğretmen[siniz]", "hasta[sınız]", "doktor[sunuz]", "üzgün[sünüz]"],
             ["onlar", "öğretmen[ler]", "hasta[lar]", "doktor[lar]", "üzgün[ler]"]],
            says=["«ben öğretmenim, ben hastayım, ben doktorum, ben üzgünüm».",
                  "«sen öğretmensin, sen hastasın, sen doktorsun, sen üzgünsün».",
                  "«o öğretmen, o hasta, o doktor, o üzgün».",
                  "«biz öğretmeniz, biz hastayız, biz doktoruz, biz üzgünüz».",
                  "«siz öğretmensiniz, siz hastasınız, siz doktorsunuz, siz üzgünsünüz».",
                  "«onlar öğretmenler, onlar hastalar, onlar doktorlar, onlar üzgünler»."],
            sub="öğretmen = Lehrer · hasta = krank · doktor = Arzt · üzgün = traurig",
            note=("Nach einem Vokal kommt bei „ich“ und „wir“ ein **y** dazu: «hasta[y]ım», «öğrenci[y]im».",
                  "Nach einem Vokal kommt bei ich und wir ein y dazu: «hastayım», «öğrenciyim»."),
            repeat=True)
    L.explain("Personalendungen: die Kurzform", [
        ("big", "ben: [-im]  ·  sen: [-sin]  ·  o: –  ·  biz: [-iz]  ·  siz: [-siniz]  ·  onlar: [-ler]",
         "ich: «im». du: «sin». er, sie, es: keine Endung. wir: «iz». ihr und Sie: «siniz». sie: «ler»."),
        ("t", "Das **i** ändert sich nach der großen Vokalharmonie: -im, -ım, -um, -üm.",
         "Das i ändert sich nach der großen Vokalharmonie: «im, ım, um, üm»."),
        ("t", "Bei „sie“ (Mehrzahl) ist die Endung **-ler/-lar** freiwillig: «Onlar öğretmen.» geht auch.",
         "Bei sie in der Mehrzahl ist die Endung «ler» freiwillig. «Onlar öğretmen» geht auch."),
        ("rule", "Bei Nationalitäten steht vor der Endung oft ein Apostroph: «Alman'ım», «Türk'üm».",
         "Bei Nationalitäten steht vor der Endung oft ein Apostroph: «Alman'ım», «Türk'üm»."),
    ])
    L.sentences("Beispielsätze: „sein“", [
        ("Ben öğrenci[y]im.", "Ich bin Student."),
        ("Sen çok yorgun[sun].", "Du bist sehr müde."),
        ("O Türk.", "Er ist Türke."),
        ("Biz Alman'[ız].", "Wir sind Deutsche."),
        ("Siz çok nazik[siniz].", "Sie sind sehr freundlich."),
        ("Onlar arkadaş[lar].", "Sie sind Freunde."),
        ("Ben mutlu[yum].", "Ich bin glücklich."),
        ("Ahmet Bey mühendis.", "Herr Ahmet ist Ingenieur."),
    ])
    L.sec("Wortschatz", "Wortschatz: Sich vorstellen")
    L.vocab("Sich vorstellen", INTRO)
    L.sec("Wortschatz", "Wortschatz: Länder & Sprachen")
    L.vocab("Länder", COUNTRIES)
    L.table("Woher? – Endung -li / -lı / -lu / -lü",
            [("Ort", "tr"), ("+ -li", "tr"), ("Deutsch", "de")],
            [["Almanya", "Almanya[lı]", "aus Deutschland"], ["Türkiye", "Türkiye[li]", "aus der Türkei"],
             ["Berlin", "Berlin[li]", "aus Berlin"], ["İstanbul", "İstanbul[lu]", "aus Istanbul"],
             ["Köln", "Köln[lü]", "aus Köln"], ["Viyana", "Viyana[lı]", "aus Wien"]],
            says=["«Almanya», «Almanyalı».", "«Türkiye», «Türkiyeli».", "«Berlin», «Berlinli».",
                  "«İstanbul», «İstanbullu».", "«Köln», «Kölnlü».", "«Viyana», «Viyanalı»."],
            intro="Mit der Endung «li» sagt man, woher jemand kommt. Sie folgt der großen Vokalharmonie.",
            note=("Mit Personalendung: «Almanyalı[yım].» = Ich komme aus Deutschland.",
                  "Mit Personalendung: «Almanyalıyım». Ich komme aus Deutschland."),
            repeat=True)
    L.sentences("Beispielsätze: Herkunft und Sprachen", [
        ("Nerelisin? – Almanyalıyım, Münihliyim.", "Woher kommst du? – Aus Deutschland, aus München."),
        ("Türk müsün? – Hayır, Avusturyalıyım.", "Bist du Türke? – Nein, ich bin Österreicher."),
        ("Almanca ve İngilizce konuşuyorum.", "Ich spreche Deutsch und Englisch."),
        ("Türkçe biliyor musun? – Biraz biliyorum.", "Kannst du Türkisch? – Ein bisschen."),
        ("İngilizce biliyor musunuz?", "Sprechen Sie Englisch?"),
        ("Annem İtalyan, babam Alman.", "Meine Mutter ist Italienerin, mein Vater ist Deutscher."),
    ])
    L.sec("Dialog", "Dialog: Kennenlernen")
    L.dialog("Dialog: Kennenlernen im Sprachkurs", {"A": ("Emre", "🧑", "tr2"), "B": ("Jonas", "👱", "tr")}, [
        ("A", "Merhaba! Benim adım Emre. Senin adın ne?", "Hallo! Ich heiße Emre. Wie heißt du?"),
        ("B", "Merhaba Emre! Benim adım Jonas.", "Hallo Emre! Ich heiße Jonas."),
        ("A", "Memnun oldum Jonas. Nerelisin?", "Freut mich, Jonas. Woher kommst du?"),
        ("B", "Ben de memnun oldum. Almanyalıyım, Hamburgluyum. Ya sen?",
         "Freut mich auch. Ich komme aus Deutschland, aus Hamburg. Und du?"),
        ("A", "Ben İzmirliyim ama İstanbul'da yaşıyorum.", "Ich komme aus Izmir, aber ich wohne in Istanbul."),
        ("B", "Ne iş yapıyorsun?", "Was machst du beruflich?"),
        ("A", "Öğrenciyim. Sen?", "Ich bin Student. Und du?"),
        ("B", "Ben mühendisim.", "Ich bin Ingenieur."),
        ("A", "Türkçen çok iyi!", "Dein Türkisch ist sehr gut!"),
        ("B", "Sağ ol! Ama sadece biraz Türkçe biliyorum.", "Danke! Aber ich kann nur ein bisschen Türkisch."),
    ])
    L.sec("Übung", "Übungen: Sich vorstellen")
    L.quiz([
        fill("Ben öğretmen___. (ich bin Lehrer)", "Ben öğretmen[im]."),
        fill("Biz yorgun___. (wir sind müde)", "Biz yorgun[uz]."),
        fill("Siz doktor___. (Sie sind Arzt)", "Siz doktor[sunuz]."),
        fill("Ben hasta___. (ich bin krank)", "Ben hasta[yım].", explain="nach Vokal: y"),
        fill("Sen çok güzel___. (du bist sehr schön)", "Sen çok güzel[sin]."),
        fill("Onlar öğrenci___. (sie sind Studenten)", "Onlar öğrenci[ler]."),
        tr("Wie heißt du?", "Adın ne?", explain="auch: Senin adın ne?"),
        tr("Ich komme aus Deutschland.", "Almanyalıyım."),
        tr("Ich spreche ein bisschen Türkisch.", "Biraz Türkçe konuşuyorum."),
        tr("Wie alt bist du?", "Kaç yaşındasın?"),
        mc("Welche Sprache spricht man in Frankreich?", "", ["«Fransa»", "«Fransız»", "«Fransızca»"], 2),
        mc("Was heißt «o»?", "", ["nur „er“", "er, sie und es", "nur „sie“"], 1, answer="er, sie und es",
           answer_say="«o» heißt er, sie und es."),
    ])
    L.summary([
        ("t", "Pronomen: «ben, sen, o, biz, siz, onlar»", "Die Pronomen: «ben, sen, o, biz, siz, onlar»."),
        ("t", "„sein“ = Endung: «öğretmen[im], öğretmen[sin], öğretmen, öğretmen[iz], öğretmen[siniz], "
              "öğretmen[ler]»",
         "Sein ist eine Endung: «öğretmenim, öğretmensin, öğretmen, öğretmeniz, öğretmensiniz, öğretmenler»."),
        ("t", "Herkunft mit «-li»: «Almanya[lı]yım» = Ich komme aus Deutschland.",
         "Herkunft mit «li»: «Almanyalıyım». Ich komme aus Deutschland."),
        ("t", "Sprachen enden auf «-ce / -ca»: «Türkçe, Almanca, İngilizce»",
         "Sprachen enden auf «ce» oder «ca»: «Türkçe», «Almanca», «İngilizce»."),
    ])
    return L
