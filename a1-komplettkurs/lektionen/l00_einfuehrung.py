"""Einführung: Kurs, Niveau A1, Lernmethode, Türkisch in einer Minute, Inhaltsverzeichnis."""

OVERVIEW = [
    (1, "Alphabet & Aussprache", "Alfabe"), (2, "Vokalharmonie & Lautregeln", "Ünlü uyumu"),
    (3, "Begrüßung & Höflichkeit", "Selamlaşma"), (4, "Sich vorstellen, sein", "Tanışma"),
    (5, "Zahlen, Alter, Preise", "Sayılar"), (6, "Fragen & Verneinung", "Sorular"),
    (7, "Dinge beschreiben, Farben", "Sıfatlar ve renkler"), (8, "Familie & Besitz", "Aile"),
    (9, "es gibt & haben", "Var ve yok"), (10, "Wohnen: wo ist was?", "Ev"),
    (11, "Uhrzeit, Tage, Monate", "Zaman"), (12, "Verben & Gegenwart", "Şimdiki zaman"),
    (13, "Unterwegs in der Stadt", "Şehirde"), (14, "Essen & Trinken", "Yemek"),
    (15, "Einkaufen & Kleidung", "Alışveriş"), (16, "Körper & Gesundheit", "Sağlık"),
    (17, "Wetter & Natur", "Hava durumu"), (18, "Beruf, Alltag, Freizeit", "Günlük hayat"),
    (19, "Die Vergangenheit", "Geçmiş zaman"), (20, "Zukunft, wollen, können", "Gelecek zaman"),
    (21, "Imperativ & Notfälle", "Emir kipi"), (22, "Sätze verbinden & Wünsche", "Bağlaçlar"),
    (23, "Wiederholung & Abschlusstest", "Tekrar ve sınav"),
]


def build(K, num):
    L = K.lesson(num, "Hoş geldiniz!", "Einführung in den Kurs", "👋", short="Einführung")
    L.course_title(
        "Türkisch A1",
        "Der komplette Kurs: Aussprache, Wortschatz, Grammatik, Dialoge und Übungen",
        ["über 1000 Wörter & Sätze", "alle A1-Grammatik", "Dialoge", "Übungen & Test"],
        ["«Merhaba!» Hallo und herzlich willkommen zum großen Türkisch-Kurs für das Niveau A1!",
         "In diesem Video lernst du alles, was du für A1 brauchst: die Aussprache, die wichtigsten Wörter, "
         "die ganze Grammatik, echte Dialoge und viele Übungen."])
    L.sec("Einführung")
    L.explain("Was bedeutet A1?", [
        "A1 ist die erste Stufe des Gemeinsamen Europäischen Referenzrahmens – das Niveau für Anfänger.",
        "Mit A1 kannst du dich **vorstellen**, einfache **Fragen** stellen und beantworten.",
        "Du kannst **einkaufen**, im Restaurant **bestellen**, nach dem **Weg** fragen und über deinen "
        "**Alltag** sprechen.",
        "Du verstehst langsame, deutliche Sätze über vertraute Themen.",
        ("rule", "Für A1 brauchst du rund 700 bis 1000 Wörter und die Grundgrammatik – genau das lernst du hier.",
         "Für A1 brauchst du rund 700 bis 1000 Wörter und die Grundgrammatik. Genau das lernst du hier."),
    ])
    L.explain("So lernst du mit diesem Video", [
        "**Hör zu:** Jedes türkische Wort hörst du zweimal – erst normal, dann langsam.",
        ("t", "**Sprich nach:** Wenn unten „Jetzt du!“ erscheint, sprich laut nach. Der rote Balken zeigt, "
              "wie viel Zeit du hast.",
         "**Sprich nach:** Wenn unten „Jetzt du!“ erscheint, sprich laut nach. Der rote Balken zeigt, "
         "wie viel Zeit du hast."),
        "**Übe:** Am Ende jeder Lektion gibt es Übungen. Sag die Antwort laut, bevor die Lösung kommt.",
        ("t", "**Aussprache:** Unter jedem Wort steht, wie man es auf Deutsch schreiben würde – "
              "z. B. «Teşekkürler» → te·schek·kür·ler.",
         "**Aussprache:** Unter jedem Wort steht, wie man es auf Deutsch schreiben würde. Zum Beispiel «Teşekkürler»."),
        ("rule", "Pausiere das Video, wann immer du mehr Zeit brauchst – und wiederhole schwierige Teile! "
                 "Die Kapitelmarken helfen dir beim Springen."),
    ])
    L.explain("Türkisch in einer Minute", [
        "Türkisch wird seit 1928 mit **lateinischen Buchstaben** geschrieben – und man spricht fast genau so, "
        "wie man schreibt.",
        ("t", "Es gibt **keine Artikel** (kein der, die, das) und **kein grammatisches Geschlecht**: "
              "«o» heißt er, sie und es.",
         "Es gibt **keine Artikel**, also kein der, die, das, und **kein grammatisches Geschlecht**: "
         "«o» heißt er, sie und es."),
        ("ex", "Ben Türkçe öğreniyorum.", "Ich lerne Türkisch. (wörtlich: Ich Türkisch lerne.)"),
        ("t", "Das **Verb** steht am **Ende** des Satzes.", "Das Verb steht am Ende des Satzes."),
        "Türkisch ist eine **Baukasten-Sprache**: Man hängt Endungen nacheinander an das Wort.",
        ("big", "«ev» → «ev[ler]» → «ev[ler][im]» → «ev[ler][im][de]»",
         "«ev»: das Haus. «evler»: die Häuser. «evlerim»: meine Häuser. «evlerimde»: in meinen Häusern."),
        ("rule", "Keine Angst: Die Endungen folgen festen Regeln – und die lernst du Schritt für Schritt."),
    ])
    L.overview(OVERVIEW, [
        "Das ist unser Weg: 23 Lektionen – vom Alphabet bis zum Abschlusstest.",
        "Jede Lektion hat Wortschatz, Grammatik, Beispielsätze und Übungen. Viele Lektionen haben auch Dialoge.",
        "Los geht's! «Hadi başlayalım!»"])
    return L
