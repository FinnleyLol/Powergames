"""Lektion 20: Zukunft (-ecek), wollen (-mek istiyorum), können (-ebilir / -emez)."""
from lektionen import de, fill, mc, tr

FUTURE_TIME = [
    ("morgen früh", "yarın sabah", "🌅"), ("morgen Abend", "yarın akşam", "🌆"),
    ("nächste Woche", "gelecek hafta", "⏭", "auch: «haftaya»"), ("nächsten Monat", "gelecek ay", "🗓"),
    ("nächstes Jahr", "gelecek yıl", "📆", "auch: «seneye»"), ("in zwei Tagen", "iki gün sonra", "⏩"),
    ("bald", "yakında", "🔜"), ("später", "daha sonra", "⏳"), ("eines Tages", "bir gün", "🌈"),
    ("vielleicht", "belki", "🤷"), ("sicher", "kesinlikle", "💯"), ("der Plan", "plan", "📝"),
]


def build(K, num):
    L = K.lesson(num, "Gelecek zaman", "Zukunft, wollen & können", "🚀", short="Zukunft & Pläne")
    L.title(["die Zukunft: «geleceğim» = ich werde kommen",
             "wollen: «gitmek istiyorum»",
             "können: «yapabilirim» – «yapamam»",
             "höflich fragen: «… -ebilir miyim?»"])
    L.sec("Grammatik", "Grammatik: die Zukunft -ecek")
    L.explain("Die Zukunft: -ecek / -acak", [
        ("t", "Stamm + **-ecek / -acak** + Personalendung = „ich werde …“",
         "Stamm, plus «ecek» oder «acak», plus Personalendung. Das heißt: ich werde."),
        ("big", "gel[eceğim] = ich werde kommen", "«geleceğim». Ich werde kommen."),
        ("t", "Kleine Vokalharmonie: **e, i, ö, ü → -ecek** · **a, ı, o, u → -acak**",
         "Kleine Vokalharmonie: nach e, i, ö, ü «ecek», nach a, ı, o, u «acak»."),
        ("t", "Vor Vokal wird k zu **ğ**: «-eceğim», «-eceğiz»", "Vor einem Vokal wird das k zu ğ: «eceğim», "
                                                                 "«eceğiz»."),
        ("t", "Nach Vokal kommt ein **y**: «oku[yacağım]», «bekle[yeceğim]»",
         "Nach einem Vokal kommt ein y dazu: «okuyacağım», «bekleyeceğim»."),
    ], status=True)
    L.table("Zukunft: ich werde kommen …",
            [("", "b"), ("gel-", "tr"), ("yap-", "tr"), ("oku-", "tr"), ("Deutsch", "de")],
            [["ben", "gel[eceğim]", "yap[acağım]", "oku[yacağım]", "ich werde …"],
             ["sen", "gel[eceksin]", "yap[acaksın]", "oku[yacaksın]", "du wirst …"],
             ["o", "gel[ecek]", "yap[acak]", "oku[yacak]", "er / sie wird …"],
             ["biz", "gel[eceğiz]", "yap[acağız]", "oku[yacağız]", "wir werden …"],
             ["siz", "gel[eceksiniz]", "yap[acaksınız]", "oku[yacaksınız]", "ihr werdet …"],
             ["onlar", "gel[ecekler]", "yap[acaklar]", "oku[yacaklar]", "sie werden …"]],
            says=["«geleceğim, yapacağım, okuyacağım».", "«geleceksin, yapacaksın, okuyacaksın».",
                  "«gelecek, yapacak, okuyacak».", "«geleceğiz, yapacağız, okuyacağız».",
                  "«geleceksiniz, yapacaksınız, okuyacaksınız».", "«gelecekler, yapacaklar, okuyacaklar»."],
            sub="gelmek = kommen · yapmak = machen · okumak = lesen",
            repeat=True)
    L.explain("Besondere Verben, Verneinung und Frage", [
        ("t", "Besonders: «gitmek → gideceğim» · «etmek → edeceğim» · «yemek → yiyeceğim»",
         "Besonders sind: «gideceğim», ich werde gehen. «edeceğim». «yiyeceğim», ich werde essen."),
        ("t", "Verneinung: **-meyecek / -mayacak**: «gel[meyeceğim]» = ich werde nicht kommen",
         "Verneinung: «meyecek» oder «mayacak»: «gelmeyeceğim». Ich werde nicht kommen."),
        ("t", "Frage: «Gelecek [misin]?» = Wirst du kommen? · «Gelecek [mi]?» = Wird er kommen?",
         "Die Frage: «Gelecek misin?» Wirst du kommen? «Gelecek mi?» Wird er kommen?"),
        ("ex", "Yarın gelecek misin? – Hayır, gelmeyeceğim.", "Kommst du morgen? – Nein, ich komme nicht."),
        ("ex", "Hava yarın güzel olacak.", "Das Wetter wird morgen schön."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Zeitangaben für die Zukunft")
    L.vocab("Wann? – in der Zukunft", FUTURE_TIME)
    L.sentences("Beispielsätze: Zukunft", [
        ("Yarın sabah erken kalkacağım.", "Morgen früh werde ich früh aufstehen."),
        ("Gelecek yaz İstanbul'a gideceğiz.", "Nächsten Sommer fahren wir nach Istanbul."),
        ("Akşam ne yapacaksın? – Film izleyeceğim.", "Was machst du heute Abend? – Ich werde einen Film schauen."),
        ("Yağmur yağacak, şemsiyeni al!", "Es wird regnen, nimm deinen Regenschirm!"),
        ("Bir gün Türkiye'de yaşayacağım.", "Eines Tages werde ich in der Türkei leben."),
        ("Seni asla unutmayacağım.", "Ich werde dich nie vergessen."),
    ])
    L.sec("Grammatik", "Grammatik: wollen – -mek istiyorum")
    L.explain("Wollen: Infinitiv + istiyorum", [
        ("t", "„Ich will / möchte … machen“ = **Infinitiv + istiyorum**", "Ich will oder möchte etwas machen: "
                                                                         "Infinitiv plus «istiyorum»."),
        ("big", "gitmek istiyorum = ich möchte gehen", "«gitmek istiyorum». Ich möchte gehen."),
        ("ex", "Türkçe öğrenmek istiyorum.", "Ich möchte Türkisch lernen."),
        ("ex", "Ne yapmak istiyorsun?", "Was möchtest du machen?"),
        ("ex", "Bugün dışarı çıkmak istemiyorum.", "Heute möchte ich nicht ausgehen."),
        ("t", "Höflicher Wunsch: «… istiyorum» → «… isterim» (ich hätte gern)",
         "Noch höflicher klingt «isterim». Ich hätte gern."),
    ], status=True)
    L.sec("Grammatik", "Grammatik: können – -ebilir / -emez")
    L.explain("Können: -ebil- / -abil-", [
        ("t", "„können“ = Stamm + **-ebilir / -abilir** (nach Vokal: **-yebilir / -yabilir**)",
         "Können: Stamm plus «ebilir» oder «abilir». Nach einem Vokal mit y: «yebilir», «yabilir»."),
        ("big", "yüz[ebilirim] = ich kann schwimmen", "«yüzebilirim». Ich kann schwimmen."),
        ("t", "nicht können = Stamm + **-eme / -ama**: «yüz[emem]» = ich kann nicht schwimmen",
         "Nicht können: Stamm plus «eme» oder «ama»: «yüzemem». Ich kann nicht schwimmen."),
        ("t", "Höflich fragen: «-ebilir miyim?» = Kann ich / Darf ich …?",
         "Höflich fragen: «ebilir miyim?» Kann ich? Darf ich?"),
        ("ex", "Pencereyi açabilir miyim?", "Darf ich das Fenster öffnen?"),
        ("ex", "Bana yardım edebilir misiniz?", "Können Sie mir helfen?"),
    ], status=True)
    L.table("Können und nicht können",
            [("", "b"), ("ich kann …", "tr"), ("ich kann nicht …", "tr"), ("Deutsch", "de")],
            [["gelmek", "gel[ebilirim]", "gel[emem]", "kommen"],
             ["yapmak", "yap[abilirim]", "yap[amam]", "machen"],
             ["yüzmek", "yüz[ebilirim]", "yüz[emem]", "schwimmen"],
             ["konuşmak", "konuş[abilirim]", "konuş[amam]", "sprechen"],
             ["beklemek", "bekle[yebilirim]", "bekle[yemem]", "warten"],
             ["okumak", "oku[yabilirim]", "oku[yamam]", "lesen"]],
            says=["«gelebilirim, gelemem».", "«yapabilirim, yapamam».", "«yüzebilirim, yüzemem».",
                  "«konuşabilirim, konuşamam».", "«bekleyebilirim, bekleyemem».", "«okuyabilirim, okuyamam»."],
            repeat=True)
    L.table("Können: alle Personen",
            [("", "b"), ("kann …", "tr"), ("kann nicht …", "tr"), ("Frage", "tr")],
            [["ben", "gel[ebilirim]", "gel[emem]", "gelebilir [miyim]?"],
             ["sen", "gel[ebilirsin]", "gel[emezsin]", "gelebilir [misin]?"],
             ["o", "gel[ebilir]", "gel[emez]", "gelebilir [mi]?"],
             ["biz", "gel[ebiliriz]", "gel[emeyiz]", "gelebilir [miyiz]?"],
             ["siz", "gel[ebilirsiniz]", "gel[emezsiniz]", "gelebilir [misiniz]?"],
             ["onlar", "gel[ebilirler]", "gel[emezler]", "gelebilirler [mi]?"]],
            says=["«gelebilirim, gelemem, gelebilir miyim?»", "«gelebilirsin, gelemezsin, gelebilir misin?»",
                  "«gelebilir, gelemez, gelebilir mi?»", "«gelebiliriz, gelemeyiz, gelebilir miyiz?»",
                  "«gelebilirsiniz, gelemezsiniz, gelebilir misiniz?»",
                  "«gelebilirler, gelemezler, gelebilirler mi?»"],
            repeat=True)
    L.sentences("Beispielsätze: wollen und können", [
        ("Türkçe konuşabiliyor musun? – Evet, biraz konuşabiliyorum.",
         "Kannst du Türkisch sprechen? – Ja, ein bisschen."),
        ("Bu akşam gelemem, çok işim var.", "Heute Abend kann ich nicht kommen, ich habe viel Arbeit."),
        ("Burada sigara içebilir miyim? – Hayır, içemezsiniz.", "Darf ich hier rauchen? – Nein, das dürfen Sie nicht."),
        ("Tekrar edebilir misiniz?", "Können Sie das wiederholen?"),
        ("Tatilde denize gitmek istiyoruz.", "Im Urlaub wollen wir ans Meer fahren."),
        ("Çocuklar dondurma yemek istiyor.", "Die Kinder wollen Eis essen."),
    ])
    L.explain("Gut zu wissen: können jetzt", [
        ("t", "Für eine Fähigkeit **im Moment** sagt man auch «-ebiliyorum»: «Türkçe konuşabiliyorum.»",
         "Für eine Fähigkeit im Moment sagt man auch «ebiliyorum»: «Türkçe konuşabiliyorum»."),
        ("t", "«İnşallah» = hoffentlich (wörtlich: so Gott will) – sehr oft bei Plänen!",
         "«İnşallah» heißt hoffentlich. Das hört man sehr oft bei Plänen."),
        ("ex", "Yarın hava güzel olacak inşallah.", "Morgen wird das Wetter hoffentlich schön."),
    ])
    L.sec("Dialog", "Dialog: Pläne für den Urlaub")
    L.dialog("Dialog: Pläne für den Urlaub", {"A": ("Emre", "🧑", "tr2"), "B": ("Sophie", "👩", "tr")}, [
        ("A", "Sophie, bu yaz tatilde ne yapacaksın?", "Sophie, was machst du diesen Sommer im Urlaub?"),
        ("B", "Türkiye'ye gideceğim! Önce İstanbul'da üç gün kalacağım.",
         "Ich fahre in die Türkei! Zuerst bleibe ich drei Tage in Istanbul."),
        ("A", "Harika! Sonra nereye gideceksin?", "Toll! Wohin fährst du danach?"),
        ("B", "Sonra Kapadokya'ya gitmek istiyorum. Balona binmek istiyorum.",
         "Danach möchte ich nach Kappadokien. Ich möchte Ballon fahren."),
        ("A", "Otobüsle mi gideceksin?", "Fährst du mit dem Bus?"),
        ("B", "Hayır, uçakla. Otobüs çok uzun sürüyor.", "Nein, ich fliege. Der Bus braucht sehr lange."),
        ("A", "Türkçe konuşabilecek misin?", "Wirst du Türkisch sprechen können?"),
        ("B", "Biraz konuşabilirim. Her gün çalışıyorum!", "Ein bisschen kann ich sprechen. Ich lerne jeden Tag!"),
        ("A", "Aferin! Ben de Ağustos ayında İstanbul'da olacağım. Buluşabiliriz!",
         "Bravo! Ich bin im August auch in Istanbul. Wir können uns treffen!"),
        ("B", "Çok iyi olur! İnşallah!", "Das wäre super! Hoffentlich!"),
    ])
    L.sec("Übung", "Übungen: Zukunft, wollen, können")
    L.quiz([
        fill("Yarın sinemaya git___. (ich werde gehen)", "Yarın sinemaya gid[eceğim].", explain="t wird zu d"),
        fill("Biz akşam film izle___. (wir werden schauen)", "Biz akşam film izle[yeceğiz]."),
        fill("O yarın gel___. (er wird nicht kommen)", "O yarın gel[meyecek]."),
        fill("Türkçe öğren___ istiyorum. (lernen)", "Türkçe öğren[mek] istiyorum."),
        fill("Ben yüz___. (ich kann nicht schwimmen)", "Ben yüz[emem]."),
        tr("Was wirst du machen?", "Ne yapacaksın?"),
        tr("Ich möchte nach Istanbul fahren.", "İstanbul'a gitmek istiyorum."),
        tr("Können Sie mir helfen?", "Bana yardım edebilir misiniz?"),
        tr("Darf ich das Fenster öffnen?", "Pencereyi açabilir miyim?"),
        tr("nächste Woche", "gelecek hafta"),
        de("Bu akşam gelemem.", "Heute Abend kann ich nicht kommen."),
        de("Seneye Türkiye'de yaşayacağız.", "Nächstes Jahr werden wir in der Türkei leben."),
        mc("„ich werde essen“ heißt:", "", ["«yeyeceğim»", "«yiyeceğim»", "«yemeceğim»"], 1),
        mc("Was bedeutet «inşallah»?", "", ["leider", "hoffentlich", "vielleicht nicht"], 1, answer="hoffentlich",
           answer_say="«inşallah» heißt hoffentlich."),
    ])
    L.summary([
        ("t", "Zukunft: «gel[eceğim], yap[acaksın], oku[yacak]»", "Die Zukunft: «geleceğim, yapacaksın, okuyacak»."),
        ("t", "Verneinung «gel[meyeceğim]» · Frage «Gelecek [misin]?»",
         "Verneinung: «gelmeyeceğim». Frage: «Gelecek misin?»"),
        ("t", "wollen: «gitmek istiyorum» · nicht wollen: «gitmek istemiyorum»",
         "Wollen: «gitmek istiyorum». Nicht wollen: «gitmek istemiyorum»."),
        ("t", "können: «yap[abilirim]» · nicht können: «yap[amam]» · «… -ebilir miyim?»",
         "Können: «yapabilirim». Nicht können: «yapamam». Und höflich: «ebilir miyim?»"),
    ])
    return L
