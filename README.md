# 🎨 ASCII Art Studio Pro

Resimleri profesyonel ASCII art'a dönüştüren modern Python GUI uygulaması.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Özellikler

- 🎨 **20+ ASCII Stili** - Standart, Matrix, Braille, Retro Gaming, Emoji ve daha fazlası
- 🖼️ **Görüntü Efektleri** - Posterize, Solarize, Threshold, Dither, Kenar Algılama
- ⚙️ **Ayarlanabilir Parametreler** - Parlaklık, Kontrast, Blur, Genişlik
- 💾 **Çoklu Export** - TXT, PNG görsel, HTML
- 🎭 **5 Tema** - Dark Neon, Cyberpunk, Matrix, Sunset, Arctic
- 🔧 **Özel Karakterler** - Kendi karakter setinizi tanımlayın
- 🎨 **Renk Seçici** - Arkaplan ve yazı rengi özelleştirme

## 📸 Ekran Görüntüsü

```
┌────────────────────────────────────────────────────────────────┐
│  🎨 ASCII Art Studio Pro                                       │
├────────────────────────────────────────────────────────────────┤
│ [📂 Aç]  [💾 Kaydet]  [🖼️ PNG]  [📋 Kopyala]  [🎨 Tema]       │
├─────────────────────────┬──────────────────────────────────────┤
│                         │                                      │
│   📷 Orijinal Resim     │          🎨 ASCII Önizleme           │
│                         │                                      │
├─────────────────────────┴──────────────────────────────────────┤
│ Stil: [▼]  Genişlik: [===●===]  Efektler: [✓]                 │
└────────────────────────────────────────────────────────────────┘
```

## 🚀 Kurulum

```bash
# Repository'yi klonla
git clone https://github.com/fthsrbst/ascii-art-studio.git
cd ascii-art-studio

# Virtual environment oluştur
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Bağımlılıkları yükle
pip install -r requirements.txt

# Uygulamayı çalıştır
python3 ascii_studio.py
```

## 📦 Bağımlılıklar

- Python 3.8+
- Pillow (PIL)
- tkinter (Python ile birlikte gelir)

## 🎮 Kullanım

1. **Resim Aç** - `📂 Aç` butonuna tıklayın veya `Ctrl+O`
2. **Stil Seç** - Dropdown'dan ASCII stilini seçin
3. **Ayarları Düzenle** - Genişlik, parlaklık, kontrast ayarlayın
4. **Efekt Uygula** - Posterize, Solarize vb. efektler deneyin
5. **Kaydet** - TXT, PNG veya HTML olarak dışa aktarın

## ⌨️ Kısayollar

| Kısayol | İşlev |
|---------|-------|
| `Ctrl+O` | Resim Aç |
| `Ctrl+S` | Kaydet |
| `Ctrl+C` | Panoya Kopyala |
| `Ctrl+Z` | Geri Al |
| `Ctrl++/-` | Font Boyutu |

## 🎨 ASCII Stilleri

| Stil | Karakterler |
|------|-------------|
| Standart | `@%#*+=-:. ` |
| Ultra Detaylı | 70 karakter |
| Blok | `█▓▒░ ` |
| Matrix | `01` |
| Braille | Unicode Braille |
| Retro Gaming | `▓▒░█▀▄■□●○◆◇` |
| Ve 15+ daha fazla... | |

## 📝 Lisans

MIT License - Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 🤝 Katkıda Bulunma

Pull request'ler kabul edilir! Büyük değişiklikler için önce bir issue açın.

---

⭐ Beğendiyseniz yıldız vermeyi unutmayın!
