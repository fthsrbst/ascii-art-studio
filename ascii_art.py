#!/usr/bin/env python3
"""
ASCII Art Generator - Resimleri ASCII art'a dönüştürür
Kullanım: python3 ascii_art.py resim.jpg [genislik]
"""

import sys
import os
from ascii_magic import AsciiArt

# Masaüstü yolu
DESKTOP_PATH = os.path.expanduser("~/Desktop")

def main():
    if len(sys.argv) < 2:
        print("Kullanım: python3 ascii_art.py <resim_yolu> [genislik]")
        print("Örnek: python3 ascii_art.py foto.jpg 120")
        sys.exit(1)
    
    image_path = sys.argv[1]
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    
    try:
        art = AsciiArt.from_image(image_path)
        art.to_terminal(columns=width)
        
        # Masaüstüne kaydet
        filename = os.path.basename(image_path).rsplit('.', 1)[0] + '_ascii.txt'
        output_file = os.path.join(DESKTOP_PATH, filename)
        with open(output_file, 'w') as f:
            f.write(art.to_ascii(columns=width))
        print(f"\n\n✅ ASCII art masaüstüne kaydedildi: {output_file}")
        
    except FileNotFoundError:
        print(f"❌ Hata: '{image_path}' dosyası bulunamadı!")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Hata: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
