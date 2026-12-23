"""Generate laporan PDF untuk tugas Python Flask dan SQLite."""

from io import BytesIO
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)

BASE = Path(__file__).resolve().parent
OUT = BASE / "FlaskSQLite_Naufal_154.pdf"
REPO = "https://github.com/coannanaufal-debug/FlaskSQLite_154"

styles = getSampleStyleSheet()
h1 = ParagraphStyle(
    "H1", parent=styles["Heading1"], fontSize=18, spaceAfter=8, alignment=TA_CENTER
)
h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=13, spaceBefore=10, spaceAfter=6)
body = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=10, leading=14)
small = ParagraphStyle("Small", parent=body, fontSize=9, textColor=colors.HexColor("#555555"))
code = ParagraphStyle(
    "Code", parent=styles["Code"], fontName="Courier", fontSize=7.2, leading=9.6,
    backColor=colors.HexColor("#F3F4F6"), borderPadding=6, leftIndent=2,
)


def code_block(rel: str) -> Preformatted:
    text = (BASE / rel).read_text(encoding="utf-8").rstrip()
    # Font Courier pada PDF tidak punya glyph emoji; tampilkan padanan teksnya di laporan.
    text = text.replace("\u2795 ", "+ ").replace(" \U0001F4D6", "")
    return Preformatted(text, code)


def screenshot(name: str, caption: str, width=170 * mm, quality=80):
    path = BASE / "screenshots" / name
    with PILImage.open(path) as im:
        im = im.convert("RGB")
        if im.width > 1100:
            im = im.resize((1100, round(im.height * 1100 / im.width)), PILImage.LANCZOS)
        buf = BytesIO()
        im.save(buf, format="JPEG", quality=quality, optimize=True)
        w, h = im.size
    buf.seek(0)
    height = width * h / w
    return [
        Image(buf, width=width, height=height),
        Paragraph(caption, small),
        Spacer(1, 8),
    ]


story = []
story.append(Paragraph("Python Flask dan SQLite &mdash; Aplikasi CRUD Daftar Buku", h1))
story.append(Paragraph("Tugas Praktikum Python Flask dan SQLite", small))
story.append(Spacer(1, 10))

story.append(Paragraph("Identitas Diri", h2))
story.append(Paragraph("<b>Nama</b>: COANNA NAUFAL RABBANI", body))
story.append(Paragraph("<b>NIM</b>: 20250140154", body))
story.append(
    Paragraph(
        "<b>Topik</b>: Aplikasi web CRUD Daftar Buku menggunakan framework Flask dan database SQLite",
        body,
    )
)
story.append(Paragraph(f"<b>Repository</b>: {REPO}", body))
story.append(Spacer(1, 8))

story.append(Paragraph("Deskripsi Aplikasi", h2))
story.append(
    Paragraph(
        "Aplikasi dibangun dengan Python Flask dan database lokal SQLite (<font face='Courier'>books.db</font>). "
        "Tabel <font face='Courier'>books</font> memiliki kolom <font face='Courier'>id</font> "
        "(INTEGER PRIMARY KEY AUTOINCREMENT), <font face='Courier'>judul</font> (VARCHAR(100) NOT NULL), "
        "dan <font face='Courier'>penulis</font> (VARCHAR(100) NOT NULL). Tabel dibuat otomatis oleh "
        "<font face='Courier'>init_db()</font> saat aplikasi pertama dijalankan.",
        body,
    )
)
story.append(
    Paragraph(
        "Service yang tersedia: menampilkan daftar buku (<font face='Courier'>GET /</font>), menambah buku "
        "(<font face='Courier'>GET/POST /add</font>), mengubah data buku (<font face='Courier'>GET/POST "
        "/edit/&lt;id&gt;</font>), dan menghapus buku (<font face='Courier'>GET /delete/&lt;id&gt;</font>). "
        "Aplikasi berjalan pada <font face='Courier'>http://127.0.0.1:6001</font> (localhost) dan "
        "<font face='Courier'>http://10.196.161.95:6001</font> (jaringan lokal) karena menggunakan "
        "<font face='Courier'>host='0.0.0.0'</font> dan <font face='Courier'>port=6001</font>.",
        body,
    )
)

for rel in ["app.py", "templates/index.html", "templates/add.html", "templates/edit.html", "static/style.css"]:
    story.append(
        KeepTogether(
            [Paragraph(f"Kode Lengkap &mdash; {rel}", h2), code_block(rel)]
        )
    )
    story.append(Spacer(1, 10))

story.append(PageBreak())
story.append(Paragraph("Screenshoot Full Hasil Eksekusi Project", h2))
story.append(
    Paragraph(
        "Aplikasi dijalankan dengan <font face='Courier'>python app.py</font> lalu dibuka di browser pada "
        "<font face='Courier'>http://127.0.0.1:6001/</font>. Pengujian CRUD dilakukan melalui aplikasi: "
        "menambah 3 buku, mengubah data buku kedua, dan menghapus buku pertama.",
        body,
    )
)
story.append(Spacer(1, 6))
story.extend(
    screenshot(
        "01_index.png",
        "Gambar 1. Halaman utama (Daftar Buku) menampilkan 3 data buku dari database SQLite dalam bentuk card.",
    )
)
story.extend(
    screenshot(
        "02_add.png",
        "Gambar 2. Halaman Tambah Buku (GET /add) — form input judul dan penulis untuk menambah data buku baru.",
    )
)
story.extend(
    screenshot(
        "03_edit.png",
        "Gambar 3. Halaman Edit Buku (GET /edit/2) — form terisi otomatis dengan data buku yang akan diubah.",
    )
)
story.extend(
    screenshot(
        "04_after_update_delete.png",
        "Gambar 4. Halaman utama setelah POST /edit/2 (\"Programming Basic\" menjadi \"Pemrograman Web Flask\" "
        "oleh Naufal) dan GET /delete/1 (buku \"Kotlin Programming\" terhapus), tersisa 2 buku.",
    )
)

story.append(Paragraph("Repository GitHub", h2))
story.append(Paragraph("Nama repository: <b>FlaskSQLite_154</b>", body))
story.append(Paragraph(f"URL: {REPO}", body))
story.append(
    Paragraph(
        "Struktur: <font face='Courier'>app.py</font>, "
        "<font face='Courier'>templates/index.html</font>, "
        "<font face='Courier'>templates/add.html</font>, "
        "<font face='Courier'>templates/edit.html</font>, "
        "<font face='Courier'>static/style.css</font>, "
        "<font face='Courier'>requirements.txt</font>, "
        "<font face='Courier'>README.md</font>, dan folder <font face='Courier'>screenshots/</font>.",
        body,
    )
)

doc = SimpleDocTemplate(
    str(OUT), pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
    title="FlaskSQLite_Naufal_154", author="COANNA NAUFAL RABBANI",
)
doc.build(story)
print(f"PDF dibuat: {OUT} ({OUT.stat().st_size} bytes)")
