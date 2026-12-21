"""Lektion 2: Vokalharmonie und Lautregeln."""
from lektionen import fill


def build(K, num):
    L = K.lesson(num, "Ünlü uyumu", "Vokalharmonie & Lautregeln", "🎵", short="Vokalharmonie")
    L.title(["die kleine Vokalharmonie: e oder a",
             "die große Vokalharmonie: i, ı, u oder ü",
             "harte und weiche Konsonanten, Bindebuchstaben"])
    L.sec("Grammatik", "Kleine und große Vokalharmonie")
    L.explain("Was ist Vokalharmonie?", [
        "Türkische Endungen passen sich dem **letzten Vokal** des Wortes an. Das klingt harmonisch – "
        "daher der Name.",
        "Es gibt zwei Arten: die **kleine** Vokalharmonie mit zwei Möglichkeiten und die **große** "
        "Vokalharmonie mit vier Möglichkeiten.",
        ("rule", "Merke: Schau immer auf den **letzten Vokal** des Wortes!"),
    ])
    L.table("Kleine Vokalharmonie: e oder a",
            [("letzter Vokal", "tr"), ("Endung", "tr"), ("Beispiel: Mehrzahl", "tr")],
            [["e · i · ö · ü", "-[e]", "ev → ev[ler]  ·  göz → göz[ler]"],
             ["a · ı · o · u", "-[a]", "kitap → kitap[lar]  ·  okul → okul[lar]"]],
            says=["Nach «e», «i», «ö» und «ü» kommt «e»: «evler», «gözler».",
                  "Nach «a», «ı», «o» und «u» kommt «a»: «kitaplar», «okullar»."],
            intro="Die kleine Vokalharmonie: Die Endung hat entweder «e» oder «a».",
            note="Die Mehrzahl-Endung heißt also **-ler** oder **-lar**.")
    L.table("Mehrzahl: -ler oder -lar",
            [("Einzahl", "tr"), ("Mehrzahl", "tr"), ("Deutsch", "de")],
            [["ev", "ev[ler]", "die Häuser"], ["kedi", "kedi[ler]", "die Katzen"],
             ["göz", "göz[ler]", "die Augen"], ["gül", "gül[ler]", "die Rosen"],
             ["araba", "araba[lar]", "die Autos"], ["kız", "kız[lar]", "die Mädchen"],
             ["okul", "okul[lar]", "die Schulen"], ["kuş", "kuş[lar]", "die Vögel"]],
            says=["«ev», «evler».", "«kedi», «kediler».", "«göz», «gözler».", "«gül», «güller».",
                  "«araba», «arabalar».", "«kız», «kızlar».", "«okul», «okullar».", "«kuş», «kuşlar»."],
            repeat=True)
    L.table("Große Vokalharmonie: i, ı, u oder ü",
            [("letzter Vokal", "tr"), ("Endung", "tr"), ("Beispiel: Frage mit mi", "tr")],
            [["e · i", "[i]", "ev [mi]?  ·  kedi [mi]?"],
             ["a · ı", "[ı]", "araba [mı]?  ·  kız [mı]?"],
             ["o · u", "[u]", "okul [mu]?  ·  su [mu]?"],
             ["ö · ü", "[ü]", "göz [mü]?  ·  gül [mü]?"]],
            says=["Nach «e» und «i» kommt «i»: «ev mi?», «kedi mi?»",
                  "Nach «a» und «ı» kommt «ı»: «araba mı?», «kız mı?»",
                  "Nach «o» und «u» kommt «u»: «okul mu?», «su mu?»",
                  "Nach «ö» und «ü» kommt «ü»: «göz mü?», «gül mü?»"],
            intro="Die große Vokalharmonie hat vier Möglichkeiten: «i», «ı», «u» oder «ü». "
                  "Ein gutes Beispiel ist das Fragewort «mi».",
            note=("Hell bleibt hell, dunkel bleibt dunkel – und gerundet bleibt gerundet.",
                  "Die Regel: Hell bleibt hell, dunkel bleibt dunkel, und gerundet bleibt gerundet."),
            repeat=True)
    L.explain("Die beiden Regeln auf einen Blick", [
        ("big", "**kleine:**  e, i, ö, ü → [e]   ·   a, ı, o, u → [a]",
         "Kleine Vokalharmonie: nach «e», «i», «ö», «ü» kommt «e». Nach «a», «ı», «o», «u» kommt «a»."),
        ("big", "**große:**  e, i → [i]  ·  a, ı → [ı]  ·  o, u → [u]  ·  ö, ü → [ü]",
         "Große Vokalharmonie: «e» und «i» ergeben «i». «a» und «ı» ergeben «ı». «o» und «u» ergeben «u». "
         "«ö» und «ü» ergeben «ü»."),
        ("rule", "In diesem Kurs ist die veränderliche Endung immer **farbig** markiert – so siehst du die "
                 "Harmonie sofort."),
    ])
    L.sec("Grammatik", "Konsonanten und Bindebuchstaben")
    L.explain("Harte Konsonanten: d wird zu t", [
        "Die harten (stimmlosen) Konsonanten sind: **f, s, t, k, ç, ş, h, p**.",
        ("rule", "Eselsbrücke: «FıSTıKÇı ŞaHaP» – Schahap, der Pistazienverkäufer.",
         "Eine Eselsbrücke: «Fıstıkçı Şahap». Schahap, der Pistazienverkäufer."),
        "Nach diesen Buchstaben wird das **d** einer Endung zu **t** und **c** zu **ç**:",
        ("ex", "ev[de]  –  kitap[ta]", "im Haus  –  im Buch"),
        ("ex", "Alman[ca]  –  Türk[çe]", "Deutsch  –  Türkisch"),
    ], status=True)
    L.explain("Weiche Konsonanten: k wird zu ğ", [
        "Endet ein Wort auf **p, ç, t, k** und kommt eine Endung mit Vokal dazu, wird der Konsonant oft weich:",
        ("big", "p → b   ·   ç → c   ·   t → d   ·   k → ğ",
         "p wird zu b, «ç» wird zu «c», t wird zu d, und k wird zu weichem g."),
        ("ex", "kitap → kita[b]ım", "das Buch → mein Buch"),
        ("ex", "çocuk → çocu[ğ]um", "das Kind → mein Kind"),
        ("ex", "ağaç → ağa[c]ı", "der Baum → sein Baum"),
        ("rule", "Kurze Wörter mit nur einer Silbe bleiben meist hart: «top» → «topu», «saç» → «saçım».",
         "Kurze Wörter mit nur einer Silbe bleiben meist hart: «topu», «saçım»."),
    ], status=True)
    L.explain("Bindebuchstaben: y, n, s", [
        "Zwei Vokale treffen nicht gern aufeinander. Dann kommt ein **Bindebuchstabe** dazwischen:",
        ("ex", "Ben öğrenci[y]im.", "Ich bin Schüler."),
        ("ex", "araba[s]ı", "sein Auto"),
        ("ex", "araba[n]ın", "des Autos"),
        ("rule", "Du musst das jetzt nicht auswendig lernen – in jeder Lektion üben wir die Regeln an echten "
                 "Beispielen."),
    ], status=True)
    L.sec("Übung", "Übungen: Vokalharmonie")
    L.quiz([
        fill("masa___ (die Tische)", "masa[lar]", explain="letzter Vokal a → -lar", instr="Mehrzahl: -ler oder -lar?"),
        fill("çiçek___ (die Blumen)", "çiçek[ler]", explain="letzter Vokal e → -ler", instr="Mehrzahl: -ler oder -lar?"),
        fill("çocuk___ (die Kinder)", "çocuk[lar]", explain="letzter Vokal u → -lar", instr="Mehrzahl: -ler oder -lar?"),
        fill("öğretmen___ (die Lehrer)", "öğretmen[ler]", explain="letzter Vokal e → -ler",
             instr="Mehrzahl: -ler oder -lar?"),
        fill("köprü___ (die Brücken)", "köprü[ler]", explain="letzter Vokal ü → -ler",
             instr="Mehrzahl: -ler oder -lar?"),
        fill("Bu kitap ___? (Ist das ein Buch?)", "Bu kitap [mı]?", explain="letzter Vokal a → mı",
             instr="Frage: mi, mı, mu oder mü?"),
        fill("Bu otobüs ___? (Ist das ein Bus?)", "Bu otobüs [mü]?", explain="letzter Vokal ü → mü",
             instr="Frage: mi, mı, mu oder mü?"),
        fill("O doktor ___? (Ist er Arzt?)", "O doktor [mu]?", explain="letzter Vokal o → mu",
             instr="Frage: mi, mı, mu oder mü?"),
        fill("Bu ev ___? (Ist das ein Haus?)", "Bu ev [mi]?", explain="letzter Vokal e → mi",
             instr="Frage: mi, mı, mu oder mü?"),
        fill("Bu çay ___? (Ist das Tee?)", "Bu çay [mı]?", explain="letzter Vokal a → mı",
             instr="Frage: mi, mı, mu oder mü?"),
    ])
    L.summary([
        "Endungen richten sich nach dem **letzten Vokal** des Wortes.",
        ("t", "Kleine Vokalharmonie: **e / a** – z. B. «-ler / -lar».",
         "Kleine Vokalharmonie: e oder a, zum Beispiel «ler» oder «lar»."),
        ("t", "Große Vokalharmonie: **i / ı / u / ü** – z. B. «mi / mı / mu / mü».",
         "Große Vokalharmonie: «i», «ı», «u» oder «ü», zum Beispiel «mi», «mı», «mu», «mü»."),
        "Nach **f, s, t, k, ç, ş, h, p** wird d zu t: «kitapta».",
        ("t", "p, ç, t, k werden vor Vokal weich: «kitabım», «çocuğum».",
         "p, «ç», t und k werden vor einem Vokal weich: «kitabım», «çocuğum»."),
    ])
    return L
