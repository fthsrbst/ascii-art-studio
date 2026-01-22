#!/usr/bin/env python3
"""
ASCII Art Studio Pro - Ultimate Image to ASCII Art Converter
Premium GUI with advanced features, animations, and professional design.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
from PIL import Image, ImageTk, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
import threading
import time

# ============== PREMIUM ASCII STYLE DEFINITIONS ==============

ASCII_STYLES = {
    "🎯 Standart": {
        "chars": "@%#*+=-:. ",
        "description": "Klasik ASCII karakterleri"
    },
    "🔥 Ultra Detaylı": {
        "chars": "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^'. ",
        "description": "70 karakter - maksimum detay"
    },
    "⬛ Blok": {
        "chars": "█▓▒░ ",
        "description": "Blok karakterleri ile dolgu"
    },
    "🎮 Retro Gaming": {
        "chars": "▓▒░█▀▄■□●○◆◇",
        "description": "8-bit oyun estetiği"
    },
    "💻 Matrix": {
        "chars": "01",
        "description": "Neo'nun dünyası"
    },
    "⚡ Braille": {
        "chars": "⣿⣷⣯⣟⡿⢿⣻⣽⣾⣶⣦⣤⣄⣀⡀ ",
        "description": "Yüksek çözünürlük braille"
    },
    "🌟 Yıldızlar": {
        "chars": "★☆✦✧⋆*+. ",
        "description": "Kozmos temalı"
    },
    "❤️ Kalpler": {
        "chars": "♥♡❤💕💗💖💘 ",
        "description": "Aşk dolu"
    },
    "🎵 Müzik": {
        "chars": "♪♫♬♩♭♮♯ ",
        "description": "Melodik sanat"
    },
    "🎲 Geometrik": {
        "chars": "■□▪▫▬▭▮▯△▲▽▼◆◇○●◐◑ ",
        "description": "Şekiller dünyası"
    },
    "🌊 Dalga": {
        "chars": "≋≈∿∾∽∼～〜 ",
        "description": "Akışkan görünüm"
    },
    "💎 Elmas": {
        "chars": "◆◇❖✦✧⬥⬦⬨⬩ ",
        "description": "Değerli taşlar"
    },
    "🔲 Çerçeve": {
        "chars": "╔╗╚╝║═╠╣╦╩╬│─┌┐└┘├┤┬┴┼ ",
        "description": "Box drawing"
    },
    "🌙 Ay Fazları": {
        "chars": "🌑🌒🌓🌔🌕🌖🌗🌘 ",
        "description": "Lunar döngü"
    },
    "⚫ Daireler": {
        "chars": "●◉◎○◌◍◐◑◒◓ ",
        "description": "Çember sanatı"
    },
    "📊 Barlar": {
        "chars": "█▇▆▅▄▃▂▁ ",
        "description": "Progress bar stili"
    },
    "🎭 Kaomoji": {
        "chars": "(╯°□°)╯︵ ┻━┻",
        "description": "Japon emojileri"
    },
    "🔢 Sayılar": {
        "chars": "9876543210 ",
        "description": "Numerik gradient"
    },
    "🔤 Harfler": {
        "chars": "MWXKDOBYSUPZACVLHITFNE ",
        "description": "Alfabetik yoğunluk"
    },
    "⚙️ Mekanik": {
        "chars": "⚙⚛⚡⚢⚣⚤⚥⚦⚧⚨⚩ ",
        "description": "Steampunk vibes"
    },
}

# Premium Color Schemes
COLOR_SCHEMES = {
    "🌙 Dark Neon": {
        "bg_dark": "#0a0a1a",
        "bg_medium": "#12122a",
        "bg_light": "#1a1a3a",
        "accent": "#00ffff",
        "accent2": "#ff00ff",
        "text": "#ffffff",
        "text_dim": "#666688",
        "success": "#00ff88",
        "warning": "#ffaa00",
        "error": "#ff4444"
    },
    "🔥 Cyberpunk": {
        "bg_dark": "#0d0221",
        "bg_medium": "#1a0533",
        "bg_light": "#2d0845",
        "accent": "#ff2a6d",
        "accent2": "#05d9e8",
        "text": "#d1f7ff",
        "text_dim": "#7b5ea7",
        "success": "#00ff9f",
        "warning": "#ffd700",
        "error": "#ff073a"
    },
    "🌲 Matrix": {
        "bg_dark": "#000000",
        "bg_medium": "#001100",
        "bg_light": "#002200",
        "accent": "#00ff00",
        "accent2": "#00cc00",
        "text": "#00ff00",
        "text_dim": "#006600",
        "success": "#00ff00",
        "warning": "#88ff00",
        "error": "#ff0000"
    },
    "🌅 Sunset": {
        "bg_dark": "#1a1423",
        "bg_medium": "#2d1f3d",
        "bg_light": "#3d2a52",
        "accent": "#ff6b6b",
        "accent2": "#feca57",
        "text": "#ffffff",
        "text_dim": "#9c88b8",
        "success": "#1dd1a1",
        "warning": "#feca57",
        "error": "#ee5253"
    },
    "❄️ Arctic": {
        "bg_dark": "#0c1821",
        "bg_medium": "#162432",
        "bg_light": "#1f3044",
        "accent": "#4fc3f7",
        "accent2": "#81d4fa",
        "text": "#ecf0f1",
        "text_dim": "#5d737e",
        "success": "#00e676",
        "warning": "#ffca28",
        "error": "#ff5252"
    },
}


class ASCIIArtStudioPro:
    def __init__(self, root):
        self.root = root
        self.root.title("🎨 ASCII Art Studio Pro")
        self.root.geometry("1400x900")
        self.root.minsize(1100, 700)
        
        # Current color scheme
        self.current_scheme = "🌙 Dark Neon"
        self.colors = COLOR_SCHEMES[self.current_scheme]
        self.root.configure(bg=self.colors["bg_dark"])
        
        # State
        self.current_image = None
        self.original_image = None
        self.current_image_path = None
        self.ascii_output = ""
        self.history = []  # Undo history
        self.history_index = -1
        
        # Variables
        self.width_var = tk.IntVar(value=100)
        self.style_var = tk.StringVar(value="🎯 Standart")
        self.invert_var = tk.BooleanVar(value=False)
        self.contrast_var = tk.DoubleVar(value=1.0)
        self.brightness_var = tk.DoubleVar(value=1.0)
        self.edge_mode_var = tk.BooleanVar(value=False)
        self.blur_var = tk.IntVar(value=0)
        self.colored_var = tk.BooleanVar(value=False)
        self.bg_color = "#000000"
        self.fg_color = "#ffffff"
        
        self.setup_styles()
        self.create_ui()
        self.bind_shortcuts()
        
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("Dark.TFrame", background=self.colors["bg_dark"])
        style.configure("Medium.TFrame", background=self.colors["bg_medium"])
        style.configure("Card.TFrame", background=self.colors["bg_light"])
        
    def create_ui(self):
        """Create the premium UI layout"""
        # Main container
        self.main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        self.create_header()
        
        # Main content with sidebar
        content_frame = tk.Frame(self.main_frame, bg=self.colors["bg_dark"])
        content_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Left sidebar - Controls
        self.create_sidebar(content_frame)
        
        # Center - Preview areas
        self.create_preview_area(content_frame)
        
        # Status bar
        self.create_status_bar()
    
    def create_header(self):
        """Create premium header"""
        header = tk.Frame(self.main_frame, bg=self.colors["bg_medium"], height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        inner = tk.Frame(header, bg=self.colors["bg_medium"])
        inner.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Logo and title
        title_frame = tk.Frame(inner, bg=self.colors["bg_medium"])
        title_frame.pack(side=tk.LEFT)
        
        logo = tk.Label(title_frame,
                       text="🎨",
                       bg=self.colors["bg_medium"],
                       fg=self.colors["accent"],
                       font=("Segoe UI Emoji", 28))
        logo.pack(side=tk.LEFT, padx=(0, 10))
        
        title_text = tk.Frame(title_frame, bg=self.colors["bg_medium"])
        title_text.pack(side=tk.LEFT)
        
        title = tk.Label(title_text,
                        text="ASCII Art Studio Pro",
                        bg=self.colors["bg_medium"],
                        fg=self.colors["text"],
                        font=("Helvetica", 20, "bold"))
        title.pack(anchor=tk.W)
        
        subtitle = tk.Label(title_text,
                           text="Ultimate Image to ASCII Converter",
                           bg=self.colors["bg_medium"],
                           fg=self.colors["text_dim"],
                           font=("Helvetica", 10))
        subtitle.pack(anchor=tk.W)
        
        # Action buttons
        btn_frame = tk.Frame(inner, bg=self.colors["bg_medium"])
        btn_frame.pack(side=tk.RIGHT)
        
        buttons = [
            ("📂 Aç", self.open_image, self.colors["accent"]),
            ("💾 Kaydet", self.save_ascii, self.colors["bg_light"]),
            ("🖼️ PNG", self.save_as_png, self.colors["bg_light"]),
            ("📋 Kopyala", self.copy_to_clipboard, self.colors["bg_light"]),
            ("🎨 Tema", self.change_theme, self.colors["accent2"]),
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(btn_frame,
                           text=text,
                           command=command,
                           bg=color,
                           fg="white",
                           font=("Helvetica", 10, "bold"),
                           relief=tk.FLAT,
                           padx=15, pady=8,
                           cursor="hand2",
                           activebackground=self.colors["bg_light"])
            btn.pack(side=tk.LEFT, padx=3)
    
    def create_sidebar(self, parent):
        """Create control sidebar"""
        sidebar = tk.Frame(parent, bg=self.colors["bg_medium"], width=320)
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        sidebar.pack_propagate(False)
        
        # Scrollable content
        canvas = tk.Canvas(sidebar, bg=self.colors["bg_medium"], 
                          highlightthickness=0, width=300)
        scrollbar = tk.Scrollbar(sidebar, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg=self.colors["bg_medium"])
        
        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Control sections
        self.create_style_section(scroll_frame)
        self.create_size_section(scroll_frame)
        self.create_image_section(scroll_frame)
        self.create_effects_section(scroll_frame)
        self.create_color_section(scroll_frame)
        self.create_export_section(scroll_frame)
    
    def create_section_header(self, parent, title, icon):
        """Create a section header"""
        header = tk.Frame(parent, bg=self.colors["bg_light"])
        header.pack(fill=tk.X, pady=(10, 5), padx=10)
        
        tk.Label(header,
                text=f"{icon} {title}",
                bg=self.colors["bg_light"],
                fg=self.colors["accent"],
                font=("Helvetica", 11, "bold")).pack(anchor=tk.W, padx=10, pady=5)
        
        return header
    
    def create_style_section(self, parent):
        """ASCII style selection"""
        self.create_section_header(parent, "ASCII Stili", "🎨")
        
        frame = tk.Frame(parent, bg=self.colors["bg_medium"])
        frame.pack(fill=tk.X, padx=10)
        
        # Style dropdown
        style_combo = ttk.Combobox(frame,
                                  textvariable=self.style_var,
                                  values=list(ASCII_STYLES.keys()),
                                  state="readonly",
                                  width=30,
                                  font=("Helvetica", 10))
        style_combo.pack(fill=tk.X, pady=5)
        style_combo.bind("<<ComboboxSelected>>", lambda e: self.convert_to_ascii())
        
        # Style description
        self.style_desc = tk.Label(frame,
                                  text=ASCII_STYLES[self.style_var.get()]["description"],
                                  bg=self.colors["bg_medium"],
                                  fg=self.colors["text_dim"],
                                  font=("Helvetica", 9),
                                  wraplength=280)
        self.style_desc.pack(anchor=tk.W, pady=(0, 5))
        
        # Custom characters
        custom_frame = tk.Frame(frame, bg=self.colors["bg_medium"])
        custom_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(custom_frame,
                text="Özel Karakterler:",
                bg=self.colors["bg_medium"],
                fg=self.colors["text_dim"],
                font=("Helvetica", 9)).pack(anchor=tk.W)
        
        self.custom_chars = tk.Entry(custom_frame,
                                    bg=self.colors["bg_dark"],
                                    fg=self.colors["text"],
                                    font=("Courier", 10),
                                    insertbackground=self.colors["text"])
        self.custom_chars.pack(fill=tk.X, pady=2)
        self.custom_chars.insert(0, "@%#*+=-:. ")
        
        use_custom_btn = tk.Button(custom_frame,
                                  text="Özel Karakterleri Kullan",
                                  command=self.use_custom_chars,
                                  bg=self.colors["bg_light"],
                                  fg=self.colors["text"],
                                  font=("Helvetica", 9),
                                  relief=tk.FLAT,
                                  cursor="hand2")
        use_custom_btn.pack(fill=tk.X, pady=5)
    
    def create_size_section(self, parent):
        """Size controls"""
        self.create_section_header(parent, "Boyut Ayarları", "📏")
        
        frame = tk.Frame(parent, bg=self.colors["bg_medium"])
        frame.pack(fill=tk.X, padx=10)
        
        # Width slider
        width_frame = tk.Frame(frame, bg=self.colors["bg_medium"])
        width_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(width_frame,
                text="Genişlik:",
                bg=self.colors["bg_medium"],
                fg=self.colors["text"],
                font=("Helvetica", 10)).pack(side=tk.LEFT)
        
        self.width_label = tk.Label(width_frame,
                                   text="100",
                                   bg=self.colors["bg_medium"],
                                   fg=self.colors["accent"],
                                   font=("Helvetica", 12, "bold"))
        self.width_label.pack(side=tk.RIGHT)
        
        width_slider = tk.Scale(frame,
                               from_=20, to=300,
                               orient=tk.HORIZONTAL,
                               variable=self.width_var,
                               bg=self.colors["bg_medium"],
                               fg=self.colors["text"],
                               highlightthickness=0,
                               troughcolor=self.colors["bg_dark"],
                               activebackground=self.colors["accent"],
                               command=self.on_width_change)
        width_slider.pack(fill=tk.X)
        
        # Preset buttons
        preset_frame = tk.Frame(frame, bg=self.colors["bg_medium"])
        preset_frame.pack(fill=tk.X, pady=5)
        
        presets = [("S", 50), ("M", 100), ("L", 150), ("XL", 200), ("XXL", 280)]
        for name, value in presets:
            btn = tk.Button(preset_frame,
                           text=name,
                           command=lambda v=value: self.set_width(v),
                           bg=self.colors["bg_light"],
                           fg=self.colors["text"],
                           font=("Helvetica", 9, "bold"),
                           relief=tk.FLAT,
                           width=4,
                           cursor="hand2")
            btn.pack(side=tk.LEFT, padx=2)
    
    def create_image_section(self, parent):
        """Image adjustment controls"""
        self.create_section_header(parent, "Görüntü Ayarları", "🖼️")
        
        frame = tk.Frame(parent, bg=self.colors["bg_medium"])
        frame.pack(fill=tk.X, padx=10)
        
        # Contrast
        self.create_slider(frame, "Kontrast", self.contrast_var, 0.5, 2.0)
        
        # Brightness
        self.create_slider(frame, "Parlaklık", self.brightness_var, 0.5, 2.0)
        
        # Blur
        blur_frame = tk.Frame(frame, bg=self.colors["bg_medium"])
        blur_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(blur_frame,
                text="Blur:",
                bg=self.colors["bg_medium"],
                fg=self.colors["text"],
                font=("Helvetica", 10)).pack(side=tk.LEFT)
        
        blur_slider = tk.Scale(blur_frame,
                              from_=0, to=10,
                              orient=tk.HORIZONTAL,
                              variable=self.blur_var,
                              bg=self.colors["bg_medium"],
                              fg=self.colors["text"],
                              highlightthickness=0,
                              troughcolor=self.colors["bg_dark"],
                              length=150,
                              command=lambda v: self.convert_to_ascii())
        blur_slider.pack(side=tk.RIGHT)
        
        # Options
        options_frame = tk.Frame(frame, bg=self.colors["bg_medium"])
        options_frame.pack(fill=tk.X, pady=10)
        
        tk.Checkbutton(options_frame,
                      text="🔄 Ters Çevir",
                      variable=self.invert_var,
                      bg=self.colors["bg_medium"],
                      fg=self.colors["text"],
                      selectcolor=self.colors["bg_dark"],
                      activebackground=self.colors["bg_medium"],
                      font=("Helvetica", 10),
                      command=self.convert_to_ascii).pack(anchor=tk.W)
        
        tk.Checkbutton(options_frame,
                      text="✏️ Kenar Algılama",
                      variable=self.edge_mode_var,
                      bg=self.colors["bg_medium"],
                      fg=self.colors["text"],
                      selectcolor=self.colors["bg_dark"],
                      activebackground=self.colors["bg_medium"],
                      font=("Helvetica", 10),
                      command=self.convert_to_ascii).pack(anchor=tk.W)
        
        # Reset button
        tk.Button(frame,
                 text="↺ Varsayılana Dön",
                 command=self.reset_settings,
                 bg=self.colors["bg_light"],
                 fg=self.colors["text"],
                 font=("Helvetica", 9),
                 relief=tk.FLAT,
                 cursor="hand2").pack(fill=tk.X, pady=5)
    
    def create_slider(self, parent, label, variable, from_, to):
        """Create a labeled slider"""
        frame = tk.Frame(parent, bg=self.colors["bg_medium"])
        frame.pack(fill=tk.X, pady=5)
        
        tk.Label(frame,
                text=f"{label}:",
                bg=self.colors["bg_medium"],
                fg=self.colors["text"],
                font=("Helvetica", 10)).pack(side=tk.LEFT)
        
        slider = tk.Scale(frame,
                         from_=from_, to=to,
                         orient=tk.HORIZONTAL,
                         variable=variable,
                         resolution=0.1,
                         bg=self.colors["bg_medium"],
                         fg=self.colors["text"],
                         highlightthickness=0,
                         troughcolor=self.colors["bg_dark"],
                         length=150,
                         command=lambda v: self.convert_to_ascii())
        slider.pack(side=tk.RIGHT)
    
    def create_effects_section(self, parent):
        """Special effects"""
        self.create_section_header(parent, "Özel Efektler", "✨")
        
        frame = tk.Frame(parent, bg=self.colors["bg_medium"])
        frame.pack(fill=tk.X, padx=10)
        
        effects = [
            ("🌀 Posterize", self.apply_posterize),
            ("🎭 Solarize", self.apply_solarize),
            ("⚫ Threshold", self.apply_threshold),
            ("🌈 Dither", self.apply_dither),
        ]
        
        for i, (text, command) in enumerate(effects):
            btn = tk.Button(frame,
                           text=text,
                           command=command,
                           bg=self.colors["bg_light"],
                           fg=self.colors["text"],
                           font=("Helvetica", 9),
                           relief=tk.FLAT,
                           cursor="hand2")
            btn.pack(fill=tk.X, pady=2)
    
    def create_color_section(self, parent):
        """Color customization"""
        self.create_section_header(parent, "Renk Ayarları", "🎨")
        
        frame = tk.Frame(parent, bg=self.colors["bg_medium"])
        frame.pack(fill=tk.X, padx=10)
        
        # Background color
        bg_frame = tk.Frame(frame, bg=self.colors["bg_medium"])
        bg_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(bg_frame,
                text="Arkaplan:",
                bg=self.colors["bg_medium"],
                fg=self.colors["text"],
                font=("Helvetica", 10)).pack(side=tk.LEFT)
        
        self.bg_color_btn = tk.Button(bg_frame,
                                     text="  ",
                                     bg=self.bg_color,
                                     width=4,
                                     relief=tk.FLAT,
                                     command=lambda: self.pick_color("bg"),
                                     cursor="hand2")
        self.bg_color_btn.pack(side=tk.RIGHT, padx=5)
        
        # Foreground color
        fg_frame = tk.Frame(frame, bg=self.colors["bg_medium"])
        fg_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(fg_frame,
                text="Yazı:",
                bg=self.colors["bg_medium"],
                fg=self.colors["text"],
                font=("Helvetica", 10)).pack(side=tk.LEFT)
        
        self.fg_color_btn = tk.Button(fg_frame,
                                     text="  ",
                                     bg=self.fg_color,
                                     width=4,
                                     relief=tk.FLAT,
                                     command=lambda: self.pick_color("fg"),
                                     cursor="hand2")
        self.fg_color_btn.pack(side=tk.RIGHT, padx=5)
    
    def create_export_section(self, parent):
        """Export options"""
        self.create_section_header(parent, "Dışa Aktarma", "💾")
        
        frame = tk.Frame(parent, bg=self.colors["bg_medium"])
        frame.pack(fill=tk.X, padx=10, pady=(0, 20))
        
        exports = [
            ("📄 TXT Olarak Kaydet", self.save_ascii),
            ("🖼️ PNG Olarak Kaydet", self.save_as_png),
            ("🌐 HTML Olarak Kaydet", self.save_as_html),
            ("📋 Panoya Kopyala", self.copy_to_clipboard),
        ]
        
        for text, command in exports:
            btn = tk.Button(frame,
                           text=text,
                           command=command,
                           bg=self.colors["accent"],
                           fg="white",
                           font=("Helvetica", 10, "bold"),
                           relief=tk.FLAT,
                           cursor="hand2")
            btn.pack(fill=tk.X, pady=3)
    
    def create_preview_area(self, parent):
        """Create image and ASCII preview areas"""
        preview_frame = tk.Frame(parent, bg=self.colors["bg_dark"])
        preview_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Tabs for different views
        tab_frame = tk.Frame(preview_frame, bg=self.colors["bg_medium"])
        tab_frame.pack(fill=tk.X)
        
        self.view_mode = tk.StringVar(value="split")
        
        views = [("⊞ Bölünmüş", "split"), ("🖼️ Resim", "image"), ("📝 ASCII", "ascii")]
        
        for text, mode in views:
            btn = tk.Radiobutton(tab_frame,
                                text=text,
                                variable=self.view_mode,
                                value=mode,
                                bg=self.colors["bg_medium"],
                                fg=self.colors["text"],
                                selectcolor=self.colors["accent"],
                                font=("Helvetica", 10),
                                indicatoron=False,
                                padx=20, pady=8,
                                command=self.update_view)
            btn.pack(side=tk.LEFT, padx=2, pady=5)
        
        # Preview container
        self.preview_container = tk.Frame(preview_frame, bg=self.colors["bg_dark"])
        self.preview_container.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Split view (default)
        self.create_split_view()
    
    def create_split_view(self):
        """Create split view with image and ASCII"""
        # Clear container
        for widget in self.preview_container.winfo_children():
            widget.destroy()
        
        # Left - Image
        left_panel = tk.Frame(self.preview_container, bg=self.colors["bg_medium"])
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        tk.Label(left_panel,
                text="📷 Orijinal",
                bg=self.colors["bg_medium"],
                fg=self.colors["accent"],
                font=("Helvetica", 11, "bold")).pack(pady=5)
        
        self.image_label = tk.Label(left_panel,
                                   text="Resim yüklemek için\n📂 Aç butonuna tıklayın\n\nveya resmi sürükleyip bırakın",
                                   bg=self.colors["bg_dark"],
                                   fg=self.colors["text_dim"],
                                   font=("Helvetica", 12))
        self.image_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Right - ASCII
        right_panel = tk.Frame(self.preview_container, bg=self.colors["bg_medium"])
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # ASCII header with font controls
        ascii_header = tk.Frame(right_panel, bg=self.colors["bg_medium"])
        ascii_header.pack(fill=tk.X, pady=5)
        
        tk.Label(ascii_header,
                text="🎨 ASCII Art",
                bg=self.colors["bg_medium"],
                fg=self.colors["accent"],
                font=("Helvetica", 11, "bold")).pack(side=tk.LEFT, padx=5)
        
        # Font size controls
        font_frame = tk.Frame(ascii_header, bg=self.colors["bg_medium"])
        font_frame.pack(side=tk.RIGHT, padx=5)
        
        tk.Button(font_frame, text="-", command=lambda: self.change_font(-1),
                 bg=self.colors["bg_light"], fg=self.colors["text"],
                 font=("Helvetica", 8), relief=tk.FLAT, width=2).pack(side=tk.LEFT)
        
        self.font_size = 5
        self.font_label = tk.Label(font_frame, text="5",
                                  bg=self.colors["bg_medium"],
                                  fg=self.colors["accent"],
                                  font=("Helvetica", 10, "bold"))
        self.font_label.pack(side=tk.LEFT, padx=5)
        
        tk.Button(font_frame, text="+", command=lambda: self.change_font(1),
                 bg=self.colors["bg_light"], fg=self.colors["text"],
                 font=("Helvetica", 8), relief=tk.FLAT, width=2).pack(side=tk.LEFT)
        
        # ASCII text area
        ascii_frame = tk.Frame(right_panel, bg=self.colors["bg_dark"])
        ascii_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        v_scroll = tk.Scrollbar(ascii_frame)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        h_scroll = tk.Scrollbar(ascii_frame, orient=tk.HORIZONTAL)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.ascii_text = tk.Text(ascii_frame,
                                 bg=self.bg_color,
                                 fg=self.fg_color,
                                 font=("Courier New", self.font_size),
                                 wrap=tk.NONE,
                                 yscrollcommand=v_scroll.set,
                                 xscrollcommand=h_scroll.set,
                                 insertbackground=self.colors["text"])
        self.ascii_text.pack(fill=tk.BOTH, expand=True)
        self.ascii_text.insert("1.0", "ASCII çıktısı burada görünecek...\n\nBir resim yükleyin ve stili seçin!")
        
        v_scroll.config(command=self.ascii_text.yview)
        h_scroll.config(command=self.ascii_text.xview)
    
    def create_status_bar(self):
        """Create status bar"""
        status = tk.Frame(self.main_frame, bg=self.colors["bg_medium"], height=30)
        status.pack(fill=tk.X, side=tk.BOTTOM)
        status.pack_propagate(False)
        
        self.status_label = tk.Label(status,
                                    text="✨ Hazır - Bir resim yükleyin başlamak için",
                                    bg=self.colors["bg_medium"],
                                    fg=self.colors["text_dim"],
                                    font=("Helvetica", 10))
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Progress indicator (hidden initially)
        self.progress_frame = tk.Frame(status, bg=self.colors["bg_medium"])
        self.progress_frame.pack(side=tk.RIGHT, padx=10)
    
    def bind_shortcuts(self):
        """Bind keyboard shortcuts"""
        self.root.bind("<Control-o>", lambda e: self.open_image())
        self.root.bind("<Control-s>", lambda e: self.save_ascii())
        self.root.bind("<Control-c>", lambda e: self.copy_to_clipboard())
        self.root.bind("<Control-z>", lambda e: self.undo())
        self.root.bind("<Control-plus>", lambda e: self.change_font(1))
        self.root.bind("<Control-minus>", lambda e: self.change_font(-1))
    
    # ============== CORE FUNCTIONS ==============
    
    def open_image(self):
        """Open and load image"""
        filetypes = [
            ("Resim Dosyaları", "*.png *.jpg *.jpeg *.bmp *.gif *.webp *.tiff"),
            ("Tüm Dosyalar", "*.*")
        ]
        
        filepath = filedialog.askopenfilename(title="Resim Seç", filetypes=filetypes)
        
        if filepath:
            try:
                self.original_image = Image.open(filepath)
                self.current_image = self.original_image.copy()
                self.current_image_path = filepath
                
                self.display_image_preview()
                self.convert_to_ascii()
                
                filename = os.path.basename(filepath)
                size = f"{self.original_image.width}x{self.original_image.height}"
                self.update_status(f"✅ Yüklendi: {filename} ({size})", "success")
                
            except Exception as e:
                messagebox.showerror("Hata", f"Resim yüklenemedi:\n{e}")
    
    def display_image_preview(self):
        """Display image in preview"""
        if self.current_image:
            img = self.current_image.copy()
            
            # Get label size
            max_w = 400
            max_h = 500
            
            # Resize maintaining aspect ratio
            ratio = min(max_w / img.width, max_h / img.height)
            new_size = (int(img.width * ratio), int(img.height * ratio))
            img = img.resize(new_size, Image.Resampling.LANCZOS)
            
            photo = ImageTk.PhotoImage(img)
            self.image_label.config(image=photo, text="")
            self.image_label.image = photo
    
    def convert_to_ascii(self):
        """Convert image to ASCII art"""
        if not self.current_image:
            return
        
        try:
            # Get settings
            width = self.width_var.get()
            style = self.style_var.get()
            
            # Get characters
            if style in ASCII_STYLES:
                chars = ASCII_STYLES[style]["chars"]
                self.style_desc.config(text=ASCII_STYLES[style]["description"])
            else:
                chars = "@%#*+=-:. "
            
            if self.invert_var.get():
                chars = chars[::-1]
            
            # Process image
            img = self.original_image.copy()
            
            # Apply adjustments
            if self.contrast_var.get() != 1.0:
                enhancer = ImageEnhance.Contrast(img)
                img = enhancer.enhance(self.contrast_var.get())
            
            if self.brightness_var.get() != 1.0:
                enhancer = ImageEnhance.Brightness(img)
                img = enhancer.enhance(self.brightness_var.get())
            
            if self.blur_var.get() > 0:
                img = img.filter(ImageFilter.GaussianBlur(radius=self.blur_var.get()))
            
            if self.edge_mode_var.get():
                img = img.filter(ImageFilter.FIND_EDGES)
            
            # Calculate dimensions
            aspect = img.height / img.width
            height = int(width * aspect * 0.55)
            
            # Resize and convert
            img = img.resize((width, height), Image.Resampling.LANCZOS)
            img = img.convert('L')
            
            # Generate ASCII
            pixels = list(img.getdata())
            char_count = len(chars)
            
            ascii_chars = []
            for pixel in pixels:
                idx = int(pixel / 256 * char_count)
                idx = min(idx, char_count - 1)
                ascii_chars.append(chars[idx])
            
            # Create output
            lines = []
            for i in range(0, len(ascii_chars), width):
                lines.append(''.join(ascii_chars[i:i+width]))
            
            self.ascii_output = '\n'.join(lines)
            
            # Display
            self.ascii_text.delete("1.0", tk.END)
            self.ascii_text.insert("1.0", self.ascii_output)
            
            # Update colors
            self.ascii_text.config(bg=self.bg_color, fg=self.fg_color)
            
            self.update_status(f"✅ Dönüştürüldü | Stil: {style} | Boyut: {width}x{height}", "success")
            
        except Exception as e:
            self.update_status(f"❌ Hata: {str(e)}", "error")
    
    def save_ascii(self):
        """Save as TXT"""
        if not self.ascii_output:
            messagebox.showwarning("Uyarı", "Kaydedilecek ASCII art yok!")
            return
        
        desktop = os.path.expanduser("~/Desktop")
        default_name = "ascii_art.txt"
        
        if self.current_image_path:
            base = os.path.basename(self.current_image_path)
            default_name = os.path.splitext(base)[0] + "_ascii.txt"
        
        filepath = filedialog.asksaveasfilename(
            title="ASCII Art Kaydet",
            initialdir=desktop,
            initialfile=default_name,
            defaultextension=".txt",
            filetypes=[("Text", "*.txt")]
        )
        
        if filepath:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.ascii_output)
            self.update_status(f"💾 Kaydedildi: {filepath}", "success")
            messagebox.showinfo("Başarılı", f"Kaydedildi:\n{filepath}")
    
    def save_as_png(self):
        """Save ASCII as PNG image"""
        if not self.ascii_output:
            messagebox.showwarning("Uyarı", "Kaydedilecek ASCII art yok!")
            return
        
        desktop = os.path.expanduser("~/Desktop")
        default_name = "ascii_art.png"
        
        if self.current_image_path:
            base = os.path.basename(self.current_image_path)
            default_name = os.path.splitext(base)[0] + "_ascii.png"
        
        filepath = filedialog.asksaveasfilename(
            title="PNG Olarak Kaydet",
            initialdir=desktop,
            initialfile=default_name,
            defaultextension=".png",
            filetypes=[("PNG", "*.png")]
        )
        
        if filepath:
            try:
                # Create image from ASCII
                lines = self.ascii_output.split('\n')
                font_size = 10
                
                try:
                    font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", font_size)
                except:
                    font = ImageFont.load_default()
                
                # Calculate image size
                char_width = font_size * 0.6
                line_height = font_size * 1.2
                
                img_width = int(len(lines[0]) * char_width) + 20
                img_height = int(len(lines) * line_height) + 20
                
                # Create image
                img = Image.new('RGB', (img_width, img_height), self.bg_color)
                draw = ImageDraw.Draw(img)
                
                # Draw text
                y = 10
                for line in lines:
                    draw.text((10, y), line, font=font, fill=self.fg_color)
                    y += line_height
                
                img.save(filepath)
                self.update_status(f"🖼️ PNG kaydedildi: {filepath}", "success")
                messagebox.showinfo("Başarılı", f"PNG kaydedildi:\n{filepath}")
                
            except Exception as e:
                messagebox.showerror("Hata", f"PNG kaydedilemedi:\n{e}")
    
    def save_as_html(self):
        """Save as HTML with styling"""
        if not self.ascii_output:
            messagebox.showwarning("Uyarı", "Kaydedilecek ASCII art yok!")
            return
        
        desktop = os.path.expanduser("~/Desktop")
        default_name = "ascii_art.html"
        
        filepath = filedialog.asksaveasfilename(
            title="HTML Olarak Kaydet",
            initialdir=desktop,
            initialfile=default_name,
            defaultextension=".html",
            filetypes=[("HTML", "*.html")]
        )
        
        if filepath:
            html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>ASCII Art</title>
    <style>
        body {{
            background: {self.bg_color};
            display: flex;
            justify-content: center;
            padding: 20px;
        }}
        pre {{
            color: {self.fg_color};
            font-family: 'Courier New', monospace;
            font-size: 8px;
            line-height: 1;
        }}
    </style>
</head>
<body>
    <pre>{self.ascii_output}</pre>
</body>
</html>"""
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html)
            
            self.update_status(f"🌐 HTML kaydedildi: {filepath}", "success")
            messagebox.showinfo("Başarılı", f"HTML kaydedildi:\n{filepath}")
    
    def copy_to_clipboard(self):
        """Copy to clipboard"""
        if not self.ascii_output:
            messagebox.showwarning("Uyarı", "Kopyalanacak içerik yok!")
            return
        
        self.root.clipboard_clear()
        self.root.clipboard_append(self.ascii_output)
        self.update_status("📋 Panoya kopyalandı!", "success")
    
    def change_theme(self):
        """Cycle through themes"""
        schemes = list(COLOR_SCHEMES.keys())
        current_idx = schemes.index(self.current_scheme)
        next_idx = (current_idx + 1) % len(schemes)
        self.current_scheme = schemes[next_idx]
        self.colors = COLOR_SCHEMES[self.current_scheme]
        
        # Refresh UI would require full rebuild, so just update status
        self.update_status(f"🎨 Tema: {self.current_scheme} (Yeniden başlatma gerekli)", "success")
        messagebox.showinfo("Tema Değişti", 
                           f"Tema değiştirildi: {self.current_scheme}\n\nTam efekt için uygulamayı yeniden başlatın.")
    
    def pick_color(self, target):
        """Open color picker"""
        color = colorchooser.askcolor(title="Renk Seç")[1]
        if color:
            if target == "bg":
                self.bg_color = color
                self.bg_color_btn.config(bg=color)
            else:
                self.fg_color = color
                self.fg_color_btn.config(bg=color)
            
            # Update ASCII text colors
            self.ascii_text.config(bg=self.bg_color, fg=self.fg_color)
    
    def change_font(self, delta):
        """Change ASCII font size"""
        self.font_size = max(2, min(20, self.font_size + delta))
        self.font_label.config(text=str(self.font_size))
        self.ascii_text.config(font=("Courier New", self.font_size))
    
    def on_width_change(self, value):
        """Handle width slider change"""
        self.width_label.config(text=str(self.width_var.get()))
        if self.current_image:
            self.convert_to_ascii()
    
    def set_width(self, value):
        """Set width from preset"""
        self.width_var.set(value)
        self.width_label.config(text=str(value))
        if self.current_image:
            self.convert_to_ascii()
    
    def use_custom_chars(self):
        """Use custom character set"""
        chars = self.custom_chars.get()
        if chars:
            ASCII_STYLES["🔧 Özel"] = {"chars": chars, "description": "Özel karakter seti"}
            self.style_var.set("🔧 Özel")
            self.convert_to_ascii()
    
    def reset_settings(self):
        """Reset all settings to default"""
        self.contrast_var.set(1.0)
        self.brightness_var.set(1.0)
        self.blur_var.set(0)
        self.invert_var.set(False)
        self.edge_mode_var.set(False)
        self.width_var.set(100)
        
        if self.original_image:
            self.current_image = self.original_image.copy()
            self.convert_to_ascii()
    
    def apply_posterize(self):
        """Apply posterize effect"""
        if self.original_image:
            from PIL import ImageOps
            self.current_image = ImageOps.posterize(self.original_image.convert('RGB'), 2)
            self.display_image_preview()
            self.convert_to_ascii()
    
    def apply_solarize(self):
        """Apply solarize effect"""
        if self.original_image:
            from PIL import ImageOps
            self.current_image = ImageOps.solarize(self.original_image.convert('RGB'), threshold=128)
            self.display_image_preview()
            self.convert_to_ascii()
    
    def apply_threshold(self):
        """Apply threshold effect"""
        if self.original_image:
            img = self.original_image.convert('L')
            self.current_image = img.point(lambda x: 255 if x > 128 else 0)
            self.display_image_preview()
            self.convert_to_ascii()
    
    def apply_dither(self):
        """Apply dither effect"""
        if self.original_image:
            self.current_image = self.original_image.convert('1')  # 1-bit dithering
            self.display_image_preview()
            self.convert_to_ascii()
    
    def update_view(self):
        """Update view mode"""
        self.create_split_view()
        if self.current_image:
            self.display_image_preview()
            self.convert_to_ascii()
    
    def undo(self):
        """Undo last action"""
        self.reset_settings()
    
    def update_status(self, message, status_type="info"):
        """Update status bar"""
        colors = {
            "success": self.colors["success"],
            "error": self.colors["error"],
            "warning": self.colors["warning"],
            "info": self.colors["text_dim"]
        }
        self.status_label.config(text=message, fg=colors.get(status_type, self.colors["text_dim"]))


def main():
    root = tk.Tk()
    
    # Set icon (if available)
    try:
        root.iconbitmap("icon.ico")
    except:
        pass
    
    app = ASCIIArtStudioPro(root)
    root.mainloop()


if __name__ == "__main__":
    main()
