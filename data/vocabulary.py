# -*- coding: utf-8 -*-
"""İngilizce - Türkçe kelime listesi.

Her kayıt: (ingilizce, türkçe, tür, kategori, örnek cümle, örneğin çevirisi)
Yeni kelime eklemek için listeye aynı biçimde satır eklemeniz yeterli.
"""

WORDS = [
    # --- Temel / Basic ---
    ("hello", "merhaba", "interjection", "Temel", "Hello, how are you?", "Merhaba, nasılsın?"),
    ("goodbye", "hoşça kal", "interjection", "Temel", "Goodbye, see you tomorrow.", "Hoşça kal, yarın görüşürüz."),
    ("please", "lütfen", "adverb", "Temel", "Please sit down.", "Lütfen oturun."),
    ("thank you", "teşekkür ederim", "phrase", "Temel", "Thank you for your help.", "Yardımın için teşekkür ederim."),
    ("sorry", "üzgünüm / pardon", "adjective", "Temel", "I am sorry for being late.", "Geç kaldığım için üzgünüm."),
    ("yes", "evet", "adverb", "Temel", "Yes, I understand.", "Evet, anlıyorum."),
    ("no", "hayır", "adverb", "Temel", "No, thank you.", "Hayır, teşekkürler."),
    ("name", "isim", "noun", "Temel", "My name is Ali.", "Benim adım Ali."),
    ("friend", "arkadaş", "noun", "Temel", "She is my best friend.", "O benim en iyi arkadaşım."),
    ("people", "insanlar", "noun", "Temel", "Many people live in Istanbul.", "İstanbul'da çok insan yaşar."),
    ("thing", "şey", "noun", "Temel", "I have many things to do.", "Yapacak çok şeyim var."),
    ("question", "soru", "noun", "Temel", "Can I ask a question?", "Bir soru sorabilir miyim?"),
    ("answer", "cevap", "noun", "Temel", "I know the answer.", "Cevabı biliyorum."),

    # --- Fiiller / Verbs ---
    ("be", "olmak", "verb", "Fiiller", "I want to be a doctor.", "Doktor olmak istiyorum."),
    ("have", "sahip olmak", "verb", "Fiiller", "I have a car.", "Bir arabam var."),
    ("do", "yapmak", "verb", "Fiiller", "I do my homework every day.", "Her gün ödevimi yaparım."),
    ("make", "yapmak / üretmek", "verb", "Fiiller", "She makes a cake.", "O bir kek yapar."),
    ("go", "gitmek", "verb", "Fiiller", "I go to school by bus.", "Okula otobüsle giderim."),
    ("come", "gelmek", "verb", "Fiiller", "Come here, please.", "Buraya gel lütfen."),
    ("see", "görmek", "verb", "Fiiller", "I can see the sea.", "Denizi görebiliyorum."),
    ("look", "bakmak", "verb", "Fiiller", "Look at the board.", "Tahtaya bak."),
    ("watch", "izlemek", "verb", "Fiiller", "We watch TV in the evening.", "Akşam televizyon izleriz."),
    ("listen", "dinlemek", "verb", "Fiiller", "I listen to music.", "Müzik dinlerim."),
    ("hear", "duymak", "verb", "Fiiller", "Can you hear me?", "Beni duyabiliyor musun?"),
    ("speak", "konuşmak", "verb", "Fiiller", "Do you speak English?", "İngilizce konuşur musun?"),
    ("say", "söylemek", "verb", "Fiiller", "What did you say?", "Ne söyledin?"),
    ("tell", "anlatmak / söylemek", "verb", "Fiiller", "Tell me a story.", "Bana bir hikaye anlat."),
    ("read", "okumak", "verb", "Fiiller", "I read a book every week.", "Her hafta bir kitap okurum."),
    ("write", "yazmak", "verb", "Fiiller", "Write your name here.", "Adını buraya yaz."),
    ("eat", "yemek", "verb", "Fiiller", "We eat dinner at seven.", "Akşam yemeğini yedide yeriz."),
    ("drink", "içmek", "verb", "Fiiller", "I drink tea every morning.", "Her sabah çay içerim."),
    ("sleep", "uyumak", "verb", "Fiiller", "Babies sleep a lot.", "Bebekler çok uyur."),
    ("work", "çalışmak", "verb", "Fiiller", "My father works in a bank.", "Babam bir bankada çalışır."),
    ("study", "ders çalışmak", "verb", "Fiiller", "She studies English.", "O İngilizce çalışıyor."),
    ("learn", "öğrenmek", "verb", "Fiiller", "I want to learn English.", "İngilizce öğrenmek istiyorum."),
    ("teach", "öğretmek", "verb", "Fiiller", "He teaches math.", "O matematik öğretir."),
    ("know", "bilmek", "verb", "Fiiller", "I know his name.", "Onun adını biliyorum."),
    ("think", "düşünmek", "verb", "Fiiller", "I think you are right.", "Bence haklısın."),
    ("understand", "anlamak", "verb", "Fiiller", "I don't understand.", "Anlamıyorum."),
    ("want", "istemek", "verb", "Fiiller", "I want some water.", "Biraz su istiyorum."),
    ("like", "sevmek / hoşlanmak", "verb", "Fiiller", "I like pizza.", "Pizzayı severim."),
    ("love", "sevmek / aşık olmak", "verb", "Fiiller", "I love my family.", "Ailemi seviyorum."),
    ("need", "ihtiyaç duymak", "verb", "Fiiller", "I need help.", "Yardıma ihtiyacım var."),
    ("help", "yardım etmek", "verb", "Fiiller", "Can you help me?", "Bana yardım edebilir misin?"),
    ("give", "vermek", "verb", "Fiiller", "Give me the book.", "Bana kitabı ver."),
    ("take", "almak", "verb", "Fiiller", "Take an umbrella.", "Bir şemsiye al."),
    ("buy", "satın almak", "verb", "Fiiller", "I buy bread every day.", "Her gün ekmek alırım."),
    ("sell", "satmak", "verb", "Fiiller", "They sell fruit.", "Meyve satarlar."),
    ("open", "açmak", "verb", "Fiiller", "Open the window, please.", "Pencereyi aç lütfen."),
    ("close", "kapatmak", "verb", "Fiiller", "Close the door.", "Kapıyı kapat."),
    ("start", "başlamak", "verb", "Fiiller", "The film starts at nine.", "Film dokuzda başlıyor."),
    ("finish", "bitirmek", "verb", "Fiiller", "I finished my work.", "İşimi bitirdim."),
    ("play", "oynamak / çalmak", "verb", "Fiiller", "Children play in the park.", "Çocuklar parkta oynar."),
    ("run", "koşmak", "verb", "Fiiller", "He runs every morning.", "O her sabah koşar."),
    ("walk", "yürümek", "verb", "Fiiller", "I walk to work.", "İşe yürüyerek giderim."),
    ("live", "yaşamak", "verb", "Fiiller", "I live in Ankara.", "Ankara'da yaşıyorum."),
    ("wait", "beklemek", "verb", "Fiiller", "Please wait here.", "Lütfen burada bekleyin."),
    ("find", "bulmak", "verb", "Fiiller", "I can't find my keys.", "Anahtarlarımı bulamıyorum."),
    ("try", "denemek", "verb", "Fiiller", "Try again.", "Tekrar dene."),
    ("use", "kullanmak", "verb", "Fiiller", "I use my phone a lot.", "Telefonumu çok kullanırım."),

    # --- Sıfatlar / Adjectives ---
    ("good", "iyi", "adjective", "Sıfatlar", "This is a good idea.", "Bu iyi bir fikir."),
    ("bad", "kötü", "adjective", "Sıfatlar", "The weather is bad today.", "Bugün hava kötü."),
    ("big", "büyük", "adjective", "Sıfatlar", "They have a big house.", "Büyük bir evleri var."),
    ("small", "küçük", "adjective", "Sıfatlar", "I have a small dog.", "Küçük bir köpeğim var."),
    ("new", "yeni", "adjective", "Sıfatlar", "I bought a new phone.", "Yeni bir telefon aldım."),
    ("old", "eski / yaşlı", "adjective", "Sıfatlar", "My grandfather is old.", "Dedem yaşlı."),
    ("young", "genç", "adjective", "Sıfatlar", "She is very young.", "O çok genç."),
    ("beautiful", "güzel", "adjective", "Sıfatlar", "What a beautiful day!", "Ne güzel bir gün!"),
    ("happy", "mutlu", "adjective", "Sıfatlar", "I am happy today.", "Bugün mutluyum."),
    ("sad", "üzgün", "adjective", "Sıfatlar", "Why are you sad?", "Neden üzgünsün?"),
    ("easy", "kolay", "adjective", "Sıfatlar", "This test is easy.", "Bu test kolay."),
    ("difficult", "zor", "adjective", "Sıfatlar", "English grammar is not difficult.", "İngilizce dilbilgisi zor değil."),
    ("hot", "sıcak", "adjective", "Sıfatlar", "The tea is hot.", "Çay sıcak."),
    ("cold", "soğuk", "adjective", "Sıfatlar", "It is cold outside.", "Dışarısı soğuk."),
    ("fast", "hızlı", "adjective", "Sıfatlar", "This car is fast.", "Bu araba hızlı."),
    ("slow", "yavaş", "adjective", "Sıfatlar", "The internet is slow.", "İnternet yavaş."),
    ("cheap", "ucuz", "adjective", "Sıfatlar", "This shirt is cheap.", "Bu gömlek ucuz."),
    ("expensive", "pahalı", "adjective", "Sıfatlar", "Gold is expensive.", "Altın pahalıdır."),
    ("important", "önemli", "adjective", "Sıfatlar", "This is very important.", "Bu çok önemli."),
    ("tired", "yorgun", "adjective", "Sıfatlar", "I am tired after work.", "İşten sonra yorgunum."),
    ("hungry", "aç", "adjective", "Sıfatlar", "Are you hungry?", "Aç mısın?"),
    ("busy", "meşgul", "adjective", "Sıfatlar", "I am busy now.", "Şu an meşgulüm."),

    # --- Zaman / Time ---
    ("today", "bugün", "adverb", "Zaman", "Today is Monday.", "Bugün pazartesi."),
    ("tomorrow", "yarın", "adverb", "Zaman", "See you tomorrow.", "Yarın görüşürüz."),
    ("yesterday", "dün", "adverb", "Zaman", "I was at home yesterday.", "Dün evdeydim."),
    ("now", "şimdi", "adverb", "Zaman", "I am busy now.", "Şimdi meşgulüm."),
    ("always", "her zaman", "adverb", "Zaman", "She is always on time.", "O her zaman dakiktir."),
    ("usually", "genellikle", "adverb", "Zaman", "I usually get up at seven.", "Genellikle yedide kalkarım."),
    ("sometimes", "bazen", "adverb", "Zaman", "I sometimes drink coffee.", "Bazen kahve içerim."),
    ("never", "asla / hiç", "adverb", "Zaman", "I never smoke.", "Asla sigara içmem."),
    ("week", "hafta", "noun", "Zaman", "I go to the gym three times a week.", "Haftada üç kez spor salonuna giderim."),
    ("month", "ay", "noun", "Zaman", "Next month I will travel.", "Gelecek ay seyahat edeceğim."),
    ("year", "yıl", "noun", "Zaman", "I was born in 2000. That year was special.", "2000'de doğdum. O yıl özeldi."),
    ("morning", "sabah", "noun", "Zaman", "Good morning!", "Günaydın!"),
    ("evening", "akşam", "noun", "Zaman", "We meet in the evening.", "Akşam buluşuruz."),
    ("night", "gece", "noun", "Zaman", "Good night.", "İyi geceler."),

    # --- Ev & Aile / Home & Family ---
    ("family", "aile", "noun", "Ev & Aile", "I have a big family.", "Kalabalık bir ailem var."),
    ("mother", "anne", "noun", "Ev & Aile", "My mother is a teacher.", "Annem öğretmen."),
    ("father", "baba", "noun", "Ev & Aile", "My father likes football.", "Babam futbolu sever."),
    ("brother", "erkek kardeş", "noun", "Ev & Aile", "I have one brother.", "Bir erkek kardeşim var."),
    ("sister", "kız kardeş", "noun", "Ev & Aile", "My sister is ten years old.", "Kız kardeşim on yaşında."),
    ("child", "çocuk", "noun", "Ev & Aile", "The child is sleeping.", "Çocuk uyuyor."),
    ("house", "ev", "noun", "Ev & Aile", "Our house is near the sea.", "Evimiz denize yakın."),
    ("room", "oda", "noun", "Ev & Aile", "My room is small.", "Odam küçük."),
    ("kitchen", "mutfak", "noun", "Ev & Aile", "Mom is in the kitchen.", "Annem mutfakta."),
    ("door", "kapı", "noun", "Ev & Aile", "Close the door, please.", "Kapıyı kapat lütfen."),
    ("window", "pencere", "noun", "Ev & Aile", "Open the window.", "Pencereyi aç."),
    ("table", "masa", "noun", "Ev & Aile", "The keys are on the table.", "Anahtarlar masanın üstünde."),
    ("chair", "sandalye", "noun", "Ev & Aile", "Sit on the chair.", "Sandalyeye otur."),

    # --- Yiyecek / Food ---
    ("water", "su", "noun", "Yiyecek", "Can I have some water?", "Biraz su alabilir miyim?"),
    ("bread", "ekmek", "noun", "Yiyecek", "We eat bread with every meal.", "Her öğünde ekmek yeriz."),
    ("apple", "elma", "noun", "Yiyecek", "An apple a day keeps the doctor away.", "Günde bir elma doktoru uzak tutar."),
    ("milk", "süt", "noun", "Yiyecek", "Children drink milk.", "Çocuklar süt içer."),
    ("egg", "yumurta", "noun", "Yiyecek", "I eat two eggs for breakfast.", "Kahvaltıda iki yumurta yerim."),
    ("meat", "et", "noun", "Yiyecek", "I don't eat meat.", "Et yemem."),
    ("fish", "balık", "noun", "Yiyecek", "We had fish for dinner.", "Akşam yemeğinde balık yedik."),
    ("breakfast", "kahvaltı", "noun", "Yiyecek", "Breakfast is ready.", "Kahvaltı hazır."),
    ("lunch", "öğle yemeği", "noun", "Yiyecek", "Let's have lunch together.", "Birlikte öğle yemeği yiyelim."),
    ("dinner", "akşam yemeği", "noun", "Yiyecek", "Dinner is at eight.", "Akşam yemeği sekizde."),

    # --- Yerler / Places ---
    ("school", "okul", "noun", "Yerler", "The school is near my house.", "Okul evime yakın."),
    ("hospital", "hastane", "noun", "Yerler", "He works at a hospital.", "O bir hastanede çalışıyor."),
    ("city", "şehir", "noun", "Yerler", "Istanbul is a big city.", "İstanbul büyük bir şehir."),
    ("country", "ülke", "noun", "Yerler", "Turkey is a beautiful country.", "Türkiye güzel bir ülke."),
    ("street", "sokak / cadde", "noun", "Yerler", "I live on this street.", "Bu sokakta yaşıyorum."),
    ("market", "market / pazar", "noun", "Yerler", "I am going to the market.", "Markete gidiyorum."),
    ("office", "ofis", "noun", "Yerler", "She is at the office.", "O ofiste."),
    ("airport", "havalimanı", "noun", "Yerler", "The airport is far from here.", "Havalimanı buradan uzak."),

    # --- Bağlaçlar & Edatlar / Connectors & Prepositions ---
    ("and", "ve", "conjunction", "Bağlaç & Edat", "I like tea and coffee.", "Çay ve kahve severim."),
    ("but", "ama", "conjunction", "Bağlaç & Edat", "I am tired but happy.", "Yorgunum ama mutluyum."),
    ("or", "veya", "conjunction", "Bağlaç & Edat", "Tea or coffee?", "Çay mı kahve mi?"),
    ("because", "çünkü", "conjunction", "Bağlaç & Edat", "I stayed home because it was raining.", "Evde kaldım çünkü yağmur yağıyordu."),
    ("so", "bu yüzden", "conjunction", "Bağlaç & Edat", "I was hungry, so I ate.", "Açtım, bu yüzden yedim."),
    ("if", "eğer", "conjunction", "Bağlaç & Edat", "If it rains, we will stay home.", "Yağmur yağarsa evde kalacağız."),
    ("with", "ile", "preposition", "Bağlaç & Edat", "I live with my parents.", "Ailemle yaşıyorum."),
    ("without", "-sız / olmadan", "preposition", "Bağlaç & Edat", "I drink coffee without sugar.", "Kahveyi şekersiz içerim."),
    ("before", "önce", "preposition", "Bağlaç & Edat", "Wash your hands before dinner.", "Yemekten önce ellerini yıka."),
    ("after", "sonra", "preposition", "Bağlaç & Edat", "I watch TV after dinner.", "Yemekten sonra TV izlerim."),
    ("under", "altında", "preposition", "Bağlaç & Edat", "The cat is under the table.", "Kedi masanın altında."),
    ("between", "arasında", "preposition", "Bağlaç & Edat", "The bank is between the school and the park.", "Banka okul ile park arasında."),
]

WORD_TYPES_TR = {
    "noun": "isim",
    "verb": "fiil",
    "adjective": "sıfat",
    "adverb": "zarf",
    "preposition": "edat",
    "conjunction": "bağlaç",
    "interjection": "ünlem",
    "phrase": "kalıp",
}


def _load_extra_words():
    """vocab_extra*.py dosyalarındaki kelimeleri ekler (tekrar edenleri atlar)."""
    import importlib
    seen = {w[0].lower() for w in WORDS}
    for mod_name, list_name in (("vocab_extra1", "WORDS_EXTRA1"),
                                ("vocab_extra2", "WORDS_EXTRA2"),
                                ("vocab_extra3", "WORDS_EXTRA3")):
        try:
            mod = importlib.import_module(f"{__package__}.{mod_name}")
        except ImportError:
            continue
        for w in getattr(mod, list_name, []):
            if len(w) == 6 and w[0].lower() not in seen:
                seen.add(w[0].lower())
                WORDS.append(tuple(w))


_load_extra_words()


def categories():
    seen = []
    for w in WORDS:
        if w[3] not in seen:
            seen.append(w[3])
    return seen
