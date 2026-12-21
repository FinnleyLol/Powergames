"""Lektion 13: Unterwegs – Dativ (wohin?), Ablativ (woher?), ile (mit), Verkehr, Stadt, Wegbeschreibung."""
from lektionen import de, fill, mc, tr

TRANSPORT = [
    ("der Bus", "otobüs", "🚌"), ("die U-Bahn", "metro", "🚇"), ("der Zug", "tren", "🚆"),
    ("die Straßenbahn", "tramvay", "🚋"), ("das Taxi", "taksi", "🚕"),
    ("das Sammeltaxi", "dolmuş", "🚐", "fährt los, wenn es voll ist"), ("das Flugzeug", "uçak", "✈"),
    ("das Schiff", "gemi", "🚢"), ("die Fähre", "vapur", "⛴", "in Istanbul über den Bosporus"),
    ("das Auto", "araba", "🚗"), ("das Fahrrad", "bisiklet", "🚲"), ("das Motorrad", "motosiklet", "🏍"),
    ("die Fahrkarte, das Ticket", "bilet", "🎫"), ("die Haltestelle", "durak", "🚏"),
    ("der Bahnhof", "istasyon", "🚉", "auch: «gar»"), ("der Flughafen", "havalimanı", "🛫"),
    ("der Busbahnhof", "otogar", "🚌"), ("hin und zurück", "gidiş dönüş", "🔁"),
    ("der Bahnsteig", "peron", "🛤"), ("die Reise", "yolculuk", "🧳", "auch: «seyahat»"),
]
CITY = [
    ("die Stadt", "şehir", "🏙"), ("das Dorf", "köy", "🏡"), ("die Straße, Gasse", "sokak", "🛣"),
    ("die Hauptstraße", "cadde", "🛣"), ("der Platz", "meydan", "⛲"), ("die Brücke", "köprü", "🌉"),
    ("der Markt, der Basar", "çarşı", "🛍", "der Wochenmarkt: «pazar»"), ("das Museum", "müze", "🏛"),
    ("die Kirche", "kilise", "⛪"), ("die Post", "postane", "📮"), ("die Polizei", "polis", "👮"),
    ("die Bibliothek", "kütüphane", "📚"), ("die Universität", "üniversite", "🎓"),
    ("das Stadtzentrum", "şehir merkezi", "🎯"), ("die Ampel", "trafik ışıkları", "🚦"),
    ("die Ecke", "köşe", "📐"),
]
DIRECTIONS = [
    ("rechts", "sağ", "👉", "nach rechts: «sağa»"), ("links", "sol", "👈", "nach links: «sola»"),
    ("geradeaus", "düz", "⬆", "immer geradeaus: «dümdüz»"),
    ("Biegen Sie rechts ab!", "Sağa dönün!", "↪"), ("Biegen Sie links ab!", "Sola dönün!", "↩"),
    ("Gehen Sie geradeaus!", "Düz gidin!", "⬆"), ("Gehen Sie über die Straße!", "Karşıya geçin!", "🚸"),
    ("die erste Straße", "ilk sokak", "1️⃣"), ("die zweite Straße", "ikinci sokak", "2️⃣"),
    ("nah", "yakın", "📍"), ("weit", "uzak", "🔭"),
    ("Wie komme ich zum Museum?", "Müzeye nasıl gidebilirim?", "🗺"),
    ("Ist es weit von hier?", "Buradan uzak mı?", "❓"),
    ("Zu Fuß fünf Minuten.", "Yürüyerek beş dakika.", "🚶"),
]


def build(K, num):
    L = K.lesson(num, "Şehirde", "Unterwegs – wohin? woher? wie?", "🚌", short="Unterwegs")
    L.title(["Dativ: wohin? – «eve, okula, İstanbul'a»",
             "Ablativ: woher? – «evden, okuldan»",
             "mit dem Bus: «otobüsle»",
             "Verkehrsmittel, Stadt und Wegbeschreibung"])
    L.sec("Grammatik", "Grammatik: der Dativ – wohin?")
    L.explain("Wohin? – nereye?", [
        ("t", "«nereye?» = wohin? → Endung **-e / -a**", "«nereye» heißt wohin. Die Antwort bekommt die Endung "
                                                         "«e» oder «a»."),
        ("big", "ev[e] gidiyorum  ·  okul[a] gidiyorum", "«eve gidiyorum», ich gehe nach Hause. "
                                                         "«okula gidiyorum», ich gehe zur Schule."),
        ("t", "Nach einem Vokal: **-ye / -ya**: «oda[ya]», «Almanya'[ya]»", "Nach einem Vokal kommt «ye» "
                                                                             "oder «ya»: «odaya», «Almanya'ya»."),
        ("t", "Weich: «kitap → kitab[a]», «sokak → soka[ğa]»", "Konsonanten werden weich: «kitaba», «sokağa»."),
        ("t", "Der Dativ heißt auch „**dem / der**“: «Ali'ye veriyorum» = ich gebe (es) Ali.",
         "Der Dativ heißt auch dem oder der: «Ali'ye veriyorum». Ich gebe es Ali."),
    ], status=True)
    L.sec("Grammatik", "Grammatik: der Ablativ – woher?")
    L.explain("Woher? – nereden?", [
        ("t", "«nereden?» = woher? → Endung **-den / -dan** (hart: **-ten / -tan**)",
         "«nereden» heißt woher. Die Endung ist «den» oder «dan», nach harten Konsonanten «ten» oder «tan»."),
        ("big", "ev[den] geliyorum  ·  okul[dan] geliyorum", "«evden geliyorum», ich komme von zu Hause. "
                                                             "«okuldan geliyorum», ich komme von der Schule."),
        ("ex", "Almanya'dan geliyorum.", "Ich komme aus Deutschland."),
        ("t", "von … bis: «-den … -e kadar»", "Von bis heißt «den» und «e kadar»."),
        ("ex", "Evden okula kadar on dakika.", "Von zu Hause bis zur Schule sind es zehn Minuten."),
        ("ex", "Dokuzdan beşe kadar çalışıyorum.", "Ich arbeite von neun bis fünf."),
    ], status=True)
    L.table("Wohin? – Wo? – Woher?",
            [("Wort", "tr"), ("wohin? -e", "tr"), ("wo? -de", "tr"), ("woher? -den", "tr")],
            [["ev", "ev[e]", "ev[de]", "ev[den]"], ["okul", "okul[a]", "okul[da]", "okul[dan]"],
             ["oda", "oda[ya]", "oda[da]", "oda[dan]"], ["mutfak", "mutfa[ğa]", "mutfak[ta]", "mutfak[tan]"],
             ["Berlin", "Berlin'[e]", "Berlin'[de]", "Berlin'[den]"],
             ["Almanya", "Almanya'[ya]", "Almanya'[da]", "Almanya'[dan]"]],
            says=["«eve, evde, evden».", "«okula, okulda, okuldan».", "«odaya, odada, odadan».",
                  "«mutfağa, mutfakta, mutfaktan».", "«Berlin'e, Berlin'de, Berlin'den».",
                  "«Almanya'ya, Almanya'da, Almanya'dan»."],
            intro="Hier sind alle drei Orts-Endungen zusammen.", repeat=True)
    L.table("Pronomen: mir, bei mir, von mir",
            [("", "b"), ("Dativ: mir …", "tr"), ("Lokativ: bei mir …", "tr"), ("Ablativ: von mir …", "tr")],
            [["ben", "ban[a]", "ben[de]", "ben[den]"], ["sen", "san[a]", "sen[de]", "sen[den]"],
             ["o", "on[a]", "on[da]", "on[dan]"], ["biz", "biz[e]", "biz[de]", "biz[den]"],
             ["siz", "siz[e]", "siz[de]", "siz[den]"], ["onlar", "onlar[a]", "onlar[da]", "onlar[dan]"]],
            says=["«bana, bende, benden».", "«sana, sende, senden».", "«ona, onda, ondan».",
                  "«bize, bizde, bizden».", "«size, sizde, sizden».", "«onlara, onlarda, onlardan»."],
            note=("Achtung: «ben → bana», «sen → sana» (nicht: bene, sene)!",
                  "Achtung: «ben» wird «bana», «sen» wird «sana»."),
            repeat=True)
    L.sec("Grammatik", "Grammatik: ile – mit")
    L.explain("Mit dem Bus: ile / -le / -la", [
        ("t", "«ile» = mit. Meistens als Endung **-le / -la** (nach Vokal **-yle / -yla**):",
         "«ile» heißt mit. Meistens hängt man es als Endung an: «le» oder «la», nach einem Vokal «yle» oder «yla»."),
        ("big", "otobüs[le] · tren[le] · araba[yla] · taksi[yle]", "«otobüsle, trenle, arabayla, taksiyle»."),
        ("ex", "İşe metroyla gidiyorum.", "Ich fahre mit der U-Bahn zur Arbeit."),
        ("ex", "Annemle konuşuyorum.", "Ich spreche mit meiner Mutter."),
        ("t", "zu Fuß = «yürüyerek» · mit wem? = «kiminle?»", "Zu Fuß heißt «yürüyerek». Mit wem heißt «kiminle?»"),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Verkehrsmittel")
    L.vocab("Verkehrsmittel", TRANSPORT)
    L.sec("Wortschatz", "Wortschatz: In der Stadt")
    L.vocab("In der Stadt", CITY, per_page=8)
    L.sec("Wortschatz", "Wortschatz: Wegbeschreibung")
    L.vocab("Nach dem Weg fragen", DIRECTIONS)
    L.sentences("Beispielsätze: unterwegs", [
        ("Nereye gidiyorsun? – Çarşıya gidiyorum.", "Wohin gehst du? – Ich gehe zum Markt."),
        ("Nereden geliyorsun? – İşten geliyorum.", "Woher kommst du? – Ich komme von der Arbeit."),
        ("Bu otobüs Taksim'e gidiyor mu?", "Fährt dieser Bus zum Taksim?"),
        ("Bir sonraki durakta iniyorum.", "Ich steige an der nächsten Haltestelle aus."),
        ("Havalimanına taksiyle gidiyoruz.", "Wir fahren mit dem Taxi zum Flughafen."),
        ("Okul evimize çok yakın.", "Die Schule ist ganz nah bei unserem Haus."),
        ("Bana yardım eder misiniz?", "Können Sie mir helfen?"),
        ("Sizden bir ricam var.", "Ich habe eine Bitte an Sie."),
    ])
    L.sec("Dialog", "Dialog: Nach dem Weg fragen")
    L.dialog("Dialog: Wo ist das Museum?", {"A": ("Tourist", "🧳", "tr"), "B": ("Passant", "🧔", "tr2")}, [
        ("A", "Affedersiniz, Arkeoloji Müzesi nerede?", "Entschuldigung, wo ist das Archäologische Museum?"),
        ("B", "Müze buradan biraz uzak. Yürüyerek yirmi dakika.", "Das Museum ist etwas weit von hier. "
                                                                    "Zu Fuß zwanzig Minuten."),
        ("A", "Otobüs var mı?", "Gibt es einen Bus?"),
        ("B", "Evet, var. Ama tramvayla daha hızlı.", "Ja. Aber mit der Straßenbahn ist es schneller."),
        ("A", "Tramvay durağı nerede?", "Wo ist die Straßenbahnhaltestelle?"),
        ("B", "Düz gidin, sonra ikinci sokaktan sağa dönün. Durak bankanın karşısında.",
         "Gehen Sie geradeaus, dann biegen Sie in die zweite Straße rechts ab. Die Haltestelle ist gegenüber "
         "der Bank."),
        ("A", "Kaç durak?", "Wie viele Haltestellen?"),
        ("B", "Üç durak. Gülhane'de inin.", "Drei Haltestellen. Steigen Sie in Gülhane aus."),
        ("A", "Çok teşekkür ederim!", "Vielen Dank!"),
        ("B", "Rica ederim. İyi günler!", "Gern geschehen. Schönen Tag noch!"),
    ])
    L.sec("Dialog", "Dialog: Am Busbahnhof")
    L.dialog("Dialog: Eine Fahrkarte nach Izmir", {"A": ("Reisender", "🧑", "tr"), "B": ("Verkäufer", "👨‍💼", "tr2")}, [
        ("A", "Merhaba, İzmir'e bir bilet lütfen.", "Hallo, eine Fahrkarte nach Izmir, bitte."),
        ("B", "Ne zaman gidiyorsunuz?", "Wann fahren Sie?"),
        ("A", "Yarın sabah.", "Morgen früh."),
        ("B", "Saat dokuz buçukta bir otobüs var.", "Um halb zehn fährt ein Bus."),
        ("A", "Güzel. Bilet ne kadar?", "Gut. Was kostet die Fahrkarte?"),
        ("B", "Tek yön dokuz yüz lira, gidiş dönüş bin altı yüz lira.",
         "Einfach neunhundert Lira, hin und zurück tausendsechshundert Lira."),
        ("A", "Tek yön lütfen. Yolculuk kaç saat sürüyor?", "Einfach, bitte. Wie viele Stunden dauert die Fahrt?"),
        ("B", "Yaklaşık sekiz saat. Otobüs on ikinci perondan kalkıyor.",
         "Ungefähr acht Stunden. Der Bus fährt vom Bahnsteig zwölf ab."),
        ("A", "Teşekkürler!", "Danke!"),
        ("B", "İyi yolculuklar!", "Gute Reise!"),
    ])
    L.sec("Übung", "Übungen: Unterwegs")
    L.quiz([
        fill("Ben okul___ gidiyorum. (zur Schule)", "Ben okul[a] gidiyorum."),
        fill("Biz İstanbul'___ geliyoruz. (aus Istanbul)", "Biz İstanbul'[dan] geliyoruz."),
        fill("Annem market___ gidiyor. (zum Supermarkt)", "Annem market[e] gidiyor."),
        fill("İşe metro___ gidiyorum. (mit der U-Bahn)", "İşe metro[yla] gidiyorum."),
        fill("Ali bana bak___. (Ali sieht mich nicht an)", "Ali bana bak[mıyor].", explain="«bakmak» + Dativ"),
        tr("Wohin gehst du?", "Nereye gidiyorsun?"),
        tr("Ich komme aus Deutschland.", "Almanya'dan geliyorum."),
        tr("Biegen Sie links ab!", "Sola dönün!"),
        tr("eine Fahrkarte, bitte", "bir bilet lütfen"),
        tr("mit dem Zug", "trenle"),
        de("Müze buradan uzak mı?", "Ist das Museum weit von hier?"),
        de("Dokuzdan beşe kadar çalışıyorum.", "Ich arbeite von neun bis fünf."),
        mc("„mir“ (Dativ) heißt:", "", ["«bene»", "«bana»", "«benden»"], 1),
        mc("Was ist ein «dolmuş»?", "", ["ein Sammeltaxi", "eine Fähre", "ein Bahnhof"], 0,
           answer="ein Sammeltaxi", answer_say="Ein «dolmuş» ist ein Sammeltaxi."),
    ])
    L.summary([
        ("t", "wohin? «ev[e], okul[a], oda[ya]» · wo? «ev[de]» · woher? «ev[den]»",
         "Wohin: «eve, okula, odaya». Wo: «evde». Woher: «evden»."),
        ("t", "«bana, sana, ona, bize, size, onlara»", "Mir, dir, ihm: «bana, sana, ona, bize, size, onlara»."),
        ("t", "mit: «otobüs[le], araba[yla]» · zu Fuß: «yürüyerek»",
         "Mit: «otobüsle, arabayla». Zu Fuß: «yürüyerek»."),
        ("t", "«Sağa dönün! Sola dönün! Düz gidin!»", "«Sağa dönün! Sola dönün! Düz gidin!»"),
    ])
    return L
