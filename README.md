# 🕌 Gonya AI - Konya Lehçesi Konuşan Yapay Zeka

**Konya'nın gözüyle yapay zeka!** Gonya AI, Konya lehçesiyle konuşan, eğlenceli ve kültürel bir AI chatbot'udur.

## 🎯 Özellikler

✅ **6 Intent Tipi**
- 👋 Selamlar & Vedalar
- 🍽️ Yemek Önerileri
- 🎭 Aktivite Bilgileri
- 🌤️ Hava Durumu
- 📚 Konya Tarihi
- 🤔 Genel Sohbet

✅ **3 Farklı Tema**
- 🕌 Osmanlı Stili (Varsayılan)
- 🌙 Koyu Mod
- 💻 Varsayılan Tema

✅ **Gelişmiş Özellikler**
- 📊 Chat İstatistikleri
- 💾 Sohbet Geçmişi
- ⚙️ Kişiselleştirilmiş Ayarlar
- 🔍 Doğal Dil İşleme (NLP)

## 📦 Kurulum

### Masaüstü (Python)

```bash
# Repository'yi klonla
git clone https://github.com/yakargunesmehmet-sketch/gonya-ai.git
cd gonya-ai

# Bağımlılıkları yükle
pip install -r requirements.txt

# Uygulamayı çalıştır
python main.py
```

### Android (APK)

```bash
# Buildozer yükle
pip install buildozer cython

# APK'yı derle
buildozer android debug

# Çıktı: bin/gonyaai-1.0-debug.apk
```

## 🚀 Kullanım

```bash
python main.py
```

**Konuş:**
- "Selam" - Karşılanacaksın
- "Yemek" - Yemek önerileri alacaksın
- "Ne yapıyorsun?" - Aktivite bilgisi
- "Hava nasıl?" - Hava durumu
- "Konya tarihi" - Tarihçe
- "Güle güle" - Veda ver

## 📁 Dosya Yapısı

```
gonya-ai/
├── main.py              # Kivy arayüzü
├── gonya_engine.py      # AI konuşma motoru
├── nlp_processor.py     # Doğal dil işleme
├── ui_theme.py          # Tema sistemi (3 tema)
├── dialogs.py           # Popup pencereleri
├── analytics.py         # İstatistikler
├── requirements.txt     # Bağımlılıklar
├── config.json          # Yapılandırma
└── buildozer.spec       # APK derlemesi
```

## 🎨 Temalar

### 1. Osmanlı Stili (Varsayılan)
- Açık krem arkaplan
- Altın butonlar
- Konya'nın geleneksel renkleri

### 2. Koyu Mod
- Siyah arkaplan
- Açık mavi aksen
- Göz rahat edici

### 3. Varsayılan
- Açık gri arkaplan
- Mavi butonlar
- Klasik tasarım

## 📊 İstatistikler

Uygulama şunları takip eder:
- 📈 Toplam mesaj sayısı
- ⏱️ Oturum süresi
- 🎯 Intent dağılımı
- 📝 Sohbet geçmişi

## 🔧 Yapılandırma

`config.json` dosyasını düzenleyerek:
- Temayı değiştir
- Bildirimleri aç/kapat
- Chat geçmişini kontrol et

## 🌐 Sistem Gereksinimleri

- Python 3.8+
- Kivy 2.2+
- Android 5.0+ (APK için)

## 💬 Konya Lehçesi Özellikleri

| Standart Türkçe | Konya Ağzı |
|---|---|
| Bak | Börü |
| Gidiyorum | Gidiyom |
| Kardeşim | Gardaşım |
| Güzel | Okkallı |
| Çok | Pek |
| Evet | Hee ya |

## 👨‍💻 Geliştirici

Gonya AI Team

## 📄 Lisans

MIT License

## 🙏 Konya'ya Saygı

Bu proje Konya kültürünü ve Mevlana'nın mirasını saygıyla temsil etmek için hazırlanmıştır.

---

**Selamün aleyküm! Hoş gelişin Konya'ya! 🕌**
