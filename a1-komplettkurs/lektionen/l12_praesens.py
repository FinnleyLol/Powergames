"""Lektion 12: Verben und Präsens (-iyor) – Bejahung, Verneinung, Frage."""
from lektionen import de, fill, mc, tr

VERBS = [
    ("kommen", "gelmek", "🚶"), ("gehen, fahren", "gitmek", "🚶", "er geht: «gidiyor» (t → d)"),
    ("machen, tun", "yapmak", "🛠"), ("essen", "yemek", "🍽", "er isst: «yiyor» · «yemek» = auch: das Essen"),
    ("trinken", "içmek", "🥤"), ("schlafen", "uyumak", "😴"), ("aufstehen", "kalkmak", "🛏"),
    ("aufwachen", "uyanmak", "⏰"), ("lesen, studieren", "okumak", "📖"), ("schreiben", "yazmak", "✍"),
    ("sprechen", "konuşmak", "🗣"), ("hören, zuhören", "dinlemek", "🎧"), ("sehen", "görmek", "👀"),
    ("schauen", "bakmak", "👁"), ("ansehen, fernsehen", "izlemek", "📺"), ("wissen, kennen", "bilmek", "🧠"),
    ("verstehen", "anlamak", "💡"), ("lieben, mögen", "sevmek", "❤"), ("wollen", "istemek", "🙏"),
    ("arbeiten, lernen", "çalışmak", "💼", "auch: für die Schule lernen"), ("lernen", "öğrenmek", "📚"),
    ("lehren, unterrichten", "öğretmek", "🧑‍🏫"), ("sitzen, wohnen", "oturmak", "🪑"),
    ("leben, wohnen", "yaşamak", "🏡"), ("warten", "beklemek", "⏳"), ("fragen", "sormak", "❓"),
    ("antworten", "cevap vermek", "💬"), ("geben", "vermek", "🎁"), ("nehmen, kaufen", "almak", "🛍"),
    ("verkaufen", "satmak", "🏷"), ("bezahlen", "ödemek", "💶"), ("öffnen", "açmak", "🔓"),
    ("schließen, ausschalten", "kapatmak", "🔒"), ("beginnen, anfangen", "başlamak", "▶"),
    ("beenden", "bitirmek", "🏁"), ("einsteigen", "binmek", "🚌"), ("aussteigen", "inmek", "🚏"),
    ("zu Fuß gehen", "yürümek", "🚶"), ("rennen, laufen", "koşmak", "🏃"), ("spielen", "oynamak", "⚽"),
    ("schwimmen", "yüzmek", "🏊"), ("kochen", "pişirmek", "🍳", "auch: «yemek yapmak»"),
    ("putzen", "temizlemek", "🧹"), ("waschen", "yıkamak", "🧼"), ("anziehen", "giymek", "👕"),
    ("denken", "düşünmek", "🤔"), ("sagen", "söylemek", "🗨"), ("anrufen, suchen", "aramak", "📞"),
    ("finden", "bulmak", "🔍"), ("benutzen", "kullanmak", "🔧"), ("bringen", "getirmek", "📦"),
    ("schicken", "göndermek", "📨"), ("gefallen", "beğenmek", "👍"), ("vergessen", "unutmak", "🤦"),
    ("sich erinnern", "hatırlamak", "💭"), ("lachen", "gülmek", "😂"), ("weinen", "ağlamak", "😢"),
    ("helfen", "yardım etmek", "🤝", "er hilft: «yardım ediyor» (t → d)"), ("tanzen", "dans etmek", "💃"),
    ("reisen", "seyahat etmek", "✈"),
]


def build(K, num):
    L = K.lesson(num, "Şimdiki zaman", "Verben & Präsens: -iyor", "🏃", short="Präsens -iyor")
    L.title(["der Infinitiv: -mek / -mak",
             "60 wichtige Verben",
             "das Präsens: «geliyorum» = ich komme",
             "Verneinung und Frage"])
    L.sec("Grammatik", "Grammatik: der Infinitiv")
    L.explain("Der Infinitiv: -mek / -mak", [
        ("t", "Alle Verben enden im Infinitiv auf **-mek** oder **-mak**:", "Alle Verben enden im Infinitiv auf "
                                                                            "«mek» oder «mak»."),
        ("big", "gel[mek] = kommen  ·  yap[mak] = machen", "«gelmek», kommen. «yapmak», machen."),
        ("t", "Ohne -mek / -mak bleibt der **Stamm**: «gel-», «yap-». Der Stamm ist auch die Befehlsform: "
              "«Gel!» = Komm!",
         "Ohne «mek» oder «mak» bleibt der Stamm: «gel», «yap». Der Stamm ist auch die Befehlsform: «Gel!» Komm!"),
        ("t", "Viele Verben sind **Nomen + etmek / yapmak**: «yardım etmek» (helfen), «spor yapmak» (Sport machen)",
         "Viele Verben bestehen aus einem Nomen und «etmek» oder «yapmak»: «yardım etmek», helfen. "
         "«spor yapmak», Sport machen."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: 60 wichtige Verben")
    L.vocab("Wichtige Verben", VERBS, per_page=8)
    L.sec("Grammatik", "Grammatik: das Präsens -iyor")
    L.explain("Das Präsens: -iyor", [
        ("t", "Das Präsens zeigt, was **jetzt** passiert – und oft auch, was man **regelmäßig** tut.",
         "Das Präsens zeigt, was jetzt passiert, und oft auch, was man regelmäßig tut."),
        ("big", "Stamm + [iyor] + Personalendung", "Stamm, plus «iyor», plus Personalendung."),
        ("ex", "gel + iyor + um → geliyorum", "ich komme / ich komme gerade"),
        ("t", "Das **i** folgt der großen Vokalharmonie: «-iyor, -ıyor, -uyor, -üyor». Das **o** in -yor "
              "ändert sich **nie**.",
         "Das i folgt der großen Vokalharmonie: «iyor, ıyor, uyor, üyor». Das o in «yor» ändert sich nie."),
    ], status=True)
    L.table("Präsens: ich komme, ich mache …",
            [("", "b"), ("gel-", "tr"), ("yap-", "tr"), ("otur-", "tr"), ("gör-", "tr")],
            [["ben", "gel[iyorum]", "yap[ıyorum]", "otur[uyorum]", "gör[üyorum]"],
             ["sen", "gel[iyorsun]", "yap[ıyorsun]", "otur[uyorsun]", "gör[üyorsun]"],
             ["o", "gel[iyor]", "yap[ıyor]", "otur[uyor]", "gör[üyor]"],
             ["biz", "gel[iyoruz]", "yap[ıyoruz]", "otur[uyoruz]", "gör[üyoruz]"],
             ["siz", "gel[iyorsunuz]", "yap[ıyorsunuz]", "otur[uyorsunuz]", "gör[üyorsunuz]"],
             ["onlar", "gel[iyorlar]", "yap[ıyorlar]", "otur[uyorlar]", "gör[üyorlar]"]],
            says=["«geliyorum, yapıyorum, oturuyorum, görüyorum».",
                  "«geliyorsun, yapıyorsun, oturuyorsun, görüyorsun».",
                  "«geliyor, yapıyor, oturuyor, görüyor».",
                  "«geliyoruz, yapıyoruz, oturuyoruz, görüyoruz».",
                  "«geliyorsunuz, yapıyorsunuz, oturuyorsunuz, görüyorsunuz».",
                  "«geliyorlar, yapıyorlar, oturuyorlar, görüyorlar»."],
            sub="gelmek = kommen · yapmak = machen · oturmak = sitzen · görmek = sehen",
            repeat=True)
    L.explain("Stamm endet auf einen Vokal", [
        ("t", "Endet der Stamm auf **e** oder **a**, fällt dieser Vokal weg:", "Endet der Stamm auf e oder a, "
                                                                               "fällt dieser Vokal weg."),
        ("ex", "başla- → başlıyorum · bekle- → bekliyorum", "ich beginne · ich warte"),
        ("ex", "anla- → anlıyorum · söyle- → söylüyorum", "ich verstehe · ich sage"),
        ("t", "Endet der Stamm auf **i, ı, u, ü**, kommt nur **-yor** dazu: «oku- → okuyorum»",
         "Endet der Stamm auf i, ı, u oder ü, kommt nur «yor» dazu: «okuyorum», ich lese."),
        ("t", "Besonders: «gitmek → gidiyorum» · «etmek → ediyorum» · «yemek → yiyorum» · «demek → diyorum»",
         "Besonders sind: «gidiyorum», ich gehe. «ediyorum». «yiyorum», ich esse. «diyorum», ich sage."),
    ], status=True)
    L.table("Wichtige Verben im Präsens",
            [("Infinitiv", "tr"), ("ich …", "tr"), ("er / sie …", "tr"), ("Deutsch", "de")],
            [["gitmek", "gid[iyorum]", "gid[iyor]", "gehen"], ["yemek", "y[iyorum]", "y[iyor]", "essen"],
             ["içmek", "iç[iyorum]", "iç[iyor]", "trinken"], ["okumak", "oku[yorum]", "oku[yor]", "lesen"],
             ["beklemek", "bekl[iyorum]", "bekl[iyor]", "warten"],
             ["konuşmak", "konuş[uyorum]", "konuş[uyor]", "sprechen"],
             ["yardım etmek", "yardım ed[iyorum]", "yardım ed[iyor]", "helfen"]],
            says=["«gitmek: gidiyorum, gidiyor».", "«yemek: yiyorum, yiyor».", "«içmek: içiyorum, içiyor».",
                  "«okumak: okuyorum, okuyor».", "«beklemek: bekliyorum, bekliyor».",
                  "«konuşmak: konuşuyorum, konuşuyor».", "«yardım etmek: yardım ediyorum, yardım ediyor»."],
            repeat=True)
    L.sentences("Beispielsätze: Präsens", [
        ("Ne yapıyorsun? – Kitap okuyorum.", "Was machst du? – Ich lese ein Buch."),
        ("Türkçe öğreniyorum.", "Ich lerne Türkisch."),
        ("Nerede çalışıyorsun? – Bir bankada çalışıyorum.", "Wo arbeitest du? – Ich arbeite bei einer Bank."),
        ("Annem mutfakta yemek pişiriyor.", "Meine Mutter kocht in der Küche."),
        ("Çocuklar parkta oynuyor.", "Die Kinder spielen im Park."),
        ("Her sabah kahve içiyorum.", "Ich trinke jeden Morgen Kaffee."),
        ("Seni seviyorum.", "Ich liebe dich."),
        ("Yarın Ankara'ya gidiyoruz.", "Morgen fahren wir nach Ankara."),
    ])
    L.explain("Gut zu wissen: Präsens für die Zukunft", [
        ("t", "Mit einer Zeitangabe kann -iyor auch die **nahe Zukunft** ausdrücken – wie im Deutschen:",
         "Mit einer Zeitangabe kann «iyor» auch die nahe Zukunft ausdrücken, genau wie im Deutschen."),
        ("ex", "Yarın geliyorum.", "Ich komme morgen."),
        ("t", "Bei „er / sie“ in der Mehrzahl lässt man **-ler** oft weg: «Çocuklar oynuyor.»",
         "Bei sie in der Mehrzahl lässt man «ler» oft weg: «Çocuklar oynuyor»."),
    ])
    L.sec("Grammatik", "Grammatik: Verneinung")
    L.explain("Verneinung: -mi- / -mı- / -mu- / -mü-", [
        ("t", "Die Verneinung kommt **direkt nach dem Stamm**: Stamm + **m + i** + yor",
         "Die Verneinung kommt direkt nach dem Stamm: Stamm, plus m und i, plus «yor»."),
        ("big", "gel[m]iyorum = ich komme nicht", "«gelmiyorum». Ich komme nicht."),
        ("ex", "Anlamıyorum.", "Ich verstehe nicht."),
        ("ex", "Bilmiyorum.", "Ich weiß es nicht."),
    ], status=True)
    L.table("Verneinung im Präsens",
            [("", "b"), ("gel-", "tr"), ("yap-", "tr"), ("otur-", "tr"), ("gör-", "tr")],
            [["ben", "gel[miyorum]", "yap[mıyorum]", "otur[muyorum]", "gör[müyorum]"],
             ["sen", "gel[miyorsun]", "yap[mıyorsun]", "otur[muyorsun]", "gör[müyorsun]"],
             ["o", "gel[miyor]", "yap[mıyor]", "otur[muyor]", "gör[müyor]"],
             ["biz", "gel[miyoruz]", "yap[mıyoruz]", "otur[muyoruz]", "gör[müyoruz]"],
             ["siz", "gel[miyorsunuz]", "yap[mıyorsunuz]", "otur[muyorsunuz]", "gör[müyorsunuz]"],
             ["onlar", "gel[miyorlar]", "yap[mıyorlar]", "otur[muyorlar]", "gör[müyorlar]"]],
            says=["«gelmiyorum, yapmıyorum, oturmuyorum, görmüyorum».",
                  "«gelmiyorsun, yapmıyorsun, oturmuyorsun, görmüyorsun».",
                  "«gelmiyor, yapmıyor, oturmuyor, görmüyor».",
                  "«gelmiyoruz, yapmıyoruz, oturmuyoruz, görmüyoruz».",
                  "«gelmiyorsunuz, yapmıyorsunuz, oturmuyorsunuz, görmüyorsunuz».",
                  "«gelmiyorlar, yapmıyorlar, oturmuyorlar, görmüyorlar»."],
            repeat=True)
    L.sec("Grammatik", "Grammatik: Fragen im Präsens")
    L.explain("Fragen im Präsens", [
        ("t", "Die Frage: «mu» + Personalendung, **getrennt** geschrieben:", "Die Frage bildet man mit «mu» "
                                                                             "und der Personalendung, getrennt "
                                                                             "geschrieben."),
        ("big", "Geliyor [musun]? = Kommst du?", "«Geliyor musun?» Kommst du?"),
        ("t", "Nach -yor heißt es **immer mu** (wegen dem o): «muyum, musun, mu, muyuz, musunuz»",
         "Nach «yor» heißt es immer «mu», wegen dem o: «muyum, musun, mu, muyuz, musunuz»."),
        ("t", "Nur bei „sie“ (Mehrzahl): «Geliyorlar mı?»", "Nur bei sie in der Mehrzahl: «Geliyorlar mı?»"),
    ], status=True)
    L.table("Fragen im Präsens",
            [("", "b"), ("Frage", "tr"), ("verneinte Frage", "tr"), ("Deutsch", "de")],
            [["ben", "geliyor [muyum]?", "gelmiyor [muyum]?", "komme ich?"],
             ["sen", "geliyor [musun]?", "gelmiyor [musun]?", "kommst du?"],
             ["o", "geliyor [mu]?", "gelmiyor [mu]?", "kommt er / sie?"],
             ["biz", "geliyor [muyuz]?", "gelmiyor [muyuz]?", "kommen wir?"],
             ["siz", "geliyor [musunuz]?", "gelmiyor [musunuz]?", "kommt ihr? / kommen Sie?"],
             ["onlar", "geliyorlar [mı]?", "gelmiyorlar [mı]?", "kommen sie?"]],
            says=["«geliyor muyum? gelmiyor muyum?»", "«geliyor musun? gelmiyor musun?»",
                  "«geliyor mu? gelmiyor mu?»", "«geliyor muyuz? gelmiyor muyuz?»",
                  "«geliyor musunuz? gelmiyor musunuz?»", "«geliyorlar mı? gelmiyorlar mı?»"],
            repeat=True)
    L.sentences("Beispielsätze: Verneinung und Frage", [
        ("Türkçe konuşuyor musun? – Evet, biraz konuşuyorum.", "Sprichst du Türkisch? – Ja, ein bisschen."),
        ("Anlıyor musunuz? – Hayır, anlamıyorum.", "Verstehen Sie? – Nein, ich verstehe nicht."),
        ("Ali bugün okula gelmiyor.", "Ali kommt heute nicht in die Schule."),
        ("Sigara içiyor musun? – Hayır, içmiyorum.", "Rauchst du? – Nein."),
        ("Neden gelmiyorsun?", "Warum kommst du nicht?"),
        ("Beni dinlemiyorsun!", "Du hörst mir nicht zu!"),
    ])
    L.sec("Dialog", "Dialog: Am Telefon")
    L.dialog("Dialog: Was machst du gerade?", {"A": ("Mert", "🧑", "tr2"), "B": ("Jan", "👱", "tr")}, [
        ("A", "Alo Jan, merhaba! Ne yapıyorsun?", "Hallo Jan! Was machst du gerade?"),
        ("B", "Merhaba Mert! Evdeyim, Türkçe çalışıyorum.", "Hallo Mert! Ich bin zu Hause und lerne Türkisch."),
        ("A", "Aferin! Zor mu?", "Bravo! Ist es schwer?"),
        ("B", "Biraz zor ama çok seviyorum. Sen ne yapıyorsun?",
         "Ein bisschen schwer, aber ich mag es sehr. Was machst du?"),
        ("A", "Ben kafedeyim, arkadaşlarımı bekliyorum. Sen de geliyor musun?",
         "Ich bin im Café und warte auf meine Freunde. Kommst du auch?"),
        ("B", "Şimdi gelmiyorum, ödevim var. Ama saat altıda geliyorum.",
         "Jetzt komme ich nicht, ich habe Hausaufgaben. Aber um sechs komme ich."),
        ("A", "Tamam, seni bekliyoruz!", "Okay, wir warten auf dich!"),
        ("B", "Görüşürüz!", "Bis dann!"),
    ])
    L.sec("Übung", "Übungen: Präsens")
    L.quiz([
        fill("Ben her gün çay iç___. (ich trinke)", "Ben her gün çay iç[iyorum]."),
        fill("Sen ne yap___? (du machst)", "Sen ne yap[ıyorsun]?"),
        fill("Biz Türkçe öğren___. (wir lernen)", "Biz Türkçe öğren[iyoruz]."),
        fill("O kitap oku___. (er liest)", "O kitap oku[yor]."),
        fill("Ben anla___. (ich verstehe nicht)", "Ben anla[mıyorum]."),
        tr("Ich gehe nach Hause.", "Eve gidiyorum."),
        tr("Was machst du?", "Ne yapıyorsun?"),
        tr("Ich weiß es nicht.", "Bilmiyorum."),
        tr("Sprechen Sie Deutsch?", "Almanca konuşuyor musunuz?"),
        tr("Wir warten.", "Bekliyoruz."),
        de("Çocuklar bahçede oynuyor.", "Die Kinder spielen im Garten."),
        de("Neden gelmiyorsun?", "Warum kommst du nicht?"),
        mc("„er isst“ heißt:", "", ["«yemiyor»", "«yiyor»", "«yeyor»"], 1),
        mc("Welche Frage ist richtig?", "", ["«Geliyor misin?»", "«Geliyor musun?»", "«Gelmiyorsun mu?»"], 1,
           explain="nach -yor immer «mu»"),
    ])
    L.summary([
        ("t", "Infinitiv: «gel[mek]», «yap[mak]» → Stamm: «gel-», «yap-»",
         "Der Infinitiv: «gelmek», «yapmak». Der Stamm: «gel», «yap»."),
        ("t", "Präsens: «gel[iyorum], yap[ıyorsun], otur[uyor], gör[üyoruz]»",
         "Das Präsens: «geliyorum, yapıyorsun, oturuyor, görüyoruz»."),
        ("t", "Verneinung: «gel[mi]yorum» · Frage: «geliyor [musun]?»",
         "Verneinung: «gelmiyorum». Frage: «geliyor musun?»"),
        ("t", "Besonders: «gidiyorum, ediyorum, yiyorum, diyorum, başlıyorum, bekliyorum»",
         "Besonders: «gidiyorum, ediyorum, yiyorum, diyorum, başlıyorum, bekliyorum»."),
    ])
    return L
