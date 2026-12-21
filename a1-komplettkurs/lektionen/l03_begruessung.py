"""Lektion 3: Begrüßung, Verabschiedung, Höflichkeit, gute Wünsche."""
from lektionen import de, mc, tr

GREET = [
    ("Hallo", "Merhaba", "👋", "geht immer – zu jeder Tageszeit"),
    ("Hi, Hallo (locker)", "Selam", "🙋", "unter Freunden"),
    ("Guten Morgen", "Günaydın", "🌅", "wörtlich: heller Tag"),
    ("Guten Tag, schönen Tag", "İyi günler", "☀", "auch zum Abschied: Schönen Tag noch!"),
    ("Guten Abend", "İyi akşamlar", "🌆", "auch zum Abschied am Abend"),
    ("Gute Nacht", "İyi geceler", "🌙"),
    ("Willkommen (zu einer Person)", "Hoş geldin", "🏠", "zu mehreren oder höflich: «Hoş geldiniz»"),
    ("Willkommen (höflich, mehrere)", "Hoş geldiniz", "🏡"),
    ("Antwort auf „Willkommen“", "Hoş bulduk", "😊", "wörtlich: Wir haben es schön vorgefunden."),
]
HOW = [
    ("Wie geht es dir?", "Nasılsın?", "🙂"),
    ("Wie geht es Ihnen? / euch?", "Nasılsınız?", "🤝"),
    ("Mir geht es gut, danke.", "İyiyim, teşekkür ederim.", "👍"),
    ("Mir geht es sehr gut.", "Çok iyiyim.", "😄"),
    ("Nicht schlecht.", "Fena değil.", "😐"),
    ("Mir geht es auch gut.", "Ben de iyiyim.", "🙂"),
    ("Und dir? / Und du?", "Ya sen?", "👉"),
    ("Und Ihnen?", "Ya siz?", "👉"),
    ("Was gibt's Neues?", "Ne var ne yok?", "💬", "locker, unter Freunden"),
    ("Alles gut. (Antwort)", "İyilik, sağlık.", "💚", "wörtlich: Güte und Gesundheit"),
]
BYE = [
    ("Tschüss (sagt, wer geht)", "Hoşça kal", "🚶", "zu mehreren oder höflich: «Hoşça kalın»"),
    ("Tschüss (sagt, wer bleibt)", "Güle güle", "👋", "wörtlich: lachend, lachend"),
    ("Bis später! Wir sehen uns!", "Görüşürüz!", "🔜"),
    ("Bis morgen!", "Yarın görüşürüz!", "📅"),
    ("Pass auf dich auf!", "Kendine iyi bak!", "💛"),
]
POLITE = [
    ("bitte (wenn man um etwas bittet)", "lütfen", "🙏"),
    ("danke", "teşekkürler", "😊"),
    ("ich danke Ihnen / dir", "teşekkür ederim", "🙏"),
    ("danke (locker)", "sağ ol", "👍", "höflich: «sağ olun»"),
    ("gern geschehen", "rica ederim", "😊", "Antwort auf „danke“"),
    ("keine Ursache", "bir şey değil", "👌"),
    ("bitte schön (beim Geben)", "buyurun", "🤲", "auch: Bitte, kommen Sie herein! / Ja, bitte?"),
    ("Entschuldigung (Verzeihung)", "özür dilerim", "😔", "wenn man etwas falsch gemacht hat"),
    ("Entschuldigung (Aufmerksamkeit)", "affedersiniz", "✋", "um jemanden anzusprechen"),
    ("ja", "evet", "✅"),
    ("nein", "hayır", "❌"),
    ("okay, in Ordnung", "tamam", "👌"),
    ("Freut mich.", "Memnun oldum.", "🤝"),
    ("Freut mich auch.", "Ben de memnun oldum.", "😊"),
]
WISHES = [
    ("Guten Appetit!", "Afiyet olsun!", "🍽"),
    ("Frohes Schaffen! (zu jemandem, der arbeitet)", "Kolay gelsin!", "🛠"),
    ("Gute Besserung!", "Geçmiş olsun!", "🤒"),
    ("Gute Reise!", "İyi yolculuklar!", "🧳"),
    ("Herzlichen Glückwunsch!", "Tebrikler!", "🎉"),
    ("Viel Glück!", "İyi şanslar!", "🍀"),
    ("Alles Gute zum Geburtstag!", "Doğum günün kutlu olsun!", "🎂"),
    ("Schöne Ferien!", "İyi tatiller!", "🏖"),
    ("Schönes Wochenende!", "İyi hafta sonları!", "🌴"),
    ("Danke fürs Essen! (Lob an den Koch)", "Elinize sağlık!", "👩‍🍳", "wörtlich: Gesundheit Ihren Händen"),
]


def build(K, num):
    L = K.lesson(num, "Selamlaşma", "Begrüßung & Höflichkeit", "👋")
    L.title(["Hallo und Tschüss sagen",
             "fragen, wie es geht – und antworten",
             "danke, bitte, Entschuldigung",
             "„du“ oder „Sie“: sen und siz"])
    L.sec("Wortschatz", "Wortschatz: Begrüßen")
    L.vocab("Begrüßen", GREET)
    L.sec("Wortschatz", "Wortschatz: Wie geht's?")
    L.vocab("Wie geht's?", HOW)
    L.sec("Wortschatz", "Wortschatz: Verabschieden")
    L.vocab("Verabschieden", BYE)
    L.explain("Hoşça kal oder Güle güle?", [
        ("t", "«Hoşça kal» sagt die Person, die **geht**.", "«Hoşça kal» sagt die Person, die geht."),
        ("t", "«Güle güle» sagt die Person, die **bleibt**.", "«Güle güle» sagt die Person, die bleibt."),
        ("ex", "– Hoşça kal! – Güle güle!", "– Tschüss! (ich gehe) – Tschüss! (ich bleibe)"),
        ("t", "«Görüşürüz» passt immer: Wir sehen uns!", "«Görüşürüz» passt immer: Wir sehen uns!"),
    ], label="Grammatik", status=True)
    L.sec("Wortschatz", "Wortschatz: Höflichkeit")
    L.vocab("Höflichkeit", POLITE)
    L.sec("Wortschatz", "Wortschatz: Gute Wünsche")
    L.vocab("Gute Wünsche", WISHES)
    L.sec("Grammatik", "Grammatik: du oder Sie?")
    L.explain("du oder Sie? – sen und siz", [
        ("t", "«sen» = **du** – für Freunde, Familie und Kinder.", "«sen» heißt du: für Freunde, Familie und Kinder."),
        ("t", "«siz» = **Sie** (höflich) und **ihr** (mehrere Personen).",
         "«siz» heißt Sie, also höflich, und ihr, für mehrere Personen."),
        ("ex", "Nasılsın?", "Wie geht es dir?"),
        ("ex", "Nasılsınız?", "Wie geht es Ihnen? / Wie geht es euch?"),
        ("rule", "Bei Fremden, Älteren und im Geschäft immer «siz» benutzen!",
         "Tipp: Bei Fremden, Älteren und im Geschäft immer «siz» benutzen!"),
    ], status=True)
    L.explain("Anreden auf Türkisch", [
        ("t", "Nach dem Vornamen: «Bey» = Herr, «Hanım» = Frau: «Ahmet Bey», «Ayşe Hanım».",
         "Nach dem Vornamen sagt man «Bey» für Herr und «Hanım» für Frau: «Ahmet Bey», «Ayşe Hanım»."),
        ("t", "Ältere Menschen spricht man oft wie Familie an: «abla» (große Schwester), «abi» (großer Bruder), "
              "«teyze» (Tante), «amca» (Onkel).",
         "Ältere Menschen spricht man oft wie Familie an: «abla», große Schwester. «abi», großer Bruder. "
         "«teyze», Tante. «amca», Onkel."),
        ("t", "«efendim» ist sehr höflich: „mein Herr / meine Dame“ – und am Telefon heißt es „Ja, bitte?“.",
         "«efendim» ist sehr höflich. Es heißt mein Herr oder meine Dame. Und am Telefon heißt es: Ja, bitte?"),
    ])
    L.sec("Dialog", "Dialoge: Begrüßung")
    L.dialog("Dialog 1: Zwei Freunde treffen sich", {"A": ("Can", "🧑", "tr2"), "B": ("Murat", "👨", "tr")}, [
        ("A", "Selam Murat! Nasılsın?", "Hi Murat! Wie geht's?"),
        ("B", "Selam Can! İyiyim, sağ ol. Sen nasılsın?", "Hi Can! Gut, danke. Und dir?"),
        ("A", "Ben de iyiyim. Ne var ne yok?", "Mir geht's auch gut. Was gibt's Neues?"),
        ("B", "İyilik, sağlık. Senden ne haber?", "Alles gut. Und was gibt's bei dir?"),
        ("A", "Her şey yolunda. Tamam, görüşürüz!", "Alles in Ordnung. Okay, bis später!"),
        ("B", "Görüşürüz, kendine iyi bak!", "Bis dann, pass auf dich auf!"),
    ])
    L.dialog("Dialog 2: Im Hotel", {"A": ("Rezeption", "🧑‍💼", "tr2"), "B": ("Herr Weber", "👨‍🦰", "tr")}, [
        ("A", "Günaydın efendim, hoş geldiniz!", "Guten Morgen, willkommen!"),
        ("B", "Günaydın, hoş bulduk.", "Guten Morgen, danke."),
        ("A", "Nasılsınız?", "Wie geht es Ihnen?"),
        ("B", "Teşekkür ederim, iyiyim. Siz nasılsınız?", "Danke, gut. Wie geht es Ihnen?"),
        ("A", "Ben de iyiyim, teşekkürler. Buyurun, anahtarınız.", "Mir geht es auch gut, danke. Bitte schön, "
                                                                   "Ihr Schlüssel."),
        ("B", "Çok teşekkürler. İyi günler!", "Vielen Dank. Schönen Tag!"),
        ("A", "Rica ederim. Size de iyi günler!", "Gern geschehen. Ihnen auch einen schönen Tag!"),
    ])
    L.sec("Übung", "Übungen: Begrüßung & Höflichkeit")
    L.quiz([
        tr("Guten Morgen!", "Günaydın!"),
        tr("Gute Nacht!", "İyi geceler!"),
        tr("Wie geht es dir?", "Nasılsın?"),
        tr("Danke.", "Teşekkür ederim.", explain="auch: Teşekkürler · Sağ ol"),
        tr("Gern geschehen.", "Rica ederim."),
        tr("Freut mich.", "Memnun oldum."),
        tr("Entschuldigung! (Ich habe etwas falsch gemacht.)", "Özür dilerim."),
        mc("Du gehst weg. Was sagst du?", "", ["«Güle güle»", "«Hoşça kal»", "«Hoş geldin»"], 1),
        mc("Jemand sagt «Hoş geldiniz!». Was antwortest du?", "",
           ["«Hoş bulduk»", "«Afiyet olsun»", "«Güle güle»"], 0),
        mc("Dein Freund ist krank. Was sagst du?", "", ["«Geçmiş olsun!»", "«Afiyet olsun!»", "«Tebrikler!»"], 0),
        de("Kolay gelsin!", "Frohes Schaffen! (zu jemandem, der arbeitet)"),
        de("Ne var ne yok?", "Was gibt's Neues?"),
    ])
    L.summary([
        ("t", "Hallo: «Merhaba» · Guten Morgen: «Günaydın» · Guten Abend: «İyi akşamlar»",
         "Hallo: «Merhaba». Guten Morgen: «Günaydın». Guten Abend: «İyi akşamlar»."),
        ("t", "Wie geht's? «Nasılsın?» / «Nasılsınız?» – «İyiyim, teşekkür ederim.»",
         "Wie geht's? «Nasılsın?» oder höflich «Nasılsınız?». Antwort: «İyiyim, teşekkür ederim.»"),
        ("t", "Tschüss: «Hoşça kal» (wer geht) – «Güle güle» (wer bleibt) – «Görüşürüz»",
         "Tschüss: «Hoşça kal» sagt, wer geht. «Güle güle» sagt, wer bleibt. Und immer passt «Görüşürüz»."),
        ("t", "«lütfen» bitte · «teşekkürler» danke · «rica ederim» gern geschehen",
         "«lütfen»: bitte. «teşekkürler»: danke. «rica ederim»: gern geschehen."),
        ("t", "«sen» = du · «siz» = Sie / ihr", "«sen» heißt du, «siz» heißt Sie oder ihr."),
    ])
    return L
