"""
Portofolio Desktop — Agun Nadini
Aplikasi biodata/portofolio dengan tampilan modern menggunakan CustomTkinter.

Jalankan:
    python main.py
"""

import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont
import webbrowser

# ----------------------------------------------------------------------------
# DATA PORTOFOLIO  (ubah bagian ini untuk memperbarui isi biodata)
# ----------------------------------------------------------------------------
DATA = {
    "nama": "Agun Nadini",
    "inisial": "AN",
    "peran": "Mahasiswa Teknik Informatika",
    "tagline": "Calon profesional IT  •  Semester 6  •  UNUSIA",
    "ringkasan": (
        "Mahasiswa Teknik Informatika semester 6 di Universitas Nahdlatul Ulama "
        "Indonesia (UNUSIA) yang antusias di bidang pengembangan perangkat lunak "
        "dan teknologi informasi. Memiliki pengalaman magang profesional di BAZNAS RI "
        "serta terlibat dalam pengerjaan proyek tingkat nasional yang dinaungi oleh "
        "Kementerian Pertahanan Republik Indonesia. Terbiasa bekerja secara tim, "
        "disiplin, dan berorientasi pada hasil."
    ),
    "kontak": {
        "Email": "agun.nadini@example.com",
        "Telepon": "+62 8xx-xxxx-xxxx",
        "Lokasi": "Indonesia",
        "LinkedIn": "linkedin.com/in/agunnadini",
    },
    "pendidikan": [
        {
            "institusi": "Universitas Nahdlatul Ulama Indonesia (UNUSIA)",
            "jurusan": "S1 Teknik Informatika",
            "periode": "Semester 6 — Sedang Berlangsung",
            "detail": "Fokus pada rekayasa perangkat lunak, pemrograman, dan sistem informasi.",
        },
    ],
    "pengalaman": [
        {
            "posisi": "Peserta Magang (Internship)",
            "instansi": "BAZNAS RI (Badan Amil Zakat Nasional)",
            "periode": "3 Bulan",
            "detail": (
                "Menjalani program magang profesional selama 3 bulan di lingkungan "
                "instansi nasional, terlibat langsung dalam aktivitas teknis dan "
                "operasional sesuai bidang teknologi informasi."
            ),
        },
    ],
    "proyek": [
        {
            "judul": "Proyek KKRI",
            "naungan": "Dinaungi oleh Kementerian Pertahanan Republik Indonesia",
            "status": "Selesai",
            "detail": (
                "Berhasil menyelesaikan pengerjaan proyek KKRI — sebuah proyek tingkat "
                "nasional yang berada di bawah naungan Kementerian Pertahanan RI. "
                "Berkontribusi dari tahap pengembangan hingga penyelesaian akhir."
            ),
        },
    ],
    "keahlian": [
        "Pemrograman", "Python", "Pengembangan Web", "Database",
        "Kerja Tim", "Problem Solving", "Manajemen Proyek", "Komunikasi",
    ],
}

# ----------------------------------------------------------------------------
# PALET WARNA
# ----------------------------------------------------------------------------
ACCENT = "#2563EB"        # biru utama
ACCENT_HOVER = "#1D4ED8"
ACCENT_LIGHT = "#3B82F6"
SIDEBAR_DARK = "#0F172A"
CARD_DARK = "#1E293B"
TEXT_MUTED = ("#475569", "#94A3B8")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def make_avatar(size: int, initials: str) -> ctk.CTkImage:
    """Membuat gambar avatar lingkaran dengan gradasi dan inisial."""
    scale = 4
    s = size * scale
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # gradasi vertikal sederhana
    top = (37, 99, 235)
    bottom = (59, 130, 246)
    for y in range(s):
        t = y / s
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        draw.line([(0, y), (s, y)], fill=(r, g, b, 255))

    # masker lingkaran
    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, s, s), fill=255)
    img.putalpha(mask)

    # tulis inisial di tengah
    try:
        font = ImageFont.truetype("arialbd.ttf", int(s * 0.4))
    except Exception:
        font = ImageFont.load_default()
    d2 = ImageDraw.Draw(img)
    bbox = d2.textbbox((0, 0), initials, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d2.text(((s - tw) / 2 - bbox[0], (s - th) / 2 - bbox[1]),
            initials, font=font, fill="white")

    img = img.resize((size, size), Image.LANCZOS)
    return ctk.CTkImage(light_image=img, dark_image=img, size=(size, size))


class PortfolioApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"Portofolio — {DATA['nama']}")
        self.geometry("1040x680")
        self.minsize(900, 600)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main()

        self.sections = {
            "Beranda": self._page_beranda,
            "Pendidikan": self._page_pendidikan,
            "Pengalaman": self._page_pengalaman,
            "Proyek": self._page_proyek,
            "Kontak": self._page_kontak,
        }
        self.show_section("Beranda")

    # ----------------------------------------------------------------- sidebar
    def _build_sidebar(self):
        bar = ctk.CTkFrame(self, width=240, corner_radius=0, fg_color=SIDEBAR_DARK)
        bar.grid(row=0, column=0, sticky="nsew")
        bar.grid_propagate(False)
        bar.grid_rowconfigure(7, weight=1)

        avatar = ctk.CTkLabel(bar, text="", image=make_avatar(96, DATA["inisial"]))
        avatar.grid(row=0, column=0, padx=20, pady=(34, 12))

        ctk.CTkLabel(bar, text=DATA["nama"], font=ctk.CTkFont(size=20, weight="bold"),
                     text_color="white").grid(row=1, column=0, padx=20)
        ctk.CTkLabel(bar, text=DATA["peran"], font=ctk.CTkFont(size=12),
                     text_color="#94A3B8").grid(row=2, column=0, padx=20, pady=(2, 24))

        self.nav_buttons = {}
        nav_items = [
            ("Beranda", "🏠"), ("Pendidikan", "🎓"), ("Pengalaman", "💼"),
            ("Proyek", "🚀"), ("Kontak", "✉"),
        ]
        for i, (name, icon) in enumerate(nav_items):
            btn = ctk.CTkButton(
                bar, text=f"  {icon}   {name}", anchor="w",
                font=ctk.CTkFont(size=14), height=44, corner_radius=10,
                fg_color="transparent", hover_color=ACCENT_HOVER,
                text_color="#CBD5E1",
                command=lambda n=name: self.show_section(n),
            )
            btn.grid(row=3 + i, column=0, padx=16, pady=4, sticky="ew")
            self.nav_buttons[name] = btn

        # toggle tema di bawah
        self.theme_switch = ctk.CTkSwitch(
            bar, text="Mode Terang", command=self._toggle_theme,
            font=ctk.CTkFont(size=12), text_color="#94A3B8",
            progress_color=ACCENT,
        )
        self.theme_switch.grid(row=8, column=0, padx=24, pady=(10, 8), sticky="w")
        ctk.CTkLabel(bar, text="© 2026  •  Dibuat dengan Python",
                     font=ctk.CTkFont(size=10), text_color="#475569"
                     ).grid(row=9, column=0, padx=20, pady=(0, 18))

    # -------------------------------------------------------------------- main
    def _build_main(self):
        self.main = ctk.CTkScrollableFrame(self, corner_radius=0,
                                           fg_color=("#F1F5F9", "#0B1220"))
        self.main.grid(row=0, column=1, sticky="nsew")
        self.main.grid_columnconfigure(0, weight=1)

    def show_section(self, name: str):
        for n, b in self.nav_buttons.items():
            b.configure(fg_color=ACCENT if n == name else "transparent",
                        text_color="white" if n == name else "#CBD5E1")
        for w in self.main.winfo_children():
            w.destroy()
        self.sections[name]()

    def _toggle_theme(self):
        mode = "light" if self.theme_switch.get() else "dark"
        ctk.set_appearance_mode(mode)
        self.theme_switch.configure(text="Mode Gelap" if mode == "light" else "Mode Terang")

    # ------------------------------------------------------------- komponen UI
    def _header(self, title, subtitle=""):
        wrap = ctk.CTkFrame(self.main, fg_color="transparent")
        wrap.grid(sticky="ew", padx=40, pady=(34, 6))
        ctk.CTkLabel(wrap, text=title, font=ctk.CTkFont(size=28, weight="bold"),
                     anchor="w").pack(anchor="w")
        if subtitle:
            ctk.CTkLabel(wrap, text=subtitle, font=ctk.CTkFont(size=13),
                         text_color=TEXT_MUTED, anchor="w").pack(anchor="w", pady=(2, 0))
        line = ctk.CTkFrame(wrap, height=3, width=60, corner_radius=2, fg_color=ACCENT)
        line.pack(anchor="w", pady=(12, 0))

    def _card(self, **kwargs):
        card = ctk.CTkFrame(self.main, corner_radius=16,
                            fg_color=("#FFFFFF", CARD_DARK), **kwargs)
        card.grid(sticky="ew", padx=40, pady=10)
        card.grid_columnconfigure(0, weight=1)
        return card

    # ----------------------------------------------------------------- HALAMAN
    def _page_beranda(self):
        self._header("Selamat Datang 👋", DATA["tagline"])

        hero = self._card()
        ctk.CTkLabel(hero, text=DATA["nama"],
                     font=ctk.CTkFont(size=24, weight="bold"), anchor="w"
                     ).grid(row=0, column=0, sticky="w", padx=26, pady=(22, 0))
        ctk.CTkLabel(hero, text=DATA["peran"], font=ctk.CTkFont(size=14),
                     text_color=ACCENT_LIGHT, anchor="w"
                     ).grid(row=1, column=0, sticky="w", padx=26, pady=(2, 10))
        ctk.CTkLabel(hero, text=DATA["ringkasan"], font=ctk.CTkFont(size=13),
                     justify="left", wraplength=600, anchor="w",
                     text_color=TEXT_MUTED
                     ).grid(row=2, column=0, sticky="w", padx=26, pady=(0, 24))

        # statistik ringkas
        stats = ctk.CTkFrame(self.main, fg_color="transparent")
        stats.grid(sticky="ew", padx=40, pady=6)
        stats.grid_columnconfigure((0, 1, 2), weight=1, uniform="s")
        for i, (val, lbl) in enumerate([
            ("Sem. 6", "Teknik Informatika"),
            ("3 Bulan", "Magang BAZNAS RI"),
            ("1 Proyek", "Skala Nasional"),
        ]):
            c = ctk.CTkFrame(stats, corner_radius=16, fg_color=("#FFFFFF", CARD_DARK))
            c.grid(row=0, column=i, padx=6, sticky="ew")
            ctk.CTkLabel(c, text=val, font=ctk.CTkFont(size=22, weight="bold"),
                         text_color=ACCENT_LIGHT).pack(pady=(18, 0))
            ctk.CTkLabel(c, text=lbl, font=ctk.CTkFont(size=12),
                         text_color=TEXT_MUTED).pack(pady=(2, 18))

        # keahlian
        skills_card = self._card()
        ctk.CTkLabel(skills_card, text="Keahlian",
                     font=ctk.CTkFont(size=16, weight="bold"), anchor="w"
                     ).grid(row=0, column=0, sticky="w", padx=26, pady=(20, 12))
        chips = ctk.CTkFrame(skills_card, fg_color="transparent")
        chips.grid(row=1, column=0, sticky="w", padx=20, pady=(0, 22))
        for i, s in enumerate(DATA["keahlian"]):
            chip = ctk.CTkLabel(chips, text=f"  {s}  ", corner_radius=14, height=30,
                                fg_color=("#EFF6FF", "#1E3A5F"),
                                text_color=ACCENT_LIGHT,
                                font=ctk.CTkFont(size=12, weight="bold"))
            chip.grid(row=i // 4, column=i % 4, padx=6, pady=6, sticky="w")

    def _timeline_card(self, title, subtitle, periode, detail, badge=None):
        card = self._card()
        top = ctk.CTkFrame(card, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew", padx=26, pady=(22, 0))
        top.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(top, text=title, font=ctk.CTkFont(size=17, weight="bold"),
                     anchor="w").grid(row=0, column=0, sticky="w")
        pill = ctk.CTkLabel(top, text=f" {periode} ", corner_radius=10, height=26,
                            fg_color=ACCENT, text_color="white",
                            font=ctk.CTkFont(size=11, weight="bold"))
        pill.grid(row=0, column=1, sticky="e")
        ctk.CTkLabel(card, text=subtitle, font=ctk.CTkFont(size=13, weight="bold"),
                     text_color=ACCENT_LIGHT, anchor="w"
                     ).grid(row=1, column=0, sticky="w", padx=26, pady=(4, 0))
        if badge:
            ctk.CTkLabel(card, text=f"🏛  {badge}", font=ctk.CTkFont(size=12),
                         text_color=TEXT_MUTED, anchor="w"
                         ).grid(row=2, column=0, sticky="w", padx=26, pady=(6, 0))
        ctk.CTkLabel(card, text=detail, font=ctk.CTkFont(size=13), justify="left",
                     wraplength=600, anchor="w", text_color=TEXT_MUTED
                     ).grid(row=3, column=0, sticky="w", padx=26, pady=(8, 24))

    def _page_pendidikan(self):
        self._header("Pendidikan", "Riwayat pendidikan formal")
        for e in DATA["pendidikan"]:
            self._timeline_card(e["institusi"], e["jurusan"], e["periode"], e["detail"])

    def _page_pengalaman(self):
        self._header("Pengalaman", "Pengalaman kerja & magang profesional")
        for e in DATA["pengalaman"]:
            self._timeline_card(e["posisi"], e["instansi"], e["periode"], e["detail"])

    def _page_proyek(self):
        self._header("Proyek", "Proyek yang pernah dikerjakan")
        for p in DATA["proyek"]:
            self._timeline_card(p["judul"], p["status"], p["status"],
                                p["detail"], badge=p["naungan"])

    def _page_kontak(self):
        self._header("Kontak", "Hubungi saya melalui kanal berikut")
        card = self._card()
        card.grid_configure(pady=(10, 30))
        icons = {"Email": "✉", "Telepon": "📞", "Lokasi": "📍", "LinkedIn": "🔗"}
        for i, (k, v) in enumerate(DATA["kontak"].items()):
            row = ctk.CTkFrame(card, fg_color="transparent")
            row.grid(row=i, column=0, sticky="ew", padx=26,
                     pady=(22 if i == 0 else 8, 22 if i == len(DATA["kontak"]) - 1 else 8))
            row.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(row, text=icons.get(k, "•"), font=ctk.CTkFont(size=20),
                         width=40).grid(row=0, column=0)
            box = ctk.CTkFrame(row, fg_color="transparent")
            box.grid(row=0, column=1, sticky="w")
            ctk.CTkLabel(box, text=k, font=ctk.CTkFont(size=11),
                         text_color=TEXT_MUTED, anchor="w").pack(anchor="w")
            ctk.CTkLabel(box, text=v, font=ctk.CTkFont(size=14, weight="bold"),
                         anchor="w").pack(anchor="w")


if __name__ == "__main__":
    app = PortfolioApp()
    app.mainloop()
