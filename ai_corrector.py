# -*- coding: utf-8 -*-
"""Gemini API ile yapay zeka destekli cümle düzeltme.

Ek kütüphane gerektirmez (sadece Python standart kütüphanesi).
API anahtarı: https://aistudio.google.com/apikey
"""
import json
import urllib.error
import urllib.request

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
DEFAULT_MODEL = "gemini-2.5-flash"

PROMPT = """Sen Türkçe konuşan öğrencilere İngilizce öğreten sabırlı bir öğretmensin.
Öğrencinin yazdığı İngilizce metni kontrol et. Dilbilgisi, yazım, kelime seçimi ve noktalama
hatalarını düzelt. Anlamı değiştirme. Açıklamalar KISA ve TÜRKÇE olsun.

Sadece şu JSON biçiminde cevap ver:
{{
  "corrected": "düzeltilmiş metin",
  "is_correct": true veya false,
  "errors": [
    {{"wrong": "hatalı kısım", "right": "doğrusu", "explanation": "Türkçe kısa kural açıklaması"}}
  ],
  "translation": "düzeltilmiş metnin Türkçe çevirisi",
  "tip": "öğrenci için tek cümlelik Türkçe ipucu"
}}

Öğrencinin metni:
\"\"\"{sentence}\"\"\"
"""


class AIError(Exception):
    pass


def correct_with_ai(sentence, api_key, model=DEFAULT_MODEL, timeout=30):
    body = {
        "contents": [{"parts": [{"text": PROMPT.format(sentence=sentence)}]}],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2},
    }
    req = urllib.request.Request(
        API_URL.format(model=model or DEFAULT_MODEL),
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key.strip()},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "ignore")
        try:
            detail = json.loads(detail)["error"]["message"]
        except Exception:
            pass
        raise AIError(f"API hatası ({e.code}): {detail}") from e
    except urllib.error.URLError as e:
        raise AIError(f"Bağlantı kurulamadı: {e.reason}") from e
    except TimeoutError as e:
        raise AIError("İstek zaman aşımına uğradı.") from e

    try:
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        result = json.loads(text)
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        raise AIError("Yapay zekadan beklenmeyen bir cevap geldi.") from e

    result.setdefault("corrected", sentence)
    result.setdefault("errors", [])
    result.setdefault("is_correct", not result["errors"])
    result["source"] = "ai"
    return result
