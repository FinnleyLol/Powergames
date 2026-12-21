"""Lektion 22: Sätze verbinden (ve, ama, çünkü, de/da …), kleine Wörter, Wünsche für jede Gelegenheit."""
from lektionen import de, fill, mc, tr

CONNECT = [
    ("und", "ve", "➕"), ("aber", "ama", "↔", "auch: «fakat»"), ("oder", "veya", "🔀", "auch: «ya da»"),
    ("weil, denn", "çünkü", "💬"), ("deshalb", "bu yüzden", "➡", "auch: «o yüzden»"),
    ("auch", "de / da", "👥", "steht nach dem Wort, getrennt geschrieben"),
    ("sowohl … als auch", "hem … hem de", "✌"), ("entweder … oder", "ya … ya da", "⚖"),
    ("zum Beispiel", "mesela", "💡", "auch: «örneğin»"), ("also, das heißt", "yani", "👉"),
    ("nur", "sadece", "☝"), ("noch, mehr", "daha", "➕"), ("immer noch", "hâlâ", "⏳"),
    ("nicht mehr / jetzt (endlich)", "artık", "🔚"), ("oder? / nicht wahr?", "değil mi?", "❓"),
    ("dann, danach", "sonra", "⏩"), ("vorher, zuerst", "önce", "⏪"),
]
WISHES = [
    ("Herzlichen Glückwunsch!", "Tebrikler!", "🎉"), ("Alles Gute zum Geburtstag!", "Doğum günün kutlu olsun!",
                                                     "🎂"),
    ("Frohes neues Jahr!", "Mutlu yıllar!", "🎆", "auch zum Geburtstag"),
    ("Viel Glück!", "İyi şanslar!", "🍀"), ("Frohes Fest!", "İyi bayramlar!", "🌙"),
    ("Möge es Glück bringen!", "Hayırlı olsun!", "🍀", "für neue Arbeit, Wohnung, Auto …"),
    ("Viel Freude damit!", "Güle güle kullan!", "🎁", "für neue Sachen"),
    ("Mein Beileid.", "Başınız sağ olsun.", "🕊"),
    ("Wie schön! (Bewunderung)", "Maşallah!", "✨", "schützt vor dem bösen Blick"),
    ("Hoffentlich!", "İnşallah!", "🤞"), ("Gute Arbeit! (beim Arbeiten)", "Kolay gelsin!", "💪"),
    ("Schönes Wochenende!", "İyi hafta sonları!", "🌞"), ("Gute Nacht!", "İyi geceler!", "🌙"),
    ("Gut gemacht! Bravo!", "Aferin!", "👏"),
]


def build(K, num):
    L = K.lesson(num, "Bağlaçlar", "Sätze verbinden & Wünsche", "🔗", short="Sätze verbinden")
    L.title(["und, aber, oder, weil, deshalb",
             "„auch“: «ben de», «sen de»",
             "kleine Wörter: nur, noch, nicht wahr?",
             "Wünsche für jede Gelegenheit"])
    L.sec("Wortschatz", "Wortschatz: Verbindungswörter")
    L.vocab("Verbindungswörter", CONNECT)
    L.sec("Grammatik", "Grammatik: Sätze verbinden")
    L.explain("und, aber, oder", [
        ("ex", "Çay ve kahve içiyorum.", "Ich trinke Tee und Kaffee."),
        ("ex", "Türkçe zor ama çok güzel.", "Türkisch ist schwer, aber sehr schön."),
        ("ex", "Çay mı içiyorsun, yoksa kahve mi?", "Trinkst du Tee oder Kaffee?"),
        ("t", "In Fragen heißt „oder“ meist «… mı, yoksa … mı?» oder kurz «… mı, … mı?»",
         "In Fragen heißt oder meistens «mı, yoksa mı», oder kurz: «mı, mı»."),
        ("ex", "Bugün ya da yarın geliyorum.", "Ich komme heute oder morgen."),
    ], status=True)
    L.explain("weil und deshalb", [
        ("t", "«çünkü» = weil, denn – die Wortstellung ändert sich **nicht**:", "«çünkü» heißt weil oder denn. "
                                                                                "Die Wortstellung ändert sich "
                                                                                "nicht."),
        ("ex", "Bugün gelmiyorum, çünkü hastayım.", "Ich komme heute nicht, weil ich krank bin."),
        ("t", "«bu yüzden» = deshalb", "«bu yüzden» heißt deshalb."),
        ("ex", "Hastayım, bu yüzden gelmiyorum.", "Ich bin krank, deshalb komme ich nicht."),
        ("t", "Frage „warum?“ = «neden?» oder «niye?»", "Die Frage warum heißt «neden» oder «niye»."),
    ], status=True)
    L.explain("Auch: de / da", [
        ("t", "„auch“ = «de / da» – es steht **nach** dem Wort und wird **getrennt** geschrieben.",
         "Auch heißt «de» oder «da». Es steht nach dem Wort und wird getrennt geschrieben."),
        ("big", "Ben de! = Ich auch!", "«Ben de!» Ich auch!"),
        ("ex", "Ben Türkçe öğreniyorum. – Ben de!", "Ich lerne Türkisch. – Ich auch!"),
        ("ex", "Ali de geliyor mu?", "Kommt Ali auch?"),
        ("rule", "Achtung: «evde» (zu Hause) ist eine Endung – «ev de» (auch das Haus) ist ein eigenes Wort!",
         "Achtung: «evde», zu Hause, ist eine Endung. «ev de», auch das Haus, sind zwei Wörter."),
        ("t", "«de / da» wird **nie** zu te / ta: «Ahmet de», «kitap da»", "«de» oder «da» wird nie zu te oder ta: "
                                                                            "«Ahmet de», «kitap da»."),
    ], status=True)
    L.explain("Zwei Teile: hem … hem de, ya … ya da", [
        ("ex", "Hem Almanca hem de Türkçe konuşuyorum.", "Ich spreche sowohl Deutsch als auch Türkisch."),
        ("ex", "Ya bugün ya da yarın gelecek.", "Er kommt entweder heute oder morgen."),
        ("ex", "Önce ders çalışıyorum, sonra futbol oynuyorum.", "Zuerst lerne ich, dann spiele ich Fußball."),
        ("t", "vor / nach: «-den önce» / «-den sonra»: «dersten sonra» = nach dem Unterricht",
         "Vor und nach: «den önce» und «den sonra». «dersten sonra», nach dem Unterricht."),
        ("ex", "Yemekten önce ellerini yıka!", "Wasch dir vor dem Essen die Hände!"),
    ], status=True)
    L.explain("Kleine Wörter, große Wirkung", [
        ("ex", "Sen Türk'sün, değil mi?", "Du bist Türke, oder?"),
        ("ex", "Sadece biraz Türkçe biliyorum.", "Ich kann nur ein bisschen Türkisch."),
        ("ex", "Bir çay daha lütfen.", "Noch einen Tee, bitte."),
        ("ex", "Hâlâ uyuyor musun?", "Schläfst du immer noch?"),
        ("ex", "Artık sigara içmiyorum.", "Ich rauche nicht mehr."),
        ("ex", "Yani, yarın gelmiyorsun?", "Also kommst du morgen nicht?"),
    ], status=True)
    L.sentences("Beispielsätze: verbinden", [
        ("Türkçe öğreniyorum, çünkü Türkiye'yi çok seviyorum.", "Ich lerne Türkisch, weil ich die Türkei sehr liebe."),
        ("Hava çok güzel, bu yüzden parka gidiyoruz.", "Das Wetter ist sehr schön, deshalb gehen wir in den Park."),
        ("Kardeşim de öğretmen.", "Mein Bruder ist auch Lehrer."),
        ("Pazartesi ya da Salı buluşalım.", "Lass uns am Montag oder Dienstag treffen."),
        ("Yorgunum ama mutluyum.", "Ich bin müde, aber glücklich."),
        ("Neden gülüyorsun? – Çünkü çok komik!", "Warum lachst du? – Weil es so lustig ist!"),
    ])
    L.sec("Wortschatz", "Wortschatz: Wünsche")
    L.vocab("Wünsche für jede Gelegenheit", WISHES)
    L.explain("Gut zu wissen: Wünsche", [
        "Im Türkischen gibt es für **fast jede Situation** einen festen Wunsch – und meistens eine feste Antwort.",
        ("t", "Neue Sachen: «Güle güle kullan!» · neue Wohnung: «Güle güle otur!»",
         "Zu neuen Sachen sagt man «Güle güle kullan!» Zu einer neuen Wohnung: «Güle güle otur!»"),
        ("t", "Nach dem Friseur oder Duschen: «Sıhhatler olsun!» – Antwort: «Teşekkürler!»",
         "Nach dem Friseur oder dem Duschen sagt man «Sıhhatler olsun!» Die Antwort ist: danke."),
        ("t", "Antwort auf gute Wünsche oft: «Sen de!» / «Siz de!» = Dir / Ihnen auch!",
         "Auf gute Wünsche antwortet man oft: «Sen de!» oder «Siz de!» Dir auch, Ihnen auch."),
    ])
    L.sec("Hörverstehen", "Hörverstehen: Thomas stellt sich vor")
    text = [
        "Merhaba! Benim adım Thomas.",
        "Otuz beş yaşındayım. Almanyalıyım, Kölnlüyüm.",
        "Evliyim ve iki çocuğum var.",
        "Mühendisim, bir otomobil şirketinde çalışıyorum.",
        "Türkçe öğreniyorum, çünkü eşim Türk.",
        "Türkçe biraz zor ama çok güzel bir dil.",
        "Boş zamanlarımda yüzmeyi ve kitap okumayı seviyorum.",
        "Geçen yaz İzmir'e gittik ve eşimin ailesini ziyaret ettik.",
        "Gelecek yıl yine Türkiye'ye gideceğiz. Çok mutluyum!",
    ]
    L.listen("Hörverstehen: Thomas stellt sich vor", text,
             intro="Hör gut zu: Thomas stellt sich vor. Er benutzt fast alles, was du gelernt hast!")
    L.sentences("Der Text: Thomas stellt sich vor", [
        (text[1], "Ich bin 35 Jahre alt. Ich komme aus Deutschland, aus Köln."),
        (text[2], "Ich bin verheiratet und habe zwei Kinder."),
        (text[3], "Ich bin Ingenieur, ich arbeite bei einer Autofirma."),
        (text[4], "Ich lerne Türkisch, weil meine Frau Türkin ist."),
        (text[5], "Türkisch ist ein bisschen schwer, aber eine sehr schöne Sprache."),
        (text[6], "In meiner Freizeit schwimme ich gern und lese gern Bücher."),
        (text[7], "Letzten Sommer sind wir nach Izmir gefahren und haben die Familie meiner Frau besucht."),
        (text[8], "Nächstes Jahr fahren wir wieder in die Türkei. Ich bin sehr glücklich!"),
    ])
    L.quiz([
        de("Thomas kaç yaşında?", "35 Jahre alt – «otuz beş yaşında».", instr="Frage zum Text:"),
        de("Thomas nereli?", "Aus Deutschland, aus Köln – «Almanyalı, Kölnlü».", instr="Frage zum Text:"),
        de("Thomas neden Türkçe öğreniyor?", "Weil seine Frau Türkin ist – «çünkü eşi Türk».",
           instr="Frage zum Text:"),
        de("Geçen yaz nereye gittiler?", "Nach Izmir – «İzmir'e».", instr="Frage zum Text:"),
    ], heading="Fragen zum Text", intro="Beantworte die Fragen zum Text. Du hörst die Frage auf Türkisch.")
    L.sec("Übung", "Übungen: Sätze verbinden")
    L.quiz([
        tr("Ich auch!", "Ben de!"),
        tr("Türkisch ist schwer, aber schön.", "Türkçe zor ama güzel."),
        tr("Tee oder Kaffee?", "Çay mı, kahve mi?"),
        tr("Noch einen Tee, bitte.", "Bir çay daha lütfen."),
        tr("Herzlichen Glückwunsch!", "Tebrikler!"),
        tr("Alles Gute zum Geburtstag!", "Doğum günün kutlu olsun!"),
        fill("Gelmiyorum, ___ hastayım. (weil)", "Gelmiyorum, [çünkü] hastayım."),
        fill("Ali ___ geliyor. (auch)", "Ali [de] geliyor."),
        fill("Sen Alman'sın, ___ ___? (oder?)", "Sen Alman'sın, [değil mi]?"),
        de("Artık sigara içmiyorum.", "Ich rauche nicht mehr."),
        de("Hem çay hem de kahve seviyorum.", "Ich mag sowohl Tee als auch Kaffee."),
        mc("Dein Freund hat ein neues Auto. Was sagst du?", "", ["«Geçmiş olsun!»", "«Güle güle kullan!»",
                                                               "«Afiyet olsun!»"], 1),
        mc("„auch“ bei «kitap»: Was ist richtig?", "", ["«kitap da»", "«kitap ta»", "«kitapda»"], 0),
    ])
    L.summary([
        ("t", "«ve» und · «ama» aber · «veya / ya da» oder · «çünkü» weil · «bu yüzden» deshalb",
         "«ve», und. «ama», aber. «veya» oder «ya da», oder. «çünkü», weil. «bu yüzden», deshalb."),
        ("t", "auch: «Ben de!» – getrennt geschrieben, nie te / ta",
         "Auch: «Ben de!» Getrennt geschrieben, und nie te oder ta."),
        ("t", "«sadece» nur · «daha» noch · «hâlâ» immer noch · «artık» nicht mehr · «değil mi?» oder?",
         "«sadece», nur. «daha», noch. «hâlâ», immer noch. «artık», nicht mehr. «değil mi», oder?"),
        ("t", "Wünsche: «Tebrikler! · Kolay gelsin! · Güle güle kullan! · Geçmiş olsun!»",
         "Wünsche: «Tebrikler!» «Kolay gelsin!» «Güle güle kullan!» «Geçmiş olsun!»"),
    ])
    return L
