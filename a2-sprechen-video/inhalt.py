"""
Drehbuch: Goethe-Zertifikat A2 · Sprechen (Teil 1, 2, 3) – Erklärungen auf Türkisch, Beispiele auf Deutsch.

Kapitel:
  0  Giriş – Einführung (Ablauf der Prüfung, Rettungssätze)
  1  Teil 1 – Fragen zur Person
  2  Teil 2 – Über das eigene Leben erzählen
  3  Teil 3 – Gemeinsam etwas planen
  4  Aussprache – Telaffuz (typische Stolpersteine für Türkischsprachige)
  5  Sınav günü – Tipps & Abschluss

Sprechtext-Auszeichnung siehe modell.py. Die türkische Stimme liest Zahlen und Abkürzungen nicht immer gut,
darum stehen sie im Sprechtext ausgeschrieben („A iki“, „Göte“).
"""
from modell import Slide

# Twemoji-Codes
I = dict(
    wave="1f44b", ear="1f442", speak="1f5e3", think="1f914", ok="2705", no="274c", bulb="1f4a1", de="1f1e9-1f1ea",
    tr="1f1f9-1f1f7", timer="23f1", people="1f465", memo="1f4dd", target="1f3af", heart="2764", cake="1f382",
    home="1f3e0", work="1f4bc", art="1f3a8", world="1f30d", family="1f46a", food="1f372", cal="1f4c5", ball="26bd",
    plane="2708", books="1f4da", cat="1f431", chat="1f4ac", hand="1f64b", woman="1f469", man="1f468", clock="1f552",
    mic="1f3a4", repeat="1f501", warn="26a0", star="1f31f", party="1f389", cart="1f6d2", run="1f3c3", coffee="2615",
    cook="1f373", gift="1f381", hospital="1f3e5", movie="1f3ac", broom="1f9f9", hair="1f487", car="1f697",
    phone="1f4de", thumb="1f44d", smile="1f60a", brain="1f9e0", lips="1f444", music="1f3b5", book="1f4d6",
    pin="1f4cc", handshake="1f91d", puzzle="1f9e9", muscle="1f4aa", trophy="1f3c6", bag="1f6cd", pizza="1f355",
    salad="1f957", sun="1f31e", moon="1f319", school="1f3eb", flag="1f6a9", key="1f511", question="2753",
    link="1f517", swim="1f3ca", bus="1f68c", sleep="1f634", tea="1f375", baby="1f476", ring="1f48d", walk="1f6b6",
    tv="1f4fa", bread="1f35e", ruler="1f4cf", arrow="27a1", up="2197", down="2198", pray="1f64f", mag="1f50e",
    hourglass="23f3", luggage="1f9f3", house="1f3e1", shop="1f3ec", soup="1f35c", sparkle="2728", rocket="1f680",
    snail="1f40c", eyes="1f440", ear2="1f9cf", stop="270b", clap="1f44f", rose="1f339", pencil="270f",
)

T1 = "Teil 1 · Fragen zur Person"
T2 = "Teil 2 · Über sich erzählen"
T3 = "Teil 3 · Gemeinsam planen"
TA = "Aussprache · Telaffuz"
T0 = "Giriş · Einführung"
T5 = "Sınav günü · Tipps"


def C(chap, icon):
    return {"chap": chap, "chapIcon": icon}


# ======================================================================================
# 0  Einführung
# ======================================================================================
def kapitel_0():
    out = []
    s = Slide("title", chapter="Giriş – Einführung", icon=I["speak"], kick="GOETHE-ZERTIFIKAT A2",
              big="Sprechen · Konuşma", bigtr="Teil 1, 2 ve 3 · adım adım, Türkçe açıklamalı",
              chips=[[I["hand"], "Teil 1 · Fragen"], [I["chat"], "Teil 2 · Erzählen"], [I["cal"], "Teil 3 · Planen"],
                     [I["lips"], "Aussprache"], [I["trophy"], "Tipps"]],
              ded="Canım eşime – sevgiyle hazırlandı ❤")
    s.step("[chord] Merhaba! Bu video senin için hazırlandı.", show="ded")
    s.step("Bu videoda Göte A iki sınavının konuşma bölümünü birlikte çalışacağız. Almancada bu bölümün adı: {Sprechen}.")
    s.step("Önce sınavın nasıl işlediğini göreceğiz. Sonra birinci, ikinci ve üçüncü bölümü tek tek çalışacağız.",
           show=["c0", "c1", "c2"])
    s.step("En sonda da telaffuz, yani Almanca sesler, ve sınav günü için ipuçları var.", show=["c3", "c4"])
    s.step("Videoda sık sık duraklamalar var. Kırmızı çubuk göründüğünde, sıra sende: cümleyi yüksek sesle tekrar et. "
           "Utanma, sesli konuşmak en iyi çalışma yöntemi!")
    out.append(s)

    s = Slide("list", **C(T0, I["target"]), h="Wie läuft die Prüfung?", ht="Sınav nasıl işliyor?", fs=38, items=[
        dict(icon=I["people"], de="Zu zweit: mit einem Partner / einer Partnerin",
             tr="Sınava başka bir adayla birlikte, çift olarak girersin."),
        dict(icon=I["timer"], de="Ungefähr 15 Minuten",
             tr="Üç bölüm toplam yaklaşık on beş dakika sürer."),
        dict(icon=I["eyes"], de="Zwei Prüfer: Sie hören zu und machen Notizen.",
             tr="Genelde iki sınav görevlisi var: biri yönetir, ikisi de dinler ve not alır."),
        dict(icon=I["memo"], de="Keine Vorbereitungszeit",
             tr="Hazırlık süresi yok: kartları sınavda görür ve hemen konuşursun."),
        dict(icon=I["puzzle"], de="Drei Teile: Fragen · Erzählen · Planen",
             tr="Soru sormak ve cevaplamak · kendi hayatını anlatmak · birlikte plan yapmak"),
    ])
    s.step("Sınav nasıl işliyor? Beş önemli bilgi.")
    s.step("Bir: Sınava tek başına değil, genelde başka bir adayla birlikte girersin. "
           "Almancada: {zu zweit}, yani iki kişi olarak. Sen ve partnerin birbirinizle konuşursunuz.", show="i0", hl="i0")
    s.step("İki: Konuşma bölümü yaklaşık on beş dakika sürer. {Ungefähr fünfzehn Minuten.}", show="i1", hl="i1")
    s.step("Üç: Odada genelde iki sınav görevlisi var. Almancada sınav görevlisine {der Prüfer} ya da kadınsa {die Prüferin} denir. "
           "Seni dinlerler ve not alırlar.", show="i2", hl="i2")
    s.step("Dört: Hazırlık süresi yok. Kartları sınavda görürsün ve hemen konuşursun. "
           "Bu yüzden kalıp cümleleri şimdiden ezberlemek çok önemli.", show="i3", hl="i3")
    s.step("Beş: Sınav üç bölümden oluşur. Birinci bölümde soru sorup cevap veriyorsun. İkinci bölümde kendi hayatını anlatıyorsun. "
           "Üçüncü bölümde partnerinle birlikte bir şey planlıyorsun.", show="i4", hl="i4")
    out.append(s)

    s = Slide("list", **C(T0, I["target"]), h="Die drei Teile", ht="Üç bölüm", cols=3, fs=40, items=[
        dict(num="1", de="Fragen zur Person", tr="Kişisel sorular: kartla soru sor, partnerinin sorusuna cevap ver",
             note="Wo wohnen Sie? – Ich wohne in Köln."),
        dict(num="2", de="Über das eigene Leben erzählen", tr="Bir kart, bir soru, dört anahtar kelime: kendini anlat",
             note="Was machen Sie am Wochenende?"),
        dict(num="3", de="Gemeinsam etwas planen", tr="İki farklı takvim: birlikte boş bir saat bul",
             note="Wann hast du am Samstag Zeit?"),
    ])
    s.step("Üç bölüme kısaca bakalım.")
    s.step("Birinci bölüm: {Fragen zur Person}. Yani kişisel sorular. Bir kartla partnerine soru sorarsın, mesela: "
           "{Wo wohnen Sie?} Partnerin cevap verir: {f:Ich wohne in Köln.}", show="i0", hl="i0")
    s.step("İkinci bölüm: {Über das eigene Leben erzählen}. Kendi hayatını anlatırsın. "
           "Kartta bir soru var, mesela: {Was machen Sie am Wochenende?} Ve etrafında dört anahtar kelime.", show="i1", hl="i1")
    s.step("Üçüncü bölüm: {Gemeinsam etwas planen}. Birlikte bir şey planlarsınız. "
           "Senin bir takvimin var, partnerinin başka bir takvimi var. Birlikte boş bir saat bulmanız gerekiyor: "
           "{Wann hast du am Samstag Zeit?}", show="i2", hl="i2")
    out.append(s)

    s = Slide("list", **C(T0, I["star"]), h="Fünf goldene Regeln", ht="Beş altın kural", fs=36, items=[
        dict(num="1", de="Keine Angst vor Fehlern!", tr="Hatasız konuşmak zorunda değilsin. Önemli olan: anlaşılmak."),
        dict(num="2", de="Ganze Sätze sprechen", tr="Tek kelime değil, tam cümle: özne + fiil + gerisi."),
        dict(num="3", de="Langsam und deutlich sprechen", tr="Hızlı değil, net konuş. Acele etme."),
        dict(num="4", de="Dem Partner zuhören und reagieren", tr="Partnerini dinle, ona cevap ver: „Ah, interessant!“"),
        dict(num="5", de="Nachfragen ist erlaubt!", tr="Anlamadığında sor. Bu normal ve izinli."),
    ])
    s.step("Şimdi beş altın kural.")
    s.step("Bir: {Keine Angst vor Fehlern!} Hatalardan korkma. A iki seviyesinde küçük hatalar normal. "
           "Sınav görevlileri senin iletişim kurabildiğini görmek istiyor.", show="i0", hl="i0")
    s.step("İki: {Ganze Sätze sprechen.} Tam cümlelerle konuş. Sadece {Köln} deme, {f:Ich wohne in Köln.} de.",
           show="i1", hl="i1")
    s.step("Üç: {Langsam und deutlich sprechen.} Yavaş ve net konuş. Hızlı konuşmak daha iyi değil.", show="i2", hl="i2")
    s.step("Dört: Partnerini dinle ve ona tepki ver. Mesela: {Ah, interessant!} ya da {Das ist schön!}", show="i3", hl="i3")
    s.step("Beş: Anlamadığında sormak serbest. Bunun için şimdi birkaç kurtarıcı cümle öğreneceğiz.", show="i4", hl="i4")
    out.append(s)

    resc = [
        ("Entschuldigung, das habe ich nicht verstanden.", "Pardon, bunu anlamadım."),
        ("Können Sie das bitte wiederholen?", "Lütfen tekrar eder misiniz?"),
        ("Können Sie bitte langsamer sprechen?", "Lütfen daha yavaş konuşur musunuz?"),
        ("Was bedeutet das?", "Bu ne demek?"),
        ("Wie sagt man das auf Deutsch?", "Bu Almanca nasıl denir?"),
        ("Moment, ich überlege kurz.", "Bir saniye, kısaca düşünüyorum."),
    ]
    s = Slide("table", **C(T0, I["key"]), h="Rettungssätze", ht="Kurtarıcı cümleler – her zaman işine yarar",
              cols=["Deutsch", "Türkçe"], cls=["de", "tr"], fs=34, rows=[[f"{d}", t] for d, t in resc])
    s.step("Bunlar kurtarıcı cümleler. Almancada: {Rettungssätze}. Sınavda ve günlük hayatta çok işine yarar. "
           "Her cümleyi dinle ve tekrar et.")
    notes = [
        "Bir şeyi anlamadıysan:",
        "Sınav görevlisinden tekrar etmesini rica etmek için:",
        "Çok hızlı konuşulduğunda:",
        "Bir kelimeyi bilmiyorsan:",
        "Türkçe bir kelimenin Almancasını bilmiyorsan:",
        "Düşünmek için zaman kazanmak istersen:",
    ]
    for i, ((d, t), n) in enumerate(zip(resc, notes)):
        s.step(f"{n} {{s:{d}}} [rep] {{{d}}}", show=f"r{i}", hl=f"r{i}")
    s.step("Bu cümleleri ezberle. Partnerine {du} diyorsan, şöyle sorarsın: {Kannst du das bitte wiederholen?}")
    out.append(s)
    return out


# ======================================================================================
# 1  Teil 1 – Fragen zur Person
# ======================================================================================
CARDS = [  # Karte, Türkisch, Frage (Sie), Türkisch, Frage (du), Antwort, Türkisch, Erklärung (Sprechtext)
    ("Geburtstag?", "doğum günü", "Wann haben Sie Geburtstag?", "Doğum gününüz ne zaman?", "Wann hast du Geburtstag?",
     "Ich habe im Mai Geburtstag, am zwölften Mai.", "Doğum günüm mayısta, on iki mayısta.",
     "Aylar için {im} kullanılır: {im Mai}. Tarih için {am}: {am zwölften Mai}."),
    ("Wohnort?", "oturduğun yer", "Wo wohnen Sie?", "Nerede oturuyorsunuz?", "Wo wohnst du?",
     "Ich wohne in Köln. Ich wohne dort seit zwei Jahren.", "Köln'de oturuyorum. İki yıldır orada oturuyorum.",
     "Şehirler için {in} kullanılır: {in Köln}, {in Berlin}. Ne zamandan beri sorusu için {seit}: {seit zwei Jahren}."),
    ("Heimatland?", "memleket", "Woher kommen Sie?", "Nerelisiniz?", "Woher kommst du?",
     "Ich komme aus der Türkei, aus Izmir.", "Türkiye'denim, İzmir'denim.",
     "Dikkat: Türkiye'nin artikeli var: {die Türkei}. Bu yüzden: {aus der Türkei}. Ama şehirlerde artikel yok: {aus Izmir}."),
    ("Beruf?", "meslek", "Was sind Sie von Beruf?", "Mesleğiniz ne?", "Was bist du von Beruf?",
     "Ich bin Friseurin von Beruf. Ich arbeite in einem Salon.", "Mesleğim kuaförlük. Bir salonda çalışıyorum.",
     "Kadınlar için meslek kelimesine {in} eklenir: {Friseur}, {f:Friseurin}. {Lehrer}, {f:Lehrerin}. "
     "Çalışmıyorsan şöyle diyebilirsin: {f:Im Moment arbeite ich nicht. Ich lerne Deutsch.}"),
    ("Sprachen?", "diller", "Welche Sprachen sprechen Sie?", "Hangi dilleri konuşuyorsunuz?", "Welche Sprachen sprichst du?",
     "Ich spreche Türkisch, Englisch und ein bisschen Deutsch.", "Türkçe, İngilizce ve biraz Almanca konuşuyorum.",
     "{ein bisschen} biraz demek. Çok güzel ve doğal bir ifade."),
    ("Familie?", "aile", "Sind Sie verheiratet?", "Evli misiniz?", "Bist du verheiratet?",
     "Ja, ich bin verheiratet. Meine Eltern wohnen in der Türkei.", "Evet, evliyim. Annemle babam Türkiye'de oturuyor.",
     "{verheiratet} evli demek. {ledig} bekar demek. {die Eltern} anne ve baba demek."),
    ("Geschwister?", "kardeşler", "Haben Sie Geschwister?", "Kardeşiniz var mı?", "Hast du Geschwister?",
     "Ja, ich habe einen Bruder und zwei Schwestern.", "Evet, bir erkek kardeşim ve iki kız kardeşim var.",
     "{haben} fiilinden sonra artikel değişir: {der Bruder} ama {ich habe einen Bruder}. "
     "Kardeşin yoksa: {f:Nein, ich habe keine Geschwister.}"),
    ("Hobby?", "hobi", "Was sind Ihre Hobbys?", "Hobileriniz neler?", "Was sind deine Hobbys?",
     "Ich koche gern und ich gehe gern spazieren.", "Yemek yapmayı ve yürüyüşe çıkmayı severim.",
     "{gern} fiilden sonra gelir ve sevmek anlamı verir: {ich koche gern}, yemek yapmayı severim."),
    ("Lieblingsessen?", "en sevdiğin yemek", "Was ist Ihr Lieblingsessen?", "En sevdiğiniz yemek ne?", "Was ist dein Lieblingsessen?",
     "Mein Lieblingsessen ist Mantı. Ich esse auch gern Salat.", "En sevdiğim yemek mantı. Salatayı da severim.",
     "{Lieblings} en sevilen demek: {Lieblingsessen}, {Lieblingsfarbe}, {Lieblingsfilm}."),
    ("Wochenende?", "hafta sonu", "Was machen Sie am Wochenende?", "Hafta sonu ne yaparsınız?", "Was machst du am Wochenende?",
     "Am Wochenende schlafe ich lange und treffe Freunde.", "Hafta sonu uzun uyurum ve arkadaşlarla buluşurum.",
     "Dikkat: cümle {Am Wochenende} ile başlıyor. Fiil yine ikinci sırada: {schlafe ich}. Bunu birazdan detaylı göreceğiz."),
    ("Sport?", "spor", "Machen Sie Sport?", "Spor yapıyor musunuz?", "Machst du Sport?",
     "Ja, ich gehe zweimal pro Woche schwimmen.", "Evet, haftada iki kez yüzmeye gidiyorum.",
     "{zweimal pro Woche} haftada iki kez demek. Spor yapmıyorsan: {f:Nein, aber ich gehe viel spazieren.}"),
    ("Reisen?", "seyahat", "Reisen Sie gern?", "Seyahat etmeyi sever misiniz?", "Reist du gern?",
     "Ja, sehr gern! Jeden Sommer fahre ich in die Türkei.", "Evet, çok severim! Her yaz Türkiye'ye giderim.",
     "Ülkeye gitmek: {in die Türkei}. Yine artikel var, dikkat!"),
    ("Deutsch lernen?", "Almanca öğrenmek", "Seit wann lernen Sie Deutsch?", "Ne zamandan beri Almanca öğreniyorsunuz?",
     "Seit wann lernst du Deutsch?",
     "Ich lerne seit acht Monaten Deutsch.", "Sekiz aydır Almanca öğreniyorum.",
     "{seit} ile şimdiki zaman kullanılır: {ich lerne seit acht Monaten}. Türkçedeki sekiz aydır öğreniyorum gibi."),
]
CARD_SAY = {"Mantı": "Manti"}


def de_say(t):
    for a, b in CARD_SAY.items():
        t = t.replace(a, b)
    return t


def kapitel_1():
    out = []
    ch = C(T1, I["hand"])
    s = Slide("title", chapter="Teil 1 – Fragen zur Person", icon=I["hand"], kick="TEIL 1", big="Fragen zur Person",
              bigtr="Kişisel sorular: soru sor ve cevap ver",
              chips=[[I["memo"], "Ablauf · işleyiş"], [I["question"], "W-Fragen"], [I["puzzle"], "Satzbau"],
                     [I["chat"], "13 Karten"], [I["warn"], "Typische Fehler"], [I["muscle"], "Übungen"]])
    s.step("[chord] Birinci bölüm: {Fragen zur Person}. Kişisel sorular.")
    s.step("Bu bölümde şunları öğreneceksin: bölüm nasıl işliyor, soru kelimeleri, cümle yapısı, en sık çıkan kartlar, "
           "tipik hatalar ve sonunda alıştırmalar.", show=[f"c{i}" for i in range(6)])
    out.append(s)

    s = Slide("list", **ch, h="So funktioniert Teil 1", ht="Birinci bölüm nasıl işliyor?", fs=36, items=[
        dict(num="1", de="Sie bekommen Karten mit einem Wort, z. B. „Wohnort?“",
             tr="Kartlar alırsın. Her kartta bir kelime ve soru işareti var."),
        dict(num="2", de="Sie stellen Ihrem Partner eine Frage: „Wo wohnen Sie?“",
             tr="Bu kelimeyle partnerine tam bir soru sorarsın."),
        dict(num="3", de="Ihr Partner antwortet: „Ich wohne in Köln.“",
             tr="Partnerin tam bir cümleyle cevap verir."),
        dict(num="4", de="Dann fragt Ihr Partner und Sie antworten.",
             tr="Sonra roller değişir: partnerin sorar, sen cevap verirsin."),
    ])
    s.step("Birinci bölüm nasıl işliyor?")
    s.step("Bir: Birkaç kart alırsın, genelde dört kart. Her kartta tek bir kelime ve bir soru işareti var. "
           "Mesela: {Wohnort?}", show="i0", hl="i0")
    s.step("İki: Bu kelimeyle partnerine tam bir soru sorarsın: {Wo wohnen Sie?} Yani: Nerede oturuyorsunuz?",
           show="i1", hl="i1")
    s.step("Üç: Partnerin tam bir cümleyle cevap verir: {f:Ich wohne in Köln.}", show="i2", hl="i2")
    s.step("Dört: Sonra partnerin sana soru sorar, sen cevap verirsin. "
           "Yani bu bölümde iki şey önemli: doğru soru sormak ve iyi cevap vermek.", show="i3", hl="i3")
    out.append(s)

    s = Slide("exercise", **ch, h="Die Karte", ht="Kart nasıl görünüyor?", ins="Kartta sadece bir kelime var. Sen soruyu kurarsın!",
              prompt={"card": "Wohnort?"}, sol={"de": "Wo wohnen Sie?", "tr": "Nerede oturuyorsunuz?", "alt": "du: Wo wohnst du?"})
    s.step("Kart aşağı yukarı böyle görünüyor. Üstte konu yazıyor: {Fragen zur Person}. Ortada kelime: {Wohnort?} "
           "Önemli: Sadece kelimeyi okuma! {Wohnort?} demek soru değil.")
    s.step("[ding] Bunun yerine tam bir soru kur: {Wo wohnen Sie?} ya da partnerine {du} diyorsan: {Wo wohnst du?}", show="sol")
    out.append(s)

    s = Slide("list", **ch, h="Sie oder du?", ht="Siz mi, sen mi?", fs=36, items=[
        dict(icon=I["handshake"], de="Sie = siz (resmi)", tr="Sie wohnen · Sie haben · Sie sind · Ihr Hobby",
             note="Tanımadığın insanlara, sınav görevlisine"),
        dict(icon=I["smile"], de="du = sen (samimi)", tr="du wohnst · du hast · du bist · dein Hobby",
             note="Arkadaşlara, aileye, kursta sınıf arkadaşlarına"),
        dict(icon=I["bulb"], de="In der Prüfung: Beides ist möglich.",
             tr="Sınavda partnerine ikisini de diyebilirsin. Önemli olan: birini seç ve hep onu kullan."),
    ])
    s.step("Önemli bir soru: {Sie} mi, {du} mu?")
    s.step("{Sie} Türkçedeki siz gibi, resmi. Fiil e ne ile biter: {Sie wohnen}, {Sie haben}, {Sie sind}. "
           "Sahiplik için büyük harfle {Ihr} kullanılır: {Ihr Hobby}, sizin hobiniz.", show="i0", hl="i0")
    s.step("{du} Türkçedeki sen gibi, samimi. Fiil çoğunlukla se te ile biter: {du wohnst}, {du hast}, {du bist}. "
           "Sahiplik için {dein}: {dein Hobby}, senin hobin.", show="i1", hl="i1")
    s.step("Sınavda partnerine ikisini de diyebilirsin. Önemli olan, birini seçip hep onu kullanmak. "
           "Bu videoda soruları önce {Sie} ile, altında da {du} ile göreceksin.", show="i2", hl="i2")
    out.append(s)

    wq = [("Wer?", "Kim?", "Wer ist das?"), ("Was?", "Ne?", "Was machen Sie gern?"), ("Wo?", "Nerede?", "Wo wohnen Sie?"),
          ("Woher?", "Nereden?", "Woher kommen Sie?"), ("Wohin?", "Nereye?", "Wohin reisen Sie gern?"),
          ("Wann?", "Ne zaman?", "Wann haben Sie Geburtstag?"), ("Wie?", "Nasıl?", "Wie heißen Sie?"),
          ("Wie viele?", "Kaç tane?", "Wie viele Geschwister haben Sie?"), ("Welche?", "Hangi?", "Welche Sprachen sprechen Sie?"),
          ("Warum?", "Neden?", "Warum lernen Sie Deutsch?"), ("Seit wann?", "Ne zamandan beri?", "Seit wann wohnen Sie hier?")]
    for part, rows in enumerate((wq[:6], wq[6:])):
        s = Slide("table", **ch, h="Die W-Fragen" + (" (2)" if part else ""), ht="Soru kelimeleri – hepsi W ile başlar",
                  cols=["Fragewort", "Türkçe", "Beispiel"], cls=["big", "tr", "de"], fs=34, rows=[list(r) for r in rows])
        if part == 0:
            s.step("Soru sormak için soru kelimelerine ihtiyacın var. Almancada neredeyse hepsi aynı harfle başlar. "
                   "Bu yüzden onlara {W-Fragen} denir. Bu harf Türkçedeki ve sesi gibi okunur.")
        for i, (w, t, ex) in enumerate(rows):
            s.step(f"{{s:{w}}} {t} [rep] {{{ex}}}", show=f"r{i}", hl=f"r{i}")
        out.append(s)

    s = Slide("order", **ch, h="W-Frage: Das Verb steht auf Position 2", ht="Soru kelimesi başta, fiil hep ikinci sırada", rows=[
        dict(parts=[["Wo", "w", "1 · W-Wort"], ["wohnen", "v", "2 · Verb"], ["Sie", "s", "3 · Subjekt"], ["?", "p", ""]],
             tr="Nerede oturuyorsunuz?  (Türkçe: fiil en sonda)"),
        dict(parts=[["Was", "w"], ["sind", "v"], ["Ihre Hobbys", "s"], ["?", "p"]], tr="Hobileriniz neler?"),
        dict(parts=[["Wann", "w"], ["haben", "v"], ["Sie", "s"], ["Geburtstag", "x"], ["?", "p"]], tr="Doğum gününüz ne zaman?"),
    ])
    s.step("Şimdi cümle yapısı. Bu çok önemli, çünkü Almanca ve Türkçe burada çok farklı.")
    s.step("Türkçede fiil sonda: Nerede oturuyorsunuz? Almancada ise fiil ikinci sırada: {Wo wohnen Sie?} "
           "Birinci sırada soru kelimesi, ikinci sırada fiil, üçüncü sırada kişi.", show="r0", hl="r0")
    s.step("{Was sind Ihre Hobbys?} Soru kelimesi, fiil, sonra kişi ya da şey.", show="r1", hl="r1")
    s.step("{Wann haben Sie Geburtstag?} Yine aynı: soru kelimesi, fiil, kişi ve en sonda geri kalan.", show="r2", hl="r2")
    s.step("Kural: W ile başlayan soruda fiil her zaman ikinci sırada. Kırmızı kutuyu hatırla!")
    out.append(s)

    s = Slide("order", **ch, h="Ja/Nein-Frage: Das Verb steht auf Position 1", ht="Evet/hayır sorusu: fiil en başta", rows=[
        dict(parts=[["Haben", "v", "1 · Verb"], ["Sie", "s", "2 · Subjekt"], ["Geschwister", "x", "Rest"], ["?", "p", ""]],
             tr="Kardeşiniz var mı?", note="Antwort: Ja, ich habe einen Bruder. / Nein, ich habe keine Geschwister."),
        dict(parts=[["Sprechen", "v"], ["Sie", "s"], ["Englisch", "x"], ["?", "p"]], tr="İngilizce konuşuyor musunuz?",
             note="Antwort: Ja, ein bisschen. / Nein, leider nicht."),
        dict(parts=[["Bist", "v"], ["du", "s"], ["verheiratet", "x"], ["?", "p"]], tr="Evli misin?",
             note="Antwort: Ja, ich bin verheiratet. / Nein, ich bin ledig."),
    ])
    s.step("Bazı sorulara evet ya da hayır ile cevap verilir. Türkçede bunun için mi eki var: Kardeşiniz var mı? "
           "Almancada mi eki yok. Onun yerine fiil en başa gelir!")
    s.step("{Haben Sie Geschwister?} Fiil başta, sonra kişi. Cevap: {f:Ja, ich habe einen Bruder.} ya da "
           "{f:Nein, ich habe keine Geschwister.}", show="r0", hl="r0")
    s.step("{Sprechen Sie Englisch?} Cevap: {f:Ja, ein bisschen.}", show="r1", hl="r1")
    s.step("{Bist du verheiratet?} Cevap: {f:Ja, ich bin verheiratet.} Sesine de dikkat et: evet hayır sorusunda ses sonda yükselir. "
           "{Bist du verheiratet?}", show="r2", hl="r2")
    out.append(s)

    s = Slide("table", **ch, h="Wichtige Verben", ht="En önemli fiiller: ich · du · Sie", cols=["", "ich", "du", "Sie"],
              cls=["big", "de", "de", "de"], fs=34, rows=[
                  ["sein · olmak", "ich bin", "du bist", "Sie sind"],
                  ["haben · sahip olmak", "ich habe", "du hast", "Sie haben"],
                  ["wohnen · oturmak", "ich wohne", "du wohnst", "Sie wohnen"],
                  ["sprechen · konuşmak", "ich spreche", "du sprichst", "Sie sprechen"],
                  ["essen · yemek", "ich esse", "du isst", "Sie essen"],
                  ["machen · yapmak", "ich mache", "du machst", "Sie machen"],
              ])
    s.step("Bu bölümde en çok kullanacağın fiiller bunlar. Dinle ve tekrar et.")
    verbs = [("sein", "ich bin, du bist, Sie sind", "{sein} olmak demek. Düzensiz bir fiil."),
             ("haben", "ich habe, du hast, Sie haben", "{haben} sahip olmak demek. Türkçedeki var gibi kullanılır."),
             ("wohnen", "ich wohne, du wohnst, Sie wohnen", "{wohnen} oturmak, yaşamak demek. Düzenli bir fiil."),
             ("sprechen", "ich spreche, du sprichst, Sie sprechen", "{sprechen} konuşmak demek. Dikkat: {du sprichst}, e harfi i oluyor."),
             ("essen", "ich esse, du isst, Sie essen", "{essen} yemek yemek demek. Yine: {du isst}."),
             ("machen", "ich mache, du machst, Sie machen", "{machen} yapmak demek.")]
    for i, (v, forms, expl) in enumerate(verbs):
        s.step(f"{expl} {{s:{forms}}} [rep]", show=f"r{i}", hl=f"r{i}")
    out.append(s)

    # Karten
    s = Slide("list", **ch, h="Die wichtigsten Karten", ht="En sık çıkan kartlar", cols=3, fs=30, items=[
        dict(icon=I["cake"], de="Geburtstag? · Wohnort? · Heimatland?", tr="doğum günü · oturduğun yer · memleket"),
        dict(icon=I["work"], de="Beruf? · Sprachen? · Familie?", tr="meslek · diller · aile"),
        dict(icon=I["family"], de="Geschwister? · Hobby? · Lieblingsessen?", tr="kardeşler · hobi · en sevdiğin yemek"),
        dict(icon=I["ball"], de="Wochenende? · Sport? · Reisen?", tr="hafta sonu · spor · seyahat"),
        dict(icon=I["book"], de="Deutsch lernen?", tr="Almanca öğrenmek"),
    ])
    s.step("Şimdi en sık çıkan on üç kartı tek tek çalışacağız. Her kart için bir soru ve örnek bir cevap var. "
           "Önce soruyu dinle ve tekrar et, sonra cevabı dinle ve tekrar et. Cevaplarda kendi bilgilerini kullanabilirsin.",
           show=[f"i{i}" for i in range(5)])
    out.append(s)

    for k in range(0, len(CARDS), 2):
        pair = CARDS[k:k + 2]
        s = Slide("qa", **ch, h="Fragen und Antworten", ht=(f"Kartlar {k + 1}–{k + len(pair)}" if len(pair) > 1 else f"Kart {k + 1}") + " · Soru ve cevap", items=[
            dict(card=c[0], cardTr=c[1], q=c[2], qTr=c[3], du=c[4], a=c[5], aTr=c[6]) for c in pair])
        for j, c in enumerate(pair):
            card, cardtr, q, qtr, du, a, atr, expl = c
            s.step(f"Kart: {{{card.rstrip('?')}}} Yani {cardtr}.", show=f"c{j}", hl=f"c{j}")
            s.step(f"Soru: {{{q}}} [rep] Partnerine {{du}} diyorsan: {{{du}}}", show=f"q{j}", hl=f"q{j}")
            s.step(f"Cevap: {{f:{de_say(a)}}} [rep] {expl}", show=f"a{j}", hl=f"a{j}")
        out.append(s)

    s = Slide("compare", **ch, h="Typische Fehler", ht="Türkçe konuşanların sık yaptığı hatalar", fs=34, stepok=True, rows=[
        ["Wo Sie wohnen?", "Wo wohnen Sie?", "Fiil ikinci sırada! Türkçedeki gibi sona koyma."],
        ["Wohne in Köln.", "Ich wohne in Köln.", "Özne şart: ich, du, Sie… Türkçede oturuyorum yeterli, Almancada değil."],
        ["Ich habe Bruder.", "Ich habe einen Bruder.", "Türkçede artikel yok, Almancada var: ein, eine, einen…"],
        ["Meine Schwester … er ist 20.", "Meine Schwester … sie ist 20.", "Türkçede hep o, Almancada: er erkek için, sie kadın için."],
        ["Ich komme aus Türkei.", "Ich komme aus der Türkei.", "die Türkei: artikel ile söylenir."],
    ])
    s.step("Şimdi Türkçe konuşanların sık yaptığı hatalara bakalım. Solda yanlış, sağda doğru.")
    expl = ["Fiil ikinci sırada olmalı. Türkçedeki gibi sona koyma: {Wo wohnen Sie?}",
            "Almancada özne şart. Türkçede oturuyorum demek yeterli, çünkü ek kişiyi gösteriyor. Almancada {ich} mutlaka söylenir: "
            "{f:Ich wohne in Köln.}",
            "Türkçede artikel yok, Almancada var. Erkek kardeş: {der Bruder}. Var demek için: {f:Ich habe einen Bruder.}",
            "Türkçede herkes için o deriz. Almancada erkek için {er}, kadın için {sie}: {f:Meine Schwester ist zwanzig. Sie ist Studentin.}",
            "Türkiye kelimesi artikelle kullanılır: {f:Ich komme aus der Türkei.}"]
    for i, e in enumerate(expl):
        s.step("", show=f"r{i}", hl=f"r{i}")
        s.step(e, show=f"ok{i}", hl=f"r{i}")
    out.append(s)

    s = Slide("dialog", **ch, h="Beispiel: So klingt Teil 1", ht="Örnek: Birinci bölüm böyle geçer", fs=31, max=4,
              people={"A": {"name": "Elif", "icon": I["woman"]}, "B": {"name": "Markus", "icon": I["man"]},
                      "P": {"name": "Prüfer", "icon": I["eyes"]}},
              lines=[
                  dict(who="P", de="Bitte stellen Sie sich gegenseitig Fragen.", tr="Lütfen birbirinize soru sorun."),
                  dict(who="A", de="Ich habe die Karte „Sprachen“. Welche Sprachen sprechen Sie?", tr="Bende „Diller“ kartı var. Hangi dilleri konuşuyorsunuz?"),
                  dict(who="B", de="Ich spreche Deutsch und Englisch. Und ein bisschen Spanisch.", tr="Almanca ve İngilizce konuşuyorum. Biraz da İspanyolca."),
                  dict(who="A", de="Oh, interessant! Wann haben Sie Geburtstag?", tr="Aa, ilginç! Doğum gününüz ne zaman?"),
                  dict(who="B", de="Im Oktober, am dritten Oktober. Jetzt frage ich: Was sind Sie von Beruf?", tr="Ekimde, üç ekimde. Şimdi ben soruyorum: Mesleğiniz ne?"),
                  dict(who="A", de="Ich bin Friseurin, aber im Moment mache ich einen Deutschkurs.", tr="Kuaförüm ama şu anda Almanca kursuna gidiyorum."),
                  dict(who="B", de="Haben Sie Geschwister?", tr="Kardeşiniz var mı?"),
                  dict(who="A", de="Ja, ich habe einen Bruder. Er wohnt in Istanbul.", tr="Evet, bir erkek kardeşim var. İstanbul'da oturuyor."),
                  dict(who="P", de="Vielen Dank.", tr="Çok teşekkürler."),
              ])
    s.step("Şimdi örnek bir sınav konuşması dinleyelim. Elif ve Markus sınavda. Dikkatle dinle.")
    voice = {"A": "f", "B": "", "P": ""}
    for i, l in enumerate(s.data["lines"]):
        v = voice[l["who"]]
        txt = l["de"].replace("„", "").replace("“", "")
        s.step(f"{{{v + ':' if v else ''}{txt}}}", show=f"l{i}", hl=f"l{i}")
    s.step("Gördün mü? Elif kartın kelimesini söylüyor ve hemen tam bir soru soruyor. Cevaba da kısa bir tepki veriyor: "
           "{f:Oh, interessant!} Bu çok doğal ve iyi bir izlenim bırakıyor.")
    out.append(s)

    s = Slide("list", **ch, h="Tipps für Teil 1", ht="Birinci bölüm için ipuçları", fs=34, items=[
        dict(icon=I["ok"], de="Eine klare, ganze Frage stellen", tr="Kartın kelimesiyle tam ve net bir soru sor."),
        dict(icon=I["chat"], de="Mit ein oder zwei Sätzen antworten", tr="Sadece evet deme. Bir iki cümle ekle: Ja, ich habe einen Bruder. Er wohnt in Istanbul."),
        dict(icon=I["thumb"], de="Kurz reagieren: Ah, schön! · Interessant! · Ich auch!", tr="Partnerinin cevabına kısa bir tepki ver."),
        dict(icon=I["question"], de="Nicht verstanden? Nachfragen!", tr="Wie bitte? · Können Sie das bitte wiederholen?"),
    ])
    s.step("Birinci bölüm için dört ipucu.")
    s.step("Bir: Net ve tam bir soru sor. Uzun bir soru gerekmez, ama tam olsun.", show="i0", hl="i0")
    s.step("İki: Cevap verirken sadece {f:Ja} deme. Bir ya da iki cümle ekle: {f:Ja, ich habe einen Bruder. Er wohnt in Istanbul.}",
           show="i1", hl="i1")
    s.step("Üç: Partnerinin cevabına kısa bir tepki ver: {f:Ah, schön!} {f:Interessant!} {f:Ich auch!}", show="i2", hl="i2")
    s.step("Dört: Anlamadıysan sor: {f:Wie bitte?} ya da {f:Können Sie das bitte wiederholen?}", show="i3", hl="i3")
    out.append(s)

    # Übungen
    ex = [("Wohnort?", "Wo wohnen Sie?", "Wo wohnst du?"), ("Sprachen?", "Welche Sprachen sprechen Sie?", "Welche Sprachen sprichst du?"),
          ("Geschwister?", "Haben Sie Geschwister?", "Hast du Geschwister?"), ("Beruf?", "Was sind Sie von Beruf?", "Was bist du von Beruf?"),
          ("Wochenende?", "Was machen Sie am Wochenende?", "Was machst du am Wochenende?"), ("Hobby?", "Was sind Ihre Hobbys?", "Was sind deine Hobbys?")]
    s = Slide("exercise", **ch, h="Übung 1: Stell die Frage!", ht="Alıştırma 1: Kartı gör, soruyu sor!",
              ins="Kartı gör → soruyu yüksek sesle sor (Sie ya da du)", prompt={"card": ex[0][0]}, sol={"de": "", "alt": ""})
    s.step("Şimdi alıştırma zamanı! Bir kart göreceksin. Bu kartla yüksek sesle bir soru sor. Sonra doğru cevabı duyacaksın.")
    out.append(s)
    for i, (card, q, du) in enumerate(ex):
        s = Slide("exercise", **ch, h="Übung 1: Stell die Frage!", ht=f"Alıştırma 1 · {i + 1}/{len(ex)}",
                  ins="Kartı gör → soruyu yüksek sesle sor", prompt={"card": card},
                  sol={"de": q, "alt": "du: " + du})
        s.step(f"{{{card.rstrip('?')}}} [think:7]")
        s.step(f"[ding] {{{q}}} ya da {{{du}}} [rep]", show="sol")
        out.append(s)

    ans = [("Woher kommen Sie?", "Nereden geliyorsunuz?", "Ich komme aus der Türkei."),
           ("Seit wann lernen Sie Deutsch?", "Ne zamandan beri Almanca öğreniyorsunuz?", "Ich lerne seit … Monaten Deutsch."),
           ("Haben Sie Geschwister?", "Kardeşiniz var mı?", "Ja, ich habe … / Nein, ich habe keine Geschwister."),
           ("Was ist Ihr Lieblingsessen?", "En sevdiğiniz yemek ne?", "Mein Lieblingsessen ist …")]
    s = Slide("exercise", **ch, h="Übung 2: Antworte!", ht="Alıştırma 2: Soruyu dinle, kendi cevabını ver!",
              ins="Soruyu dinle → tam bir cümleyle kendi cevabını ver", prompt={"de": ans[0][0], "tr": ans[0][1]})
    s.step("İkinci alıştırma: Bu sefer soruyu ben soruyorum. Sen kendi bilgilerinle, tam bir cümleyle cevap ver.")
    out.append(s)
    for i, (q, qt, a) in enumerate(ans):
        s = Slide("exercise", **ch, h="Übung 2: Antworte!", ht=f"Alıştırma 2 · {i + 1}/{len(ans)}",
                  ins="Soruyu dinle → tam bir cümleyle kendi cevabını ver", prompt={"de": q, "tr": qt},
                  sol={"de": a, "tr": "Örnek cevap – kendi bilgilerini kullan!", "fs": 44})
        s.step(f"{{{q}}} [think:9]")
        a_say = a.replace("…", "").replace(" / ", ". ").replace("  ", " ")
        s.step(f"[ding] Örnek cevap: {{f:{a_say}}}", show="sol")
        out.append(s)
    return out


# ======================================================================================
# 2  Teil 2 – Über das eigene Leben erzählen
# ======================================================================================
def kapitel_2():
    out = []
    ch = C(T2, I["chat"])
    s = Slide("title", chapter="Teil 2 – Über sich erzählen", icon=I["chat"], kick="TEIL 2", big="Über das eigene Leben erzählen", bigfs=92,
              bigtr="Kendi hayatını anlat",
              chips=[[I["memo"], "Ablauf"], [I["target"], "Strategie"], [I["puzzle"], "Satzbau & weil"],
                     [I["clock"], "Perfekt"], [I["star"], "2 Musterantworten"], [I["mic"], "Übungen"]])
    s.step("[chord] İkinci bölüm: {Über das eigene Leben erzählen}. Kendi hayatını anlatmak.")
    s.step("Bu bölümde işleyişi, iyi bir strateji, önemli gramer konularını, iki örnek cevabı ve alıştırmaları göreceğiz.",
           show=[f"c{i}" for i in range(6)])
    out.append(s)

    kws = [["Familie?", "aile"], ["Freunde?", "arkadaşlar"], ["Sport?", "spor"], ["Einkaufen?", "alışveriş"]]
    s = Slide("card2", **ch, h="So funktioniert Teil 2", ht="İkinci bölüm nasıl işliyor?", q="Was machen Sie am Wochenende?",
              qTr="Hafta sonu ne yaparsınız?", kws=kws, sfs=31, side=[
                  dict(icon=I["memo"], de="Eine Karte: eine Frage + vier Stichwörter", tr="Bir kart: ortada soru, köşelerde dört anahtar kelime"),
                  dict(icon=I["chat"], de="Sie erzählen ca. 1–2 Minuten", tr="Yaklaşık bir iki dakika kendin hakkında anlatırsın"),
                  dict(icon=I["question"], de="Danach: eine kurze Frage", tr="Sonra sana kısa bir soru sorulabilir: ona da cevap ver"),
                  dict(icon=I["repeat"], de="Dann ist Ihr Partner dran", tr="Sonra partnerin başka bir kartla konuşur"),
              ])
    s.step("İkinci bölümde bir kart alırsın. Ortada bir soru var, mesela: {Was machen Sie am Wochenende?} Hafta sonu ne yaparsınız?")
    s.step("Köşelerde dört anahtar kelime var: {Familie?} {Freunde?} {Sport?} {Einkaufen?} Bunlar sana fikir veriyor.",
           show="i0", hl="i0")
    s.step("Sen bu soru hakkında yaklaşık bir iki dakika konuşursun. Kendi hayatını anlatırsın.", show="i1", hl="i1")
    s.step("Konuşmandan sonra sınav görevlisi ya da partnerin sana kısa bir soru sorabilir. Ona da kısa bir cevap ver.",
           show="i2", hl="i2")
    s.step("Sonra sıra partnerinde. O da başka bir kartla konuşur. Sen dinlersin.", show="i3", hl="i3")
    out.append(s)

    s = Slide("list", **ch, h="Die Strategie: 4 × W", ht="Strateji: her anahtar kelime için 2–3 cümle", fs=34, items=[
        dict(num="1", de="Anfang: „Ich erzähle von meinem Wochenende.“", tr="Başlangıç: kısa bir giriş cümlesi"),
        dict(num="2", de="Alle vier Stichwörter benutzen!", tr="Dört kelimenin hepsini kullan. Hiçbirini atlama."),
        dict(num="3", de="Was? · Wann? · Mit wem? · Warum?", tr="Her kelime için kendine sor: Ne? Ne zaman? Kiminle? Neden?"),
        dict(num="4", de="Verbinden: zuerst · dann · außerdem · aber · weil", tr="Cümleleri bağlaçlarla birleştir"),
        dict(num="5", de="Schluss: „Ich finde mein Wochenende sehr schön.“", tr="Bitiriş: kısa bir son cümle"),
    ])
    s.step("Peki ne söyleyeceksin? İşte çok kolay bir strateji.")
    s.step("Bir: Kısa bir girişle başla: {f:Ich erzähle von meinem Wochenende.} Hafta sonumdan bahsediyorum.", show="i0", hl="i0")
    s.step("İki: Dört anahtar kelimenin hepsini kullan. Sınav görevlileri bunu bekliyor.", show="i1", hl="i1")
    s.step("Üç: Her kelime için kendine dört soru sor: {Was?} ne? {Wann?} ne zaman? {Mit wem?} kiminle? {Warum?} neden? "
           "Böylece her kelime için kolayca iki üç cümle bulursun.", show="i2", hl="i2")
    s.step("Dört: Cümleleri bağlaçlarla birleştir: {zuerst} önce, {dann} sonra, {außerdem} ayrıca, {aber} ama, {weil} çünkü.",
           show="i3", hl="i3")
    s.step("Beş: Kısa bir cümleyle bitir: {f:Ich finde mein Wochenende sehr schön.}", show="i4", hl="i4")
    out.append(s)

    s = Slide("table", **ch, h="Beispiel: Stichwort „Sport?“", ht="Örnek: Spor kelimesi için dört soru", cols=["Frage", "Antwort", "Türkçe"],
              cls=["big", "de", "tr"], fs=32, rows=[
                  ["Was?", "Ich gehe joggen.", "Koşuya giderim."],
                  ["Wann?", "Am Sonntagmorgen, meistens um acht Uhr.", "Pazar sabahları, çoğunlukla saat sekizde."],
                  ["Mit wem?", "Mit meiner Nachbarin.", "Komşumla."],
                  ["Warum?", "Weil Sport gut für die Gesundheit ist.", "Çünkü spor sağlık için iyidir."],
              ])
    s.step("Bir örnek yapalım. Anahtar kelime: {Sport?}")
    for i, (q, a) in enumerate([("Was?", "Ich gehe joggen."), ("Wann?", "Am Sonntagmorgen, meistens um acht Uhr."),
                                ("Mit wem?", "Mit meiner Nachbarin."), ("Warum?", "Weil Sport gut für die Gesundheit ist.")]):
        s.step(f"{{{q}}} {{f:{a}}}", show=f"r{i}", hl=f"r{i}")
    s.step("Şimdi hepsi birlikte: {f:Am Sonntagmorgen gehe ich meistens joggen. Ich gehe mit meiner Nachbarin. "
           "Sport ist mir wichtig, weil er gut für die Gesundheit ist.} Gördün mü? Tek bir kelimeden üç güzel cümle!")
    out.append(s)

    s = Slide("order", **ch, h="Zeit am Anfang? Verb bleibt auf Position 2!", ht="Cümle zamanla başlarsa: fiil yine ikinci sırada, özne fiilden sonra", rows=[
        dict(parts=[["Ich", "s", "1"], ["gehe", "v", "2 · Verb"], ["am Samstag", "x", ""], ["einkaufen", "x", ""], [".", "p", ""]],
             tr="Cumartesi alışverişe giderim."),
        dict(parts=[["Am Samstag", "w", "1"], ["gehe", "v", "2 · Verb"], ["ich", "s", "3"], ["einkaufen", "x", ""], [".", "p", ""]],
             tr="Cumartesi alışverişe giderim.  (aynı anlam!)"),
        dict(parts=[["Danach", "w"], ["trinke", "v"], ["ich", "s"], ["Kaffee", "x"], ["mit Freunden", "x"], [".", "p"]],
             tr="Sonra arkadaşlarla kahve içerim."),
    ])
    s.step("Şimdi ikinci bölüm için en önemli gramer kuralı.")
    s.step("Normal cümle: {Ich gehe am Samstag einkaufen.} Özne birinci sırada, fiil ikinci sırada.", show="r0", hl="r0")
    s.step("Ama anlatırken cümleye çoğu zaman zamanla başlarız: {Am Samstag gehe ich einkaufen.} "
           "Dikkat: Fiil yine ikinci sırada! Özne {ich} fiilden sonraya geçiyor.", show="r1", hl="r1")
    s.step("{zuerst}, {dann}, {danach} gibi kelimelerde de aynı kural: {Danach trinke ich Kaffee mit Freunden.} "
           "Yanlış: {Danach ich trinke.} Doğru: {Danach trinke ich.}", show="r2", hl="r2")
    out.append(s)

    s = Slide("order", **ch, h="Sätze verbinden: und · aber · denn · deshalb · weil", ht="Cümleleri bağlamak", fs=34, rows=[
        dict(parts=[["Ich koche gern,", "x"], ["aber", "k", "0 · ama"], ["ich", "s"], ["backe", "v"], ["nicht gern", "x"], [".", "p"]],
             tr="Yemek yapmayı severim ama pasta yapmayı sevmem.", note="und · aber · oder · denn → normal sıra"),
        dict(parts=[["Ich arbeite viel.", "x"], ["Deshalb", "k", "1 · bu yüzden"], ["schlafe", "v", "2 · Verb"], ["ich", "s"], ["am Sonntag lange", "x"], [".", "p"]],
             tr="Çok çalışıyorum. Bu yüzden pazar günü uzun uyurum.", note="deshalb · dann · danach · außerdem → fiil hemen sonra"),
        dict(parts=[["Ich lerne Deutsch,", "x"], ["weil", "k", "çünkü"], ["ich", "s"], ["in Deutschland", "x"], ["wohne", "e", "Verb am Ende!"], [".", "p"]],
             tr="Almanca öğreniyorum, çünkü Almanya'da oturuyorum.", note="weil → fiil en sonda (tıpkı Türkçedeki gibi!)"),
    ])
    s.step("Cümleleri bağlamak konuşmanı çok daha iyi yapar. Üç grup var.")
    s.step("Birinci grup: {und} ve, {aber} ama, {oder} ya da, {denn} çünkü. Bunlardan sonra cümle normal devam eder: "
           "{Ich koche gern, aber ich backe nicht gern.}", show="r0", hl="r0")
    s.step("İkinci grup: {deshalb} bu yüzden, {dann} sonra, {danach} ondan sonra, {außerdem} ayrıca. "
           "Bunlardan sonra fiil hemen gelir: {Deshalb schlafe ich am Sonntag lange.}", show="r1", hl="r1")
    s.step("Üçüncü grup: {weil} çünkü. {weil} ile fiil en sona gider! Bu sana tanıdık gelecek, çünkü Türkçede de fiil sonda: "
           "{Ich lerne Deutsch, weil ich in Deutschland wohne.} Almanya'da oturduğum için.", show="r2", hl="r2")
    s.step("Kolay bir ipucu: {denn} ve {weil} aynı anlama gelir. Eğer {weil} zor gelirse, {denn} kullan: "
           "{Ich lerne Deutsch, denn ich wohne in Deutschland.}")
    out.append(s)

    s = Slide("table", **ch, h="Wie oft?", ht="Ne sıklıkla?", cols=["Deutsch", "Türkçe", "Beispiel"], cls=["big", "tr", "de"], fs=34, rows=[
        ["immer", "her zaman", "Ich trinke immer Tee zum Frühstück."],
        ["meistens", "çoğunlukla", "Am Sonntag koche ich meistens."],
        ["oft", "sık sık", "Ich gehe oft spazieren."],
        ["manchmal", "bazen", "Manchmal gehen wir ins Kino."],
        ["selten", "nadiren", "Ich esse selten im Restaurant."],
        ["nie", "asla", "Ich rauche nie."],
    ])
    s.step("Kendi hayatını anlatırken bu kelimeler çok işine yarar. Ne sıklıkla bir şey yaptığını söylerler.")
    for i, r in enumerate(s.data["rows"]):
        s.step(f"{{s:{r[0]}}} {r[1]}. {{f:{r[2]}}}", show=f"r{i}", hl=f"r{i}")
    out.append(s)

    s = Slide("table", **ch, h="gern · lieber · am liebsten", ht="Sevmek · daha çok sevmek · en çok sevmek", cols=["Deutsch", "Türkçe", "Beispiel"],
              cls=["big", "tr", "de"], fs=38, rows=[
                  ["gern", "severek", "Ich trinke gern Kaffee."],
                  ["lieber", "daha çok severek", "Aber ich trinke lieber Tee."],
                  ["am liebsten", "en çok severek", "Am liebsten trinke ich türkischen Tee."],
              ])
    s.step("Sevdiğin şeyleri anlatmak için üç basamak var.")
    for i, r in enumerate(s.data["rows"]):
        s.step(f"{{s:{r[0]}}} {r[1]}. {{f:{r[2]}}}", show=f"r{i}", hl=f"r{i}")
    s.step("{gern}, {lieber} ve {am liebsten} fiilden sonra gelir. Ama {am liebsten} çoğu zaman cümlenin başında durur: "
           "{f:Am liebsten trinke ich türkischen Tee.}")
    out.append(s)

    s = Slide("table", **ch, h="Perfekt mit haben", ht="Geçmiş zaman: haben + Partizip II (sonda)",
              cols=["Infinitiv", "Perfekt", "Türkçe"], cls=["de", "big", "tr"], fs=34, rows=[
                  ["machen", "ich habe … gemacht", "yaptım"],
                  ["kaufen", "ich habe … gekauft", "satın aldım"],
                  ["besuchen", "ich habe … besucht", "ziyaret ettim"],
                  ["essen", "ich habe … gegessen", "yedim"],
                  ["treffen", "ich habe … getroffen", "buluştum"],
              ])
    s2 = Slide("table", **ch, h="Perfekt mit sein", ht="Hareket bildiren fiiller: sein + Partizip II",
               cols=["Infinitiv", "Perfekt", "Türkçe"], cls=["de", "big", "tr"], fs=38, rows=[
                   ["gehen", "ich bin … gegangen", "gittim (yürüyerek)"],
                   ["fahren", "ich bin … gefahren", "gittim (araçla)"],
                   ["fliegen", "ich bin … geflogen", "uçtum"],
               ])
    s.step("Anlatırken geçmişten de bahsetmek iyi bir izlenim bırakır. Mesela geçen hafta sonu ne yaptın? "
           "Bunun için konuşmada {Perfekt} kullanılır. Türkçedeki di li geçmiş zaman gibi.")
    s.step("Kural: {haben} ya da {sein} ikinci sırada, asıl fiil en sonda. Bu ikinci fiile {Partizip zwei} denir. "
           "Çoğunlukla başına ge eki gelir: {machen}, {gemacht}.")
    perf = [("machen", "Ich habe einen Kuchen gemacht."), ("kaufen", "Ich habe ein Kleid gekauft."),
            ("besuchen", "Ich habe meine Freundin besucht."), ("essen", "Wir haben Pizza gegessen."),
            ("treffen", "Ich habe Freunde getroffen.")]
    for i, (r, (_, ex)) in enumerate(zip(s.data["rows"], perf)):
        s.step(f"{{s:{r[0]}}} {{{ex}}} [rep]", show=f"r{i}", hl=f"r{i}")
    out.append(s)
    s2.step("Dikkat: Hareket bildiren fiiller, yani bir yerden bir yere gitmek, {haben} değil {sein} ile kullanılır.")
    for i, (r, ex) in enumerate(zip(s2.data["rows"], ["Wir sind ins Kino gegangen.", "Ich bin nach Hamburg gefahren.",
                                                      "Wir sind in die Türkei geflogen."])):
        s2.step(f"{{s:{r[0]}}} {{{ex}}} [rep]", show=f"r{i}", hl=f"r{i}")
    out.append(s2)

    s = Slide("order", **ch, h="Perfekt: die Satzklammer", ht="Perfekt cümlesi: iki parça fiil, arada her şey", fs=40, rows=[
        dict(parts=[["Letztes Wochenende", "w", "1"], ["habe", "v", "2 · haben/sein"], ["ich", "s"], ["meine Freundin", "x"], ["besucht", "e", "Ende · Partizip II"], [".", "p"]],
             tr="Geçen hafta sonu arkadaşımı ziyaret ettim."),
        dict(parts=[["Am Sonntag", "w"], ["sind", "v"], ["wir", "s"], ["ins Kino", "x"], ["gegangen", "e"], [".", "p"]],
             tr="Pazar günü sinemaya gittik."),
        dict(parts=[["Gestern", "w"], ["habe", "v"], ["ich", "s"], ["Mantı", "x"], ["gekocht", "e"], [".", "p"]],
             tr="Dün mantı pişirdim."),
    ])
    s.step("Perfekt cümlesinde fiil iki parça olur. Bir parça ikinci sırada, diğeri en sonda. Arada her şey var. "
           "Bir kıskaç gibi düşün.")
    s.step("{Letztes Wochenende habe ich meine Freundin besucht.}", show="r0", hl="r0")
    s.step("{Am Sonntag sind wir ins Kino gegangen.}", show="r1", hl="r1")
    s.step("{Gestern habe ich Manti gekocht.} Bu üç kelimeyi de öğren: {gestern} dün, {letzte Woche} geçen hafta, "
           "{letztes Wochenende} geçen hafta sonu.", show="r2", hl="r2")
    out.append(s)

    # Musterantwort 1
    paras = [
        dict(tag="Anfang", de="Ich erzähle von meinem Wochenende. Am Wochenende habe ich endlich Zeit für meine Familie und für mich.",
             tr="Hafta sonumdan bahsediyorum. Hafta sonu sonunda ailem ve kendim için zamanım oluyor.", kw=None),
        dict(tag="Familie?", de="Am Samstag frühstücke ich lange mit meiner Familie. Wir essen Brot, Käse, Oliven und Eier, "
                                 "und wir trinken <i>natürlich</i> türkischen Tee.",
             tr="Cumartesi ailemle uzun bir kahvaltı yaparım. Ekmek, peynir, zeytin ve yumurta yeriz, tabii ki Türk çayı içeriz.", kw=0),
        dict(tag="Einkaufen?", de="<i>Danach</i> gehe ich einkaufen. Ich kaufe <i>meistens</i> im Supermarkt ein, "
                                   "<i>aber</i> Obst und Gemüse kaufe ich auf dem Markt, <i>weil</i> sie dort frischer sind.",
             tr="Sonra alışverişe giderim. Çoğunlukla süpermarketten alırım, ama meyve ve sebzeyi pazardan alırım, çünkü orada daha taze.", kw=3),
        dict(tag="Sport?", de="Am Sonntagmorgen gehe ich <i>oft</i> joggen. Sport ist wichtig für mich, <i>denn</i> ich sitze "
                               "in der Woche sehr viel.",
             tr="Pazar sabahı sık sık koşuya giderim. Spor benim için önemli, çünkü hafta içi çok oturuyorum.", kw=2),
        dict(tag="Freunde?", de="Am Nachmittag treffe ich <i>manchmal</i> Freunde. Wir trinken Kaffee oder gehen spazieren. "
                                 "Letzten Sonntag <i>sind</i> wir zusammen ins Kino <i>gegangen</i>. Das war sehr schön!",
             tr="Öğleden sonra bazen arkadaşlarla buluşurum. Kahve içeriz ya da yürüyüşe çıkarız. Geçen pazar birlikte sinemaya gittik. Çok güzeldi!", kw=1),
        dict(tag="Schluss", de="Ich finde mein Wochenende immer zu kurz!", tr="Bence hafta sonum hep çok kısa!", kw=None),
    ]
    s = Slide("card2", **ch, h="Musterantwort 1", ht="Örnek cevap 1 · Dinle, oku, anla", q="Was machen Sie am Wochenende?",
              qTr="Hafta sonu ne yaparsınız?", kws=kws, paras=paras, fs=36)
    s.step("Şimdi bu kart için tam bir örnek cevap dinleyelim. Renkli kelimelere dikkat et: bağlaçlar ve sıklık kelimeleri.")
    done = []
    for i, p in enumerate(paras):
        txt = p["de"].replace("<i>", "").replace("</i>", "")
        s.step(f"{{f:{txt}}} [p:0.4] {p['tr']}", para=i, kwon=p["kw"], kwdone=list(done), hl=f"p{i}")
        if p["kw"] is not None:
            done.append(p["kw"])
    s.step("Dört anahtar kelimenin hepsi kullanıldı. Bağlaçlar var, sıklık kelimeleri var, bir de geçmiş zaman cümlesi var. "
           "Bu çok iyi bir cevap!", para=len(paras) - 1, kwon=None, kwdone=[0, 1, 2, 3])
    out.append(s)

    s = Slide("dialog", **ch, h="Die Frage danach", ht="Konuşmadan sonraki kısa soru", fs=36, max=4,
              people={"A": {"name": "Elif", "icon": I["woman"]}, "P": {"name": "Prüfer", "icon": I["eyes"]}},
              lines=[
                  dict(who="P", de="Und was machen Sie am Sonntagabend?", tr="Peki pazar akşamı ne yaparsınız?"),
                  dict(who="A", de="Am Sonntagabend bin ich meistens zu Hause. Ich koche und sehe ein bisschen fern.",
                       tr="Pazar akşamı çoğunlukla evdeyim. Yemek yaparım ve biraz televizyon izlerim."),
              ])
    s.step("Konuşmadan sonra kısa bir soru gelebilir. Mesela:")
    s.step("{Und was machen Sie am Sonntagabend?}", show="l0", hl="l0")
    s.step("İki kısa cümle yeterli: {f:Am Sonntagabend bin ich meistens zu Hause. Ich koche und sehe ein bisschen fern.}",
           show="l1", hl="l1")
    out.append(s)

    # Musterantwort 2
    kws2 = [["Frühstück?", "kahvaltı"], ["Mittagessen?", "öğle yemeği"], ["Kochen?", "yemek yapmak"], ["Restaurant?", "restoran"]]
    paras2 = [
        dict(tag="Anfang", de="Ich esse sehr gern und ich koche auch gern.", tr="Yemek yemeyi çok severim, yemek yapmayı da severim.", kw=None),
        dict(tag="Frühstück?", de="Zum Frühstück esse ich <i>meistens</i> Brot mit Käse, Tomaten und Gurken. Dazu trinke ich <i>immer</i> schwarzen Tee.",
             tr="Kahvaltıda çoğunlukla peynirli ekmek, domates ve salatalık yerim. Yanında her zaman siyah çay içerim.", kw=0),
        dict(tag="Mittagessen?", de="Mittags habe ich nicht viel Zeit. <i>Deshalb</i> esse ich oft nur eine Suppe oder einen Salat.",
             tr="Öğlenleri pek vaktim olmaz. Bu yüzden çoğu zaman sadece bir çorba ya da salata yerim.", kw=1),
        dict(tag="Kochen?", de="Abends koche ich für meine Familie. <i>Am liebsten</i> koche ich türkische Gerichte, zum Beispiel Linsensuppe oder Mantı.",
             tr="Akşamları ailem için yemek yaparım. En çok Türk yemekleri yapmayı severim, mesela mercimek çorbası ya da mantı.", kw=2),
        dict(tag="Restaurant?", de="Wir gehen <i>selten</i> ins Restaurant, <i>weil</i> es teuer ist. <i>Aber</i> letzten Monat <i>haben</i> wir italienisch <i>gegessen</i>. Die Pizza war super!",
             tr="Restorana nadiren gideriz, çünkü pahalı. Ama geçen ay İtalyan yemeği yedik. Pizza harikaydı!", kw=3),
    ]
    s = Slide("card2", **ch, h="Musterantwort 2", ht="Örnek cevap 2", q="Was essen und trinken Sie gern?",
              qTr="Neler yiyip içmeyi seversiniz?", kws=kws2, paras=paras2, fs=36)
    s.step("İkinci örnek. Kart: {Was essen und trinken Sie gern?} Anahtar kelimeler: {Frühstück?} {Mittagessen?} {Kochen?} {Restaurant?}")
    done = []
    for i, p in enumerate(paras2):
        txt = de_say(p["de"].replace("<i>", "").replace("</i>", ""))
        s.step(f"{{f:{txt}}} [p:0.4] {p['tr']}", para=i, kwon=p["kw"], kwdone=list(done), hl=f"p{i}")
        if p["kw"] is not None:
            done.append(p["kw"])
    s.step("Yine dört kelime, bağlaçlar, sıklık kelimeleri ve bir geçmiş zaman cümlesi. Bu kalıbı her karta uygulayabilirsin.",
           para=len(paras2) - 1, kwon=None, kwdone=[0, 1, 2, 3])
    out.append(s)

    s = Slide("table", **ch, h="Nützliche Sätze für Teil 2", ht="İkinci bölüm için kullanışlı cümleler", cols=["Deutsch", "Türkçe"],
              cls=["de", "tr"], fs=32, rows=[
                  ["Ich erzähle von …", "… hakkında anlatıyorum."],
                  ["Zuerst … · Dann … · Danach … · Am Ende …", "Önce … · Sonra … · Ondan sonra … · En sonunda …"],
                  ["Das macht mir Spaß.", "Bu bana keyif veriyor."],
                  ["Das finde ich sehr wichtig.", "Bunu çok önemli buluyorum."],
                  ["Das gefällt mir (nicht).", "Bunu beğeniyorum (beğenmiyorum)."],
                  ["Zum Beispiel …", "Mesela …"],
                  ["In der Türkei ist das anders: …", "Türkiye'de bu farklı: …"],
              ])
    s.step("Her kartta kullanabileceğin cümleler. Dinle ve tekrar et.")
    say = ["Ich erzähle von meiner Familie.", "Zuerst frühstücke ich, dann gehe ich einkaufen.", "Das macht mir Spaß.",
           "Das finde ich sehr wichtig.", "Das gefällt mir.", "Zum Beispiel koche ich gern Suppe.",
           "In der Türkei ist das anders."]
    for i, x in enumerate(say):
        s.step(f"{{s:{x}}} [rep]", show=f"r{i}", hl=f"r{i}")
    s.step("Son cümle çok kullanışlı: Türkiye ile karşılaştırma yapmak. Bu konuşmanı kişisel ve ilginç yapar.")
    out.append(s)

    s = Slide("list", **ch, h="Häufige Themen in Teil 2", ht="İkinci bölümde sık çıkan konular – evde hazırla!", cols=2, fs=30, items=[
        dict(icon=I["sun"], de="Was machen Sie in Ihrer Freizeit?", tr="Boş zamanınızda ne yaparsınız?"),
        dict(icon=I["home"], de="Wie wohnen Sie?", tr="Nasıl bir evde oturuyorsunuz?"),
        dict(icon=I["cake"], de="Wie feiern Sie Ihren Geburtstag?", tr="Doğum gününüzü nasıl kutlarsınız?"),
        dict(icon=I["luggage"], de="Was machen Sie im Urlaub?", tr="Tatilde ne yaparsınız?"),
        dict(icon=I["bus"], de="Wie kommen Sie zur Arbeit / zum Kurs?", tr="İşe / kursa nasıl gidiyorsunuz?"),
        dict(icon=I["cart"], de="Wo kaufen Sie ein?", tr="Nereden alışveriş yaparsınız?"),
        dict(icon=I["phone"], de="Wie benutzen Sie das Handy?", tr="Cep telefonunu nasıl kullanıyorsunuz?"),
        dict(icon=I["book"], de="Wie lernen Sie Deutsch?", tr="Almancayı nasıl öğreniyorsunuz?"),
    ])
    s.step("İkinci bölümde sık çıkan konular bunlar. Her biri için evde dört anahtar kelime düşün ve bir dakika konuşmayı dene.")
    for i, it in enumerate(s.data["items"]):
        s.step(f"{{{it['de'].replace(' / ', ' oder ')}}}", show=f"i{i}", hl=f"i{i}")
    out.append(s)

    # Übungen
    s = Slide("exercise", **ch, h="Übung 3: Satzbau", ht="Alıştırma 3: Cümleyi doğru kur!", ins="Parçalardan doğru cümleyi kur ve yüksek sesle söyle",
              prompt={"de": "Am Wochenende · ich · schlafen · lange"})
    s.step("Şimdi alıştırma! Parçalardan doğru bir cümle kur. İpucu: Cümle zamanla başlıyor.")
    out.append(s)
    tasks = [
        ("Am Wochenende · ich · schlafen · lange", "Am Wochenende schlafe ich lange.", "Hafta sonu uzun uyurum."),
        ("Danach · ich · trinken · einen Kaffee", "Danach trinke ich einen Kaffee.", "Sonra bir kahve içerim."),
        ("Ich lerne Deutsch, · weil · ich · in Deutschland · arbeiten möchte",
         "Ich lerne Deutsch, weil ich in Deutschland arbeiten möchte.", "Almanca öğreniyorum, çünkü Almanya'da çalışmak istiyorum."),
        ("Gestern · ich · meine Mutter · anrufen (Perfekt)", "Gestern habe ich meine Mutter angerufen.", "Dün annemi aradım."),
        ("Letzten Sommer · wir · in die Türkei · fliegen (Perfekt)", "Letzten Sommer sind wir in die Türkei geflogen.", "Geçen yaz Türkiye'ye uçtuk."),
    ]
    for i, (p, a, t) in enumerate(tasks):
        s = Slide("exercise", **ch, h="Übung 3: Satzbau", ht=f"Alıştırma 3 · {i + 1}/{len(tasks)}",
                  ins="Parçalardan doğru cümleyi kur ve yüksek sesle söyle", prompt={"de": p, "fs": 48}, sol={"de": a, "tr": t, "fs": 46})
        hint = {3: "İpucu: {anrufen} fiilinin {Partizip} hali {angerufen}. ", 4: "İpucu: {fliegen} hareket bildirir. "}.get(i, "")
        s.step(f"{hint}[think:12]")
        s.step(f"[ding] {{{a}}} [rep]", show="sol")
        out.append(s)

    s = Slide("card2", **ch, h="Übung 4: Jetzt du! Erzähl 1 Minute.", ht="Alıştırma 4: Şimdi sen! Bir dakika anlat.",
              q="Was machen Sie in Ihrer Freizeit?", qTr="Boş zamanınızda ne yaparsınız?",
              kws=[["Sport?", "spor"], ["Musik?", "müzik"], ["Freunde?", "arkadaşlar"], ["Handy?", "cep telefonu"]], sfs=30, side=[
                  dict(icon=I["memo"], de="Anfang: Ich erzähle von meiner Freizeit.", tr="Giriş cümlesi"),
                  dict(icon=I["question"], de="Was? · Wann? · Mit wem? · Warum?", tr="Her kelime için 2–3 cümle"),
                  dict(icon=I["link"], de="zuerst · dann · aber · weil · denn", tr="Bağlaçlar"),
                  dict(icon=I["clock"], de="Letzte Woche habe ich …", tr="Bir geçmiş zaman cümlesi"),
              ])
    s.step("Şimdi gerçek bir sınav gibi! Kart: {Was machen Sie in Ihrer Freizeit?} Anahtar kelimeler: {Sport?} {Musik?} {Freunde?} {Handy?} "
           "Sağdaki planı kullan. Bir dakikan var. Başla!", show=["i0", "i1", "i2", "i3"])
    s.step("[speak:60]", mode=None)
    s.step("[ding] Süre doldu! Bravo. İstersen videoyu geri sar ve bir kez daha dene. Her seferinde daha kolay olacak.")
    out.append(s)
    return out


# ======================================================================================
# 3  Teil 3 – Gemeinsam etwas planen
# ======================================================================================
CAL_A = {"name": "Elif", "icon": I["woman"], "ev": [
    [8, 9, "Joggen", I["run"]], [9, 10, "Frühstück mit Familie", I["coffee"]], [10, 12, "Deutschkurs", I["school"]],
    [15.5, 17, "Friseur", I["hair"]], [18, 20, "Abendessen mit Gästen", I["cook"]]]}
CAL_B = {"name": "Markus", "icon": I["man"], "ev": [
    [10, 11, "Auto waschen", I["car"]], [11.5, 13, "Fußball", I["ball"]], [13, 14, "Mittagessen (Eltern)", I["food"]],
    [16, 18, "Wohnung aufräumen", I["broom"]], [19, 20, "Kino mit Tom", I["movie"]]]}


def kapitel_3():
    out = []
    ch = C(T3, I["cal"])
    s = Slide("title", chapter="Teil 3 – Gemeinsam etwas planen", icon=I["cal"], kick="TEIL 3", big="Gemeinsam etwas planen",
              bigtr="Birlikte bir şey planla",
              chips=[[I["memo"], "Ablauf"], [I["clock"], "Uhrzeiten"], [I["pin"], "um · am · von … bis"],
                     [I["puzzle"], "müssen · können"], [I["chat"], "Redemittel"], [I["handshake"], "Musterdialog"], [I["muscle"], "Übungen"]])
    s.step("[chord] Üçüncü bölüm: {Gemeinsam etwas planen}. Birlikte bir şey planlamak.")
    s.step("Bu bölümde işleyişi, saatleri, zaman edatlarını, önemli fiilleri, kalıp cümleleri, örnek bir diyaloğu ve alıştırmaları göreceğiz.",
           show=[f"c{i}" for i in range(7)])
    out.append(s)

    s = Slide("list", **ch, h="So funktioniert Teil 3", ht="Üçüncü bölüm nasıl işliyor?", fs=34, items=[
        dict(num="1", de="Eine Aufgabe: „Sie möchten am Samstag zusammen ein Geschenk kaufen.“",
             tr="Bir görev alırsınız: Cumartesi birlikte bir hediye almak istiyorsunuz."),
        dict(num="2", de="Jeder hat einen eigenen Terminkalender.", tr="Herkesin kendi takvimi var. Partnerinin takvimini görmezsin."),
        dict(num="3", de="Sie machen Vorschläge und reagieren.", tr="Öneri yaparsın, partnerinin önerisine evet ya da hayır dersin ve sebebini söylersin."),
        dict(num="4", de="Sie finden zusammen einen Termin.", tr="Sonunda ikinizin de boş olduğu bir saat bulursunuz."),
    ])
    s.step("Üçüncü bölüm nasıl işliyor?")
    s.step("Bir: Bir görev alırsınız. Mesela: {Sie möchten am Samstag zusammen ein Geschenk für eine Freundin kaufen.} "
           "Cumartesi birlikte bir arkadaşa hediye almak istiyorsunuz.", show="i0", hl="i0")
    s.step("İki: Herkesin kendi takvimi var. Bu takvim o günün planı. Partnerinin takvimini göremezsin, sadece kendininkini.",
           show="i1", hl="i1")
    s.step("Üç: Öneri yaparsın: {Hast du um zehn Uhr Zeit?} Partnerin cevap verir: {f:Nein, da habe ich einen Deutschkurs.} "
           "Sonra yeni bir öneri.", show="i2", hl="i2")
    s.step("Dört: Sonunda ikinizin de boş olduğu bir saat bulursunuz. Önemli: Burada partnerinle gerçekten konuşmak, "
           "yani soru sorup tepki vermek değerlendirilir.", show="i3", hl="i3")
    out.append(s)

    s = Slide("clocks", **ch, h="Die Uhrzeit: offiziell", ht="Resmi saat: kolay ve her zaman doğru!", cols=2, items=[
        dict(t="09:00", i="neun Uhr", tr="saat dokuz"),
        dict(t="14:00", i="vierzehn Uhr", tr="saat on dört"),
        dict(t="10:15", i="zehn Uhr fünfzehn", tr="on onbeş"),
        dict(t="16:30", i="sechzehn Uhr dreißig", tr="on altı otuz"),
    ])
    s.step("Üçüncü bölümde saatleri doğru söylemek çok önemli. Almancada saati söylemenin iki yolu var: resmi ve günlük.")
    s.step("Resmi yol çok kolay: önce saat, sonra {Uhr}, sonra dakika. {neun Uhr}. Saat dokuz.", show="t0", hl="t0")
    s.step("{vierzehn Uhr}. Öğleden sonra için yirmi dört saat kullanılır.", show="t1", hl="t1")
    s.step("{zehn Uhr fünfzehn}. Saat, {Uhr}, sonra dakika.", show="t2", hl="t2")
    s.step("{sechzehn Uhr dreißig}. Bu yol sınavda her zaman doğru. Emin değilsen, resmi saati kullan!", show="t3", hl="t3")
    out.append(s)

    s = Slide("clocks", **ch, h="Die Uhrzeit: im Alltag", ht="Günlük konuşmada saat", cols=3, items=[
        dict(t="10:15", i="Viertel nach zehn", tr="onu çeyrek geçiyor"),
        dict(t="10:45", i="Viertel vor elf", tr="on bire çeyrek var"),
        dict(t="10:10", i="zehn nach zehn", tr="onu on geçiyor"),
        dict(t="10:50", i="zehn vor elf", tr="on bire on var"),
        dict(t="10:30", i="halb elf", tr="on buçuk  (DİKKAT!)"),
        dict(t="14:30", i="halb drei", tr="iki buçuk  (DİKKAT!)"),
    ])
    s.step("Günlük konuşmada Almanlar saati Türkçeye çok benzer şekilde söyler. İyi haber!")
    s.step("{Viertel nach zehn}. Onu çeyrek geçiyor. {nach} geçiyor demek.", show="t0", hl="t0")
    s.step("{Viertel vor elf}. On bire çeyrek var. {vor} var demek. Tıpkı Türkçedeki gibi!", show="t1", hl="t1")
    s.step("{zehn nach zehn}. Onu on geçiyor.", show="t2", hl="t2")
    s.step("{zehn vor elf}. On bire on var.", show="t3", hl="t3")
    s.step("Ama şimdi çok dikkat! {halb elf}. Bu on bir buçuk değil! On buçuk demek. "
           "Almanca mantık şöyle: on bire yarım saat var.", show="t4", hl="t4")
    s.step("{halb drei}. Bu da iki buçuk demek, on dört otuz. Yani {halb} dediğinde, bir saat geri git. "
           "Türkler bunu çok sık karıştırır. Emin değilsen resmi saati kullan: {vierzehn Uhr dreißig}.", show="t5", hl="t5")
    out.append(s)

    s = Slide("table", **ch, h="Wann? · um, am, von … bis …", ht="Zaman edatları", cols=["Deutsch", "Beispiel", "Türkçe"],
              cls=["big", "de", "tr"], fs=31, rows=[
                  ["um", "um zehn Uhr", "saat onda"],
                  ["am", "am Samstag · am Vormittag · am Abend", "cumartesi · öğleden önce · akşam"],
                  ["von … bis …", "von neun bis elf Uhr", "dokuzdan on bire kadar"],
                  ["ab", "ab fünfzehn Uhr", "saat on beşten itibaren"],
                  ["vor / nach", "vor dem Kurs · nach dem Mittagessen", "kurstan önce · öğle yemeğinden sonra"],
                  ["zwischen", "zwischen zwölf und zwei", "on iki ile iki arasında"],
              ])
    s.step("Zaman söylemek için küçük kelimeler: zaman edatları.")
    ex = ["{um} saat için: {um zehn Uhr}.", "{am} günler ve günün bölümleri için: {am Samstag}, {am Vormittag}, {am Abend}.",
          "{von bis} bir saatten bir saate kadar: {von neun bis elf Uhr}.", "{ab} itibaren: {ab fünfzehn Uhr habe ich Zeit.}",
          "{vor} önce, {nach} sonra: {vor dem Kurs}, {nach dem Mittagessen}.", "{zwischen} arasında: {zwischen zwölf und zwei}."]
    for i, e in enumerate(ex):
        s.step(e, show=f"r{i}", hl=f"r{i}")
    out.append(s)

    s = Slide("table", **ch, h="Die Tageszeiten", ht="Günün bölümleri", cols=["Deutsch", "Türkçe", "Uhrzeit"], cls=["de", "tr", "x"],
              fs=33, rows=[
                  ["der Morgen · am Morgen", "sabah", "6–9 Uhr"],
                  ["der Vormittag · am Vormittag", "öğleden önce", "9–12 Uhr"],
                  ["der Mittag · am Mittag", "öğle", "12–14 Uhr"],
                  ["der Nachmittag · am Nachmittag", "öğleden sonra", "14–18 Uhr"],
                  ["der Abend · am Abend", "akşam", "18–22 Uhr"],
                  ["die Nacht · in der Nacht", "gece", "22–6 Uhr"],
              ])
    s.step("Günün bölümleri. Hepsi {am} ile kullanılır, sadece gece {in der Nacht}.")
    for i, r in enumerate(s.data["rows"]):
        s.step(f"{{s:{r[0].split(' · ')[1]}}} {r[1]}.", show=f"r{i}", hl=f"r{i}")
    out.append(s)

    s = Slide("order", **ch, h="Termine nennen: müssen, können, trennbare Verben", ht="Takvimden cümle kurmak", fs=38, rows=[
        dict(parts=[["Um neun Uhr", "w", "1"], ["muss", "v", "2 · Modalverb"], ["ich", "s"], ["arbeiten", "e", "Ende · Infinitiv"], [".", "p"]],
             tr="Saat dokuzda çalışmak zorundayım."),
        dict(parts=[["Am Nachmittag", "w"], ["kann", "v"], ["ich", "s"], ["leider nicht", "x"], [".", "p"]],
             tr="Öğleden sonra maalesef olmaz (yapamam)."),
        dict(parts=[["Um zehn Uhr", "w"], ["kaufe", "v", "einkaufen"], ["ich", "s"], ["ein", "e", "Ende!"], [".", "p"]],
             tr="Saat onda alışveriş yapıyorum.", note="einkaufen · aufräumen · abholen · anrufen: ön ek sona gider"),
    ])
    s.step("Takvimdeki randevuları söylemek için bu cümle kalıpları çok önemli.")
    s.step("{müssen} zorunda olmak. {Um neun Uhr muss ich arbeiten.} {muss} ikinci sırada, asıl fiil {arbeiten} en sonda.",
           show="r0", hl="r0")
    s.step("{können} yapabilmek. {Am Nachmittag kann ich leider nicht.} Öğleden sonra maalesef olmaz. Bu cümle çok kullanışlı!",
           show="r1", hl="r1")
    s.step("Ayrılabilen fiiller: {einkaufen} alışveriş yapmak. Cümlede ön ek en sona gider: {Um zehn Uhr kaufe ich ein.} "
           "Aynısı: {aufräumen} toplamak, {abholen} almaya gitmek, {anrufen} telefon etmek.", show="r2", hl="r2")
    out.append(s)

    groups = [
        dict(icon=I["bulb"], de="Vorschlag machen", tr="öneri yapmak", color="var(--blue)", items=[
            ["Hast du um zehn Uhr Zeit?", "Saat onda vaktin var mı?"],
            ["Wollen wir uns um zwei treffen?", "Saat ikide buluşalım mı?"],
            ["Wie wäre es um drei Uhr?", "Saat üçe ne dersin?"],
            ["Geht es bei dir am Nachmittag?", "Öğleden sonra senin için olur mu?"]]),
        dict(icon=I["ok"], de="Ja sagen", tr="kabul etmek", color="var(--green)", items=[
            ["Ja, das passt mir gut.", "Evet, bana uyar."],
            ["Gute Idee!", "İyi fikir!"],
            ["Einverstanden.", "Anlaştık."],
            ["Ja, da habe ich Zeit.", "Evet, o saatte vaktim var."]]),
        dict(icon=I["no"], de="Nein sagen + Grund", tr="reddetmek + sebep", color="var(--red)", items=[
            ["Tut mir leid, da kann ich nicht.", "Üzgünüm, o saatte olmaz."],
            ["Da habe ich leider keine Zeit.", "Maalesef o saatte vaktim yok."],
            ["Da muss ich arbeiten.", "O saatte çalışmam lazım."],
            ["Da habe ich einen Termin beim Arzt.", "O saatte doktor randevum var."]]),
    ]
    s = Slide("redemittel", **ch, h="Redemittel 1", ht="Kalıp cümleler: önermek, kabul etmek, reddetmek", cols=3, fs=29, groups=groups)
    s.step("Şimdi üçüncü bölümün kalıp cümleleri. Almancada: {Redemittel}. Bunları mutlaka ezberle!")
    intro = ["Önce öneri yapmak için.", "Kabul etmek için.", "Reddetmek için. Önemli: hayır dediğinde sebebini de söyle."]
    for gi, g in enumerate(groups):
        s.step(intro[gi], show=f"g{gi}")
        for pi, p in enumerate(g["items"]):
            s.step(f"{{s:{p[0]}}} [rep]", show=f"p{gi}_{pi}", hl=f"p{gi}_{pi}")
    out.append(s)

    groups2 = [
        dict(icon=I["repeat"], de="Neuer Vorschlag", tr="karşı öneri", color="var(--amber)", items=[
            ["Und um zwölf? Geht das?", "Peki on ikide? Olur mu?"],
            ["Hast du vielleicht später Zeit?", "Belki daha sonra vaktin var mı?"],
            ["Ich habe erst ab drei Uhr Zeit.", "Ancak saat üçten itibaren vaktim var."],
            ["Und was machst du am Vormittag?", "Peki öğleden önce ne yapıyorsun?"]]),
        dict(icon=I["handshake"], de="Abschluss", tr="anlaşmak ve bitirmek", color="var(--teal)", items=[
            ["Also, wir treffen uns um zwei Uhr.", "Yani saat ikide buluşuyoruz."],
            ["Wo treffen wir uns?", "Nerede buluşalım?"],
            ["Vor dem Kaufhaus.", "Mağazanın önünde."],
            ["Super, dann bis Samstag!", "Süper, o zaman cumartesiye kadar!"]]),
    ]
    s = Slide("redemittel", **ch, h="Redemittel 2", ht="Kalıp cümleler: karşı öneri ve anlaşma", cols=2, fs=31, groups=groups2)
    s.step("Ve iki grup daha.")
    intro = ["Yeni bir öneri yapmak için. Sadece hayır deme, hemen yeni bir saat öner!",
             "Anlaşmak ve konuşmayı bitirmek için. Sonunda anlaştığınız saati tekrar söyle."]
    for gi, g in enumerate(groups2):
        s.step(intro[gi], show=f"g{gi}")
        for pi, p in enumerate(g["items"]):
            s.step(f"{{s:{p[0]}}} [rep]", show=f"p{gi}_{pi}", hl=f"p{gi}_{pi}")
    out.append(s)

    # Musterdialog mit Kalendern
    lines = [
        dict(who="B", de="Hallo Elif! Wir wollen am Samstag ein Geschenk für Anna kaufen. Wann hast du Zeit? Geht es um neun Uhr?",
             tr="Merhaba Elif! Cumartesi Anna için hediye almak istiyoruz. Ne zaman vaktin var? Saat dokuzda olur mu?"),
        dict(who="A", de="Um neun? Tut mir leid, da frühstücke ich mit meiner Familie. Und von zehn bis zwölf habe ich Deutschkurs.",
             tr="Dokuzda mı? Üzgünüm, o saatte ailemle kahvaltı yapıyorum. Ondan on ikiye kadar da Almanca kursum var."),
        dict(who="A", de="Hast du um zwölf Uhr Zeit?", tr="Saat on ikide vaktin var mı?"),
        dict(who="B", de="Nein, um zwölf kann ich leider nicht. Da spiele ich Fußball. Und danach esse ich bei meinen Eltern.",
             tr="Hayır, on ikide maalesef olmaz. O saatte futbol oynuyorum. Sonra da annemlerde yemek yiyorum."),
        dict(who="B", de="Wie wäre es am Nachmittag, um zwei Uhr?", tr="Öğleden sonraya ne dersin, saat ikiye?"),
        dict(who="A", de="Um zwei? Ja, das passt mir gut! Aber um halb vier muss ich zum Friseur.",
             tr="İkide mi? Evet, bana uyar! Ama üç buçukta kuaföre gitmem lazım."),
        dict(who="B", de="Kein Problem. Dann haben wir eineinhalb Stunden Zeit. Das reicht.", tr="Sorun değil. O zaman bir buçuk saatimiz var. Yeter."),
        dict(who="A", de="Super! Wo treffen wir uns?", tr="Süper! Nerede buluşalım?"),
        dict(who="B", de="Vor dem Kaufhaus am Marktplatz?", tr="Meydandaki mağazanın önünde?"),
        dict(who="A", de="Einverstanden. Also, bis Samstag um zwei Uhr!", tr="Anlaştık. O zaman cumartesi saat ikide görüşürüz!"),
    ]
    people = {"A": {"name": "Elif", "icon": I["woman"]}, "B": {"name": "Markus", "icon": I["man"]}}
    s = Slide("calendar", **ch, task="<b>Aufgabe:</b> Sie möchten am Samstag zusammen ein Geschenk für Anna kaufen. Wann haben Sie beide Zeit?",
              taskTr="Görev: Cumartesi birlikte Anna'ya hediye almak istiyorsunuz. İkinizin de ne zaman vakti var?",
              A=CAL_A, B=CAL_B, day="Samstag · cumartesi", lines=lines, people=people, max=2, fs=28, rowh=52)
    s.step("Şimdi tam bir örnek. Solda Elif'in takvimi, ortada Markus'un takvimi. Normalde partnerinin takvimini göremezsin. "
           "Burada ikisini birlikte gösteriyoruz ki konuşmayı takip edebilesin.")
    s.step("Görev: {Sie möchten am Samstag zusammen ein Geschenk für Anna kaufen. Wann haben Sie beide Zeit?}")
    marks = [
        dict(band=[["B", 9, 10, True]]),
        dict(band=[["A", 9, 10, False], ["A", 10, 12, False]], x=[["A", 9], ["A", 10]]),
        dict(band=[["A", 12, 13, True]], x=[]),
        dict(band=[["B", 11.5, 14, False]], x=[["B", 11.5], ["B", 13]]),
        dict(band=[["B", 14, 15.5, True]], x=[]),
        dict(band=[["A", 14, 15.5, True], ["A", 15.5, 17, False]], x=[["A", 15.5]]),
        dict(band=[["*", 14, 15.5, True]], x=[]),
        dict(), dict(), dict(),
    ]
    voice = {"A": "f:", "B": ""}
    for i, (l, m) in enumerate(zip(lines, marks)):
        s.step(f"{{{voice[l['who']]}{l['de']}}}", show=f"l{i}", hl=f"l{i}", **m)
    s.step("Gördüğün gibi, ikisinin de boş olduğu zaman: saat ikiden üç buçuğa kadar. "
           "Her hayırdan sonra bir sebep söylendi ve hemen yeni bir öneri yapıldı. Sonunda da buluşma yeri konuşuldu.",
           band=[["*", 14, 15.5, True]], x=[])
    out.append(s)

    s = Slide("list", **ch, h="Tipps für Teil 3", ht="Üçüncü bölüm için ipuçları", fs=33, items=[
        dict(icon=I["no"], de="Nicht nur „Nein“ sagen: immer einen Grund nennen!", tr="Sadece hayır deme. Takvimdeki sebebi söyle: Da muss ich arbeiten."),
        dict(icon=I["repeat"], de="Sofort einen neuen Vorschlag machen", tr="Hayır dedikten sonra hemen yeni bir saat öner."),
        dict(icon=I["ear"], de="Auf den Partner reagieren", tr="Partnerini dinle: Ah, schade! · Kein Problem. · Super!"),
        dict(icon=I["handshake"], de="Am Ende zusammenfassen", tr="Sonunda anlaşmayı tekrar et: Also, wir treffen uns um zwei Uhr."),
        dict(icon=I["chat"], de="Noch Zeit? Details besprechen", tr="Vakit kalırsa detayları konuş: Wo treffen wir uns? Was kaufen wir?"),
    ])
    s.step("Üçüncü bölüm için beş ipucu.")
    tips = ["Bir: Sadece {f:Nein} deme. Her zaman takviminden bir sebep söyle: {f:Da muss ich arbeiten.}",
            "İki: Hayır dedikten sonra hemen yeni bir öneri yap. Böylece konuşma akar.",
            "Üç: Partnerine tepki ver: {f:Ah, schade!} yazık. {f:Kein Problem.} sorun değil. {f:Super!}",
            "Dört: Sonunda anlaşmayı özetle: {f:Also, wir treffen uns um zwei Uhr.}",
            "Beş: Hâlâ vakit varsa detayları konuşun: {Wo treffen wir uns?} {Was kaufen wir?} {Wie viel Geld geben wir aus?}"]
    for i, t in enumerate(tips):
        s.step(t, show=f"i{i}", hl=f"i{i}")
    out.append(s)

    # Übungen
    ex_clock = [("09:30", "halb zehn", "neun Uhr dreißig"), ("07:15", "Viertel nach sieben", "sieben Uhr fünfzehn"),
                ("18:45", "Viertel vor sieben", "achtzehn Uhr fünfundvierzig"), ("13:30", "halb zwei", "dreizehn Uhr dreißig")]
    s = Slide("exercise", **ch, h="Übung 5: Wie spät ist es?", ht="Alıştırma 5: Saat kaç?", ins="Saati iki şekilde söyle: günlük ve resmi",
              prompt={"de": ex_clock[0][0], "fs": 110})
    s.step("Alıştırma! Saati gör ve iki şekilde söyle: günlük ve resmi.")
    out.append(s)
    for i, (t, inf, off) in enumerate(ex_clock):
        s = Slide("exercise", **ch, h="Übung 5: Wie spät ist es?", ht=f"Alıştırma 5 · {i + 1}/{len(ex_clock)}",
                  ins="Saati iki şekilde söyle: günlük ve resmi", prompt={"de": t, "fs": 120},
                  sol={"de": inf, "alt": "offiziell: " + off})
        s.step("[think:8]")
        s.step(f"[ding] {{{inf}}} ya da {{{off}}}", show="sol")
        out.append(s)

    cal_me = {"name": "Du · sen", "icon": I["woman"], "ev": [
        [9, 10, "Deutschkurs", I["school"]], [10, 12, "Termin beim Arzt", I["hospital"]],
        [14, 16, "Arbeit", I["work"]], [16, 18, "Tochter abholen", I["baby"]]]}
    cal_p = {"name": "Partner", "icon": I["man"], "ev": [
        [8, 10, "Arbeit", I["work"]], [11, 12, "Einkaufen", I["cart"]], [13, 15, "Fitnessstudio", I["muscle"]],
        [18, 20, "Besuch bei Oma", I["home"]]]}
    plines = [
        dict(who="B", de="Hast du um zehn Uhr Zeit?", tr="Saat onda vaktin var mı?"),
        dict(who="A", de="Nein, tut mir leid. Da habe ich einen Termin beim Arzt.", tr="Hayır, üzgünüm. O saatte doktor randevum var."),
        dict(who="B", de="Und am Nachmittag? Um zwei Uhr?", tr="Peki öğleden sonra? Saat ikide?"),
        dict(who="A", de="Da muss ich leider arbeiten. Aber um zwölf habe ich Zeit. Geht das bei dir?",
             tr="O saatte maalesef çalışmam lazım. Ama on ikide vaktim var. Senin için olur mu?"),
        dict(who="B", de="Um zwölf? Ja, das passt mir gut!", tr="On ikide mi? Evet, bana uyar!"),
    ]
    s = Slide("calendar", **ch, h="Übung 6: Antworte mit deinem Kalender", ht="Alıştırma 6: Kendi takvimine bak ve cevap ver",
              A=cal_me, B=cal_p, day="Freitag · cuma", lines=plines, people={"A": {"name": "Du", "icon": I["woman"]},
                                                                             "B": {"name": "Partner", "icon": I["man"]}},
              max=2, fs=27, rowh=40, range=[8, 20])
    s.step("Son alıştırma. Soldaki takvim senin. Partnerin sana soru soruyor. Takvimine bak ve yüksek sesle cevap ver. "
           "Sebebini de söylemeyi unutma!")
    s.step("{Hast du um zehn Uhr Zeit?}", show="l0", hl="l0", x=[["A", 10]])
    s.step("[think:9]")
    s.step("[ding] Örnek cevap: {f:Nein, tut mir leid. Da habe ich einen Termin beim Arzt.}", show="l1", hl="l1")
    s.step("{Und am Nachmittag? Um zwei Uhr?}", show="l2", hl="l2", x=[["A", 14]])
    s.step("Saat ikide çalışıyorsun. Bunu söyle ve kendin yeni bir saat öner. Takvimine bak: ne zaman boşsun? [think:12]")
    s.step("[ding] Örnek cevap: {f:Da muss ich leider arbeiten. Aber um zwölf habe ich Zeit. Geht das bei dir?}",
           show="l3", hl="l3", x=[], band=[["A", 12, 13, True]])
    s.step("{Um zwölf? Ja, das passt mir gut!}", show="l4", hl="l4", band=[["*", 12, 13, True]])
    s.step("Harika! Takvime bakarsan, ikinizin de boş olduğu tek saat on iki ile on üç arası. Bravo!")
    out.append(s)
    return out


# ======================================================================================
# 4  Aussprache
# ======================================================================================
def kapitel_4():
    out = []
    ch = C(TA, I["lips"])
    s = Slide("title", chapter="Aussprache – Telaffuz", icon=I["lips"], kick="AUSSPRACHE", big="Gut verstanden werden",
              bigtr="Telaffuz: Türkçe konuşanlar için en önemli ipuçları",
              chips=[[I["smile"], "ö · ü"], [I["ruler"], "lang · kurz"], [I["puzzle"], "ei · ie · eu"], [I["key"], "z · w · v · s"],
                     [I["run"], "sp · st"], [I["think"], "ch"], [I["music"], "r"], [I["target"], "Betonung"], [I["up"], "Melodie"]])
    s.step("[chord] Telaffuz. Almancada {Aussprache}. Sınavda telaffuz da değerlendirilir. Ama merak etme: "
           "amaç anlaşılmak, Alman gibi konuşmak değil.")
    s.step("Türkçe konuşanlar için en önemli konulara bakacağız. Her kelimeyi dinle ve tekrar et.", show=[f"c{i}" for i in range(9)])
    out.append(s)

    def tiles(h, ht, rule, items, cols=4, intro="", fs=52, outro="", rule_icon=None):
        sl = Slide("tiles", **ch, h=h, ht=ht, rule=rule, items=[dict(w=w, h=hh, t=t) for w, hh, t, _ in items], cols=cols, fs=fs,
                   ruleIcon=rule_icon)
        if intro:
            sl.step(intro)
        for i, (w, hh, t, say) in enumerate(items):
            sl.step(f"{{s:{say or w}}} [rep] {{{say or w}}}", show=f"w{i}", hl=f"w{i}")
        if outro:
            sl.step(outro)
        out.append(sl)

    tiles("Gute Nachricht: ö und ü", "İyi haber: ö ve ü Türkçede de var!",
          "Türkçedeki <b>ö</b> ve <b>ü</b> ile aynı: öğretmen, üzüm → <b>schön, Tür</b>",
          [("schön", "güzel", "", ""), ("hören", "duymak", "", ""), ("möchten", "istemek", "", ""), ("Österreich", "Avusturya", "", ""),
           ("müde", "yorgun", "", ""), ("Tür", "kapı", "", ""), ("fünf", "beş", "", ""), ("Übung", "alıştırma", "", "")],
          intro="Önce iyi bir haber! Almancadaki ö ve ü harfleri Türkçedekiyle aynı. Birçok öğrenci bunlarla zorlanır, sen zorlanmazsın!",
          fs=62)

    tiles("Lange und kurze Vokale", "Uzun ve kısa sesliler", "Uzun: <b>ie</b>, sesliden sonra <b>h</b>, çift sesli (aa, ee) · "
          "Kısa: iki ünsüzden önce (ll, tt, mm)",
          [("Miete", "uzun i: kira", "", ""), ("Mitte", "kısa i: orta", "", ""), ("wohnen", "uzun o: oturmak", "", ""),
           ("wollen", "kısa o: istemek", "", ""), ("Staat", "uzun a: devlet", "", ""), ("Stadt", "kısa a: şehir", "", ""),
           ("Ofen", "uzun o: fırın", "", ""), ("offen", "kısa o: açık", "", "")],
          intro="Türkçede sesli harfler genelde aynı uzunlukta. Almancada ise uzun ve kısa sesliler var, ve anlam değişebilir. "
                "Her çiftte önce uzun, sonra kısa sesli var. Farkı dinle.", fs=60)

    tiles("ei · ie · eu", "Harf birleşimleri: yazıldığı gibi okunmaz!",
          "<b>ei</b> = „ay“ · <b>ie</b> = uzun „i“ · <b>eu / äu</b> = „oy“ · <b>au</b> = „au“",
          [("mein", "ei = ay · benim", "", ""), ("Zeit", "ei = ay · zaman", "", ""), ("Arbeit", "ei = ay · iş", "", ""),
           ("vier", "ie = iii · dört", "", ""), ("spielen", "ie = iii · oynamak", "", ""), ("heute", "eu = oy · bugün", "", ""),
           ("Deutsch", "eu = oy · Almanca", "", ""), ("Freunde", "eu = oy · arkadaşlar", "", "")],
          intro="Şimdi Türkçe konuşanların çok sık yaptığı bir hata: harf birleşimleri. Türkçede her harf ayrı okunur. "
                "Almancada e i harfleri ay gibi, i e harfleri uzun i gibi, e u harfleri oy gibi okunur.", fs=58,
          outro="Bu iki kelimeyi karşılaştır: {Wein}, şarap, ay sesiyle. {Wien}, Viyana, uzun i sesiyle.")

    tiles("Buchstaben mit anderem Laut", "Türkçeden farklı okunan harfler",
          "<b>z</b> = ts · <b>w</b> = Türkçe v · <b>v</b> = f · <b>s</b> + sesli = Türkçe z · <b>sch</b> = ş · <b>tsch</b> = ç · <b>j</b> = y",
          [("Zeit", "z = ts", "", ""), ("zehn", "z = ts", "", ""), ("Wasser", "w = v", "", ""), ("wohnen", "w = v", "", ""),
           ("Vater", "v = f", "", ""), ("viel", "v = f", "", ""), ("Sonntag", "s = z", "", ""), ("sagen", "s = z", "", ""),
           ("Schule", "sch = ş", "", ""), ("Deutsch", "tsch = ç", "", ""), ("ja", "j = y", "", ""), ("Jahr", "j = y", "", "")],
          cols=6, fs=50,
          intro="Bazı harfler Türkçeden farklı okunur. Ze harfi ts gibi okunur. Dabılyu harfi Türkçedeki ve gibi. Ve harfi çoğunlukla fe gibi. "
                "Sesli harften önce se harfi Türkçedeki ze gibi. Se ce he birlikte ş gibi, te se ce he birlikte ç gibi, je harfi de ye gibi okunur.")

    tiles("sp · st am Wortanfang", "Kelime başında sp ve st: „şp“ ve „şt“ – önüne ı ekleme!",
          "<b>Sport</b> = „şport“, <b>Ispor</b> değil! · <b>Stadt</b> = „ştat“, <b>Istat</b> değil!",
          [("Sport", "şport", "", ""), ("spielen", "şpiilın", "", ""), ("sprechen", "şprehın", "", ""), ("Spaß", "şpaas", "", ""),
           ("Stadt", "ştat", "", ""), ("Straße", "ştraase", "", ""), ("Stunde", "ştunde", "", ""), ("verstehen", "ferşteeın", "", "")],
          intro="Kelime başında se pe ve se te, şp ve şt gibi okunur. Ve çok önemli bir nokta: Türkçede kelime iki ünsüzle başlamaz, "
                "bu yüzden önüne bir ı ekleriz: ıspor, ıstasyon. Almancada bunu yapma! Doğrudan başla: {Sport}.", fs=58)

    tiles("ch: zwei Laute", "ch: iki farklı ses", "Yumuşak <b>ch</b> (i, e, ü, ö, ei, eu ve ünsüzden sonra): „ihtiyaç“ kelimesindeki <b>h</b> gibi · "
                                                 "Sert <b>ch</b> (a, o, u, au'dan sonra): boğazdan gelen sert bir h",
          [("ich", "yumuşak", "", ""), ("nicht", "yumuşak", "", ""), ("Milch", "yumuşak", "", ""), ("sprechen", "yumuşak", "", ""),
           ("acht", "sert", "", ""), ("Buch", "sert", "", ""), ("auch", "sert", "", ""), ("kochen", "sert", "", "")],
          intro="Ce he harfleri iki farklı şekilde okunur. Yumuşak ch, Türkçedeki ihtiyaç kelimesindeki h harfine benzer. Dilin ortası damağa yaklaşır "
                "ve hava geçer. Sert ch ise a, o, u'dan sonra gelir ve boğazdan çıkar.", fs=60,
          outro="Bir ipucu daha: kelime sonundaki i ge de yumuşak ce he gibi okunur: {zwanzig}, {billig}, {wichtig}.")

    tiles("Das r am Wortende", "Kelime sonundaki r: hafif bir „a“ gibi", "<b>-er</b> ve sesliden sonraki <b>r</b>: neredeyse „a“ · "
                                                                        "Kelime başında r: boğazdan ya da dil ucuyla – ikisi de anlaşılır",
          [("Vater", "fata", "", ""), ("Lehrer", "leera", "", ""), ("aber", "aaba", "", ""), ("Wasser", "vasa", "", ""),
           ("hier", "hia", "", ""), ("Uhr", "ua", "", ""), ("Tür", "tüa", "", ""), ("Bruder", "bruuda", "", "")],
          intro="Türkler r harfini dille güçlü bir şekilde söyler. Almancada kelime başında r genelde boğazdan söylenir. "
                "Ama merak etme: dille söylenen r de anlaşılır. Daha önemlisi şu: kelime sonundaki e re ve sesliden sonraki re harfi neredeyse a gibi okunur. "
                "{Vater} fatırrr değil, {Vater}.", fs=58)

    tiles("Die Betonung", "Vurgu: Almancada çoğunlukla ilk hece!",
          "Türkçede vurgu çoğunlukla <b>sonda</b> (kitAP) · Almancada çoğunlukla <b>başta</b> · ama: be-, ge-, ver- vurgusuz",
          [("<span class=stress>Ar</span>beit", "iş", "", "Arbeit"), ("<span class=stress>Woh</span>nung", "daire", "", "Wohnung"),
           ("<span class=stress>Früh</span>stück", "kahvaltı", "", "Frühstück"), ("<span class=stress>ein</span>kaufen", "alışveriş yapmak", "", "einkaufen"),
           ("be<span class=stress>su</span>chen", "ziyaret etmek", "", "besuchen"), ("ver<span class=stress>ste</span>hen", "anlamak", "", "verstehen"),
           ("Ge<span class=stress>burts</span>tag", "doğum günü", "", "Geburtstag"), ("Restau<span class=stress>rant</span>", "restoran", "", "Restaurant")],
          intro="Vurgu çok önemli. Türkçede vurgu çoğunlukla kelimenin sonunda: kitap, arkadaş. Almancada ise çoğunlukla başta! "
                "Kırmızı hece vurgulu.", fs=52,
          outro="Dikkat: be, ge ve fer gibi ön ekler vurgusuzdur. Ve yabancı kelimelerde vurgu genelde sonda, tıpkı Türkçedeki gibi: {Restaurant}, {Telefon}, {Musik}.")

    tiles("b, d, g am Wortende", "Kelime sonunda b, d, g sertleşir: p, t, k",
          "Tıpkı Türkçedeki gibi: kitap → kitabı · Almanca: <b>Kind</b> = „kint“",
          [("Kind", "kint", "", ""), ("Tag", "taak", "", ""), ("halb", "halp", "", ""), ("und", "unt", "", ""),
           ("Abend", "aabınt", "", ""), ("Freund", "froynt", "", "")],
          cols=3, intro="İyi bir haber daha: Kelime sonunda b, d ve g sertleşir ve p, t, k gibi okunur. Bu Türkçede de var: kitap, kitabı. "
                        "Bu yüzden sana kolay gelecek.", fs=64)

    s = Slide("list", **ch, h="Die Satzmelodie", ht="Cümle melodisi: ses ne zaman iner, ne zaman çıkar?", fs=38, items=[
        dict(icon=I["down"], de="Aussage: Ich wohne in Köln. ↘", tr="Normal cümle: ses sonda iner"),
        dict(icon=I["down"], de="W-Frage: Wo wohnen Sie? ↘", tr="W ile başlayan soru: ses sonda iner"),
        dict(icon=I["up"], de="Ja/Nein-Frage: Wohnen Sie in Köln? ↗", tr="Evet/hayır sorusu: ses sonda çıkar"),
    ])
    s.step("Son olarak cümle melodisi. Sesin yükselip alçalması.")
    s.step("Normal cümlede ses sonda iner: {Ich wohne in Köln.} [rep]", show="i0", hl="i0")
    s.step("W ile başlayan soruda da ses sonda iner: {Wo wohnen Sie?} [rep]", show="i1", hl="i1")
    s.step("Evet hayır sorusunda ses sonda çıkar: {Wohnen Sie in Köln?} [rep]", show="i2", hl="i2")
    out.append(s)

    sents = [("Ich heiße Elif und ich komme aus der Türkei.", "Benim adım Elif ve Türkiye'denim."),
             ("Ich spreche Türkisch, Englisch und ein bisschen Deutsch.", "Türkçe, İngilizce ve biraz Almanca konuşuyorum."),
             ("Am Wochenende gehe ich gern mit Freunden spazieren.", "Hafta sonu arkadaşlarla yürüyüşe çıkmayı severim."),
             ("Tut mir leid, um zehn Uhr muss ich arbeiten.", "Üzgünüm, saat onda çalışmam lazım."),
             ("Wie wäre es um halb drei?", "İki buçuğa ne dersin?")]
    s = Slide("table", **ch, h="Satz-Training", ht="Cümle antrenmanı: önce yavaş, sonra normal", cols=["Deutsch", "Türkçe"], cls=["de", "tr"],
              fs=33, rows=[list(x) for x in sents])
    s.step("Şimdi her şeyi birlikte çalışalım. Her cümleyi önce yavaş, sonra normal hızda duyacaksın. İkisinden sonra da tekrar et.")
    for i, (d, t) in enumerate(sents):
        s.step(f"{{s:{d}}} [rep] {{{d}}} [rep]", show=f"r{i}", hl=f"r{i}")
    out.append(s)
    return out


# ======================================================================================
# 5  Prüfungstag & Abschluss
# ======================================================================================
def kapitel_5():
    out = []
    ch = C(T5, I["trophy"])
    s = Slide("list", chapter="Sınav günü – Tipps & Abschluss", **ch, h="Am Prüfungstag", ht="Sınav günü için on ipucu", cols=2, fs=29, items=[
        dict(num="1", de="Früh da sein, ruhig atmen", tr="Erken git, derin nefes al."),
        dict(num="2", de="Freundlich begrüßen: Guten Morgen!", tr="Güler yüzle selamla."),
        dict(num="3", de="Langsam und deutlich sprechen", tr="Acele etme, net konuş."),
        dict(num="4", de="Teil 1: ganze Fragen stellen", tr="Kartı okuma, soru kur."),
        dict(num="5", de="Teil 2: alle vier Stichwörter", tr="Her kelime için 2–3 cümle."),
        dict(num="6", de="Teil 2: weil, deshalb, Perfekt", tr="Bağlaç ve geçmiş zaman kullan."),
        dict(num="7", de="Teil 3: Nein + Grund + neuer Vorschlag", tr="Sebep söyle, yeni saat öner."),
        dict(num="8", de="Dem Partner helfen und reagieren", tr="Partnerinle birlikte çalış."),
        dict(num="9", de="Fehler? Einfach weitersprechen!", tr="Hata mı yaptın? Devam et."),
        dict(num="10", de="Jeden Tag 5 Minuten Deutsch sprechen", tr="Evde her gün beş dakika pratik!"),
    ])
    s.step("Son olarak, sınav günü için on ipucu.")
    tips = ["Bir: Erken git ve sakin ol. Derin nefes al. Sen hazırsın!",
            "İki: Odaya girince güler yüzle selamla: {f:Guten Morgen!} ya da {f:Guten Tag!}",
            "Üç: Yavaş ve net konuş. Acele etmene gerek yok.",
            "Dört: Birinci bölümde kartı sadece okuma, tam bir soru kur.",
            "Beş: İkinci bölümde dört anahtar kelimenin hepsini kullan. Her biri için iki üç cümle.",
            "Altı: Bağlaçları ve bir geçmiş zaman cümlesini unutma: {weil}, {deshalb}, {letztes Wochenende habe ich}.",
            "Yedi: Üçüncü bölümde: hayır, sebep, yeni öneri. Bu üçlüyü hatırla!",
            "Sekiz: Partnerine yardım et ve ona tepki ver. Üçüncü bölüm bir takım çalışması.",
            "Dokuz: Hata mı yaptın? Sorun değil. Durma, konuşmaya devam et.",
            "On: Sınava kadar her gün beş dakika Almanca konuş. Mesela evde, eşinle! Kendi cevaplarını telefona kaydedip dinlemek de çok faydalı."]
    for i, t in enumerate(tips):
        s.step(t, show=f"i{i}", hl=f"i{i}")
    out.append(s)

    s = Slide("table", **ch, h="Das Wichtigste auf einen Blick", ht="Özet: en önemli kalıplar · videoyu durdur ve fotoğrafını çek!",
              cols=["", "Deutsch", "Türkçe"], cls=["big", "de", "tr"], fs=28, rows=[
                  ["Teil 1", "Wo wohnen Sie? · Haben Sie Geschwister?", "W-soru: fiil 2. sırada · Evet/hayır: fiil başta"],
                  ["Teil 1", "Ich habe einen Bruder. · Ich komme aus der Türkei.", "artikel unutma · özneyi unutma"],
                  ["Teil 2", "Am Samstag gehe ich einkaufen.", "zamanla başla → fiil yine 2. sırada"],
                  ["Teil 2", "…, weil ich in Deutschland wohne.", "weil → fiil en sonda"],
                  ["Teil 2", "Letztes Wochenende habe ich … gemacht.", "Perfekt: haben/sein + Partizip II"],
                  ["Teil 3", "Hast du um zehn Uhr Zeit? · Wie wäre es um zwei?", "öneri yapmak"],
                  ["Teil 3", "Tut mir leid, da muss ich arbeiten.", "hayır + sebep"],
                  ["Teil 3", "halb drei = 14:30 (!) · Also, wir treffen uns um …", "halb: bir saat geri · sonunda özetle"],
              ])
    s.all("İşte en önemli kalıpların özeti. Videoyu burada durdurabilir ve bu sayfanın fotoğrafını çekebilirsin. "
          "Sınavdan önce bir kez daha bak. [p:6]")
    out.append(s)

    s = Slide("outro", icons=[I["heart"], I["trophy"], I["heart"]], big="Viel Erfolg!", tr="Bol şans! Sen bunu başarırsın!",
              s="Du schaffst das! · Seninle gurur duyuyorum ❤")
    s.step("[chord] Tebrikler! Videonun sonuna geldin. Artık sınavın konuşma bölümünü çok iyi biliyorsun: soru sormak, "
           "kendini anlatmak ve birlikte plan yapmak.")
    s.step("Bu videoyu istediğin kadar tekrar izle ve her seferinde yüksek sesle konuş. {f:Du schaffst das!} "
           "Sen bunu başarırsın. Seninle gurur duyuyorum. Bol şans! {Viel Erfolg!}", show="s")
    out.append(s)
    return out


def build():
    """Liste von Kapiteln; jedes Kapitel ist eine Liste von Folien."""
    return [kapitel_0(), kapitel_1(), kapitel_2(), kapitel_3(), kapitel_4(), kapitel_5()]
