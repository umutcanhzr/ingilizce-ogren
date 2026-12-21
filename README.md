# 📚 İngilizce Öğren

Türkçe konuşanlar için sade bir İngilizce öğrenme masaüstü uygulaması (Python + tkinter).

## Özellikler
| Sekme | Ne yapar? |
|---|---|
| 📖 Sözlük | Arama, kategori filtresi, okunuş (IPA + Türkçe), 🔊 sesli okuma, örnek cümle sütunu |
| 🃏 Kelime Kartları | Kartı çevir (tıkla / Boşluk), "Biliyorum" işaretle, ilerleme kaydedilir |
| 📘 Gramer | 34 ders (A1–B1): zamanlar, koşul cümleleri, edilgen yapı, dolaylı anlatım, kelime yapısı... |
| ✍️ Cümle Düzeltme | Yazdığın cümleyi düzeltir, hataları Türkçe açıklar |
| 📝 Alıştırma | Kelime ve gramer quizleri (10 soru) |
| ⚙️ Ayarlar | Gemini API anahtarı, ilerlemeyi sıfırlama |

**Cümle düzeltme iki modda çalışır:**
- 🤖 **Yapay zeka (Gemini):** API anahtarı girilirse; tüm hataları yakalar, çeviri ve ipucu verir.
- 📘 **Temel mod:** İnternet/anahtar gerekmez; sık yapılan hataları kurallarla yakalar
  (he go → he goes, I am agree → I agree, didn't went → didn't go, a apple → an apple ...).
  AI isteği başarısız olursa otomatik olarak bu moda geçer.

## Kurulum
1. Python 3.8+ kurun: https://www.python.org/downloads/ (kurulumda **"Add Python to PATH"** işaretleyin)
2. Çalıştırın:
   ```
   python main.py
   ```
   veya `baslat.bat` dosyasına çift tıklayın.

Ek kütüphane gerekmez.

## Yapay zeka (isteğe bağlı)
https://aistudio.google.com/apikey adresinden ücretsiz anahtar alın → **Ayarlar** sekmesine yapıştırın → Kaydet.
Alternatif: `GEMINI_API_KEY` ortam değişkeni. Anahtar `settings.json` dosyasında saklanır.

## Dosyalar
```
main.py            Arayüz
corrector.py       Kural tabanlı düzeltici (python corrector.py ile test edilebilir)
ai_corrector.py    Gemini API bağlantısı
data/vocabulary.py Kelime listesi (yeni kelime eklemek kolay)
data/grammar.py    Gramer dersleri ve quiz soruları
```
