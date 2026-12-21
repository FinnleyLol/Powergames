"""Lektion 21: Imperativ, „lass uns“, Sätze für den Kurs, Notfälle und Schilder."""
from lektionen import de, fill, mc, tr

CLASS = [
    ("Ich habe es nicht verstanden.", "Anlamadım.", "🤷"),
    ("Können Sie das wiederholen?", "Tekrar eder misiniz?", "🔁"),
    ("Langsamer, bitte.", "Daha yavaş lütfen.", "🐢"), ("Was bedeutet das?", "Bu ne demek?", "❓"),
    ("Wie sagt man das auf Türkisch?", "Türkçe nasıl denir?", "🇹🇷"), ("Wie schreibt man das?", "Nasıl yazılır?",
                                                                     "✍"),
    ("Ich weiß es nicht.", "Bilmiyorum.", "🤔"), ("Ich habe eine Frage.", "Bir sorum var.", "🙋"),
    ("richtig", "doğru", "✅"), ("falsch", "yanlış", "❌"), ("der Unterricht, die Stunde", "ders", "📚"),
    ("die Hausaufgabe", "ödev", "📝"), ("die Prüfung", "sınav", "🧪"), ("das Wörterbuch", "sözlük", "📖"),
    ("die Klasse, das Klassenzimmer", "sınıf", "🏫"), ("das Beispiel", "örnek", "💡"),
]
COMMANDS = [
    ("Öffnet eure Bücher!", "Kitaplarınızı açın!", "📖"), ("Hört zu!", "Dinleyin!", "👂"),
    ("Lest!", "Okuyun!", "📚"), ("Schreibt!", "Yazın!", "✍"), ("Wiederholt!", "Tekrar edin!", "🔁"),
    ("Sprecht nach!", "Tekrarlayın!", "🗣"), ("Schaut an die Tafel!", "Tahtaya bakın!", "🧑‍🏫"),
    ("Arbeitet zu zweit!", "İkişer çalışın!", "👥"), ("Setzt euch!", "Oturun!", "🪑"),
    ("Steht auf!", "Kalkın!", "🧍"), ("Ruhe, bitte!", "Sessiz olun lütfen!", "🤫"),
]
EMERGENCY = [
    ("Hilfe!", "İmdat!", "🆘"), ("Helfen Sie mir!", "Yardım edin!", "🙏"),
    ("Rufen Sie die Polizei!", "Polisi arayın!", "👮"), ("Rufen Sie einen Krankenwagen!", "Ambulans çağırın!", "🚑"),
    ("Es brennt!", "Yangın var!", "🔥"), ("Vorsicht! Achtung!", "Dikkat!", "⚠"),
    ("Ich habe mich verlaufen.", "Kayboldum.", "🗺"), ("Meine Tasche wurde gestohlen.", "Çantam çalındı.", "👜"),
    ("Ich brauche einen Arzt.", "Bir doktora ihtiyacım var.", "🧑‍⚕️"),
    ("Notruf 112|Notruf eins eins zwei", "Acil: yüz on iki", "☎", "Notruf in der Türkei: 112"),
    ("die Polizeiwache", "karakol", "🚓"), ("Lassen Sie mich in Ruhe!", "Beni rahat bırakın!", "✋"),
]
SIGNS = [
    ("Eingang", "Giriş", "🚪"), ("Ausgang", "Çıkış", "🚪"), ("Drücken", "İtiniz", "👉"), ("Ziehen", "Çekiniz", "👈"),
    ("Geöffnet", "Açık", "🟢"), ("Geschlossen", "Kapalı", "🔴"), ("Verboten", "Yasak", "⛔"),
    ("Rauchen verboten", "Sigara içilmez", "🚭"), ("Herren", "Bay", "🚹"), ("Damen", "Bayan", "🚺"),
    ("frei", "Boş", "🟩"), ("besetzt", "Dolu", "🟥"), ("Notausgang", "Acil çıkış", "🏃"),
    ("Information", "Danışma", "ℹ"),
]


def build(K, num):
    L = K.lesson(num, "Emir kipi", "Imperativ, Kurs & Notfälle", "📢", short="Imperativ & Notfälle")
    L.title(["der Imperativ: «Gel!» – «Gelin!»",
             "„lass uns …“: «Gidelim!»",
             "wichtige Sätze im Türkischkurs",
             "Notfälle und Schilder"])
    L.sec("Grammatik", "Grammatik: der Imperativ")
    L.explain("Der Imperativ: Gel! – Gelin!", [
        ("t", "„du“: nur der **Stamm**: «Gel!» = Komm! · «Otur!» = Setz dich!",
         "Für du nimmt man nur den Stamm: «Gel!» Komm! «Otur!» Setz dich!"),
        ("t", "„ihr / Sie“: Stamm + **-in / -ın / -un / -ün** (nach Vokal **-yin**): «Gelin!» «Bekleyin!»",
         "Für ihr oder Sie: Stamm plus «in», nach einem Vokal «yin». «Gelin!» «Bekleyin!»"),
        ("t", "Sehr höflich (Schilder, Durchsagen): **-iniz**: «Lütfen bekleyiniz.»",
         "Sehr höflich, zum Beispiel auf Schildern: «iniz». «Lütfen bekleyiniz»."),
        ("t", "Verbot: **-me / -ma**: «Gelme!» = Komm nicht! · «Gelmeyin!» = Kommen Sie nicht!",
         "Verbote mit «me» oder «ma»: «Gelme!» Komm nicht! «Gelmeyin!» Kommen Sie nicht!"),
    ], status=True)
    L.table("Imperativ",
            [("Infinitiv", "tr"), ("du!", "tr"), ("ihr / Sie!", "tr"), ("du nicht!", "tr"), ("Sie nicht!", "tr")],
            [["gelmek", "Gel!", "Gel[in]!", "Gel[me]!", "Gel[meyin]!"],
             ["oturmak", "Otur!", "Otur[un]!", "Otur[ma]!", "Otur[mayın]!"],
             ["beklemek", "Bekle!", "Bekle[yin]!", "Bekle[me]!", "Bekle[meyin]!"],
             ["gitmek", "Git!", "Gid[in]!", "Git[me]!", "Git[meyin]!"],
             ["okumak", "Oku!", "Oku[yun]!", "Oku[ma]!", "Oku[mayın]!"],
             ["dinlemek", "Dinle!", "Dinle[yin]!", "Dinle[me]!", "Dinle[meyin]!"]],
            says=["«Gel! Gelin! Gelme! Gelmeyin!»", "«Otur! Oturun! Oturma! Oturmayın!»",
                  "«Bekle! Bekleyin! Bekleme! Beklemeyin!»", "«Git! Gidin! Gitme! Gitmeyin!»",
                  "«Oku! Okuyun! Okuma! Okumayın!»", "«Dinle! Dinleyin! Dinleme! Dinlemeyin!»"],
            note=("Mit «lütfen» wird jeder Imperativ freundlicher: «Lütfen oturun.»",
                  "Mit «lütfen» wird jeder Imperativ freundlicher: «Lütfen oturun»."),
            repeat=True)
    L.explain("„Lass uns …“: -elim / -alım", [
        ("t", "Vorschlag „lass uns …“ = Stamm + **-elim / -alım** (nach Vokal **-yelim**)",
         "Ein Vorschlag, also lass uns, ist Stamm plus «elim» oder «alım»."),
        ("big", "Hadi gid[elim]! = Komm, lass uns gehen!", "«Hadi gidelim!» Komm, lass uns gehen!"),
        ("ex", "Bu akşam pizza yiyelim mi?", "Wollen wir heute Abend Pizza essen?"),
        ("ex", "Biraz bekleyelim.", "Lass uns ein bisschen warten."),
        ("t", "«Hadi!» = Los! Komm schon! · «Haydi!» ist dasselbe.", "«Hadi!» heißt los, komm schon."),
    ], status=True)
    L.sentences("Beispielsätze: Imperativ", [
        ("Lütfen içeri gelin.", "Bitte kommen Sie herein."),
        ("Kapıyı kapat!", "Mach die Tür zu!"),
        ("Burada sigara içmeyin!", "Rauchen Sie hier nicht!"),
        ("Merak etme!", "Mach dir keine Sorgen!"),
        ("Dikkat et! Araba geliyor!", "Pass auf! Ein Auto kommt!"),
        ("Hadi, sinemaya gidelim!", "Komm, lass uns ins Kino gehen!"),
    ])
    L.sec("Wortschatz", "Wortschatz: Im Türkischkurs")
    L.vocab("Im Türkischkurs", CLASS)
    L.vocab("Anweisungen im Unterricht", COMMANDS)
    L.sec("Wortschatz", "Wortschatz: Notfälle")
    L.vocab("Notfälle", EMERGENCY)
    L.explain("Brauchen: lazım und ihtiyacım var", [
        ("t", "„Ich brauche …“ = «… lazım» oder «… ihtiyacım var»", "Ich brauche heißt «lazım» oder "
                                                                       "«ihtiyacım var»."),
        ("ex", "Bana bir doktor lazım.", "Ich brauche einen Arzt."),
        ("ex", "Yardıma ihtiyacım var.", "Ich brauche Hilfe."),
        ("t", "«lazım» ist einfach: «Su lazım mı?» = Braucht man Wasser? – «Lazım değil.» = Nicht nötig.",
         "«lazım» ist einfach: «Su lazım mı?» Braucht man Wasser? «Lazım değil». Nicht nötig."),
        ("t", "Notrufnummer in der Türkei: **112** – für Polizei, Feuerwehr und Krankenwagen.",
         "Die Notrufnummer in der Türkei ist eins eins zwei, für Polizei, Feuerwehr und Krankenwagen."),
    ], status=True)
    L.sec("Wortschatz", "Wortschatz: Schilder")
    L.vocab("Schilder lesen", SIGNS)
    L.sec("Dialog", "Dialog: Im Türkischkurs")
    L.dialog("Dialog: Im Türkischkurs", {"A": ("Lehrer", "🧑‍🏫", "tr2"), "B": ("Mia", "👩", "tr")}, [
        ("A", "Günaydın! Lütfen oturun. Kitaplarınızı açın, sayfa yirmi iki.",
         "Guten Morgen! Bitte setzt euch. Öffnet eure Bücher, Seite zweiundzwanzig."),
        ("B", "Affedersiniz hocam, kaçıncı sayfa?", "Entschuldigung, Herr Lehrer, welche Seite?"),
        ("A", "Yirmi iki. Şimdi metni dinleyin.", "Zweiundzwanzig. Jetzt hört euch den Text an."),
        ("B", "Hocam, bir sorum var. „Sözlük“ ne demek?", "Herr Lehrer, ich habe eine Frage. Was bedeutet "
                                                          "«sözlük»?"),
        ("A", "Sözlük bir kitap. İçinde kelimeler ve anlamları var.", "Ein «sözlük» ist ein Buch. Darin stehen "
                                                                      "Wörter und ihre Bedeutungen."),
        ("B", "Anlamadım. Tekrar eder misiniz? Daha yavaş lütfen.", "Ich habe es nicht verstanden. Können Sie es "
                                                                     "wiederholen? Langsamer, bitte."),
        ("A", "Tabii. Bakın, bu bir sözlük. Almanca-Türkçe sözlük.", "Natürlich. Schaut, das ist ein Wörterbuch. "
                                                                     "Ein deutsch-türkisches Wörterbuch."),
        ("B", "Ha, şimdi anladım! Teşekkürler!", "Ah, jetzt habe ich es verstanden! Danke!"),
        ("A", "Rica ederim. Ödeviniz: sayfa yirmi üç. Unutmayın!", "Gern geschehen. Eure Hausaufgabe: Seite "
                                                                     "dreiundzwanzig. Vergesst es nicht!"),
    ])
    L.explain("Gut zu wissen: hocam", [
        ("t", "Lehrer spricht man mit «hocam» an (wörtlich: mein Lehrer) – auch Professoren und Ärzte.",
         "Lehrer spricht man mit «hocam» an, wörtlich: mein Lehrer. Das sagt man auch zu Professoren."),
        ("t", "«Merak etme!» = Mach dir keine Sorgen! – «merak» heißt auch Neugier.",
         "«Merak etme!» Mach dir keine Sorgen! «merak» heißt auch Neugier."),
    ])
    L.sec("Übung", "Übungen: Imperativ & Notfälle")
    L.quiz([
        tr("Komm! (du)", "Gel!"),
        tr("Kommen Sie herein!", "İçeri gelin!"),
        tr("Warte nicht!", "Bekleme!"),
        tr("Lass uns gehen!", "Hadi gidelim!"),
        tr("Hilfe!", "İmdat!"),
        tr("Können Sie das wiederholen?", "Tekrar eder misiniz?"),
        tr("Was bedeutet das?", "Bu ne demek?"),
        fill("Lütfen otur___. (setzen Sie sich)", "Lütfen otur[un]."),
        fill("Kapıyı aç___! (öffne nicht!)", "Kapıyı aç[ma]!"),
        de("Çantam çalındı.", "Meine Tasche wurde gestohlen."),
        de("Kayboldum.", "Ich habe mich verlaufen."),
        mc("An einer Tür steht «İtiniz». Was machst du?", "", ["ziehen", "drücken", "klingeln"], 1,
           answer="drücken", answer_say="«İtiniz» heißt drücken."),
        mc("Die Notrufnummer in der Türkei ist:", "", ["110", "112", "155"], 1, answer="112",
           answer_say="Die Notrufnummer ist eins eins zwei, auf Türkisch «yüz on iki»."),
    ])
    L.summary([
        ("t", "du: «Gel!» · ihr / Sie: «Gel[in]!» · nicht: «Gel[me]! Gel[meyin]!»",
         "Für du: «Gel!» Für ihr oder Sie: «Gelin!» Verbote: «Gelme!» «Gelmeyin!»"),
        ("t", "lass uns: «Hadi gid[elim]!»", "Lass uns: «Hadi gidelim!»"),
        ("t", "Kurs: «Anlamadım. · Tekrar eder misiniz? · Bu ne demek?»",
         "Im Kurs: «Anlamadım». «Tekrar eder misiniz?» «Bu ne demek?»"),
        ("t", "Notfall: «İmdat! · Yardım edin! · Polisi arayın!» · 112",
         "Im Notfall: «İmdat!» «Yardım edin!» «Polisi arayın!» Und die Nummer eins eins zwei."),
    ])
    return L
