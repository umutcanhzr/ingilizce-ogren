# -*- coding: utf-8 -*-
"""İngilizce Öğren - sade bir masaüstü uygulaması.

Çalıştırmak için:  python main.py
Ek kütüphane gerekmez (Python 3.8+ ve tkinter yeterli).
"""
import json
import os
import queue
import random
import threading
import tkinter as tk
import webbrowser
from tkinter import ttk, messagebox

from ai_corrector import DEFAULT_MODEL, AIError, correct_with_ai
from corrector import correct_sentence
from data.grammar import LESSONS
from data.vocabulary import WORD_TYPES_TR, WORDS, categories
from pronunciation import Pronouncer, Speaker

APP_DIR = os.path.dirname(os.path.abspath(__file__))
SETTINGS_FILE = os.path.join(APP_DIR, "settings.json")

# --- Renkler & yazı tipleri ---
BG = "#f5f7fb"
CARD = "#ffffff"
ACCENT = "#4f6bed"
TEXT = "#1f2937"
MUTED = "#6b7280"
GREEN = "#15803d"
RED = "#b91c1c"
FONT = ("Segoe UI", 11)
FONT_B = ("Segoe UI", 11, "bold")
FONT_H = ("Segoe UI", 16, "bold")


# ---------------------------------------------------------------- Ayarlar
class Settings:
    def __init__(self):
        self.data = {"api_key": "", "model": DEFAULT_MODEL, "use_ai": True, "known_words": []}
        try:
            with open(SETTINGS_FILE, encoding="utf-8") as fh:
                self.data.update(json.load(fh))
        except (OSError, json.JSONDecodeError):
            pass

    def save(self):
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as fh:
                json.dump(self.data, fh, ensure_ascii=False, indent=2)
        except OSError as e:
            messagebox.showerror("Hata", f"Ayarlar kaydedilemedi:\n{e}")

    @property
    def api_key(self):
        return self.data.get("api_key") or os.environ.get("GEMINI_API_KEY", "")

    @property
    def ai_enabled(self):
        return bool(self.data.get("use_ai") and self.api_key)


def scrolled_text(parent, **kw):
    frame = ttk.Frame(parent, style="Card.TFrame")
    txt = tk.Text(frame, wrap="word", relief="flat", bg=CARD, fg=TEXT, font=FONT,
                  padx=14, pady=12, highlightthickness=0, **kw)
    sb = ttk.Scrollbar(frame, orient="vertical", command=txt.yview)
    txt.configure(yscrollcommand=sb.set)
    txt.pack(side="left", fill="both", expand=True)
    sb.pack(side="right", fill="y")
    return frame, txt


# ---------------------------------------------------------------- Sözlük
class DictionaryTab(ttk.Frame):
    def __init__(self, master, pron, speaker):
        super().__init__(master, padding=16)
        self.pron, self.speaker = pron, speaker
        self.current = None
        top = ttk.Frame(self)
        top.pack(fill="x")
        ttk.Label(top, text="Ara:").pack(side="left")
        self.query = tk.StringVar()
        self.query.trace_add("write", lambda *_: self.refresh())
        entry = ttk.Entry(top, textvariable=self.query, width=30, font=FONT)
        entry.pack(side="left", padx=(6, 16))
        entry.focus_set()
        ttk.Label(top, text="Kategori:").pack(side="left")
        self.cat = tk.StringVar(value="Tümü")
        cb = ttk.Combobox(top, textvariable=self.cat, values=["Tümü"] + categories(),
                          state="readonly", width=18)
        cb.pack(side="left", padx=6)
        cb.bind("<<ComboboxSelected>>", lambda _: self.refresh())
        self.count = ttk.Label(top, style="Muted.TLabel")
        self.count.pack(side="right")

        cols = ("en", "say", "tr", "type", "ex")
        titles = ("İngilizce", "Okunuş", "Türkçe", "Tür", "Örnek Cümle")
        widths = (140, 130, 170, 70, 380)
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=14)
        for c, title, w in zip(cols, titles, widths):
            self.tree.heading(c, text=title)
            self.tree.column(c, width=w, minwidth=60, anchor="w", stretch=(c == "ex"))
        self.tree.pack(fill="both", expand=True, pady=12)
        self.tree.bind("<<TreeviewSelect>>", self.show_detail)
        self.tree.bind("<Double-1>", lambda _: self.speak(False))

        bottom = ttk.Frame(self, style="Card.TFrame", padding=14)
        bottom.pack(fill="x")
        self.detail = ttk.Label(bottom, style="Card.TLabel", wraplength=620, justify="left",
                                text="Bir kelime seçin. Çift tıklayınca kelime sesli okunur.")
        self.detail.pack(side="left", fill="x", expand=True)
        btns = ttk.Frame(bottom, style="Card.TFrame")
        btns.pack(side="right")
        ttk.Button(btns, text="🔊 Kelimeyi dinle", style="Accent.TButton",
                   command=lambda: self.speak(False)).pack(fill="x", pady=2)
        ttk.Button(btns, text="🔊 Cümleyi dinle", command=lambda: self.speak(True)).pack(fill="x", pady=2)
        self.slow = tk.BooleanVar(value=False)
        tk.Checkbutton(btns, text="🐢 Yavaş oku", variable=self.slow, bg=CARD, fg=TEXT,
                       activebackground=CARD, font=FONT).pack(anchor="w")
        if not speaker.available:
            ttk.Label(btns, text="(Ses yalnızca Windows'ta)", style="Card.TLabel").pack()
        self.refresh()

    def speak(self, sentence):
        if self.current:
            self.speaker.say(self.current[4] if sentence else self.current[0], self.slow.get())

    def refresh(self):
        q = self.query.get().strip().lower()
        cat = self.cat.get()
        self.tree.delete(*self.tree.get_children())
        n = 0
        for i, (en, tr, typ, c, _, _) in enumerate(WORDS):
            if cat != "Tümü" and c != cat:
                continue
            if q and q not in en.lower() and q not in tr.lower():
                continue
            self.tree.insert("", "end", iid=str(i), values=(
                en, self.pron.get(en)[1], tr, WORD_TYPES_TR.get(typ, typ), WORDS[i][4]))
            n += 1
        self.count.config(text=f"{n} kelime")

    def show_detail(self, _=None):
        sel = self.tree.selection()
        if not sel:
            return
        self.current = WORDS[int(sel[0])]
        en, tr, typ, cat, ex, ex_tr = self.current
        ipa, say = self.pron.get(en)
        reading = f"   /{ipa}/   okunuşu: {say}" if say else ""
        self.detail.config(text=f"{en}{reading}\n{tr}   ({WORD_TYPES_TR.get(typ, typ)} · {cat})\n\n"
                                f"Örnek:  {ex}\n            {ex_tr}")


# ---------------------------------------------------------------- Kelime kartları
class FlashcardTab(ttk.Frame):
    def __init__(self, master, settings, pron, speaker):
        super().__init__(master, padding=16)
        self.settings = settings
        self.pron, self.speaker = pron, speaker
        self.known = set(settings.data.get("known_words", []))

        top = ttk.Frame(self)
        top.pack(fill="x")
        ttk.Label(top, text="Kategori:").pack(side="left")
        self.cat = tk.StringVar(value="Tümü")
        cb = ttk.Combobox(top, textvariable=self.cat, values=["Tümü"] + categories(),
                          state="readonly", width=18)
        cb.pack(side="left", padx=6)
        cb.bind("<<ComboboxSelected>>", lambda _: self.build_deck())
        self.only_unknown = tk.BooleanVar(value=False)
        ttk.Checkbutton(top, text="Sadece bilmediklerim", variable=self.only_unknown,
                        command=self.build_deck).pack(side="left", padx=12)
        self.tr_first = tk.BooleanVar(value=False)
        ttk.Checkbutton(top, text="Önce Türkçe göster", variable=self.tr_first,
                        command=self.show).pack(side="left")
        ttk.Button(top, text="🔀 Karıştır", command=self.shuffle).pack(side="right")

        self.card = tk.Label(self, bg=CARD, fg=TEXT, font=("Segoe UI", 30, "bold"),
                             wraplength=650, justify="center", cursor="hand2",
                             relief="flat", bd=0, height=5)
        self.card.pack(fill="both", expand=True, pady=16)
        self.card.bind("<Button-1>", lambda _: self.flip())
        self.sub = ttk.Label(self, style="Muted.TLabel", anchor="center", justify="center",
                             wraplength=650)
        self.sub.pack(fill="x")

        nav = ttk.Frame(self)
        nav.pack(pady=12)
        ttk.Button(nav, text="◀ Önceki", command=lambda: self.move(-1)).pack(side="left", padx=4)
        ttk.Button(nav, text="Çevir (Boşluk)", command=self.flip).pack(side="left", padx=4)
        ttk.Button(nav, text="Sonraki ▶", command=lambda: self.move(1)).pack(side="left", padx=4)
        ttk.Button(nav, text="🔊 Dinle", command=self.speak).pack(side="left", padx=4)
        ttk.Button(nav, text="✓ Biliyorum", style="Green.TButton",
                   command=lambda: self.mark(True)).pack(side="left", padx=(20, 4))
        ttk.Button(nav, text="✗ Tekrar et", style="Red.TButton",
                   command=lambda: self.mark(False)).pack(side="left", padx=4)
        self.status = ttk.Label(self, style="Muted.TLabel")
        self.status.pack()
        self.build_deck()

    def build_deck(self):
        cat = self.cat.get()
        self.deck = [w for w in WORDS
                     if (cat == "Tümü" or w[3] == cat)
                     and not (self.only_unknown.get() and w[0] in self.known)]
        self.idx = 0
        self.show()

    def shuffle(self):
        random.shuffle(self.deck)
        self.idx = 0
        self.show()

    def show(self):
        self.flipped = False
        self._render()

    def _render(self):
        if not self.deck:
            self.card.config(text="🎉 Bu listede kelime kalmadı!", fg=GREEN)
            self.sub.config(text="")
            self.status.config(text=f"Bilinen kelime: {len(self.known)} / {len(WORDS)}")
            return
        en, tr, typ, _, ex, ex_tr = self.deck[self.idx]
        front, back = (tr, en) if self.tr_first.get() else (en, tr)
        if not self.flipped:
            self.card.config(text=front, fg=TEXT)
            say = self.pron.get(en)[1]
            hint = f"okunuşu: {say}    ·    " if say and not self.tr_first.get() else ""
            self.sub.config(text=hint + "Anlamını görmek için karta tıklayın")
        else:
            self.card.config(text=back, fg=ACCENT)
            self.sub.config(text=f"({WORD_TYPES_TR.get(typ, typ)})   {ex}\n{ex_tr}")
        mark = "  ✓ biliniyor" if en in self.known else ""
        self.status.config(text=f"{self.idx + 1} / {len(self.deck)}{mark}    ·    "
                                f"Bilinen kelime: {len(self.known)} / {len(WORDS)}")

    def flip(self):
        self.flipped = not self.flipped
        self._render()

    def speak(self):
        if self.deck:
            self.speaker.say(self.deck[self.idx][0])

    def move(self, step):
        if self.deck:
            self.idx = (self.idx + step) % len(self.deck)
            self.show()

    def mark(self, known):
        if not self.deck:
            return
        en = self.deck[self.idx][0]
        (self.known.add if known else self.known.discard)(en)
        self.settings.data["known_words"] = sorted(self.known)
        self.settings.save()
        if known and self.only_unknown.get():
            self.deck.pop(self.idx)
            if self.idx >= len(self.deck):
                self.idx = 0
            self.show()
        else:
            self.move(1)


# ---------------------------------------------------------------- Gramer
class GrammarTab(ttk.Frame):
    def __init__(self, master, on_quiz):
        super().__init__(master, padding=16)
        self.on_quiz = on_quiz
        left = ttk.Frame(self)
        left.pack(side="left", fill="y")
        ttk.Label(left, text="Dersler", style="H.TLabel").pack(anchor="w", pady=(0, 8))
        self.listbox = tk.Listbox(left, width=34, font=FONT, relief="flat", bg=CARD, fg=TEXT,
                                  selectbackground=ACCENT, selectforeground="white",
                                  highlightthickness=0, activestyle="none", exportselection=False)
        for les in LESSONS:
            self.listbox.insert("end", f"  [{les['level']}]  {les['title']}")
        self.listbox.pack(fill="y", expand=True)
        self.listbox.bind("<<ListboxSelect>>", self.show_lesson)

        right = ttk.Frame(self)
        right.pack(side="left", fill="both", expand=True, padx=(16, 0))
        frame, self.text = scrolled_text(right)
        frame.pack(fill="both", expand=True)
        self.quiz_btn = ttk.Button(right, text="📝 Bu dersin alıştırmasını çöz",
                                   style="Accent.TButton", command=self._quiz)
        self.quiz_btn.pack(anchor="e", pady=(10, 0))

        t = self.text
        t.tag_configure("title", font=("Segoe UI", 18, "bold"), foreground=TEXT, spacing3=8)
        t.tag_configure("h", font=("Segoe UI", 13, "bold"), foreground=ACCENT, spacing1=12, spacing3=4)
        t.tag_configure("p", spacing3=4, lmargin1=4, lmargin2=16)
        t.tag_configure("f", font=("Consolas", 11, "bold"), background="#eef2ff",
                        foreground="#3730a3", lmargin1=10, lmargin2=10, spacing1=4, spacing3=4)
        t.tag_configure("en", font=FONT_B, foreground=GREEN, lmargin1=20)
        t.tag_configure("tr", foreground=MUTED, lmargin1=20, spacing3=6)
        t.tag_configure("tip", background="#fef9c3", foreground="#854d0e", lmargin1=10,
                        lmargin2=10, spacing1=10, spacing3=4)
        self.listbox.selection_set(0)
        self.show_lesson()

    def show_lesson(self, _=None):
        sel = self.listbox.curselection()
        if not sel:
            return
        les = LESSONS[sel[0]]
        t = self.text
        t.config(state="normal")
        t.delete("1.0", "end")
        t.insert("end", les["title"] + "\n", "title")
        t.insert("end", f"Seviye: {les['level']}\n\n", "tr")
        for kind, val in les["content"]:
            if kind == "ex":
                t.insert("end", "▸ " + val[0] + "\n", "en")
                t.insert("end", "   " + val[1] + "\n", "tr")
            elif kind == "tip":
                t.insert("end", " 💡 " + val + " \n", "tip")
            else:
                t.insert("end", val + "\n", kind)
        t.config(state="disabled")

    def _quiz(self):
        sel = self.listbox.curselection()
        if sel:
            self.on_quiz(sel[0])


# ---------------------------------------------------------------- Cümle düzeltme
class CorrectionTab(ttk.Frame):
    def __init__(self, master, settings):
        super().__init__(master, padding=16)
        self.settings = settings
        self.results = queue.Queue()

        ttk.Label(self, text="İngilizce bir cümle yazın:", style="H.TLabel").pack(anchor="w")
        self.input = tk.Text(self, height=4, wrap="word", font=("Segoe UI", 13), relief="flat",
                             bg=CARD, fg=TEXT, padx=12, pady=10, highlightthickness=1,
                             highlightbackground="#d1d5db", highlightcolor=ACCENT)
        self.input.pack(fill="x", pady=8)
        self.input.bind("<Control-Return>", lambda _: (self.check(), "break")[1])

        row = ttk.Frame(self)
        row.pack(fill="x")
        self.btn = ttk.Button(row, text="✔ Düzelt  (Ctrl+Enter)", style="Accent.TButton",
                              command=self.check)
        self.btn.pack(side="left")
        ttk.Button(row, text="Temizle", command=self.clear).pack(side="left", padx=8)
        self.mode = ttk.Label(row, style="Muted.TLabel")
        self.mode.pack(side="right")

        frame, self.out = scrolled_text(self)
        frame.pack(fill="both", expand=True, pady=(12, 0))
        o = self.out
        o.tag_configure("label", font=FONT_B, foreground=MUTED, spacing1=8)
        o.tag_configure("ok", font=("Segoe UI", 14, "bold"), foreground=GREEN, spacing3=6)
        o.tag_configure("corrected", font=("Segoe UI", 14, "bold"), foreground=TEXT, spacing3=6)
        o.tag_configure("wrong", foreground=RED, overstrike=True, font=FONT_B)
        o.tag_configure("right", foreground=GREEN, font=FONT_B)
        o.tag_configure("explain", foreground=TEXT, lmargin1=24, lmargin2=24, spacing3=6)
        o.tag_configure("muted", foreground=MUTED)
        o.tag_configure("tip", background="#fef9c3", foreground="#854d0e")
        self.update_mode()
        self._write([("Örnek: \"she dont like apple\" yazıp Düzelt'e basın.", "muted")])

    def update_mode(self):
        if self.settings.ai_enabled:
            self.mode.config(text="🤖 Yapay zeka modu (Gemini)")
        else:
            self.mode.config(text="📘 Temel mod (çevrimdışı kurallar) — AI için Ayarlar'a API anahtarı girin")

    def clear(self):
        self.input.delete("1.0", "end")
        self._write([])
        self.input.focus_set()

    def _write(self, parts):
        o = self.out
        o.config(state="normal")
        o.delete("1.0", "end")
        for text, tag in parts:
            o.insert("end", text, tag)
        o.config(state="disabled")

    def check(self):
        sentence = self.input.get("1.0", "end").strip()
        if not sentence:
            return
        self.update_mode()
        if not self.settings.ai_enabled:
            self.render(correct_sentence(sentence))
            return
        self.btn.config(state="disabled")
        self._write([("Yapay zeka kontrol ediyor...", "muted")])
        key, model = self.settings.api_key, self.settings.data.get("model") or DEFAULT_MODEL

        def worker():
            try:
                self.results.put(("ok", correct_with_ai(sentence, key, model)))
            except AIError as e:
                res = correct_sentence(sentence)
                res["warning"] = f"{e}\nTemel kurallarla kontrol edildi."
                self.results.put(("ok", res))

        threading.Thread(target=worker, daemon=True).start()
        self.after(100, self._poll)

    def _poll(self):
        try:
            _, res = self.results.get_nowait()
        except queue.Empty:
            self.after(100, self._poll)
            return
        self.btn.config(state="normal")
        self.render(res)

    def render(self, res):
        parts = []
        if res.get("warning"):
            parts.append(("⚠ " + res["warning"] + "\n\n", "tip"))
        errors = res.get("errors", [])
        if res.get("is_correct") and not errors:
            parts.append(("✓ Harika! Cümlende hata bulunamadı.\n", "ok"))
            parts.append((res.get("corrected", "") + "\n", "corrected"))
        else:
            parts.append(("Doğru hali:\n", "label"))
            parts.append((res.get("corrected", "") + "\n", "corrected"))
            parts.append((f"\nHatalar ({len(errors)}):\n", "label"))
            for i, e in enumerate(errors, 1):
                parts.append((f"{i}. ", "muted"))
                parts.append((e.get("wrong", ""), "wrong"))
                parts.append(("  →  ", "muted"))
                parts.append((e.get("right", "") + "\n", "right"))
                parts.append((e.get("explanation", "") + "\n", "explain"))
        if res.get("translation"):
            parts.append(("\nTürkçe anlamı:\n", "label"))
            parts.append((res["translation"] + "\n", "explain"))
        if res.get("tip"):
            parts.append(("\n 💡 " + res["tip"] + " \n", "tip"))
        if res.get("source") == "rule":
            parts.append(("\n(Temel mod yalnızca sık yapılan hataları yakalar. Daha ayrıntılı "
                          "düzeltme için Ayarlar'dan Gemini API anahtarı ekleyin.)", "muted"))
        self._write(parts)


# ---------------------------------------------------------------- Quiz
class QuizTab(ttk.Frame):
    VOCAB_EN = "Kelime: İngilizce → Türkçe"
    VOCAB_TR = "Kelime: Türkçe → İngilizce"
    GRAMMAR_ALL = "Gramer: Karışık"
    QUESTION_COUNT = 10

    def __init__(self, master):
        super().__init__(master, padding=16)
        top = ttk.Frame(self)
        top.pack(fill="x")
        ttk.Label(top, text="Alıştırma türü:").pack(side="left")
        self.source = tk.StringVar(value=self.VOCAB_EN)
        values = [self.VOCAB_EN, self.VOCAB_TR, self.GRAMMAR_ALL] + \
                 [f"Gramer: {les['title']}" for les in LESSONS]
        ttk.Combobox(top, textvariable=self.source, values=values, state="readonly",
                     width=45).pack(side="left", padx=8)
        ttk.Button(top, text="▶ Başla", style="Accent.TButton", command=self.start).pack(side="left")
        self.progress = ttk.Label(top, style="Muted.TLabel")
        self.progress.pack(side="right")

        self.q_label = ttk.Label(self, style="Question.TLabel", wraplength=700, justify="center",
                                 anchor="center")
        self.q_label.pack(fill="x", pady=(30, 20))
        self.opt_frame = ttk.Frame(self)
        self.opt_frame.pack()
        self.buttons = []
        for i in range(4):
            b = tk.Button(self.opt_frame, font=("Segoe UI", 12), width=40, relief="flat",
                          bg=CARD, fg=TEXT, activebackground="#e0e7ff", cursor="hand2",
                          bd=0, pady=8, command=lambda i=i: self.answer(i))
            b.pack(pady=4)
            self.buttons.append(b)
        self.feedback = ttk.Label(self, wraplength=700, justify="center", anchor="center", font=FONT)
        self.feedback.pack(fill="x", pady=14)
        self.next_btn = ttk.Button(self, text="Sonraki ▶", command=self.next_question)
        self.next_btn.pack()
        self.reset_view("Bir alıştırma türü seçip 'Başla' butonuna basın.")

    def reset_view(self, msg):
        self.q_label.config(text=msg)
        for b in self.buttons:
            b.pack_forget()
        self.feedback.config(text="")
        self.next_btn.pack_forget()
        self.progress.config(text="")

    def select_lesson(self, index):
        self.source.set(f"Gramer: {LESSONS[index]['title']}")
        self.start()

    def _vocab_questions(self, en_to_tr):
        words = random.sample(WORDS, min(self.QUESTION_COUNT, len(WORDS)))
        qs = []
        for w in words:
            ask, ans = (w[0], w[1]) if en_to_tr else (w[1], w[0])
            pool = [x for x in WORDS if x[2] == w[2] and x[0] != w[0]] or WORDS
            wrong = []
            for x in random.sample(pool, len(pool)):
                val = x[1] if en_to_tr else x[0]
                if val != ans and val not in wrong:
                    wrong.append(val)
                if len(wrong) == 3:
                    break
            opts = wrong + [ans]
            random.shuffle(opts)
            lang = "Türkçesi" if en_to_tr else "İngilizcesi"
            qs.append({"q": f"'{ask}' kelimesinin {lang} nedir?", "options": opts,
                       "answer": opts.index(ans), "explain": f"{w[0]} = {w[1]}   ·   {w[4]}"})
        return qs

    def start(self):
        src = self.source.get()
        if src == self.VOCAB_EN:
            qs = self._vocab_questions(True)
        elif src == self.VOCAB_TR:
            qs = self._vocab_questions(False)
        elif src == self.GRAMMAR_ALL:
            qs = [q for les in LESSONS for q in les["quiz"]]
            qs = random.sample(qs, min(self.QUESTION_COUNT, len(qs)))
        else:
            title = src.replace("Gramer: ", "", 1)
            qs = list(next(les["quiz"] for les in LESSONS if les["title"] == title))
            random.shuffle(qs)
        self.questions, self.i, self.score = qs, 0, 0
        for b in self.buttons:
            b.pack(pady=4)
        self.show_question()

    def show_question(self):
        q = self.questions[self.i]
        self.answered = False
        self.q_label.config(text=q["q"])
        for b, opt in zip(self.buttons, q["options"]):
            b.config(text=opt, bg=CARD, fg=TEXT, state="normal")
        self.feedback.config(text="")
        self.next_btn.pack_forget()
        self.progress.config(text=f"Soru {self.i + 1} / {len(self.questions)}   ·   Puan: {self.score}")

    def answer(self, idx):
        if self.answered:
            return
        self.answered = True
        q = self.questions[self.i]
        correct = idx == q["answer"]
        if correct:
            self.score += 1
        for j, b in enumerate(self.buttons):
            if j == q["answer"]:
                b.config(bg="#dcfce7", fg=GREEN)
            elif j == idx:
                b.config(bg="#fee2e2", fg=RED)
        head = "✓ Doğru!" if correct else "✗ Yanlış."
        self.feedback.config(text=f"{head}  {q.get('explain', '')}", foreground=GREEN if correct else RED)
        self.progress.config(text=f"Soru {self.i + 1} / {len(self.questions)}   ·   Puan: {self.score}")
        last = self.i == len(self.questions) - 1
        self.next_btn.config(text="Sonucu gör" if last else "Sonraki ▶")
        self.next_btn.pack()

    def next_question(self):
        self.i += 1
        if self.i < len(self.questions):
            self.show_question()
            return
        total = len(self.questions)
        pct = round(100 * self.score / total)
        msg = "Mükemmel! 🎉" if pct >= 90 else "Çok iyi! 👍" if pct >= 70 else \
              "Fena değil, biraz daha pratik! 💪" if pct >= 50 else "Dersi tekrar gözden geçirelim 📘"
        self.reset_view(f"Sonuç: {self.score} / {total}  (%{pct})\n{msg}\n\nTekrar denemek için 'Başla'ya basın.")


# ---------------------------------------------------------------- Ayarlar
class SettingsTab(ttk.Frame):
    def __init__(self, master, settings, on_change):
        super().__init__(master, padding=24)
        self.settings, self.on_change = settings, on_change
        ttk.Label(self, text="Yapay Zeka (Gemini) Ayarları", style="H.TLabel").pack(anchor="w")
        ttk.Label(self, style="Muted.TLabel", wraplength=700, justify="left",
                  text="Cümle düzeltmenin daha akıllı olması için ücretsiz bir Gemini API anahtarı "
                       "girebilirsiniz. Anahtar yoksa uygulama çevrimdışı temel kurallarla çalışır.").pack(anchor="w", pady=(4, 16))

        form = ttk.Frame(self)
        form.pack(anchor="w")
        ttk.Label(form, text="API anahtarı:").grid(row=0, column=0, sticky="w", pady=6)
        self.key = tk.StringVar(value=settings.data.get("api_key", ""))
        self.key_entry = ttk.Entry(form, textvariable=self.key, width=50, show="•")
        self.key_entry.grid(row=0, column=1, padx=8)
        self.show_key = tk.BooleanVar(value=False)
        ttk.Checkbutton(form, text="Göster", variable=self.show_key,
                        command=lambda: self.key_entry.config(show="" if self.show_key.get() else "•")
                        ).grid(row=0, column=2)
        ttk.Label(form, text="Model:").grid(row=1, column=0, sticky="w", pady=6)
        self.model = tk.StringVar(value=settings.data.get("model", DEFAULT_MODEL))
        ttk.Entry(form, textvariable=self.model, width=50).grid(row=1, column=1, padx=8)
        self.use_ai = tk.BooleanVar(value=settings.data.get("use_ai", True))
        ttk.Checkbutton(form, text="Cümle düzeltmede yapay zekayı kullan",
                        variable=self.use_ai).grid(row=2, column=1, sticky="w", pady=6)

        btns = ttk.Frame(self)
        btns.pack(anchor="w", pady=12)
        ttk.Button(btns, text="💾 Kaydet", style="Accent.TButton", command=self.save).pack(side="left")
        ttk.Button(btns, text="Bağlantıyı test et", command=self.test).pack(side="left", padx=8)
        link = ttk.Label(self, text="🔑 Ücretsiz API anahtarı almak için tıklayın (aistudio.google.com)",
                         foreground=ACCENT, cursor="hand2")
        link.pack(anchor="w", pady=(8, 0))
        link.bind("<Button-1>", lambda _: webbrowser.open("https://aistudio.google.com/apikey"))
        if os.environ.get("GEMINI_API_KEY"):
            ttk.Label(self, style="Muted.TLabel",
                      text="Not: GEMINI_API_KEY ortam değişkeni bulundu; alan boşsa o kullanılır.").pack(anchor="w", pady=8)
        self.status = ttk.Label(self, wraplength=700, justify="left")
        self.status.pack(anchor="w", pady=12)

        ttk.Separator(self).pack(fill="x", pady=16)
        ttk.Label(self, text="İlerleme", style="H.TLabel").pack(anchor="w")
        ttk.Button(self, text="Bildiğim kelimeleri sıfırla", command=self.reset_progress).pack(anchor="w", pady=8)

    def save(self):
        self.settings.data.update(api_key=self.key.get().strip(),
                                  model=self.model.get().strip() or DEFAULT_MODEL,
                                  use_ai=self.use_ai.get())
        self.settings.save()
        self.status.config(text="✓ Ayarlar kaydedildi.", foreground=GREEN)
        self.on_change()

    def test(self):
        self.save()
        if not self.settings.api_key:
            self.status.config(text="Önce bir API anahtarı girin.", foreground=RED)
            return
        self.status.config(text="Test ediliyor...", foreground=MUTED)
        q = queue.Queue()

        def worker():
            try:
                r = correct_with_ai("she dont like apple", self.settings.api_key,
                                    self.settings.data.get("model"))
                q.put((True, f"✓ Bağlantı başarılı! Örnek: {r.get('corrected')}"))
            except AIError as e:
                q.put((False, f"✗ {e}"))

        def poll():
            try:
                ok, msg = q.get_nowait()
                self.status.config(text=msg, foreground=GREEN if ok else RED)
            except queue.Empty:
                self.after(100, poll)

        threading.Thread(target=worker, daemon=True).start()
        poll()

    def reset_progress(self):
        if messagebox.askyesno("Onay", "Bildiğiniz kelimeler listesi sıfırlansın mı?"):
            self.settings.data["known_words"] = []
            self.settings.save()
            self.on_change(reset_cards=True)


# ---------------------------------------------------------------- Ana pencere
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("İngilizce Öğren")
        self.geometry("1120x720")
        self.minsize(820, 560)
        self.configure(bg=BG)
        self.settings = Settings()
        self._style()

        header = ttk.Frame(self, padding=(20, 14, 20, 0))
        header.pack(fill="x")
        ttk.Label(header, text="📚 İngilizce Öğren", style="Title.TLabel").pack(side="left")
        ttk.Label(header, text="Kelimeler · Gramer · Cümle Düzeltme · Alıştırmalar",
                  style="Muted.TLabel").pack(side="left", padx=14, pady=(6, 0))

        self.nb = ttk.Notebook(self)
        self.nb.pack(fill="both", expand=True, padx=12, pady=12)
        self.pron, self.speaker = Pronouncer(), Speaker()
        self.dictionary = DictionaryTab(self.nb, self.pron, self.speaker)
        self.cards = FlashcardTab(self.nb, self.settings, self.pron, self.speaker)
        self.grammar = GrammarTab(self.nb, self.open_quiz)
        self.correction = CorrectionTab(self.nb, self.settings)
        self.quiz = QuizTab(self.nb)
        self.settings_tab = SettingsTab(self.nb, self.settings, self.settings_changed)
        for tab, name in ((self.dictionary, "  📖 Sözlük  "), (self.cards, "  🃏 Kelime Kartları  "),
                          (self.grammar, "  📘 Gramer  "), (self.correction, "  ✍️ Cümle Düzeltme  "),
                          (self.quiz, "  📝 Alıştırma  "), (self.settings_tab, "  ⚙️ Ayarlar  ")):
            self.nb.add(tab, text=name)

        self.bind("<space>", self._space)
        self.protocol("WM_DELETE_WINDOW", self._close)
        self._fill_missing_pronunciations()

    def _fill_missing_pronunciations(self):
        """Sonradan eklenen kelimelerin okunuşunu arka planda üretir."""
        missing = self.pron.missing([w[0] for w in WORDS])
        if not missing:
            return
        done = threading.Event()
        threading.Thread(target=lambda: (self.pron.generate(missing), done.set()), daemon=True).start()

        def poll():
            if done.is_set():
                self.dictionary.refresh()
            else:
                self.after(500, poll)
        poll()

    def _close(self):
        self.speaker.close()
        self.destroy()

    def _space(self, event):
        if self.nb.select() == str(self.cards) and not isinstance(event.widget, (tk.Entry, tk.Text, ttk.Entry)):
            self.cards.flip()

    def _style(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure(".", background=BG, foreground=TEXT, font=FONT)
        s.configure("TFrame", background=BG)
        s.configure("Card.TFrame", background=CARD)
        s.configure("TLabel", background=BG, foreground=TEXT)
        s.configure("Card.TLabel", background=CARD)
        s.configure("Muted.TLabel", foreground=MUTED)
        s.configure("H.TLabel", font=FONT_H)
        s.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), foreground=ACCENT)
        s.configure("Question.TLabel", font=("Segoe UI", 18, "bold"))
        s.configure("TNotebook", background=BG, borderwidth=0)
        s.configure("TNotebook.Tab", padding=(8, 8), font=FONT, background="#e5e7eb")
        s.map("TNotebook.Tab", background=[("selected", CARD)], foreground=[("selected", ACCENT)])
        s.configure("TButton", padding=(12, 6), background="#e5e7eb", borderwidth=0)
        s.map("TButton", background=[("active", "#d1d5db")])
        s.configure("Accent.TButton", background=ACCENT, foreground="white", font=FONT_B)
        s.map("Accent.TButton", background=[("active", "#3b55d9"), ("disabled", "#a5b4fc")])
        s.configure("Green.TButton", background="#dcfce7", foreground=GREEN)
        s.map("Green.TButton", background=[("active", "#bbf7d0")])
        s.configure("Red.TButton", background="#fee2e2", foreground=RED)
        s.map("Red.TButton", background=[("active", "#fecaca")])
        s.configure("TCheckbutton", background=BG)
        s.configure("Treeview", rowheight=28, font=FONT, background=CARD, fieldbackground=CARD)
        s.configure("Treeview.Heading", font=FONT_B, background="#e5e7eb")
        s.map("Treeview", background=[("selected", ACCENT)])

    def open_quiz(self, lesson_index):
        self.nb.select(self.quiz)
        self.quiz.select_lesson(lesson_index)

    def settings_changed(self, reset_cards=False):
        self.correction.update_mode()
        if reset_cards:
            self.cards.known = set()
            self.cards.build_deck()


if __name__ == "__main__":
    App().mainloop()
