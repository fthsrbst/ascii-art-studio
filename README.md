```
    _    ____   ____ ___ ___      _    ____ _____   ____ _____ _   _ ____ ___ ___  
   / \  / ___| / ___|_ _|_ _|    / \  |  _ \_   _| / ___|_   _| | | |  _ \_ _/ _ \ 
  / _ \ \___ \| |    | | | |    / _ \ | |_) || |   \___ \ | | | | | | | | | | | | |
 / ___ \ ___) | |___ | | | |   / ___ \|  _ < | |    ___) || | | |_| | |_| | | |_| |
/_/   \_\____/ \____|___|___| /_/   \_\_| \_\|_|   |____/ |_|  \___/|____/___\___/ 
                                                                          PRO v1.0
```

<div align="center">

**Modern Python GUI Application for Converting Images to ASCII Art**

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

</div>
<img width="1393" height="845" alt="Ekran Resmi 2026-01-25 22 01 28" src="https://github.com/user-attachments/assets/245551ca-c59b-4edf-80de-8f547c65e880" />

---

## Features

```
+------------------+------------------------------------------------+
|     CATEGORY     |                  DESCRIPTION                   |
+------------------+------------------------------------------------+
| ASCII Styles     | 20+ unique character sets including Standard,  |
|                  | Matrix, Braille, Retro Gaming, Geometric, etc. |
+------------------+------------------------------------------------+
| Image Effects    | Posterize, Solarize, Threshold, Dither,        |
|                  | Edge Detection filters                         |
+------------------+------------------------------------------------+
| Adjustments      | Brightness, Contrast, Blur, Width controls     |
+------------------+------------------------------------------------+
| Export Formats   | TXT (plain text), PNG (image), HTML (web)      |
+------------------+------------------------------------------------+
| Themes           | Dark Neon, Cyberpunk, Matrix, Sunset, Arctic   |
+------------------+------------------------------------------------+
| Customization    | Custom character sets, color picker            |
+------------------+------------------------------------------------+
```

---

## Preview

```
+=========================================================================+
|                     ASCII ART STUDIO PRO                                |
+=========================================================================+
| [Open]  [Save]  [PNG]  [Copy]  [Theme]                                  |
+---------------------------------+---------------------------------------+
|                                 |                                       |
|        ORIGINAL IMAGE           |           ASCII OUTPUT                |
|                                 |                                       |
|       +---------------+         |   @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@      |
|       |               |         |   @@@@@%%%%%%%%%%%%%%%@@@@@@@@@      |
|       |    [IMAGE]    |         |   @@@@###############@@@@@@@@@@      |
|       |               |         |   @@@*****************@@@@@@@@@      |
|       +---------------+         |   @@+++++++++++++++++++@@@@@@@@      |
|                                 |   @=====================@@@@@@@      |
|                                 |                                       |
+---------------------------------+---------------------------------------+
| Style: [Dropdown]  Width: [===o===] 100   Effects: [x] Invert          |
+=========================================================================+
```

---

## Installation

```bash
# Clone the repository
git clone https://github.com/fthsrbst/ascii-art-studio.git
cd ascii-art-studio

# Create virtual environment
python3 -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python3 ascii_studio.py
```

---

## Requirements

```
+------------------+-------------+
|     PACKAGE      |   VERSION   |
+------------------+-------------+
| Python           | 3.8+        |
| Pillow           | 9.0+        |
| tkinter          | (built-in)  |
+------------------+-------------+
```

---

## Usage

```
STEP 1: Open an image file
         -> Click "Open" or press Ctrl+O
         -> Select any JPG, PNG, BMP, GIF, or WEBP file

STEP 2: Select ASCII style
         -> Choose from 20+ predefined styles
         -> Or define your own character set

STEP 3: Adjust parameters
         -> Width: 20-300 characters
         -> Brightness, Contrast, Blur
         -> Apply special effects

STEP 4: Export result
         -> Save as TXT (plain text)
         -> Save as PNG (rendered image)
         -> Save as HTML (web page)
         -> Copy to clipboard
```

---

## Keyboard Shortcuts

```
+------------------+------------------+
|     SHORTCUT     |      ACTION      |
+------------------+------------------+
| Ctrl + O         | Open Image       |
| Ctrl + S         | Save as TXT      |
| Ctrl + C         | Copy to Clipboard|
| Ctrl + Z         | Reset/Undo       |
| Ctrl + +         | Increase Font    |
| Ctrl + -         | Decrease Font    |
+------------------+------------------+
```

---

## ASCII Styles

```
STANDARD        @%#*+=-:. 
DETAILED        $@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,"^'.
BLOCK           [][][][][]
MATRIX          01010101
BRAILLE         [Unicode Braille Patterns]
RETRO GAMING    [][][][][][][][][]
GEOMETRIC       [][][][][][][][][]
STARS           [][][]   
... and 15+ more styles
```

---

## Project Structure

```
ascii-art-studio/
|
|-- ascii_studio.py      # Main GUI application
|-- ascii_art.py         # Command-line interface
|-- requirements.txt     # Python dependencies
|-- README.md            # Documentation
|-- LICENSE              # MIT License
|-- .gitignore           # Git ignore rules
```

---

## Command Line Interface

For quick conversions without GUI:

```bash
# Basic usage
python3 ascii_art.py input.jpg

# With custom width
python3 ascii_art.py input.jpg 150

# Output saved to Desktop automatically
```

---

## License

```
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files.
```

See [LICENSE](LICENSE) for full details.

---

## Contributing

```
1. Fork the repository
2. Create a feature branch (git checkout -b feature/new-feature)
3. Commit your changes (git commit -m 'Add new feature')
4. Push to the branch (git push origin feature/new-feature)
5. Open a Pull Request
```

---

<div align="center">

```
+-------------------------------------------------------+
|  If you find this project useful, please give it      |
|  a star on GitHub. Contributions are welcome!         |
+-------------------------------------------------------+
```

**[Report Bug](https://github.com/fthsrbst/ascii-art-studio/issues) | [Request Feature](https://github.com/fthsrbst/ascii-art-studio/issues)**

</div>
