# -*- coding: utf-8 -*-
"""Kural tabanlı (çevrimdışı) cümle düzeltici.

Yapay zeka kadar akıllı değildir; Türkçe konuşanların en sık yaptığı
temel hataları yakalamak için tasarlanmıştır.
"""
import re

VOWELS = "aeiou"

IRREGULAR_PAST = {
    "went": "go", "gone": "go", "ate": "eat", "eaten": "eat", "saw": "see", "seen": "see",
    "came": "come", "took": "take", "taken": "take", "gave": "give", "given": "give",
    "made": "make", "had": "have", "did": "do", "done": "do", "bought": "buy",
    "wrote": "write", "written": "write", "spoke": "speak", "spoken": "speak",
    "drank": "drink", "slept": "sleep", "ran": "run", "found": "find", "told": "tell",
    "said": "say", "knew": "know", "known": "know", "thought": "think", "taught": "teach",
    "sold": "sell", "got": "get", "left": "leave", "met": "meet", "sat": "sit",
    "stood": "stand", "felt": "feel", "heard": "hear", "understood": "understand",
    "began": "begin", "swam": "swim", "drove": "drive", "flew": "fly", "forgot": "forget",
    "won": "win", "lost": "lose", "paid": "pay", "sent": "send", "spent": "spend",
    "brought": "bring", "caught": "catch", "fell": "fall", "broke": "break",
    "chose": "choose", "wore": "wear", "sang": "sing", "became": "become",
}

# "read", "put", "cut" gibi geçmiş hali aynı olan fiiller bilerek eklenmedi.
BASE_VERBS = {
    "go", "come", "eat", "drink", "play", "work", "live", "like", "love", "want", "need",
    "know", "think", "speak", "write", "watch", "listen", "study", "learn", "teach",
    "see", "look", "make", "take", "give", "buy", "sell", "open", "close", "start",
    "finish", "run", "walk", "sleep", "wait", "find", "try", "use", "get", "say", "tell",
    "help", "cook", "drive", "swim", "feel", "understand", "visit", "travel", "call",
    "clean", "wash", "sing", "dance", "hate", "prefer", "begin", "leave", "meet", "sit",
    "stand", "wear", "carry", "fly", "cry", "fix", "miss", "catch", "do", "smoke",
    "enjoy", "stay", "talk", "ask", "answer", "remember", "forget", "believe", "hope",
    "bring", "send", "spend", "pay", "win", "lose", "break", "choose", "become", "fall",
    "hear", "agree", "seem", "mean", "keep", "move", "change", "show", "follow", "arrive",
}

AUX_BLOCKERS = {
    "does", "did", "doesn't", "didn't", "do", "don't", "will", "would", "can", "could",
    "should", "must", "may", "might", "won't", "can't", "cannot", "couldn't", "shouldn't",
    "wouldn't", "let", "make", "made", "help", "to", "and", "or", "not", "if",
}

QUESTION_STARTERS = {
    "do", "does", "did", "is", "are", "am", "was", "were", "can", "could", "will", "would",
    "should", "have", "has", "what", "where", "when", "who", "whom", "whose", "why", "how",
    "which", "may", "must", "shall", "isn't", "aren't", "don't", "doesn't", "didn't",
}

CONTRACTIONS = {
    "dont": "don't", "doesnt": "doesn't", "didnt": "didn't", "cant": "can't", "wont": "won't",
    "isnt": "isn't", "arent": "aren't", "wasnt": "wasn't", "werent": "weren't",
    "havent": "haven't", "hasnt": "hasn't", "couldnt": "couldn't", "shouldnt": "shouldn't",
    "wouldnt": "wouldn't", "im": "I'm", "ive": "I've", "youre": "you're", "theyre": "they're",
    "thats": "that's", "whats": "what's",
}

PROPER_WORDS = [
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "january", "february", "april", "june", "july", "august", "september", "october",
    "november", "december", "english", "turkish", "german", "french", "spanish", "italian",
    "arabic", "russian", "japanese", "chinese", "turkey", "istanbul", "ankara", "izmir",
    "london", "paris", "america", "england", "europe", "germany", "france",
]

DOUBLE_COMPARATIVES = [
    "better", "worse", "bigger", "smaller", "taller", "shorter", "older", "younger",
    "faster", "slower", "cheaper", "easier", "happier", "longer", "hotter", "colder",
    "best", "worst", "biggest", "smallest", "tallest", "oldest", "youngest", "fastest",
    "cheapest", "easiest", "happiest", "longest", "hottest", "coldest",
]

CONSONANT_SOUND_EXCEPTIONS = (
    "university", "universe", "universal", "unit", "union", "unique", "uniform", "use",
    "usual", "euro", "one", "once", "ewe", "utensil", "ukrain",
)
VOWEL_SOUND_EXCEPTIONS = ("hour", "honest", "honor", "honour", "heir")


def third_person(verb):
    if verb == "have":
        return "has"
    if verb.endswith(("s", "sh", "ch", "x", "z", "o")):
        return verb + "es"
    if verb.endswith("y") and len(verb) > 1 and verb[-2] not in VOWELS:
        return verb[:-1] + "ies"
    return verb + "s"


THIRD_TO_BASE = {third_person(v): v for v in BASE_VERBS}
THIRD_TO_BASE["has"] = "have"


def past_regular(verb):
    if verb.endswith("e"):
        return verb + "d"
    if verb.endswith("y") and verb[-2] not in VOWELS:
        return verb[:-1] + "ied"
    return verb + "ed"


ED_TO_BASE = {past_regular(v): v for v in BASE_VERBS}


def to_base(word):
    """Fiilin çekimli halini yalın hale çevirir; bilinmiyorsa None döner."""
    w = word.lower()
    if w in BASE_VERBS:
        return None
    for table in (IRREGULAR_PAST, THIRD_TO_BASE, ED_TO_BASE):
        if w in table:
            return table[w]
    return None


def starts_with_vowel_sound(word):
    w = word.lower()
    if w.startswith(VOWEL_SOUND_EXCEPTIONS):
        return True
    if w.startswith(CONSONANT_SOUND_EXCEPTIONS):
        return False
    return w[:1] in VOWELS


def match_case(src, new):
    if src[:1].isupper() and new:
        return new[0].upper() + new[1:]
    return new


def previous_word(text, pos):
    m = re.search(r"([A-Za-z']+)\W*$", text[:pos])
    return m.group(1).lower() if m else ""


class _Fixer:
    def __init__(self, text):
        self.text = text
        self.errors = []

    def sub(self, pattern, repl, explanation, flags=re.IGNORECASE):
        def _cb(m):
            new = repl(m) if callable(repl) else m.expand(repl)
            if new is None or new == m.group(0):
                return m.group(0)
            self.errors.append({"wrong": m.group(0), "right": new, "explanation": explanation})
            return new

        self.text = re.sub(pattern, _cb, self.text, flags=flags)


def correct_sentence(text):
    f = _Fixer(text)

    # Boşluk düzenleme (hata olarak gösterilmez)
    f.text = re.sub(r"\s+", " ", f.text).strip()
    f.text = re.sub(r"\s+([,.!?;:])", r"\1", f.text)
    if not f.text:
        return {"corrected": "", "is_correct": True, "errors": [], "source": "rule"}

    # 1) Kesme işaretsiz kısaltmalar
    f.sub(r"\b(" + "|".join(CONTRACTIONS) + r")\b",
          lambda m: match_case(m.group(0), CONTRACTIONS[m.group(0).lower()]),
          "Kısaltmalarda kesme işareti (') kullanılır: don't, can't, I'm.")

    # 2) Küçük 'i'
    f.sub(r"\bi\b", "I", "'I' (ben) her zaman büyük harfle yazılır.", flags=0)

    # 3) Yaş: I have 20 years old -> I am 20 years old
    be_for = {"i": "am", "he": "is", "she": "is", "it": "is", "you": "are", "we": "are", "they": "are"}
    f.sub(r"\b(I|you|we|they|he|she)\s+(have|has)\s+(\d+)\s+(years?)\s+old\b",
          lambda m: f"{m.group(1)} {be_for[m.group(1).lower()]} {m.group(3)} {m.group(4)} old",
          "Yaş söylerken 'have' değil 'be' (am/is/are) kullanılır: I am 20 years old.")

    # 4) to be uyumu
    f.sub(r"\b(I)\s+(is|are)\b", r"\1 am", "'I' öznesi ile 'am' kullanılır.")
    f.sub(r"\b(he|she|it)\s+(are|am)\b", r"\1 is", "He / She / It ile 'is' kullanılır.")
    f.sub(r"\b(you|we|they)\s+(is|am)\b", r"\1 are", "You / We / They ile 'are' kullanılır.")
    f.sub(r"\b(people|children|men|women)\s+is\b", r"\1 are",
          "Bu kelime çoğuldur; 'are' ile kullanılır.")

    def _was(m):
        if previous_word(m.string, m.start()) in ("if", "wish"):
            return None  # If I were you... (doğru kullanım)
        return f"{m.group(1)} was"
    f.sub(r"\b(I|he|she|it)\s+were\b", _was, "I / He / She / It ile geçmişte 'was' kullanılır.")
    f.sub(r"\b(you|we|they)\s+was\b", r"\1 were", "You / We / They ile geçmişte 'were' kullanılır.")

    # 5) agree 'be' ile kullanılmaz
    f.sub(r"\b(I|you|we|they|he|she)\s+(am|is|are)\s+agree\b",
          lambda m: f"{m.group(1)} {'agrees' if m.group(1).lower() in ('he', 'she') else 'agree'}",
          "'agree' bir fiildir, önüne am/is/are gelmez: I agree.")

    # 6) do/does & have/has uyumu
    f.sub(r"\b(he|she|it)\s+don't\b", r"\1 doesn't", "He / She / It ile 'doesn't' kullanılır.")
    f.sub(r"\b(he|she|it)\s+do not\b", r"\1 does not", "He / She / It ile 'does not' kullanılır.")
    f.sub(r"\b(I|you|we|they)\s+doesn't\b", r"\1 don't", "I / You / We / They ile 'don't' kullanılır.")
    f.sub(r"\b(I|you|we|they)\s+does not\b", r"\1 do not", "I / You / We / They ile 'do not' kullanılır.")

    def _has(m):
        if previous_word(m.string, m.start()) in AUX_BLOCKERS:
            return None
        return f"{m.group(1)} has"
    f.sub(r"\b(he|she|it)\s+have\b", _has, "He / She / It ile 'has' kullanılır.")
    f.sub(r"\b(I|you|we|they)\s+has\b", r"\1 have", "I / You / We / They ile 'have' kullanılır.")

    # 7) Modal + to
    f.sub(r"\b(can|could|must|should|will|might|may)\s+to\s+(\w+)", r"\1 \2",
          "Modal fiillerden (can, will, must...) sonra 'to' kullanılmaz.")

    # 8) Yardımcı fiil / modal sonrası yalın fiil
    aux = (r"can|could|must|should|will|would|might|did|didn't|does|doesn't|do|don't|"
           r"won't|can't|cannot|couldn't|shouldn't|wouldn't")

    def _base2(m):
        base = to_base(m.group(2))
        return f"{m.group(1)} {match_case(m.group(2), base)}" if base else None
    f.sub(r"\b(" + aux + r"|did not|does not|do not|will not)\s+([A-Za-z]+)\b", _base2,
          "Yardımcı fiil veya modaldan (did, does, can, will...) sonra fiil yalın halde kullanılır.")

    def _base3(m):
        base = to_base(m.group(3))
        return f"{m.group(1)} {m.group(2)} {base}" if base else None
    f.sub(r"\b(" + aux + r")\s+(I|you|he|she|it|we|they)\s+([A-Za-z]+)\b", _base3,
          "Soru cümlesinde yardımcı fiilden sonra ana fiil yalın halde kullanılır: Did you go?")

    # 9) Geniş zaman 3. tekil şahıs -s
    def _third(m):
        verb = m.group(2).lower()
        if verb not in BASE_VERBS:
            return None
        if previous_word(m.string, m.start()) in AUX_BLOCKERS:
            return None
        return f"{m.group(1)} {third_person(verb)}"
    f.sub(r"\b(he|she|it)\s+([A-Za-z]+)\b", _third,
          "Geniş zamanda He / She / It ile fiil -s / -es takısı alır: she works, he goes.")

    # 10) Çift olumsuz
    f.sub(r"\b(don't|doesn't|didn't|can't|won't|isn't|aren't|wasn't|haven't|hasn't|not)"
          r"((?:\s+\w+){0,2})\s+nothing\b",
          lambda m: f"{m.group(1)}{m.group(2)} anything",
          "İngilizcede çift olumsuz kullanılmaz: I don't have anything (I don't have nothing ✗).")

    # 11) Çift karşılaştırma
    f.sub(r"\b(more|most)\s+(" + "|".join(DOUBLE_COMPARATIVES) + r")\b", r"\2",
          "Karşılaştırma ekli sıfatla 'more / most' birlikte kullanılmaz: better (more better ✗).")

    # 12) Türkçe konuşanların sık yaptığı hatalar
    f.sub(r"\b(listen|listens|listening|listened)\s+(?!to\b)(music|me|him|her|them|us|it|the|this|my|your)\b",
          r"\1 to \2", "'listen' fiilinden sonra 'to' gelir: listen to music.")
    f.sub(r"\b(go|goes|going|went|gone|come|comes|coming|came|get|got)\s+to\s+home\b", r"\1 home",
          "'home' ile 'to' kullanılmaz: go home, come home.")
    f.sub(r"\b(discuss|discusses|discussed|discussing)\s+about\b", r"\1",
          "'discuss' fiilinden sonra 'about' gelmez: discuss the problem.")
    f.sub(r"\bmarried\s+with\b", "married to", "'married' ile 'to' kullanılır: married to someone.")

    # 13) a / an
    def _article(m):
        art, word = m.group(1), m.group(2)
        if word.lower() in ("is", "are", "was", "and", "or", "of", "in", "on", "at", "if", "it"):
            return None  # "Plan A is..." gibi durumlar
        correct = "an" if starts_with_vowel_sound(word) else "a"
        if art.lower() == correct:
            return None
        return f"{match_case(art, correct)} {word}"
    f.sub(r"\b(a|an)\s+([A-Za-z]+)\b", _article,
          "Sesli harf SESİ ile başlayan kelimelerden önce 'an', diğerlerinde 'a' kullanılır.")

    # 14) Özel isimler
    f.sub(r"\b(" + "|".join(PROPER_WORDS) + r")\b", lambda m: m.group(0).capitalize(),
          "Gün, ay, dil, ülke ve şehir isimleri büyük harfle başlar.", flags=0)

    # 15) Cümle başı büyük harf
    f.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(),
          "Cümle büyük harfle başlar.", flags=0)

    # 16) Noktalama
    sentences = re.split(r"(?<=[.!?])\s+", f.text)
    last = sentences[-1]
    words = re.findall(r"[A-Za-z']+", last.lower())
    is_question = bool(words) and words[0] in QUESTION_STARTERS and not (
        len(words) > 1 and words[0] in ("what", "how") and words[1] in ("a", "an"))
    if not f.text.endswith((".", "!", "?")):
        mark = "?" if is_question else "."
        f.errors.append({"wrong": last, "right": last + mark,
                         "explanation": "Cümlenin sonuna noktalama işareti konur (soru ise '?')."})
        f.text += mark
    elif f.text.endswith(".") and is_question:
        f.errors.append({"wrong": last, "right": last[:-1] + "?",
                         "explanation": "Soru cümleleri soru işareti (?) ile biter."})
        f.text = f.text[:-1] + "?"

    # Tekrarlanan hataları temizle
    unique, seen = [], set()
    for e in f.errors:
        key = (e["wrong"].lower(), e["right"].lower())
        if key not in seen:
            seen.add(key)
            unique.append(e)

    return {"corrected": f.text, "is_correct": not unique, "errors": unique, "source": "rule"}


if __name__ == "__main__":
    tests = [
        "i am agree with you",
        "he go to school every day",
        "she dont like apple",
        "I didn't went to home yesterday",
        "does she likes english",
        "they is my friends",
        "I have 25 years old",
        "this is more better",
        "I can to swim",
        "i listen music on monday",
        "I don't have nothing",
        "she is a honest woman and i have a apple",
        "If I were you, I would go.",
        "where do you live",
        "Does he go to school?",
    ]
    for t in tests:
        r = correct_sentence(t)
        print(f"{t!r:50} -> {r['corrected']!r}  ({len(r['errors'])} hata)")
