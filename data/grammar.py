# -*- coding: utf-8 -*-
"""Gramer dersleri.

Her ders:
  title   : Başlık
  level   : Seviye (A1, A2, B1)
  content : (tür, metin) listesi
            tür = "h" başlık | "p" paragraf | "f" formül | "ex" örnek (ing, tr) | "tip" ipucu
  quiz    : çoktan seçmeli sorular {q, options, answer (index), explain}
"""

LESSONS = [
    {
        "title": "Cümle Yapısı (S + V + O)",
        "level": "A1",
        "content": [
            ("p", "İngilizcede kelime sırası Türkçeden farklıdır. Türkçede fiil sondadır "
                  "(Ben elma yerim), İngilizcede ise fiil özneden hemen sonra gelir."),
            ("f", "Özne (Subject) + Fiil (Verb) + Nesne (Object) + Yer + Zaman"),
            ("ex", ("I eat an apple.", "Ben bir elma yerim.")),
            ("ex", ("She reads books at home every evening.", "O her akşam evde kitap okur.")),
            ("h", "Kurallar"),
            ("p", "1) Her cümlenin bir öznesi olmalıdır. Türkçedeki gibi özne düşürülemez: "
                  "'Geliyorum' → 'I am coming' (sadece 'am coming' yanlıştır)."),
            ("p", "2) Konu 'hava, zaman, mesafe' ise özne olarak 'It' kullanılır: It is cold. It is 5 o'clock."),
            ("p", "3) Yer bilgisi genellikle zaman bilgisinden önce gelir."),
            ("tip", "Aklında tut: 'Kim? → Ne yapıyor? → Neyi? → Nerede? → Ne zaman?'"),
        ],
        "quiz": [
            {"q": "Hangisi doğru kelime sırasıdır?",
             "options": ["I football play.", "I play football.", "Play I football.", "Football I play."],
             "answer": 1, "explain": "Özne + Fiil + Nesne: I + play + football."},
            {"q": "'Hava sıcak.' cümlesinin doğru çevirisi hangisidir?",
             "options": ["Is hot.", "Weather hot.", "It is hot.", "Hot is."],
             "answer": 2, "explain": "Hava durumunda özne olarak 'It' kullanılır."},
            {"q": "Hangisi doğrudur?",
             "options": ["I go every day to school.", "I go to school every day.",
                         "Every day I school go.", "I to school go every day."],
             "answer": 1, "explain": "Yer (to school) zamandan (every day) önce gelir."},
        ],
    },
    {
        "title": "To Be (am / is / are)",
        "level": "A1",
        "content": [
            ("p", "'To be' fiili Türkçedeki '-dır, -im, -sin' eklerinin karşılığıdır. "
                  "Durum, kimlik, yer ve yaş bildirir."),
            ("f", "I → am   |   He / She / It → is   |   You / We / They → are"),
            ("ex", ("I am a student.", "Ben bir öğrenciyim.")),
            ("ex", ("She is at home.", "O evde.")),
            ("ex", ("They are happy.", "Onlar mutlu.")),
            ("h", "Olumsuz ve Soru"),
            ("f", "Olumsuz: I am not / He is not (isn't) / They are not (aren't)"),
            ("f", "Soru: Am I...? / Is he...? / Are they...?"),
            ("ex", ("Is he a doctor? — No, he isn't.", "O doktor mu? — Hayır, değil.")),
            ("h", "Geçmiş: was / were"),
            ("f", "I / He / She / It → was   |   You / We / They → were"),
            ("tip", "Yaş söylerken 'have' değil 'be' kullanılır: I am 20 years old. (I have 20 years old ✗)"),
        ],
        "quiz": [
            {"q": "They ___ my friends.", "options": ["am", "is", "are", "be"], "answer": 2,
             "explain": "They ile 'are' kullanılır."},
            {"q": "She ___ a teacher.", "options": ["is", "are", "am", "be"], "answer": 0,
             "explain": "He/She/It ile 'is' kullanılır."},
            {"q": "'20 yaşındayım' nasıl söylenir?",
             "options": ["I have 20 years.", "I am 20 years old.", "I have 20 years old.", "I is 20."],
             "answer": 1, "explain": "Yaş 'be' fiili ile söylenir: I am 20 years old."},
            {"q": "We ___ at the cinema yesterday.", "options": ["was", "were", "are", "is"], "answer": 1,
             "explain": "Geçmişte We ile 'were' kullanılır."},
        ],
    },
    {
        "title": "Simple Present (Geniş Zaman)",
        "level": "A1",
        "content": [
            ("p", "Alışkanlıkları, rutinleri ve genel doğruları anlatır. Türkçedeki geniş zamana (-r, -ar, -er) karşılık gelir."),
            ("f", "I / You / We / They + fiil        →  I work."),
            ("f", "He / She / It + fiil + s / es     →  She works."),
            ("ex", ("I drink coffee every morning.", "Her sabah kahve içerim.")),
            ("ex", ("He plays football on Sundays.", "O pazar günleri futbol oynar.")),
            ("ex", ("Water boils at 100 degrees.", "Su 100 derecede kaynar.")),
            ("h", "-s / -es kuralı"),
            ("p", "• -s, -sh, -ch, -x, -o ile bitenlere -es: watch → watches, go → goes"),
            ("p", "• Sessiz harf + y → ies: study → studies (ama play → plays)"),
            ("p", "• Düzensiz: have → has"),
            ("h", "Olumsuz ve Soru (do / does)"),
            ("f", "Olumsuz: I don't work. / She doesn't work."),
            ("f", "Soru: Do you work? / Does she work?"),
            ("tip", "does / doesn't kullanınca fiile -s EKLENMEZ: She doesn't works ✗ → She doesn't work ✓"),
            ("p", "Sıklık zarfları: always, usually, often, sometimes, never — genellikle fiilden önce gelir: I always get up early."),
        ],
        "quiz": [
            {"q": "She ___ to school by bus.", "options": ["go", "goes", "going", "gos"], "answer": 1,
             "explain": "He/She/It ile fiil -s/-es alır: go → goes."},
            {"q": "___ you like pizza?", "options": ["Does", "Are", "Do", "Is"], "answer": 2,
             "explain": "You ile soru 'Do' ile yapılır."},
            {"q": "He ___ coffee.", "options": ["don't drink", "doesn't drinks", "doesn't drink", "not drink"],
             "answer": 2, "explain": "doesn't'tan sonra fiil yalın halde kalır."},
            {"q": "My brother ___ English at university.", "options": ["studys", "studies", "study", "studyes"],
             "answer": 1, "explain": "Sessiz harf + y → ies: studies."},
        ],
    },
    {
        "title": "Present Continuous (Şimdiki Zaman)",
        "level": "A1",
        "content": [
            ("p", "Şu anda olan veya geçici durumları anlatır. Türkçedeki '-iyor' ekine benzer."),
            ("f", "Özne + am / is / are + fiil-ing"),
            ("ex", ("I am reading a book now.", "Şu an bir kitap okuyorum.")),
            ("ex", ("They are playing in the garden.", "Bahçede oynuyorlar.")),
            ("h", "-ing yazım kuralları"),
            ("p", "• Sonu -e ile bitenler: write → writing"),
            ("p", "• Kısa, sessiz-sesli-sessiz: run → running, swim → swimming"),
            ("p", "• -ie → -ying: lie → lying"),
            ("h", "Olumsuz ve Soru"),
            ("f", "She isn't sleeping.  /  Are you listening?"),
            ("tip", "Durum fiilleri (know, like, want, need, understand) genelde -ing almaz: I know ✓, I am knowing ✗"),
        ],
        "quiz": [
            {"q": "Listen! The baby ___.", "options": ["cries", "is crying", "cry", "crying"], "answer": 1,
             "explain": "Şu anda olan eylem: is crying."},
            {"q": "Hangisi doğru yazımdır?", "options": ["runing", "running", "runnning", "runeing"], "answer": 1,
             "explain": "run → running (son harf ikizlenir)."},
            {"q": "I ___ the answer.", "options": ["am knowing", "knowing", "know", "knows"], "answer": 2,
             "explain": "'know' durum fiilidir, -ing almaz."},
        ],
    },
    {
        "title": "Simple Past (Geçmiş Zaman)",
        "level": "A2",
        "content": [
            ("p", "Geçmişte başlayıp bitmiş eylemleri anlatır (-di, -dı)."),
            ("f", "Düzenli fiiller: fiil + ed  →  work → worked, play → played"),
            ("f", "Düzensiz fiiller ezberlenir: go → went, eat → ate, see → saw, have → had"),
            ("ex", ("I visited my grandmother yesterday.", "Dün büyükannemi ziyaret ettim.")),
            ("ex", ("We went to the cinema last night.", "Dün gece sinemaya gittik.")),
            ("h", "Olumsuz ve Soru (did)"),
            ("f", "Olumsuz: I didn't go.    Soru: Did you go?"),
            ("tip", "did / didn't'tan sonra fiil YALIN halde kullanılır: I didn't went ✗ → I didn't go ✓"),
            ("p", "Sık kullanılan zaman ifadeleri: yesterday, last week, two days ago, in 2010."),
        ],
        "quiz": [
            {"q": "I ___ a film last night.", "options": ["watch", "watched", "watching", "watches"], "answer": 1,
             "explain": "Geçmiş zaman: watched."},
            {"q": "She ___ to Paris in 2019.", "options": ["goed", "gone", "went", "go"], "answer": 2,
             "explain": "go düzensizdir: went."},
            {"q": "Did you ___ your homework?", "options": ["did", "do", "done", "doing"], "answer": 1,
             "explain": "Did'den sonra fiil yalın: do."},
            {"q": "They ___ come to the party.", "options": ["didn't", "don't", "wasn't", "not"], "answer": 0,
             "explain": "Geçmiş olumsuz: didn't + yalın fiil."},
        ],
    },
    {
        "title": "Future (will / be going to)",
        "level": "A2",
        "content": [
            ("h", "will"),
            ("p", "Anlık kararlar, tahminler ve sözler için kullanılır."),
            ("f", "Özne + will + yalın fiil"),
            ("ex", ("I will help you.", "Sana yardım edeceğim.")),
            ("ex", ("It will rain tomorrow.", "Yarın yağmur yağacak.")),
            ("h", "be going to"),
            ("p", "Önceden planlanmış niyetler ve kanıta dayalı tahminler için kullanılır."),
            ("f", "Özne + am/is/are + going to + yalın fiil"),
            ("ex", ("We are going to visit Antalya next summer.", "Gelecek yaz Antalya'yı ziyaret edeceğiz.")),
            ("ex", ("Look at the clouds! It is going to rain.", "Bulutlara bak! Yağmur yağacak.")),
            ("tip", "will'den sonra 'to' gelmez: I will to go ✗ → I will go ✓. Olumsuz: won't (will not)."),
        ],
        "quiz": [
            {"q": "I ___ you tomorrow.", "options": ["will call", "will to call", "will calling", "calls"],
             "answer": 0, "explain": "will + yalın fiil."},
            {"q": "Look at the sky! It ___ rain.", "options": ["will", "is going to", "go to", "going"],
             "answer": 1, "explain": "Kanıta dayalı tahmin: be going to."},
            {"q": "'will not' kısaltması hangisidir?", "options": ["willn't", "wont", "won't", "wiln't"],
             "answer": 2, "explain": "will not → won't."},
        ],
    },
    {
        "title": "Present Perfect",
        "level": "B1",
        "content": [
            ("p", "Geçmişte olan ama ne zaman olduğu önemli olmayan veya etkisi şimdi devam eden eylemleri anlatır."),
            ("f", "Özne + have / has + fiilin 3. hali (V3)"),
            ("ex", ("I have finished my homework.", "Ödevimi bitirdim (şu an bitmiş durumda).")),
            ("ex", ("She has visited London twice.", "Londra'yı iki kez ziyaret etti.")),
            ("ex", ("Have you ever eaten sushi?", "Hiç suşi yedin mi?")),
            ("h", "Sık kullanılan kelimeler"),
            ("p", "ever, never, already, yet, just, for (süre), since (başlangıç noktası)"),
            ("ex", ("I have lived here for five years.", "Beş yıldır burada yaşıyorum.")),
            ("ex", ("I have lived here since 2020.", "2020'den beri burada yaşıyorum.")),
            ("tip", "Belirli geçmiş zamanla (yesterday, last year) Present Perfect kullanılmaz: I have seen him yesterday ✗ → I saw him yesterday ✓"),
        ],
        "quiz": [
            {"q": "She ___ her keys.", "options": ["have lost", "has lost", "has lose", "have lose"],
             "answer": 1, "explain": "She + has + V3 (lost)."},
            {"q": "I have known him ___ 2015.", "options": ["for", "since", "from", "ago"], "answer": 1,
             "explain": "Başlangıç noktası için 'since'."},
            {"q": "Hangisi doğrudur?", "options": ["I have seen him yesterday.", "I saw him yesterday.",
                                               "I have saw him yesterday.", "I seen him yesterday."],
             "answer": 1, "explain": "'yesterday' belirli zamandır → Simple Past."},
        ],
    },
    {
        "title": "Artikeller (a / an / the)",
        "level": "A1",
        "content": [
            ("h", "a / an (belirsiz)"),
            ("p", "Tekil ve sayılabilen isimlerin önünde, 'bir' anlamında kullanılır."),
            ("p", "• Sessiz harf SESİ ile başlayanlar: a book, a car, a university (yu- sesi)"),
            ("p", "• Sesli harf SESİ ile başlayanlar: an apple, an egg, an hour (h okunmaz)"),
            ("h", "the (belirli)"),
            ("p", "Bilinen, daha önce bahsedilen veya tek olan şeyler için kullanılır."),
            ("ex", ("I saw a dog. The dog was very big.", "Bir köpek gördüm. Köpek çok büyüktü.")),
            ("ex", ("The sun is hot.", "Güneş sıcak.")),
            ("h", "Artikel kullanılmayan durumlar"),
            ("p", "Genel anlamda çoğul ve sayılamayan isimler: I like music. Dogs are friendly."),
            ("tip", "Kural harfe değil SESE göre işler: an hour, a university, an umbrella, a European."),
        ],
        "quiz": [
            {"q": "I eat ___ apple every day.", "options": ["a", "an", "the", "-"], "answer": 1,
             "explain": "apple sesli harf sesiyle başlar → an."},
            {"q": "She is ___ university student.", "options": ["a", "an", "the", "-"], "answer": 0,
             "explain": "university 'yu' sesiyle başlar → a."},
            {"q": "___ moon is beautiful tonight.", "options": ["A", "An", "The", "-"], "answer": 2,
             "explain": "Tek olan şeyler için 'the'."},
            {"q": "I waited for ___ hour.", "options": ["a", "an", "the", "-"], "answer": 1,
             "explain": "hour'da h okunmaz → an."},
        ],
    },
    {
        "title": "Çoğul İsimler (Plurals)",
        "level": "A1",
        "content": [
            ("f", "Genel kural: isim + s  →  book → books"),
            ("p", "• -s, -sh, -ch, -x, -z → -es: box → boxes, watch → watches"),
            ("p", "• Sessiz + y → -ies: city → cities (ama day → days)"),
            ("p", "• -f / -fe → -ves: knife → knives, leaf → leaves"),
            ("h", "Düzensiz çoğullar"),
            ("p", "man → men, woman → women, child → children, person → people, "
                  "foot → feet, tooth → teeth, mouse → mice"),
            ("tip", "Türkçede sayıdan sonra çoğul eki gelmez (üç kitap), İngilizcede gelir: three books."),
            ("p", "Sayılamayan isimler çoğul olmaz: water, money, information, advice."),
        ],
        "quiz": [
            {"q": "child kelimesinin çoğulu?", "options": ["childs", "childes", "children", "childrens"],
             "answer": 2, "explain": "Düzensiz: children."},
            {"q": "city kelimesinin çoğulu?", "options": ["citys", "cities", "cityes", "citis"], "answer": 1,
             "explain": "Sessiz + y → ies."},
            {"q": "I have three ___.", "options": ["book", "books", "bookes", "a book"], "answer": 1,
             "explain": "Sayıdan sonra çoğul kullanılır."},
        ],
    },
    {
        "title": "Kelime Yapısı (Ön ek & Son ek)",
        "level": "A2",
        "content": [
            ("p", "İngilizcede birçok kelime kök + ek ile türetilir. Ekleri bilmek, yeni kelimelerin anlamını tahmin etmeyi kolaylaştırır."),
            ("h", "Ön ekler (Prefix) — anlamı değiştirir"),
            ("p", "• un- (değil): happy → unhappy, known → unknown"),
            ("p", "• im- / in- (değil): possible → impossible, correct → incorrect"),
            ("p", "• dis- (zıt): agree → disagree, like → dislike"),
            ("p", "• re- (yeniden): write → rewrite, do → redo"),
            ("p", "• pre- (önce): view → preview"),
            ("h", "Son ekler (Suffix) — kelime türünü değiştirir"),
            ("p", "• -er / -or (yapan kişi): teach → teacher, act → actor"),
            ("p", "• -ness (isim yapar): happy → happiness, kind → kindness"),
            ("p", "• -tion (isim yapar): inform → information, educate → education"),
            ("p", "• -ful (dolu, -lı): help → helpful, beauty → beautiful"),
            ("p", "• -less (-sız): home → homeless, care → careless"),
            ("p", "• -ly (zarf yapar): quick → quickly, slow → slowly"),
            ("p", "• -able (-ebilir): read → readable, comfort → comfortable"),
            ("tip", "Bir kelimeyi bilmiyorsan kökünü ve ekini ayır: un + friend + ly = unfriendly (arkadaş canlısı olmayan)."),
        ],
        "quiz": [
            {"q": "'possible' kelimesinin zıttı?", "options": ["unpossible", "dispossible", "impossible", "nonpossible"],
             "answer": 2, "explain": "im- ön eki: impossible."},
            {"q": "'teach' + -er = ?", "options": ["öğretmek", "öğretmen", "öğretim", "öğretici olmayan"],
             "answer": 1, "explain": "-er yapan kişiyi belirtir: teacher = öğretmen."},
            {"q": "'careless' ne demek?", "options": ["dikkatli", "dikkatsiz", "dikkat", "dikkatle"], "answer": 1,
             "explain": "-less = -sız: dikkatsiz."},
            {"q": "'quick' kelimesini zarf yapın.", "options": ["quickness", "quickful", "quickly", "quicker"],
             "answer": 2, "explain": "-ly zarf yapar: quickly."},
        ],
    },
    {
        "title": "Sıfat ve Zarf (Adjective & Adverb)",
        "level": "A2",
        "content": [
            ("p", "Sıfat ismi niteler, zarf fiili niteler."),
            ("ex", ("She is a careful driver.", "O dikkatli bir sürücü. (sıfat)")),
            ("ex", ("She drives carefully.", "O dikkatlice araba kullanır. (zarf)")),
            ("h", "Sıralama"),
            ("p", "İngilizcede sıfat isimden ÖNCE gelir: a red car (a car red ✗)."),
            ("p", "Sıfatlar çoğul olmaz: beautiful flowers (beautifuls ✗)."),
            ("h", "Düzensiz zarflar"),
            ("p", "good → well, fast → fast, hard → hard"),
            ("ex", ("He speaks English well.", "İngilizceyi iyi konuşur.")),
        ],
        "quiz": [
            {"q": "He runs very ___.", "options": ["quick", "quickly", "quickness", "quicker"], "answer": 1,
             "explain": "Fiili (runs) niteleyen zarf: quickly."},
            {"q": "She sings ___.", "options": ["good", "well", "goodly", "best"], "answer": 1,
             "explain": "good'un zarf hali: well."},
            {"q": "Hangisi doğru?", "options": ["a car red", "a red car", "red a car", "a reds car"], "answer": 1,
             "explain": "Sıfat isimden önce gelir."},
        ],
    },
    {
        "title": "Karşılaştırma (Comparatives & Superlatives)",
        "level": "A2",
        "content": [
            ("h", "Kısa sıfatlar (tek hece)"),
            ("f", "-er than / the -est   →  tall → taller → the tallest"),
            ("h", "Uzun sıfatlar (iki+ hece)"),
            ("f", "more ... than / the most ...  →  beautiful → more beautiful → the most beautiful"),
            ("p", "• -y ile bitenler: happy → happier → the happiest"),
            ("h", "Düzensizler"),
            ("p", "good → better → the best   |   bad → worse → the worst   |   far → further → the furthest"),
            ("ex", ("Ali is taller than Can.", "Ali, Can'dan daha uzun.")),
            ("ex", ("This is the most expensive car.", "Bu en pahalı araba.")),
            ("tip", "İkisini birlikte kullanma: more better ✗ → better ✓"),
        ],
        "quiz": [
            {"q": "This book is ___ than that one.", "options": ["more interesting", "interestinger", "most interesting", "more interestinger"],
             "answer": 0, "explain": "Uzun sıfat: more interesting."},
            {"q": "He is ___ student in the class.", "options": ["the best", "the goodest", "better", "the most good"],
             "answer": 0, "explain": "good → the best."},
            {"q": "Today is ___ than yesterday.", "options": ["more hot", "hoter", "hotter", "most hot"], "answer": 2,
             "explain": "hot → hotter (son harf ikizlenir)."},
        ],
    },
    {
        "title": "Yer ve Zaman Edatları (in / on / at)",
        "level": "A1",
        "content": [
            ("h", "Zaman"),
            ("p", "• at: saatler ve belirli anlar → at 5 o'clock, at night, at the weekend"),
            ("p", "• on: günler ve tarihler → on Monday, on 10 May, on my birthday"),
            ("p", "• in: aylar, yıllar, mevsimler, gün bölümleri → in July, in 2024, in winter, in the morning"),
            ("h", "Yer"),
            ("p", "• at: belirli nokta → at the bus stop, at school, at home"),
            ("p", "• on: yüzey → on the table, on the wall"),
            ("p", "• in: kapalı alan, şehir, ülke → in the box, in Istanbul, in Turkey"),
            ("tip", "Küçükten büyüğe: at (nokta) → on (yüzey/gün) → in (alan/ay/yıl)"),
        ],
        "quiz": [
            {"q": "I was born ___ 1998.", "options": ["at", "on", "in", "to"], "answer": 2, "explain": "Yıllar: in."},
            {"q": "The meeting is ___ Monday.", "options": ["in", "on", "at", "by"], "answer": 1, "explain": "Günler: on."},
            {"q": "See you ___ 7 o'clock.", "options": ["in", "on", "at", "to"], "answer": 2, "explain": "Saatler: at."},
            {"q": "The book is ___ the table.", "options": ["in", "on", "at", "to"], "answer": 1, "explain": "Yüzey: on."},
        ],
    },
    {
        "title": "Soru Cümleleri",
        "level": "A1",
        "content": [
            ("p", "İngilizcede soru yapmak için yardımcı fiil öznenin ÖNÜNE alınır."),
            ("f", "(Soru kelimesi) + Yardımcı fiil + Özne + Fiil ...?"),
            ("ex", ("You are a student. → Are you a student?", "Sen öğrencisin. → Öğrenci misin?")),
            ("ex", ("Where do you live?", "Nerede yaşıyorsun?")),
            ("ex", ("What did she say?", "O ne dedi?")),
            ("h", "Soru kelimeleri"),
            ("p", "What (ne), Where (nerede), When (ne zaman), Who (kim), Why (neden), "
                  "How (nasıl), Which (hangi), How much (ne kadar - sayılamaz), How many (kaç tane)"),
            ("tip", "Yardımcı fiil yoksa do / does / did ekle: You like tea → Do you like tea?"),
        ],
        "quiz": [
            {"q": "___ do you live?", "options": ["What", "Where", "Who", "Which"], "answer": 1,
             "explain": "Yer sorusu: Where."},
            {"q": "Hangisi doğru soru?", "options": ["You are happy?", "Are you happy?", "Happy are you?", "Do you are happy?"],
             "answer": 1, "explain": "Yardımcı fiil (are) öznenin önüne gelir."},
            {"q": "___ brothers do you have?", "options": ["How much", "How many", "How", "What"], "answer": 1,
             "explain": "Sayılabilen çoğul isim: How many."},
        ],
    },
    {
        "title": "Modal Fiiller (can, must, should...)",
        "level": "A2",
        "content": [
            ("p", "Modal fiiller yetenek, izin, zorunluluk, tavsiye gibi anlamlar katar."),
            ("f", "Özne + modal + yalın fiil   (to yok, -s yok)"),
            ("p", "• can: yapabilmek → I can swim."),
            ("p", "• could: geçmişte yapabilmek / kibar rica → Could you help me?"),
            ("p", "• must: zorunluluk → You must wear a seatbelt."),
            ("p", "• should: tavsiye → You should drink more water."),
            ("p", "• may / might: olasılık → It might rain."),
            ("tip", "Modal'dan sonra 'to' gelmez ve fiil -s almaz: She can to swims ✗ → She can swim ✓"),
        ],
        "quiz": [
            {"q": "She ___ speak three languages.", "options": ["can", "cans", "can to", "is can"], "answer": 0,
             "explain": "Modal fiiller -s almaz."},
            {"q": "You ___ see a doctor. (tavsiye)", "options": ["should", "can", "might", "could to"], "answer": 0,
             "explain": "Tavsiye: should."},
            {"q": "Hangisi doğru?", "options": ["He must goes.", "He must to go.", "He must go.", "He musts go."],
             "answer": 2, "explain": "Modal + yalın fiil."},
        ],
    },
]


def _load_extra_lessons():
    """grammar_extra*.py dosyalarındaki dersleri ekler ve seviyeye göre sıralar."""
    import importlib
    titles = {les["title"] for les in LESSONS}
    for mod_name, list_name in (("grammar_extra1", "LESSONS_EXTRA1"),
                                ("grammar_extra2", "LESSONS_EXTRA2")):
        try:
            mod = importlib.import_module(f"{__package__}.{mod_name}")
        except ImportError:
            continue
        for les in getattr(mod, list_name, []):
            if les.get("title") not in titles:
                titles.add(les["title"])
                LESSONS.append(les)
    order = {"A1": 0, "A2": 1, "B1": 2, "B2": 3}
    LESSONS.sort(key=lambda les: order.get(les.get("level"), 9))


_load_extra_lessons()
