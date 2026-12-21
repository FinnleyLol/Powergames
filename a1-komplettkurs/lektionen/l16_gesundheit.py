"""Lektion 16: Körper & Gesundheit – Körperteile, Beschwerden, beim Arzt, -meli (sollen/müssen)."""
from lektionen import de, fill, mc, tr

BODY = [
    ("der Körper", "vücut", "🧍"), ("der Kopf", "baş", "🙂", "auch: «kafa»"), ("das Haar", "saç", "💇"),
    ("das Gesicht", "yüz", "😀", "«yüz» heißt auch: hundert"), ("das Auge", "göz", "👁"), ("das Ohr", "kulak", "👂"),
    ("die Nase", "burun", "👃", "meine Nase: «burnum»"), ("der Mund", "ağız", "👄", "mein Mund: «ağzım»"),
    ("der Zahn", "diş", "🦷"), ("die Zunge", "dil", "👅"), ("der Hals (außen)", "boyun", "🦒",
                                                          "mein Hals: «boynum»"),
    ("der Hals (innen)", "boğaz", "🗣"), ("die Schulter", "omuz", "🤷"), ("der Arm", "kol", "💪"),
    ("die Hand", "el", "✋"), ("der Finger", "parmak", "☝"), ("die Brust", "göğüs", "🫁"),
    ("der Bauch", "karın", "🤰", "mein Bauch: «karnım»"), ("der Magen", "mide", "🫃"), ("der Rücken", "sırt", "🔙"),
    ("das Bein", "bacak", "🦵"), ("das Knie", "diz", "🦵"), ("der Fuß", "ayak", "🦶"), ("das Herz", "kalp", "❤"),
]
ILL = [
    ("krank", "hasta", "🤒"), ("gesund", "sağlıklı", "💪"), ("der Schmerz", "ağrı", "⚡"),
    ("Ich habe Kopfschmerzen.", "Başım ağrıyor.", "🤕", "wörtlich: Mein Kopf schmerzt."),
    ("Ich habe Halsschmerzen.", "Boğazım ağrıyor.", "😣"), ("Ich habe Zahnschmerzen.", "Dişim ağrıyor.", "🦷"),
    ("Ich habe Fieber.", "Ateşim var.", "🌡"), ("Ich habe Husten.", "Öksürüğüm var.", "😷"),
    ("Ich habe Schnupfen.", "Nezleyim.", "🤧"), ("Ich habe die Grippe.", "Grip oldum.", "🤒"),
    ("Mir ist übel.", "Midem bulanıyor.", "🤢"), ("Mir ist schwindelig.", "Başım dönüyor.", "😵"),
    ("Meine Nase läuft.", "Burnum akıyor.", "💧"), ("Ich habe eine Allergie.", "Alerjim var.", "🌼"),
    ("Ich fühle mich nicht gut.", "Kendimi iyi hissetmiyorum.", "😞"),
]
MEDICAL = [
    ("der Arzt, die Ärztin", "doktor", "🧑‍⚕️", "auch: «hekim»"), ("der Zahnarzt", "diş hekimi", "🦷",
                                                                      "umgangssprachlich: «dişçi»"),
    ("die Krankenschwester", "hemşire", "👩‍⚕️"), ("das Krankenhaus", "hastane", "🏥"),
    ("die Notaufnahme", "acil", "🚑", "«acil» heißt: dringend"), ("die Apotheke", "eczane", "💊"),
    ("das Medikament", "ilaç", "💊"), ("die Tablette", "hap", "💊"), ("der Sirup", "şurup", "🧴"),
    ("das Rezept", "reçete", "📋"), ("der Termin", "randevu", "📅"), ("die Untersuchung", "muayene", "🩺"),
    ("die Versicherung", "sigorta", "📄"), ("der Krankenwagen", "ambulans", "🚑"),
    ("Gute Besserung!", "Geçmiş olsun!", "💐", "wörtlich: Möge es vorbei sein!"),
    ("Gesundheit! (beim Niesen)", "Çok yaşa!", "🤧", "Antwort: «Sen de gör!»"),
]


def build(K, num):
    L = K.lesson(num, "Sağlık", "Körper & Gesundheit", "🩺", short="Gesundheit")
    L.title(["Körperteile",
             "sagen, was weh tut: «Başım ağrıyor.»",
             "beim Arzt und in der Apotheke",
             "Ratschläge mit -meli: du solltest …"])
    L.sec("Wortschatz", "Wortschatz: Der Körper")
    L.vocab("Der Körper", BODY, per_page=8)
    L.sec("Wortschatz", "Wortschatz: Beschwerden")
    L.vocab("Beschwerden", ILL)
    L.sec("Grammatik", "Grammatik: Was tut weh?")
    L.explain("Was tut weh? – … ağrıyor", [
        ("t", "Schmerzen: Körperteil + **Possessiv** + «ağrıyor» (schmerzt)",
         "Schmerzen sagt man so: Körperteil, plus Possessivendung, plus «ağrıyor»."),
        ("big", "baş[ım] ağrıyor = Ich habe Kopfschmerzen", "«Başım ağrıyor». Mein Kopf schmerzt. "
                                                            "Ich habe Kopfschmerzen."),
        ("t", "Der Arzt fragt: «Neren ağrıyor?» (du) · «Nereniz ağrıyor?» (Sie) = Wo tut es weh?",
         "Der Arzt fragt: «Nereniz ağrıyor?» Wo tut es Ihnen weh?"),
        ("t", "„haben“ bei Krankheiten = **var**: «Ateşim var.» = Ich habe Fieber.",
         "Haben bei Krankheiten ist wieder «var»: «Ateşim var». Ich habe Fieber."),
    ], status=True)
    L.table("Mein … tut weh",
            [("Körperteil", "tr"), ("mein … tut weh", "tr"), ("Deutsch", "de")],
            [["baş", "baş[ım] ağrıyor", "Kopfschmerzen"], ["diş", "diş[im] ağrıyor", "Zahnschmerzen"],
             ["boğaz", "boğaz[ım] ağrıyor", "Halsschmerzen"], ["karın", "karn[ım] ağrıyor", "Bauchschmerzen"],
             ["sırt", "sırt[ım] ağrıyor", "Rückenschmerzen"], ["ayak", "ayağ[ım] ağrıyor", "der Fuß tut weh"],
             ["kulak", "kulağ[ım] ağrıyor", "Ohrenschmerzen"]],
            says=["«baş, başım ağrıyor».", "«diş, dişim ağrıyor».", "«boğaz, boğazım ağrıyor».",
                  "«karın, karnım ağrıyor».", "«sırt, sırtım ağrıyor».", "«ayak, ayağım ağrıyor».",
                  "«kulak, kulağım ağrıyor»."],
            note=("Achtung: «karın → karnım» (Vokal fällt weg) · «ayak → ayağım» (k wird ğ)",
                  "Achtung: «karın» wird «karnım», der Vokal fällt weg. «ayak» wird «ayağım»."),
            repeat=True)
    L.sec("Wortschatz", "Wortschatz: Arzt und Apotheke")
    L.vocab("Arzt und Apotheke", MEDICAL)
    L.sec("Grammatik", "Grammatik: -meli – sollen, müssen")
    L.explain("Ratschläge: -meli / -malı", [
        ("t", "Stamm + **-meli / -malı** + Personalendung = sollen, müssen", "Stamm, plus «meli» oder «malı», "
                                                                             "plus Personalendung. Das heißt "
                                                                             "sollen oder müssen."),
        ("big", "dinlen[melisin] = du solltest dich ausruhen", "«dinlenmelisin». Du solltest dich ausruhen."),
        ("t", "Verneinung: **-memeli / -mamalı**: «Sigara içmemelisin.» = Du solltest nicht rauchen.",
         "Die Verneinung ist «memeli» oder «mamalı»: «Sigara içmemelisin». Du solltest nicht rauchen."),
    ], status=True)
    L.table("-meli: ich sollte, du solltest …",
            [("", "b"), ("gitmek", "tr"), ("yatmak", "tr"), ("Deutsch", "de")],
            [["ben", "git[meliyim]", "yat[malıyım]", "ich sollte"], ["sen", "git[melisin]", "yat[malısın]",
                                                                      "du solltest"],
             ["o", "git[meli]", "yat[malı]", "er / sie sollte"], ["biz", "git[meliyiz]", "yat[malıyız]",
                                                                   "wir sollten"],
             ["siz", "git[melisiniz]", "yat[malısınız]", "ihr solltet / Sie sollten"],
             ["onlar", "git[meliler]", "yat[malılar]", "sie sollten"]],
            says=["«gitmeliyim, yatmalıyım».", "«gitmelisin, yatmalısın».", "«gitmeli, yatmalı».",
                  "«gitmeliyiz, yatmalıyız».", "«gitmelisiniz, yatmalısınız».", "«gitmeliler, yatmalılar»."],
            sub="gitmek = gehen · yatmak = sich hinlegen, ins Bett gehen", repeat=True)
    L.sentences("Beispielsätze: Gesundheit", [
        ("Doktora gitmelisin.", "Du solltest zum Arzt gehen."),
        ("Bol su içmelisiniz.", "Sie sollten viel Wasser trinken."),
        ("Bu ilacı günde üç kez alın.", "Nehmen Sie dieses Medikament dreimal am Tag."),
        ("Yemekten sonra bir hap alın.", "Nehmen Sie nach dem Essen eine Tablette."),
        ("Bugün işe gitmiyorum, hastayım.", "Heute gehe ich nicht zur Arbeit, ich bin krank."),
        ("Yarın için randevu alabilir miyim?", "Kann ich einen Termin für morgen bekommen?"),
        ("En yakın eczane nerede?", "Wo ist die nächste Apotheke?"),
        ("Geçmiş olsun! – Sağ ol.", "Gute Besserung! – Danke."),
    ])
    L.sec("Dialog", "Dialog: Beim Arzt")
    L.dialog("Dialog: Beim Arzt", {"A": ("Doktor", "🧑‍⚕️", "tr2"), "B": ("Patient", "🤒", "tr")}, [
        ("A", "Buyurun, oturun. Şikâyetiniz ne?", "Bitte, setzen Sie sich. Was fehlt Ihnen?"),
        ("B", "Kendimi iyi hissetmiyorum. Başım ve boğazım çok ağrıyor.",
         "Ich fühle mich nicht gut. Mein Kopf und mein Hals tun sehr weh."),
        ("A", "Ateşiniz var mı?", "Haben Sie Fieber?"),
        ("B", "Evet, biraz ateşim var. Öksürüğüm de var.", "Ja, ich habe ein bisschen Fieber. Und Husten habe "
                                                            "ich auch."),
        ("A", "Ne zamandan beri?", "Seit wann?"),
        ("B", "İki günden beri.", "Seit zwei Tagen."),
        ("A", "Ağzınızı açın lütfen… Sizde grip var.", "Öffnen Sie bitte den Mund… Sie haben die Grippe."),
        ("A", "Size bir reçete yazıyorum. Bu ilacı günde iki kez alın.",
         "Ich schreibe Ihnen ein Rezept. Nehmen Sie dieses Medikament zweimal am Tag."),
        ("A", "Evde dinlenmeli ve bol su içmelisiniz.", "Sie sollten sich zu Hause ausruhen und viel Wasser "
                                                         "trinken."),
        ("B", "Teşekkür ederim doktor bey.", "Danke schön, Herr Doktor."),
        ("A", "Geçmiş olsun!", "Gute Besserung!"),
    ])
    L.explain("Gut zu wissen: seit und mal", [
        ("t", "seit = «-den beri»: «iki günden beri» = seit zwei Tagen", "Seit heißt «den beri»: «iki günden "
                                                                          "beri», seit zwei Tagen."),
        ("t", "mal = «kez» oder «defa»: «günde üç kez» = dreimal am Tag",
         "Mal heißt «kez» oder «defa»: «günde üç kez», dreimal am Tag."),
        ("t", "vor / nach dem Essen = «yemekten önce» / «yemekten sonra»",
         "Vor dem Essen: «yemekten önce». Nach dem Essen: «yemekten sonra»."),
    ], status=True)
    L.sec("Übung", "Übungen: Gesundheit")
    L.quiz([
        tr("Ich habe Kopfschmerzen.", "Başım ağrıyor."),
        tr("Ich habe Fieber.", "Ateşim var."),
        tr("Gute Besserung!", "Geçmiş olsun!"),
        tr("die Apotheke", "eczane"),
        tr("Mir ist übel.", "Midem bulanıyor."),
        tr("Du solltest zum Arzt gehen.", "Doktora gitmelisin."),
        fill("Karn___ ağrıyor. (mein Bauch)", "Karn[ım] ağrıyor."),
        fill("Dinlen___. (Sie sollten sich ausruhen)", "Dinlen[melisiniz]."),
        fill("Sigara iç___. (du solltest nicht rauchen)", "Sigara iç[memelisin]."),
        de("Nereniz ağrıyor?", "Wo tut es Ihnen weh?"),
        de("Günde iki kez alın.", "Nehmen Sie es zweimal am Tag."),
        mc("Jemand niest. Was sagst du?", "", ["«Geçmiş olsun!»", "«Çok yaşa!»", "«Kolay gelsin!»"], 1),
        mc("Was ist «diş»?", "", ["die Zunge", "der Zahn", "das Knie"], 1, answer="der Zahn",
           answer_say="«diş» ist der Zahn."),
    ])
    L.summary([
        ("t", "Körper: «baş, göz, kulak, burun, ağız, diş, el, kol, bacak, ayak, karın, sırt»",
         "Der Körper: «baş, göz, kulak, burun, ağız, diş, el, kol, bacak, ayak, karın, sırt»."),
        ("t", "Schmerzen: «Baş[ım] ağrıyor.» · Krankheit + var: «Ateşim var.»",
         "Schmerzen: «Başım ağrıyor». Krankheit mit var: «Ateşim var»."),
        ("t", "sollen: «git[meli]yim», «iç[memeli]sin»", "Sollen: «gitmeliyim». Nicht sollen: «içmemelisin»."),
        ("t", "«Geçmiş olsun!» · «Çok yaşa!»", "«Geçmiş olsun!» Und beim Niesen: «Çok yaşa!»"),
    ])
    return L
