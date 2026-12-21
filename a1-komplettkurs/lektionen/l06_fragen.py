"""Lektion 6: Fragen stellen (mi, Fragewörter) und verneinen (değil)."""
from lektionen import de, fill, mc, tr

QUESTION_WORDS = [
    ("was?", "ne?", "❓", None, "Bu ne?", "Was ist das?"),
    ("wer?", "kim?", "🕵", None, "O kim?", "Wer ist das?"),
    ("wo?", "nerede?", "📍", None, "Tuvalet nerede?", "Wo ist die Toilette?"),
    ("wohin?", "nereye?", "➡", None, "Nereye gidiyorsun?", "Wohin gehst du?"),
    ("woher?", "nereden?", "⬅", None, "Nereden geliyorsun?", "Woher kommst du?"),
    ("wann?", "ne zaman?", "⏰", None, "Ders ne zaman?", "Wann ist der Unterricht?"),
    ("wie?", "nasıl?", "🤔", None, "Nasılsın?", "Wie geht es dir?"),
    ("warum?", "neden?", "🤷", "auch: niçin? · niye?", "Neden gülüyorsun?", "Warum lachst du?"),
    ("wie viele?", "kaç?", "🔢", None, "Kaç kişisiniz?", "Wie viele Personen seid ihr?"),
    ("wie viel? wie teuer?", "ne kadar?", "🏷", None, "Bu ne kadar?", "Was kostet das?"),
    ("welche, welcher, welches?", "hangi?", "👈", None, "Hangi renk?", "Welche Farbe?"),
    ("wessen?", "kimin?", "👜", None, "Bu çanta kimin?", "Wem gehört diese Tasche?"),
    ("Was bedeutet das?", "Bu ne demek?", "💬"),
]


def build(K, num):
    L = K.lesson(num, "Sorular ve olumsuzluk", "Fragen stellen & verneinen", "❓", short="Fragen & Verneinung")
    L.title(["Ja-Nein-Fragen mit mi / mı / mu / mü",
             "verneinen mit değil: „nicht, kein“",
             "die wichtigsten Fragewörter"])
    L.sec("Grammatik", "Grammatik: Ja-Nein-Fragen mit mi")
    L.explain("Ja-Nein-Fragen mit mi", [
        ("t", "Für Ja-Nein-Fragen gibt es das Fragewort **mi** – nach der großen Vokalharmonie: «mi, mı, mu, mü».",
         "Für Ja-Nein-Fragen gibt es das Fragewort «mi». Es folgt der großen Vokalharmonie: «mi, mı, mu, mü»."),
        ("t", "«mi» wird **getrennt** geschrieben und steht **hinter** dem Wort, nach dem man fragt.",
         "«mi» wird getrennt geschrieben und steht hinter dem Wort, nach dem man fragt."),
        ("ex", "Bu çay [mı]?", "Ist das Tee?"),
        ("ex", "O öğretmen [mi]?", "Ist er Lehrer?"),
        ("ex", "Hava soğuk [mu]?", "Ist es kalt?"),
        ("ex", "Ev büyük [mü]?", "Ist das Haus groß?"),
    ], status=True)
    L.explain("mi verschiebt die Frage", [
        ("ex", "Ali [mi] bugün geliyor?", "Kommt ALI heute? (oder jemand anderes?)"),
        ("ex", "Ali bugün [mü] geliyor?", "Kommt Ali HEUTE? (oder an einem anderen Tag?)"),
        ("ex", "Ali bugün geliyor [mu]?", "Kommt Ali heute? (ja oder nein?)"),
        ("rule", "«mi» steht direkt hinter dem Wort, das gefragt ist – meist am Satzende."),
    ], status=True)
    L.table("Fragen mit Personalendung",
            [("", "b"), ("öğretmen (Lehrer)", "tr"), ("yorgun (müde)", "tr"), ("Deutsch", "de")],
            [["ben", "öğretmen [miyim]?", "yorgun [muyum]?", "bin ich …?"],
             ["sen", "öğretmen [misin]?", "yorgun [musun]?", "bist du …?"],
             ["o", "öğretmen [mi]?", "yorgun [mu]?", "ist er / sie …?"],
             ["biz", "öğretmen [miyiz]?", "yorgun [muyuz]?", "sind wir …?"],
             ["siz", "öğretmen [misiniz]?", "yorgun [musunuz]?", "sind Sie / seid ihr …?"],
             ["onlar", "öğretmenler [mi]?", "yorgunlar [mı]?", "sind sie …?"]],
            says=["«öğretmen miyim? yorgun muyum?»", "«öğretmen misin? yorgun musun?»", "«öğretmen mi? yorgun mu?»",
                  "«öğretmen miyiz? yorgun muyuz?»", "«öğretmen misiniz? yorgun musunuz?»",
                  "«öğretmenler mi? yorgunlar mı?»"],
            intro="Bei Fragen mit sein hängt die Personalendung an «mi».",
            note=("Die Personalendung hängt an **mi**: «Öğretmen misin?» = Bist du Lehrer?",
                  "Die Personalendung hängt an «mi»: «Öğretmen misin?» Bist du Lehrer?"),
            repeat=True)
    L.sec("Grammatik", "Grammatik: Verneinung mit değil")
    L.table("Verneinung: değil = nicht / kein",
            [("", "b"), ("Türkisch", "tr"), ("Deutsch", "de")],
            [["ben", "öğretmen [değilim]", "ich bin kein Lehrer"],
             ["sen", "öğretmen [değilsin]", "du bist kein Lehrer"],
             ["o", "öğretmen [değil]", "er / sie ist kein Lehrer"],
             ["biz", "öğretmen [değiliz]", "wir sind keine Lehrer"],
             ["siz", "öğretmen [değilsiniz]", "Sie sind keine Lehrer"],
             ["onlar", "öğretmen [değiller]", "sie sind keine Lehrer"]],
            says=["«öğretmen değilim»: ich bin kein Lehrer.", "«öğretmen değilsin».", "«öğretmen değil».",
                  "«öğretmen değiliz».", "«öğretmen değilsiniz».", "«öğretmen değiller»."],
            intro="Nomen und Adjektive verneint man mit «değil». Die Personalendung hängt an «değil».",
            note=("«değil» ändert sich nie – es ist immer «değil» + Endung.",
                  "«değil» ändert sich nie. Es ist immer «değil» plus Endung."),
            repeat=True)
    L.explain("Frage + verneinte Frage", [
        ("ex", "Yorgun değil misin?", "Bist du nicht müde?"),
        ("ex", "Bu senin çantan değil mi?", "Ist das nicht deine Tasche?"),
        ("t", "«değil mi?» am Satzende = „nicht wahr?“: «Güzel, değil mi?» = Schön, nicht wahr?",
         "«değil mi?» am Satzende heißt: nicht wahr? «Güzel, değil mi?» Schön, nicht wahr?"),
    ], status=True)
    L.sentences("Fragen und Antworten", [
        ("Öğrenci misin? – Evet, öğrenciyim.", "Bist du Student? – Ja, ich bin Student."),
        ("Türk müsünüz? – Hayır, Türk değilim. Alman'ım.",
         "Sind Sie Türke? – Nein, ich bin kein Türke. Ich bin Deutscher."),
        ("Yorgun musun? – Hayır, yorgun değilim.", "Bist du müde? – Nein, ich bin nicht müde."),
        ("Bu kahve mi? – Hayır, kahve değil, çay.", "Ist das Kaffee? – Nein, das ist kein Kaffee, sondern Tee."),
        ("Hava sıcak mı? – Evet, çok sıcak.", "Ist es warm? – Ja, sehr warm."),
        ("Evli misiniz? – Hayır, bekârım.", "Sind Sie verheiratet? – Nein, ich bin ledig."),
        ("Ev uzak mı? – Hayır, uzak değil.", "Ist die Wohnung weit weg? – Nein, sie ist nicht weit."),
        ("İstanbul çok güzel, değil mi?", "Istanbul ist sehr schön, nicht wahr?"),
    ])
    L.sec("Wortschatz", "Wortschatz: Fragewörter")
    L.vocab("Fragewörter", QUESTION_WORDS)
    L.explain("Fragen mit Fragewort", [
        ("t", "Das Fragewort steht meist **direkt vor dem Verb** oder am Satzende: «Sen nerede yaşıyorsun?»",
         "Das Fragewort steht meist direkt vor dem Verb oder am Satzende: «Sen nerede yaşıyorsun?»"),
        ("t", "Bei Fragewörtern gibt es **kein mi**: «Nerede?» – nicht «Nerede mi?».",
         "Bei Fragewörtern gibt es kein «mi»."),
        ("t", "Auch Fragewörter bekommen Personalendungen: «Neredesin?» = Wo bist du? · «Nasılsınız?» · "
              "«Kimsin?» = Wer bist du?",
         "Auch Fragewörter bekommen Personalendungen: «Neredesin?» Wo bist du? «Kimsin?» Wer bist du?"),
    ])
    L.sentences("Beispielsätze mit Fragewörtern", [
        ("Bu ne? – Bu bir kitap.", "Was ist das? – Das ist ein Buch."),
        ("O kim? – O benim arkadaşım.", "Wer ist das? – Das ist mein Freund."),
        ("Neredesin? – Evdeyim.", "Wo bist du? – Ich bin zu Hause."),
        ("Ne zaman geliyorsun? – Yarın.", "Wann kommst du? – Morgen."),
        ("Hangi dili konuşuyorsun? – Almanca.", "Welche Sprache sprichst du? – Deutsch."),
        ("Neden Türkçe öğreniyorsun?", "Warum lernst du Türkisch?"),
    ])
    L.sec("Übung", "Übungen: Fragen & Verneinung")
    L.quiz([
        fill("Sen öğrenci ___? (Bist du Student?)", "Sen öğrenci [misin]?"),
        fill("O doktor ___? (Ist er Arzt?)", "O doktor [mu]?"),
        fill("Siz Türk ___? (Sind Sie Türke?)", "Siz Türk [müsünüz]?"),
        fill("Ben öğretmen ___. (Ich bin kein Lehrer.)", "Ben öğretmen [değilim]."),
        fill("Biz yorgun ___. (Wir sind nicht müde.)", "Biz yorgun [değiliz]."),
        tr("Wo ist die Toilette?", "Tuvalet nerede?"),
        tr("Wer ist das?", "O kim?", explain="auch: Bu kim?"),
        tr("Was kostet das?", "Bu ne kadar?"),
        tr("Schön, nicht wahr?", "Güzel, değil mi?"),
        mc("Welches Fragewort passt? «___ gidiyorsun?» (Wohin gehst du?)", "",
           ["«Nerede»", "«Nereye»", "«Nereden»"], 1),
        de("Neden?", "Warum?"),
        de("Bu ne demek?", "Was bedeutet das?"),
    ])
    L.summary([
        ("t", "Ja-Nein-Frage: «mi / mı / mu / mü» hinter dem gefragten Wort: «Çay mı?»",
         "Ja-Nein-Frage: «mi», «mı», «mu» oder «mü» hinter dem gefragten Wort."),
        ("t", "Personalendung an «mi»: «Öğrenci misin?»", "Die Personalendung hängt an «mi»: «Öğrenci misin?»"),
        ("t", "Verneinung: «değil» + Endung: «Öğrenci değilim.»", "Verneinung: «değil» plus Endung: «Öğrenci değilim»."),
        ("t", "«ne, kim, nerede, nereye, nereden, ne zaman, nasıl, neden, kaç, ne kadar, hangi»",
         "Die Fragewörter: «ne, kim, nerede, nereye, nereden, ne zaman, nasıl, neden, kaç, ne kadar, hangi»."),
    ])
    return L
