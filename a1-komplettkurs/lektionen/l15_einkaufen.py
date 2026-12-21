"""Lektion 15: Einkaufen – Geld & Preise, Mengen, Kleidung, im Geschäft, auf dem Markt."""
from lektionen import de, fill, mc, tr

MONEY = [
    ("das Geld", "para", "💶"), ("die Lira", "lira", "💷", "1 Lira = 100 Kuruş"), ("der Kuruş", "kuruş", "🪙"),
    ("Wie viel kostet das?", "Bu ne kadar?", "🏷", "auch: «Kaç lira?»"), ("der Preis", "fiyat", "💲"),
    ("teuer", "pahalı", "💎"), ("billig", "ucuz", "🏷"), ("der Rabatt, der Ausverkauf", "indirim", "🔖"),
    ("bar, das Bargeld", "nakit", "💵"), ("die Kreditkarte", "kredi kartı", "💳"),
    ("der Kassenbon", "fiş", "🧾"), ("die Tüte", "poşet", "🛍"), ("die Kasse", "kasa", "🏧"),
    ("der Laden, das Geschäft", "dükkân", "🏪", "auch: «mağaza» (größer)"),
    ("das Einkaufszentrum", "alışveriş merkezi", "🏬", "kurz: «AVM»"),
    ("einkaufen", "alışveriş yapmak", "🛒"),
]
AMOUNTS = [
    ("ein Kilo", "bir kilo", "⚖"), ("ein halbes Kilo", "yarım kilo", "⚖"), ("200 Gramm|zweihundert Gramm",
                                                                            "iki yüz gram", "⚖"),
    ("ein Liter", "bir litre", "🥛"), ("eine Flasche", "bir şişe", "🍾"), ("eine Packung", "bir paket", "📦"),
    ("eine Dose, eine Schachtel", "bir kutu", "🥫"), ("ein Stück", "bir tane", "1️⃣"),
    ("eine Scheibe", "bir dilim", "🍕"), ("ein Glas", "bir bardak", "🥛"), ("ein Kilo Tomaten", "bir kilo domates",
                                                                             "🍅", "nach Mengen: Einzahl!"),
    ("zwei Flaschen Wasser", "iki şişe su", "💧"),
]
CLOTHES = [
    ("die Kleidung", "kıyafet", "👚", "auch: «giysi»"), ("das Hemd", "gömlek", "👔"),
    ("die Hose", "pantolon", "👖"), ("der Rock", "etek", "👗"), ("das Kleid", "elbise", "👗"),
    ("das T-Shirt", "tişört", "👕"), ("der Pullover", "kazak", "🧶"), ("die Jacke", "ceket", "🧥"),
    ("der Mantel", "mont", "🧥", "auch: «palto»"), ("die Schuhe", "ayakkabı", "👞"), ("die Socke", "çorap", "🧦"),
    ("der Hut, die Mütze", "şapka", "👒"), ("der Schal", "atkı", "🧣"), ("die Tasche", "çanta", "👜"),
    ("die Größe (Kleidung)", "beden", "📏", "Schuhgröße: «numara»"), ("die Umkleidekabine", "deneme kabini", "🚪"),
]
SHOP = [
    ("Kann ich Ihnen helfen?", "Yardımcı olabilir miyim?", "🙋"),
    ("Ich schaue nur.", "Sadece bakıyorum.", "👀"),
    ("Haben Sie …?", "… var mı?", "❓", "z. B. «Mavi gömlek var mı?»"),
    ("Welche Größe?", "Kaç beden?", "📏"), ("Kann ich das anprobieren?", "Bunu deneyebilir miyim?", "👕"),
    ("Es ist zu groß.", "Çok büyük.", "⬆"), ("Haben Sie es kleiner?", "Daha küçüğü var mı?", "⬇"),
    ("Es passt.", "Oldu.", "👍", "wörtlich: Es ist geworden."), ("Ich nehme es.", "Bunu alıyorum.", "🛍"),
    ("Kann ich mit Karte zahlen?", "Kartla ödeyebilir miyim?", "💳"),
    ("Etwas billiger?", "Biraz indirim olur mu?", "🤝", "auf dem Basar darf man handeln!"),
    ("Möchten Sie eine Tüte?", "Poşet ister misiniz?", "🛍"),
]


def build(K, num):
    L = K.lesson(num, "Alışveriş", "Einkaufen – Preise, Mengen, Kleidung", "🛍", short="Einkaufen")
    L.title(["Geld und Preise: «Bu ne kadar?»",
             "Mengen: ein Kilo, eine Flasche …",
             "Kleidung und Größen",
             "im Geschäft und auf dem Markt"])
    L.sec("Wortschatz", "Wortschatz: Geld und Preise")
    L.vocab("Geld und Preise", MONEY)
    L.explain("Preise sagen", [
        ("t", "Preis fragen: «Bu ne kadar?» · «Kaç lira?» · «Fiyatı ne?»",
         "Den Preis fragt man so: «Bu ne kadar?» «Kaç lira?» Oder: «Fiyatı ne?»"),
        ("ex", "Bu ne kadar? – Elli lira.", "Was kostet das? – Fünfzig Lira."),
        ("ex", "Yirmi beş lira elli kuruş.", "25,50 Lira"),
        ("t", "Zu teuer: «Çok pahalı!» · Etwas Billigeres? «Daha ucuz bir şey var mı?»",
         "Zu teuer: «Çok pahalı!» Etwas Billigeres? «Daha ucuz bir şey var mı?»"),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Mengen")
    L.vocab("Mengen", AMOUNTS)
    L.explain("Mengen + Nomen", [
        ("t", "Nach Mengen steht das Nomen in der **Einzahl** – ohne „von“: «bir kilo domates»",
         "Nach Mengen steht das Nomen in der Einzahl, ganz ohne von: «bir kilo domates», ein Kilo Tomaten."),
        ("ex", "Yarım kilo peynir, iki şişe su ve bir paket çay lütfen.",
         "Ein halbes Kilo Käse, zwei Flaschen Wasser und eine Packung Tee, bitte."),
        ("t", "«tane» = Stück: «Kaç tane?» – «Üç tane.»", "«tane» heißt Stück. «Kaç tane?» «Üç tane»."),
        ("t", "Begriffe auf dem Markt: «taze» = frisch · «kilosu» = das Kilo (davon)",
         "Auf dem Markt hörst du: «taze», frisch. Und «kilosu», das Kilo davon."),
        ("ex", "Domatesin kilosu kaç lira?", "Was kostet das Kilo Tomaten?"),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Kleidung")
    L.vocab("Kleidung", CLOTHES, per_page=8)
    L.sec("Wortschatz", "Wortschatz: Im Geschäft")
    L.vocab("Im Geschäft", SHOP)
    L.explain("Gut zu wissen: dieses hier", [
        ("t", "Beim Zeigen braucht man oft den Akkusativ: «bunu» (dieses), «şunu» (das da), «onu» (jenes)",
         "Beim Zeigen braucht man oft den Akkusativ: «bunu», dieses. «şunu», das da. «onu», jenes."),
        ("ex", "Şunu görebilir miyim?", "Kann ich das da sehen?"),
        ("t", "Mit Adjektiv + Akkusativ: «kırmızıyı» = den roten · «büyüğü» = den großen",
         "Mit einem Adjektiv: «kırmızıyı», den roten. «büyüğü», den großen."),
        ("ex", "Maviyi değil, siyahı istiyorum.", "Ich möchte nicht den blauen, sondern den schwarzen."),
    ], status=True)
    L.sentences("Beispielsätze: Einkaufen", [
        ("Bu ceket ne kadar? – Bin iki yüz lira.", "Was kostet diese Jacke? – 1200 Lira."),
        ("Çok pahalı! Daha ucuz bir şey var mı?", "Sehr teuer! Gibt es etwas Billigeres?"),
        ("Bu ayakkabının kırk iki numarası var mı?", "Gibt es diesen Schuh in Größe 42?"),
        ("Kaç beden giyiyorsunuz? – Otuz sekiz.", "Welche Größe tragen Sie? – 38."),
        ("Pantolon biraz uzun.", "Die Hose ist ein bisschen lang."),
        ("Nakit mi, kartla mı?", "Bar oder mit Karte?"),
        ("Bugün her şey yüzde elli indirimli.", "Heute ist alles fünfzig Prozent reduziert."),
        ("Pazardan taze meyve alıyorum.", "Ich kaufe frisches Obst auf dem Markt."),
    ])
    L.sec("Dialog", "Dialog: Auf dem Markt")
    L.dialog("Dialog: Auf dem Markt", {"A": ("Händler", "🧔", "tr2"), "B": ("Kundin", "👩", "tr")}, [
        ("A", "Buyurun abla! Domatesler çok taze!", "Bitte schön! Die Tomaten sind ganz frisch!"),
        ("B", "Domatesin kilosu kaç lira?", "Was kostet das Kilo Tomaten?"),
        ("A", "Kırk lira.", "Vierzig Lira."),
        ("B", "İki kilo domates lütfen. Biber de var mı?", "Zwei Kilo Tomaten, bitte. Haben Sie auch Paprika?"),
        ("A", "Var tabii. Ne kadar istiyorsunuz?", "Natürlich. Wie viel möchten Sie?"),
        ("B", "Yarım kilo yeter. Hepsi ne kadar?", "Ein halbes Kilo reicht. Was macht das zusammen?"),
        ("A", "Domates seksen, biber otuz. Toplam yüz on lira.", "Tomaten achtzig, Paprika dreißig. "
                                                                  "Zusammen hundertzehn Lira."),
        ("B", "Yüz lira olur mu?", "Geht auch hundert Lira?"),
        ("A", "Olur abla, sizin için!", "Geht in Ordnung, für Sie!"),
        ("B", "Çok teşekkürler, kolay gelsin!", "Vielen Dank, frohes Schaffen!"),
    ])
    L.sec("Dialog", "Dialog: Im Kleidergeschäft")
    L.dialog("Dialog: Im Kleidergeschäft", {"A": ("Verkäufer", "👨‍💼", "tr2"), "B": ("Kunde", "👱", "tr")}, [
        ("A", "Merhaba, yardımcı olabilir miyim?", "Hallo, kann ich Ihnen helfen?"),
        ("B", "Evet, bir kazak arıyorum.", "Ja, ich suche einen Pullover."),
        ("A", "Hangi renk istiyorsunuz?", "Welche Farbe möchten Sie?"),
        ("B", "Lacivert ya da gri.", "Dunkelblau oder grau."),
        ("A", "Bu lacivert kazak çok güzel. Kaç beden?", "Dieser dunkelblaue Pullover ist sehr schön. "
                                                         "Welche Größe?"),
        ("B", "Elli. Deneyebilir miyim?", "Größe fünfzig. Kann ich ihn anprobieren?"),
        ("A", "Tabii, deneme kabini şurada.", "Natürlich, die Umkleidekabine ist da drüben."),
        ("B", "Biraz büyük. Daha küçüğü var mı?", "Er ist ein bisschen groß. Haben Sie ihn kleiner?"),
        ("A", "Buyurun, bu kırk sekiz beden.", "Bitte, das ist Größe achtundvierzig."),
        ("B", "Tamam, oldu. Bunu alıyorum. Kartla ödeyebilir miyim?",
         "Gut, er passt. Ich nehme ihn. Kann ich mit Karte zahlen?"),
    ])
    L.explain("Gut zu wissen: Kolay gelsin!", [
        ("t", "Zu Menschen bei der Arbeit sagt man: «Kolay gelsin!» – „Möge es dir leicht fallen!“",
         "Zu Menschen bei der Arbeit sagt man: «Kolay gelsin!» Möge es dir leicht fallen."),
        ("t", "Händler rufen Kundinnen oft «abla» und Kunden «abi» oder «ağabey».",
         "Händler rufen Kundinnen oft «abla», und Kunden «abi»."),
        "Auf dem Basar (**çarşı**, **pazar**) darf man handeln – im Supermarkt nicht.",
    ])
    L.sec("Übung", "Übungen: Einkaufen")
    L.quiz([
        tr("Wie viel kostet das?", "Bu ne kadar?"),
        tr("ein Kilo Äpfel", "bir kilo elma", explain="nach Mengen: Einzahl"),
        tr("zwei Flaschen Wasser", "iki şişe su"),
        tr("Ich schaue nur.", "Sadece bakıyorum."),
        tr("Kann ich das anprobieren?", "Bunu deneyebilir miyim?"),
        tr("Ich nehme es.", "Bunu alıyorum."),
        tr("die Hose", "pantolon"),
        fill("Daha ucuz bir şey ___ ___? (Gibt es …?)", "Daha ucuz bir şey [var mı]?"),
        de("Nakit mi, kartla mı?", "Bar oder mit Karte?"),
        de("Çok pahalı!", "Sehr teuer!"),
        de("Kaç beden?", "Welche Größe?"),
        mc("Was ist «ayakkabı»?", "", ["der Schuh", "der Schal", "die Socke"], 0, answer="der Schuh",
           answer_say="«ayakkabı» ist der Schuh."),
        mc("Was sagt man zu Menschen bei der Arbeit?", "", ["«Kolay gelsin!»", "«Hoş geldiniz!»",
                                                          "«Afiyet olsun!»"], 0),
    ])
    L.summary([
        ("t", "«Bu ne kadar?» · «Kaç lira?» · «Çok pahalı!»", "«Bu ne kadar?» «Kaç lira?» «Çok pahalı!»"),
        ("t", "Mengen + Einzahl: «bir kilo domates», «iki şişe su»",
         "Mengen mit Einzahl: «bir kilo domates», «iki şişe su»."),
        ("t", "Kleidung: «gömlek, pantolon, etek, elbise, kazak, ceket, ayakkabı»",
         "Kleidung: «gömlek, pantolon, etek, elbise, kazak, ceket, ayakkabı»."),
        ("t", "«Bunu deneyebilir miyim?» · «Bunu alıyorum.» · «Kartla ödeyebilir miyim?»",
         "«Bunu deneyebilir miyim?» «Bunu alıyorum». «Kartla ödeyebilir miyim?»"),
    ])
    return L
