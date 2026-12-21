"""Lektion 14: Essen & Trinken – Lebensmittel, Getränke, Restaurant, Akkusativ, istemek."""
from lektionen import de, fill, mc, tr

FOOD = [
    ("das Brot", "ekmek", "🍞"), ("der Käse", "peynir", "🧀", "Schafskäse: «beyaz peynir»"),
    ("die Olive", "zeytin", "🫒"), ("das Ei", "yumurta", "🥚"), ("der Honig", "bal", "🍯"),
    ("die Marmelade", "reçel", "🍓"), ("die Butter", "tereyağı", "🧈"), ("die Tomate", "domates", "🍅"),
    ("die Gurke", "salatalık", "🥒"), ("das Fleisch", "et", "🥩"), ("das Hähnchen", "tavuk", "🍗"),
    ("der Fisch", "balık", "🐟"), ("der Reis", "pilav", "🍚", "roher Reis: «pirinç»"),
    ("die Nudeln", "makarna", "🍝"), ("die Suppe", "çorba", "🍲"), ("der Salat", "salata", "🥗"),
    ("das Gemüse", "sebze", "🥦"), ("das Obst", "meyve", "🍎"), ("der Apfel", "elma", "🍏"),
    ("die Orange", "portakal", "🍊"), ("die Banane", "muz", "🍌"), ("die Traube", "üzüm", "🍇"),
    ("die Erdbeere", "çilek", "🍓"), ("die Wassermelone", "karpuz", "🍉"), ("die Kartoffel", "patates", "🥔"),
    ("die Zwiebel", "soğan", "🧅"), ("die Paprika", "biber", "🫑", "auch: Pfeffer"),
    ("der Zucker", "şeker", "🍬", "«şeker» heißt auch: Bonbon"), ("das Salz", "tuz", "🧂"),
    ("der Joghurt", "yoğurt", "🥣", "das Wort kommt aus dem Türkischen!"),
]
DRINKS = [
    ("das Wasser", "su", "💧"), ("der Tee", "çay", "🍵"), ("der Kaffee", "kahve", "☕"),
    ("die Milch", "süt", "🥛"), ("der Saft", "meyve suyu", "🧃", "Orangensaft: «portakal suyu»"),
    ("das Joghurtgetränk", "ayran", "🥛"), ("das Mineralwasser", "maden suyu", "🫧", "auch: «soda»"),
    ("die Limonade", "limonata", "🍋"), ("das Bier", "bira", "🍺"), ("der Wein", "şarap", "🍷"),
    ("das Glas", "bardak", "🥛", "Teeglas: «çay bardağı»"), ("die Tasse", "fincan", "☕"),
]
MEALS = [
    ("das Essen, die Mahlzeit", "yemek", "🍽"), ("das Frühstück", "kahvaltı", "🍳"),
    ("das Mittagessen", "öğle yemeği", "🥙"), ("das Abendessen", "akşam yemeği", "🍲"),
    ("Ich habe Hunger.", "Acıktım.", "😋", "wörtlich: Ich bin hungrig geworden."),
    ("Ich habe Durst.", "Susadım.", "🥵"), ("Ich bin satt.", "Doydum.", "😌"),
    ("lecker", "lezzetli", "😋", "auch: «nefis»"), ("süß", "tatlı", "🍰", "«tatlı» = auch: Nachtisch"),
    ("salzig", "tuzlu", "🧂"), ("scharf", "acı", "🌶", "«acı» heißt auch: bitter"), ("sauer", "ekşi", "🍋"),
]
RESTAURANT = [
    ("der Kellner", "garson", "🤵"), ("die Speisekarte", "menü", "📜"),
    ("Die Speisekarte, bitte.", "Menü lütfen.", "📜"), ("Was möchten Sie?", "Ne istersiniz?", "❓"),
    ("Ich möchte eine Linsensuppe.", "Bir mercimek çorbası istiyorum.", "🍲"),
    ("Kann ich … haben?", "… alabilir miyim?", "🙋", "z. B. «Bir çay alabilir miyim?»"),
    ("Was empfehlen Sie?", "Ne önerirsiniz?", "👍"), ("Ich bin Vegetarier.", "Vejetaryenim.", "🥕"),
    ("Die Rechnung, bitte.", "Hesap lütfen.", "🧾"), ("Guten Appetit!", "Afiyet olsun!", "🍽"),
    ("Gesegnet seien Ihre Hände!", "Elinize sağlık!", "👐", "Dank an den Koch / die Köchin"),
    ("Das war sehr lecker.", "Çok lezzetliydi.", "😋"),
]


def build(K, num):
    L = K.lesson(num, "Yemek", "Essen & Trinken", "🍽", short="Essen & Trinken")
    L.title(["Lebensmittel und Getränke",
             "Hunger, Durst und Geschmack",
             "im Restaurant bestellen",
             "der Akkusativ: «çayı», «kitabı»"])
    L.sec("Wortschatz", "Wortschatz: Lebensmittel")
    L.vocab("Lebensmittel", FOOD, per_page=8)
    L.sec("Wortschatz", "Wortschatz: Getränke")
    L.vocab("Getränke", DRINKS)
    L.sec("Wortschatz", "Wortschatz: Mahlzeiten & Geschmack")
    L.vocab("Mahlzeiten und Geschmack", MEALS)
    L.explain("Das türkische Frühstück", [
        ("t", "Das türkische Frühstück (**kahvaltı**) ist berühmt: Brot, Käse, Oliven, Tomaten, Gurken, Eier, "
              "Honig, Marmelade – und natürlich **Tee**.",
         "Das türkische Frühstück, «kahvaltı», ist berühmt: Brot, Käse, Oliven, Tomaten, Gurken, Eier, Honig, "
         "Marmelade, und natürlich Tee."),
        ("t", "«kahvaltı» kommt von «kahve altı» – „vor dem Kaffee“.",
         "«kahvaltı» kommt von «kahve altı», vor dem Kaffee."),
        ("t", "Tee trinkt man aus kleinen Gläsern: «Bir çay lütfen!»", "Tee trinkt man aus kleinen Gläsern. "
                                                                         "«Bir çay lütfen!»"),
        ("t", "Typische Gerichte: «mercimek çorbası» (Linsensuppe), «köfte», «döner», «lahmacun», «baklava»",
         "Typische Gerichte sind: «mercimek çorbası», die Linsensuppe. «köfte». «döner». «lahmacun». "
         "Und «baklava»."),
    ])
    L.sec("Grammatik", "Grammatik: der Akkusativ")
    L.explain("Der Akkusativ: -i / -ı / -u / -ü", [
        ("t", "Ist das Objekt **bestimmt** („den Tee“, „das Buch“), bekommt es die Endung **-i**:",
         "Ist das Objekt bestimmt, also den Tee oder das Buch, bekommt es die Endung «i»."),
        ("ex", "Çay içiyorum.", "Ich trinke Tee. (irgendeinen Tee – unbestimmt)"),
        ("ex", "Çayı içiyorum.", "Ich trinke den Tee. (diesen Tee – bestimmt)"),
        ("t", "Große Vokalharmonie: **-i, -ı, -u, -ü** · nach Vokal: **-yi, -yı, -yu, -yü**",
         "Große Vokalharmonie: «i, ı, u, ü». Nach einem Vokal: «yi, yı, yu, yü»."),
        ("t", "Immer Akkusativ bei Namen, Pronomen und Wörtern mit Possessiv: «Ali'yi», «beni», «kitabımı»",
         "Immer Akkusativ bei Namen, Pronomen und Wörtern mit Possessivendung: «Ali'yi», «beni», «kitabımı»."),
    ], status=True)
    L.table("Akkusativ: den, die, das",
            [("Wort", "tr"), ("Akkusativ", "tr"), ("Beispiel", "tr"), ("Deutsch", "de")],
            [["ev", "ev[i]", "Evi görüyorum.", "Ich sehe das Haus."],
             ["çay", "çay[ı]", "Çayı içiyorum.", "Ich trinke den Tee."],
             ["süt", "süt[ü]", "Sütü içiyorum.", "Ich trinke die Milch."],
             ["kitap", "kitab[ı]", "Kitabı okuyorum.", "Ich lese das Buch."],
             ["elma", "elma[yı]", "Elmayı yiyorum.", "Ich esse den Apfel."],
             ["Ali", "Ali'[yi]", "Ali'yi tanıyorum.", "Ich kenne Ali."]],
            says=["«ev, evi. Evi görüyorum».", "«çay, çayı. Çayı içiyorum».", "«süt, sütü. Sütü içiyorum».",
                  "«kitap, kitabı. Kitabı okuyorum».", "«elma, elmayı. Elmayı yiyorum».",
                  "«Ali, Ali'yi. Ali'yi tanıyorum»."],
            repeat=True)
    L.table("Pronomen im Akkusativ: mich, dich …",
            [("", "b"), ("Akkusativ", "tr"), ("Beispiel", "tr"), ("Deutsch", "de")],
            [["ben", "ben[i]", "Beni seviyor musun?", "Liebst du mich?"],
             ["sen", "sen[i]", "Seni seviyorum.", "Ich liebe dich."],
             ["o", "on[u]", "Onu tanımıyorum.", "Ich kenne ihn / sie nicht."],
             ["biz", "biz[i]", "Bizi bekliyorlar.", "Sie warten auf uns."],
             ["siz", "siz[i]", "Sizi anlamıyorum.", "Ich verstehe Sie nicht."],
             ["onlar", "onlar[ı]", "Onları görüyorum.", "Ich sehe sie."]],
            says=["«beni. Beni seviyor musun?»", "«seni. Seni seviyorum».", "«onu. Onu tanımıyorum».",
                  "«bizi. Bizi bekliyorlar».", "«sizi. Sizi anlamıyorum».", "«onları. Onları görüyorum»."],
            note=("Auch «bu, şu, o» haben einen Akkusativ: «bunu, şunu, onu» → «Bunu istiyorum.» = Ich möchte das.",
                  "Auch «bu, şu, o» haben einen Akkusativ: «bunu, şunu, onu». «Bunu istiyorum». Ich möchte das."),
            repeat=True)
    L.explain("Wollen und möchten: istemek", [
        ("t", "«istemek» = wollen, möchten. Beim Bestellen: «… istiyorum» oder höflich «… alabilir miyim?»",
         "«istemek» heißt wollen oder möchten. Beim Bestellen sagt man: «istiyorum», oder höflicher: "
         "«alabilir miyim?»"),
        ("ex", "Bir çay istiyorum.", "Ich möchte einen Tee."),
        ("ex", "Bir su alabilir miyim?", "Kann ich ein Wasser haben?"),
        ("t", "Noch kürzer: einfach das Wort + «lütfen»: «İki ayran lütfen!»",
         "Noch kürzer: einfach das Wort und «lütfen»: «İki ayran lütfen!»"),
        ("t", "Fragen: «Ne istersin?» (du) · «Ne istersiniz?» (Sie) = Was möchtest du / möchten Sie?",
         "Die Frage: «Ne istersin?» Was möchtest du? Oder höflich: «Ne istersiniz?»"),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Im Restaurant")
    L.vocab("Im Restaurant", RESTAURANT)
    L.sentences("Beispielsätze: Essen und Trinken", [
        ("Kahvaltıda ne yiyorsun? – Peynir, zeytin ve ekmek yiyorum.",
         "Was isst du zum Frühstück? – Ich esse Käse, Oliven und Brot."),
        ("Çay mı kahve mi? – Çay lütfen.", "Tee oder Kaffee? – Tee, bitte."),
        ("Et yemiyorum, vejetaryenim.", "Ich esse kein Fleisch, ich bin Vegetarier."),
        ("Bu çorba çok lezzetli!", "Diese Suppe ist sehr lecker!"),
        ("Yemek biraz acı.", "Das Essen ist ein bisschen scharf."),
        ("Pastayı kim yiyor?", "Wer isst den Kuchen?"),
        ("Şekerli mi, şekersiz mi?", "Mit oder ohne Zucker?"),
        ("Afiyet olsun! – Teşekkürler, size de!", "Guten Appetit! – Danke, Ihnen auch!"),
    ])
    L.explain("Mit und ohne: -li und -siz", [
        ("t", "«-li / -lı / -lu / -lü» = mit: «şekerli» = mit Zucker · «sütlü» = mit Milch",
         "«li» heißt mit: «şekerli», mit Zucker. «sütlü», mit Milch."),
        ("t", "«-siz / -sız / -suz / -süz» = ohne: «şekersiz» = ohne Zucker · «sütsüz» = ohne Milch",
         "«siz» heißt ohne: «şekersiz», ohne Zucker. «sütsüz», ohne Milch."),
        ("ex", "Sütlü kahve lütfen.", "Kaffee mit Milch, bitte."),
        ("ex", "Etsiz bir yemek var mı?", "Gibt es ein Gericht ohne Fleisch?"),
    ], status=True)
    L.sec("Dialog", "Dialog: Im Restaurant")
    L.dialog("Dialog: Im Restaurant", {"A": ("Kellner", "🤵", "tr2"), "B": ("Gast", "👱", "tr")}, [
        ("A", "Hoş geldiniz! Buyurun, menü.", "Willkommen! Bitte sehr, die Speisekarte."),
        ("B", "Teşekkürler. Ne önerirsiniz?", "Danke. Was empfehlen Sie?"),
        ("A", "Mercimek çorbamız ve köftemiz çok güzel.", "Unsere Linsensuppe und unsere Köfte sind sehr gut."),
        ("B", "Tamam, bir mercimek çorbası ve bir porsiyon köfte istiyorum.",
         "Gut, ich möchte eine Linsensuppe und eine Portion Köfte."),
        ("A", "Köftenin yanında pilav mı, patates mi?", "Reis oder Kartoffeln zur Köfte?"),
        ("B", "Pilav lütfen. Bir de salata.", "Reis, bitte. Und noch einen Salat."),
        ("A", "Ne içersiniz?", "Was möchten Sie trinken?"),
        ("B", "Bir ayran alabilir miyim?", "Kann ich ein Ayran haben?"),
        ("A", "Tabii. Afiyet olsun!", "Natürlich. Guten Appetit!"),
        ("B", "Her şey çok lezzetliydi. Hesap lütfen.", "Alles war sehr lecker. Die Rechnung, bitte."),
    ])
    L.sec("Übung", "Übungen: Essen & Trinken")
    L.quiz([
        tr("das Frühstück", "kahvaltı"),
        tr("Ich habe Hunger.", "Acıktım."),
        tr("Die Rechnung, bitte.", "Hesap lütfen."),
        tr("Ich möchte einen Tee.", "Bir çay istiyorum."),
        tr("Kaffee mit Milch", "sütlü kahve"),
        tr("Guten Appetit!", "Afiyet olsun!"),
        fill("Kitab___ okuyorum. (das Buch)", "Kitab[ı] okuyorum."),
        fill("Elma___ yiyorum. (den Apfel)", "Elma[yı] yiyorum."),
        fill("___ seviyorum. (ich liebe dich)", "[Seni] seviyorum."),
        fill("___ istiyorum. (ich möchte das)", "[Bunu] istiyorum."),
        de("Et yemiyorum.", "Ich esse kein Fleisch."),
        de("Bu çorba biraz tuzlu.", "Diese Suppe ist ein bisschen salzig."),
        mc("Was sagt man zur Köchin nach dem Essen?", "", ["«Afiyet olsun!»", "«Elinize sağlık!»",
                                                         "«Geçmiş olsun!»"], 1),
        mc("„ohne Zucker“ heißt:", "", ["«şekerli»", "«şekersiz»", "«şekerci»"], 1),
    ])
    L.summary([
        ("t", "«ekmek, peynir, zeytin, yumurta · su, çay, kahve, süt, ayran»",
         "«ekmek, peynir, zeytin, yumurta». «su, çay, kahve, süt, ayran»."),
        ("t", "Bestellen: «Bir çay istiyorum.» · «Bir su alabilir miyim?» · «Hesap lütfen.»",
         "Bestellen: «Bir çay istiyorum». «Bir su alabilir miyim?» «Hesap lütfen»."),
        ("t", "Akkusativ (bestimmt): «çay[ı], ev[i], süt[ü], elma[yı]» · «beni, seni, onu»",
         "Der Akkusativ für bestimmte Objekte: «çayı, evi, sütü, elmayı». Und: «beni, seni, onu»."),
        ("t", "mit «-li»: «şekerli» · ohne «-siz»: «şekersiz»", "Mit: «şekerli». Ohne: «şekersiz»."),
        ("t", "«Afiyet olsun!» · «Elinize sağlık!»", "«Afiyet olsun!» Und: «Elinize sağlık!»"),
    ])
    return L
