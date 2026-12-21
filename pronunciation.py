# -*- coding: utf-8 -*-
"""Okunuş (yazılı) ve sesli telaffuz.

Windows'un yerleşik İngilizce sesini (System.Speech / SAPI) kullanır, ek kütüphane gerekmez.
- Speaker: kelime/cümleyi sesli okur (arka planda tek bir PowerShell süreci).
- Pronouncer: kelimelerin okunuşunu (IPA + Türkçe okunuş) üretir ve
  data/pronunciation.json dosyasında saklar. Yeni eklenen kelimeler otomatik üretilir.
"""
import base64
import json
import os
import subprocess
import sys
import tempfile
import threading

APP_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_FILE = os.path.join(APP_DIR, "data", "pronunciation.json")
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0

# SAPI en-US fonem numaraları -> ARPAbet
ARPA = [None, "-", "!", "&", ",", ".", "?", "_", "1", "2",
        "aa", "ae", "ah", "ao", "aw", "ax", "ay", "b", "ch", "d", "dh", "eh", "er", "ey",
        "f", "g", "h", "ih", "iy", "jh", "k", "l", "m", "n", "ng", "ow", "oy", "p", "r",
        "s", "sh", "t", "th", "uh", "uw", "v", "w", "y", "z", "zh"]

TO_TR = {"aa": "a", "ae": "e", "ah": "a", "ao": "o", "aw": "au", "ax": "ı", "ay": "ay",
         "ch": "ç", "dh": "d", "eh": "e", "er": "ır", "ey": "ey", "ih": "i", "iy": "i",
         "jh": "c", "ng": "ng", "ow": "ou", "oy": "oy", "sh": "ş", "th": "t", "uh": "u",
         "uw": "u", "zh": "j"}
TO_IPA = {"aa": "ɑ", "ae": "æ", "ah": "ʌ", "ao": "ɔ", "aw": "aʊ", "ax": "ə", "ay": "aɪ",
          "ch": "tʃ", "dh": "ð", "eh": "ɛ", "er": "ɝ", "ey": "eɪ", "ih": "ɪ", "iy": "i",
          "jh": "dʒ", "ng": "ŋ", "ow": "oʊ", "oy": "ɔɪ", "sh": "ʃ", "th": "θ", "uh": "ʊ",
          "uw": "u", "y": "j", "zh": "ʒ", "r": "ɹ"}

_VOICE_PS = r"""
[Console]::InputEncoding = New-Object System.Text.UTF8Encoding($false)
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$v = $s.GetInstalledVoices() | Where-Object { $_.Enabled -and $_.VoiceInfo.Culture.Name -like 'en*' } | Select-Object -First 1
if ($v) { $s.SelectVoice($v.VoiceInfo.Name) }
"""

_SPEAK_PS = _VOICE_PS + r"""
while (($line = [Console]::In.ReadLine()) -ne $null) {
    $p = $line.Split('|', 2)
    $s.SpeakAsyncCancelAll()
    $s.Rate = [int]$p[0]
    [void]$s.SpeakAsync($p[1])
}
"""

_PHONEME_PS = _VOICE_PS + r"""
if (-not $v) { exit 3 }
$s.SetOutputToNull()
$ph = New-Object System.Collections.ArrayList
$s.add_PhonemeReached({ param($o, $e) foreach ($c in $e.Phoneme.ToCharArray()) { [void]$ph.Add([int]$c) } })
foreach ($w in [IO.File]::ReadAllLines('__FILE__', [Text.Encoding]::UTF8)) {
    $ph.Clear()
    $s.Speak($w)
    [Console]::Out.WriteLine($w + "`t" + ($ph -join ' '))
}
"""


def _encode(script):
    return base64.b64encode(script.encode("utf-16-le")).decode("ascii")


def _powershell(script):
    return ["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
            "-EncodedCommand", _encode(script)]


def phonemes_to_text(ids):
    """SAPI fonem numaralarını (IPA, Türkçe okunuş) ikilisine çevirir."""
    ipa, tr = [], []
    for i in ids:
        p = ARPA[i] if 0 < i < len(ARPA) else None
        if p in (None, "-", "!", ",", ".", "?", "1", "2"):
            continue
        if p in ("_", "&"):
            ipa.append(" ")
            tr.append(" ")
            continue
        ipa.append(TO_IPA.get(p, p))
        tr.append(TO_TR.get(p, p))
    ipa_s = " ".join("".join(ipa).split()).replace("ɝɹ", "ɝ")
    tr_s = " ".join("".join(tr).split()).replace("ırr", "ır").replace("ngk", "nk")
    return ipa_s, tr_s


class Speaker:
    """Metni Windows'un İngilizce sesiyle okur."""

    def __init__(self):
        self.available = sys.platform == "win32"
        self._proc = None
        self._lock = threading.Lock()

    def say(self, text, slow=False):
        if not self.available or not text:
            return
        line = f"{-4 if slow else -1}|{' '.join(text.split())}\n"
        with self._lock:
            try:
                if self._proc is None or self._proc.poll() is not None:
                    self._proc = subprocess.Popen(
                        _powershell(_SPEAK_PS), stdin=subprocess.PIPE,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                        creationflags=NO_WINDOW, text=True, encoding="utf-8")
                self._proc.stdin.write(line)
                self._proc.stdin.flush()
            except OSError:
                self.available = False

    def close(self):
        if self._proc and self._proc.poll() is None:
            self._proc.terminate()


class Pronouncer:
    """Kelime okunuşlarını saklar ve eksikleri üretir."""

    def __init__(self):
        self.data = {}
        try:
            with open(CACHE_FILE, encoding="utf-8") as fh:
                self.data = json.load(fh)
        except (OSError, json.JSONDecodeError):
            pass

    def get(self, word):
        """(ipa, türkçe_okunuş) döner; bilinmiyorsa ("", "")."""
        return tuple(self.data.get(word.lower(), ("", "")))

    def missing(self, words):
        return [w for w in dict.fromkeys(words) if w.lower() not in self.data]

    def generate(self, words):
        """Eksik kelimelerin okunuşunu üretip kaydeder. Üretilen kelime sayısını döner."""
        words = [w for w in self.missing(words) if "\n" not in w]
        if not words or sys.platform != "win32":
            return 0
        fd, path = tempfile.mkstemp(suffix=".txt")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write("\n".join(words))
            script = _PHONEME_PS.replace("__FILE__", path.replace("'", "''"))
            out = subprocess.run(_powershell(script), capture_output=True, timeout=600,
                                 creationflags=NO_WINDOW).stdout.decode("utf-8", "ignore")
        except (OSError, subprocess.SubprocessError):
            return 0
        finally:
            try:
                os.remove(path)
            except OSError:
                pass
        count = 0
        for line in out.splitlines():
            if "\t" not in line:
                continue
            word, ids = line.lstrip("\ufeff").split("\t", 1)
            nums = [int(x) for x in ids.split() if x.isdigit()]
            if nums:
                self.data[word.lower()] = list(phonemes_to_text(nums))
                count += 1
        if count:
            try:
                with open(CACHE_FILE, "w", encoding="utf-8") as fh:
                    json.dump(self.data, fh, ensure_ascii=False, indent=0, sort_keys=True)
            except OSError:
                pass
        return count


if __name__ == "__main__":
    # Tüm kelimelerin okunuşunu önceden üretmek için:  python pronunciation.py
    from data.vocabulary import WORDS
    p = Pronouncer()
    n = p.generate([w[0] for w in WORDS])
    print(f"{n} kelimenin okunuşu üretildi. Toplam: {len(p.data)}")
    for w in ("hello", "thought", "beautiful", "university", "thank you", "water"):
        print(w, "->", p.get(w))
