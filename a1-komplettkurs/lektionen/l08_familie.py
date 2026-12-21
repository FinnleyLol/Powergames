"""Lektion 8: Familie – Possessivendungen (mein, dein …), Genitiv, kim / kimin."""
from lektionen import de, fill, mc, tr

FAMILY = [
    ("die Familie", "aile", "👨‍👩‍👧‍👦"),
    ("die Mutter", "anne", "👩"),
    ("der Vater", "baba", "👨"),
    ("die Eltern", "anne baba", "👫", "auch: «ebeveyn»"),
    ("das Kind", "çocuk", "🧒", "mein Kind: «çocuğum»"),
    ("der Sohn", "oğul", "👦", "mein Sohn: «oğlum»"),
    ("die Tochter", "kız", "👧", "kız heißt auch: Mädchen"),
    ("das Geschwister", "kardeş", "🧑‍🤝‍🧑"),
    ("der (jüngere) Bruder", "erkek kardeş", "👦", "erkek = männlich"),
    ("die (jüngere) Schwester", "kız kardeş", "👧"),
    ("der ältere Bruder", "ağabey", "🧔", "gesprochen meist: «abi»"),
    ("die ältere Schwester", "abla", "👩"),
    ("der Großvater", "dede", "👴"),
    ("die Großmutter (Mutters Seite)", "anneanne", "👵", "wörtlich: Mutter-Mutter"),
    ("die Großmutter (Vaters Seite)", "babaanne", "👵", "wörtlich: Vater-Mutter"),
    ("der Enkel, die Enkelin", "torun", "👶"),
    ("der Ehepartner", "eş", "💑", "mein Mann / meine Frau: «eşim»"),
    ("die Frau", "kadın", "👩"),
    ("der Mann", "adam", "👨", "männlich: «erkek»"),
    ("das Baby", "bebek", "👶"),
    ("der Mensch", "insan", "🧍"),
    ("der Freund, die Freundin", "arkadaş", "🤝"),
]
RELATIVES = [
    ("der Onkel (Bruder des Vaters)", "amca", "👨"),
    ("der Onkel (Bruder der Mutter)", "dayı", "👨"),
    ("die Tante (Schwester des Vaters)", "hala", "👩"),
    ("die Tante (Schwester der Mutter)", "teyze", "👩", "auch: freundlich für ältere Frauen"),
    ("der Cousin, die Cousine", "kuzen", "🧑"),
    ("der Neffe, die Nichte", "yeğen", "🧒"),
    ("der Verwandte", "akraba", "👪"),
    ("die Schwiegermutter", "kayınvalide", "👵", "auch: «kaynana»"),
    ("der Schwiegervater", "kayınpeder", "👴"),
    ("die Braut, die Schwiegertochter", "gelin", "👰"),
    ("der Bräutigam, der Schwiegersohn", "damat", "🤵"),
    ("der Schwager (Mann der Schwester)", "enişte", "🧔"),
]


def build(K, num):
    L = K.lesson(num, "Aile", "Familie – mein, dein, sein", "👨‍👩‍👧", short="Familie")
    L.title(["Wörter für die ganze Familie",
             "Possessivendungen: mein, dein, sein …",
             "Genitiv: Alis Auto, der Name meiner Mutter",
             "fragen: Wer? Wessen?"])
    L.sec("Wortschatz", "Wortschatz: Familie")
    L.vocab("Die Familie", FAMILY)
    L.explain("Ältere und jüngere Geschwister", [
        ("t", "Türkisch unterscheidet **ältere** und **jüngere** Geschwister:",
         "Türkisch unterscheidet ältere und jüngere Geschwister."),
        ("t", "älterer Bruder = «ağabey» (gesprochen: «abi») · ältere Schwester = «abla»",
         "Den älteren Bruder nennt man «ağabey», gesprochen meistens «abi». Die ältere Schwester heißt «abla»."),
        ("t", "jüngere Geschwister = «kardeş»: «erkek kardeş», «kız kardeş»",
         "Jüngere Geschwister heißen einfach «kardeş»: «erkek kardeş» und «kız kardeş»."),
        "Man ruft ältere Geschwister meistens **nicht beim Namen**, sondern „Abla!“ oder „Abi!“ – auch "
        "Fremde, z. B. eine Verkäuferin.",
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Verwandte")
    L.vocab("Onkel, Tanten und andere Verwandte", RELATIVES)
    L.explain("Mutters Seite – Vaters Seite", [
        ("t", "Vaters Seite: «amca» (Onkel) · «hala» (Tante) · «babaanne» (Oma)",
         "Auf der Seite des Vaters: «amca», der Onkel. «hala», die Tante. «babaanne», die Oma."),
        ("t", "Mutters Seite: «dayı» (Onkel) · «teyze» (Tante) · «anneanne» (Oma)",
         "Auf der Seite der Mutter: «dayı», der Onkel. «teyze», die Tante. «anneanne», die Oma."),
        ("t", "Kinder sagen zu älteren Fremden oft freundlich «amca» oder «teyze».",
         "Kinder sagen zu älteren Fremden oft freundlich «amca» oder «teyze»."),
    ], status=True)
    L.sec("Grammatik", "Grammatik: Possessivendungen")
    L.explain("Mein, dein, sein – als Endung", [
        "„Mein“, „dein“, „sein“ … sind im Türkischen **Endungen** am Nomen.",
        ("big", "ev → ev[im]  ·  anne → anne[m]", "«ev», das Haus. «evim», mein Haus. «anne», die Mutter. "
                                                  "«annem», meine Mutter."),
        ("t", "Nach einem **Konsonanten** kommt ein Vokal dazu (-im, -ın, -um, -üm), nach einem **Vokal** nicht.",
         "Nach einem Konsonanten kommt ein Vokal dazu: «im, ın, um, üm». Nach einem Vokal nicht."),
        "Der Vokal folgt der **großen Vokalharmonie**.",
    ], status=True)
    L.table("Possessivendungen",
            [("", "b"), ("ev", "tr"), ("okul", "tr"), ("anne", "tr"), ("baba", "tr")],
            [["benim", "ev[im]", "okul[um]", "anne[m]", "baba[m]"],
             ["senin", "ev[in]", "okul[un]", "anne[n]", "baba[n]"],
             ["onun", "ev[i]", "okul[u]", "anne[si]", "baba[sı]"],
             ["bizim", "ev[imiz]", "okul[umuz]", "anne[miz]", "baba[mız]"],
             ["sizin", "ev[iniz]", "okul[unuz]", "anne[niz]", "baba[nız]"],
             ["onların", "ev[leri]", "okul[ları]", "anne[leri]", "baba[ları]"]],
            says=["«benim evim, benim okulum, benim annem, benim babam».",
                  "«senin evin, senin okulun, senin annen, senin baban».",
                  "«onun evi, onun okulu, onun annesi, onun babası».",
                  "«bizim evimiz, bizim okulumuz, bizim annemiz, bizim babamız».",
                  "«sizin eviniz, sizin okulunuz, sizin anneniz, sizin babanız».",
                  "«onların evleri, onların okulları, onların anneleri, onların babaları»."],
            sub="ev = Haus · okul = Schule · anne = Mutter · baba = Vater",
            note=("Die Wörter «benim, senin, onun …» kann man **weglassen**: «Annem» reicht.",
                  "Die Wörter «benim, senin, onun» kann man weglassen. «Annem» reicht schon."),
            repeat=True)
    L.explain("Achtung: Konsonanten werden weich", [
        ("t", "Endet ein Wort auf **p, ç, t, k**, wird es vor einem Vokal oft weich:",
         "Endet ein Wort auf p, ç, t oder k, wird es vor einem Vokal oft weich."),
        ("ex", "kitap → kitabım · ağaç → ağacım", "das Buch → mein Buch · der Baum → mein Baum"),
        ("ex", "çocuk → çocuğum · renk → rengim", "das Kind → mein Kind · die Farbe → meine Farbe"),
        ("t", "Bei manchen Wörtern fällt ein Vokal weg: «oğul → oğlum», «isim → ismim»",
         "Bei manchen Wörtern fällt ein Vokal weg: «oğul», «oğlum». «isim», «ismim»."),
        ("ex", "Benim ismim Anna. = Benim adım Anna.", "Mein Name ist Anna."),
    ], status=True)
    L.sec("Grammatik", "Grammatik: Genitiv")
    L.explain("Der Genitiv: Alis Auto", [
        "Für „Alis Auto“ braucht man **zwei** Endungen:",
        ("big", "Ali'[nin] araba[sı]", "«Ali'nin arabası». Alis Auto."),
        ("t", "Der Besitzer bekommt **-in / -ın / -un / -ün** (nach Vokal: **-nin**).",
         "Der Besitzer bekommt die Endung «in», nach einem Vokal «nin»."),
        ("t", "Die Sache bekommt die Endung für „sein / ihr“: **-i / -si**.",
         "Die Sache bekommt die Endung für sein oder ihr: «i» oder «si»."),
        ("ex", "annemin adı", "der Name meiner Mutter"),
        ("ex", "öğretmenin çantası", "die Tasche des Lehrers"),
    ], status=True)
    L.table("Genitiv: wessen?",
            [("Wort", "tr"), ("Genitiv", "tr"), ("Beispiel", "tr"), ("Deutsch", "de")],
            [["Ali", "Ali'[nin]", "Ali'nin kardeşi", "Alis Bruder"],
             ["Murat", "Murat'[ın]", "Murat'ın evi", "Murats Haus"],
             ["anne", "anne[nin]", "annenin adı", "der Name der Mutter"],
             ["kardeş", "kardeş[in]", "kardeşin okulu", "die Schule des Bruders"],
             ["doktor", "doktor[un]", "doktorun odası", "das Zimmer des Arztes"],
             ["müdür", "müdür[ün]", "müdürün arabası", "das Auto des Direktors"]],
            says=["«Ali, Ali'nin, Ali'nin kardeşi».", "«Murat, Murat'ın, Murat'ın evi».",
                  "«anne, annenin, annenin adı».", "«kardeş, kardeşin, kardeşin okulu».",
                  "«doktor, doktorun, doktorun odası».", "«müdür, müdürün, müdürün arabası»."],
            intro="Hier siehst du den Genitiv mit der großen Vokalharmonie.",
            note=("Pronomen im Genitiv: «benim, senin, onun, bizim, sizin, onların» – das kennst du schon!",
                  "Die Pronomen im Genitiv kennst du schon: «benim, senin, onun, bizim, sizin, onların»."))
    L.explain("Wer? Wessen?", [
        ("t", "«kim?» = wer? → «Bu kim?» = Wer ist das?", "«kim» heißt wer. «Bu kim?» Wer ist das?"),
        ("t", "«kimin?» = wessen? → «Bu kimin?» = Wem gehört das?",
         "«kimin» heißt wessen. «Bu kimin?» Wem gehört das?"),
        ("ex", "Bu çanta kimin? – Benim.", "Wem gehört diese Tasche? – Mir."),
        ("ex", "Bu kimin kitabı? – Ayşe'nin.", "Wessen Buch ist das? – Von «Ayşe»."),
        ("ex", "Annenin adı ne? – Annemin adı Fatma.", "Wie heißt deine Mutter? – Meine Mutter heißt Fatma."),
    ], status=True)
    L.sentences("Beispielsätze: Familie", [
        ("Bu benim ailem.", "Das ist meine Familie."),
        ("Annemin adı Ayşe, babamın adı Mehmet.", "Meine Mutter heißt «Ayşe», mein Vater heißt «Mehmet»."),
        ("Ağabeyim doktor, ablam öğretmen.", "Mein älterer Bruder ist Arzt, meine ältere Schwester ist Lehrerin."),
        ("Kız kardeşim on iki yaşında.", "Meine kleine Schwester ist zwölf Jahre alt."),
        ("Dedem ve babaannem İzmir'de yaşıyor.", "Mein Opa und meine Oma wohnen in Izmir."),
        ("Eşim Türk, ben Alman'ım.", "Mein Mann ist Türke, ich bin Deutsche."),
        ("Oğlumuz Berlin'de okuyor.", "Unser Sohn studiert in Berlin."),
        ("Arkadaşının adı ne?", "Wie heißt dein Freund?"),
    ])
    L.sec("Dialog", "Dialog: Familienfotos")
    L.dialog("Dialog: Familienfotos", {"A": ("Deniz", "🧑", "tr2"), "B": ("Lukas", "👱", "tr")}, [
        ("A", "Bu fotoğraf çok güzel! Bunlar kim?", "Das Foto ist sehr schön! Wer ist das?"),
        ("B", "Bunlar benim ailem. Bu annem, bu da babam.", "Das ist meine Familie. Das ist meine Mutter, "
                                                            "und das ist mein Vater."),
        ("A", "Annen çok genç! Kaç yaşında?", "Deine Mutter ist sehr jung! Wie alt ist sie?"),
        ("B", "Elli iki yaşında. Babam elli beş yaşında.", "Sie ist zweiundfünfzig. Mein Vater ist fünfundfünfzig."),
        ("A", "Peki, bu küçük çocuk kim?", "Und wer ist das kleine Kind?"),
        ("B", "O benim yeğenim, ablamın oğlu. Adı Leon.", "Das ist mein Neffe, der Sohn meiner älteren "
                                                          "Schwester. Er heißt Leon."),
        ("A", "Çok tatlı! Ablan nerede yaşıyor?", "Wie süß! Wo wohnt deine Schwester?"),
        ("B", "Münih'te. Eşi de Münihli.", "In München. Ihr Mann kommt auch aus München."),
        ("A", "Bu yaşlı adam kim? Deden mi?", "Wer ist der alte Mann? Dein Opa?"),
        ("B", "Evet, annemin babası. Çok iyi bir insan.", "Ja, der Vater meiner Mutter. Ein sehr guter Mensch."),
    ])
    L.sec("Übung", "Übungen: Familie")
    L.quiz([
        fill("Benim anne___ (meine Mutter)", "Benim anne[m]"),
        fill("Senin ev___ (dein Haus)", "Senin ev[in]"),
        fill("Onun baba___ (sein Vater)", "Onun baba[sı]"),
        fill("Bizim okul___ (unsere Schule)", "Bizim okul[umuz]"),
        fill("Ali'___ arabası (Alis Auto)", "Ali'[nin] arabası"),
        fill("Benim çocu___ (mein Kind)", "Benim çocu[ğum]", explain="k wird zu ğ"),
        tr("meine ältere Schwester", "ablam"),
        tr("Wie heißt deine Mutter?", "Annenin adı ne?"),
        tr("Das ist mein Vater.", "Bu benim babam."),
        de("teyze", "die Tante – Schwester der Mutter"),
        de("Kardeşim öğrenci.", "Mein Bruder (oder: meine Schwester) ist Student."),
        mc("Wie heißt „der Bruder des Vaters“?", "", ["«dayı»", "«amca»", "«enişte»"], 1),
        mc("Wie fragt man „Wessen …?“", "", ["«kim?»", "«kimin?»", "«ne?»"], 1),
    ])
    L.summary([
        ("t", "Familie: «anne, baba, kardeş, abla, ağabey, dede, babaanne, anneanne»",
         "Die Familie: «anne, baba, kardeş, abla, ağabey, dede, babaanne, anneanne»."),
        ("t", "Possessiv: «ev[im], ev[in], ev[i], ev[imiz], ev[iniz], ev[leri]»",
         "Possessivendungen: «evim, evin, evi, evimiz, eviniz, evleri»."),
        ("t", "nach Vokal: «anne[m], anne[n], anne[si]» · weich: «kitap → kitabım»",
         "Nach einem Vokal: «annem, annen, annesi». Und weich: «kitap» wird «kitabım»."),
        ("t", "Genitiv: «Ali'[nin] araba[sı]» = Alis Auto", "Genitiv: «Ali'nin arabası». Alis Auto."),
        ("t", "«kim?» wer? · «kimin?» wessen?", "«kim», wer. «kimin», wessen."),
    ])
    return L
