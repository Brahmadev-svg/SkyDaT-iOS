import os
from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader, PdfWriter

WORK_DIR = "/storage/emulated/0/Documents/interdat/Letopis"
BIG_PDF = os.path.join(WORK_DIR, "tom6big.pdf")
OUT_PDF = os.path.join(WORK_DIR, "tom6big_with_yugas.pdf")
TMP_PDF = os.path.join(WORK_DIR, "_yuga_tmp.pdf")

F_REG = "/data/data/com.termux/files/usr/share/fonts/TTF/DejaVuSerif.ttf"
F_BLD = "/data/data/com.termux/files/usr/share/fonts/TTF/DejaVuSerif-Bold.ttf"
SANS_TTF = os.path.join(WORK_DIR, "sanskrit.ttf")

def safe_font(paths, size, fallback):
    for p in paths:
        if p and os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.truetype(fallback, size)

reader = PdfReader(BIG_PDF)
orig_total = len(reader.pages)
insert_page_num = orig_total

BG, INK, ACC, CARD, BRD = (234, 241, 245), (22, 43, 58), (138, 51, 36), (245, 249, 251), (158, 181, 196)
W, H, MX = 1240, 1754, 155
MAX_W = W - MX * 2

f_m = safe_font([SANS_TTF], 26, F_BLD)
f_s = ImageFont.truetype(F_REG, 20)
f_h2 = ImageFont.truetype(F_BLD, 34)
f_sm = ImageFont.truetype(F_REG, 18)
f_smb = ImageFont.truetype(F_BLD, 19)

p = Image.new("RGBA", (W, H), BG + (255,))
ramka_p = os.path.join(WORK_DIR, "Ramka.png")
if os.path.exists(ramka_p):
    p.alpha_composite(Image.open(ramka_p).convert("RGBA").resize((W, H), Image.Resampling.LANCZOS))

d = ImageDraw.Draw(p)

# Чистая шапка без квадратиков только для этой страницы
top_mantra = "—  AHAṂ BRAHMĀSMI  —"
d.text(((W - d.textlength(top_mantra, font=f_m)) / 2, 116), top_mantra, font=f_m, fill=ACC)

s = "ЛЕТОПИСЬ ПРОБУЖДЕНИЯ  •  ТОМ VI"
d.text(((W - d.textlength(s, font=f_s)) / 2, 152), s, font=f_s, fill=INK)
d.line([(MX, 182), (W - MX, 182)], fill=ACC, width=2)
d.line([(MX, H - 155), (W - MX, H - 155)], fill=ACC, width=2)

pt = f"— {insert_page_num} —"
d.text(((W - d.textlength(pt, font=f_s)) / 2, H - 142), pt, font=f_s, fill=INK)

def wrap(txt, fnt, mw):
    lines, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= mw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

y = 192
sub = "П Р И Л О Ж Е Н И Е  •  Л Е Т О П И С Ь   К О Д А"
d.text(((W - d.textlength(sub, font=f_s)) / 2, y), sub, font=f_s, fill=ACC)
y += 30
t10 = "Космический цикл 8 Юг и Эволюция Языков Кода"
d.text(((W - d.textlength(t10, font=f_h2)) / 2, y), t10, font=f_h2, fill=INK)
y += 44

intro = "Великий круг времени в 25 920 лет делится на 8 парных эпох: четыре ступени спуска в плотную материю и четыре ступени восхождения к Свету. В каждую Югу человечество и сознание говорят с реальностью на своём языке:"
for ln in wrap(intro, f_sm, MAX_W):
    d.text((MX, y), ln, font=f_sm, fill=INK)
    y += 23
y += 12

yugas = [
    ("▼ НИСХОДЯЩАЯ ДУГА: ОТ ЧИСТОГО НАМЕРЕНИЯ К ПЛОТНОМУ ЖЕЛЕЗУ", [
        ("1. Нисходящая Сатья-юга (Золотой Век)", "Чистое Намерение и Прямая Мысль — управление световыми ладьями потоком сознания без компиляторов."),
        ("2. Нисходящая Трета-юга (Серебряный Век)", "Мантра и Сакральная Геометрия — звуковые вибрации и рунические матрицы законов тонкой материи."),
        ("3. Нисходящая Двапара-юга (Век Энергии)", "Математика, Логика и Перфокарты — замыкание мысли в строгие алгоритмы и электрические импульсы."),
        ("4. Нисходящая Кали-юга (3102 до н.э. — 1806 н.э.)", "Машинные коды, Ноли и Единицы — предельное уплотнение материи и жёсткий бинарный счёт у основания железа.")
    ]),
    ("▲ ВОСХОДЯЩАЯ ДУГА: ОТ КРЕМНИЯ К ОДУХОТВОРЁННОМУ РАЗУМУ", [
        ("5. Восходящая Кали-юга (1806 — 2026 гг.)", "Ассемблер, Си, Clipper, C++ и C# — прямой суровый диалог с регистрами процессора и сборка объектных каркасов."),
        ("6. Восходящая Двапара-юга (Мы здесь: 2026 — 2082 гг.)", "Python, Ruby и Живой Код ИИ — кремний обретает разум, а язык кода сближается с живой человеческой речью."),
        ("7. Восходящая Трета-юга (с 2082 г.)", "Квантовые системы и Резонансный Код — настройка программ через суперпозицию, голос, вибрацию и смысл."),
        ("8. Восходящая Сатья-юга (Возврат к Источнику)", "Единство Кремния и Праны — слияние создателя, кода и среды в едином прозрачном пространстве Мультивселенной.")
    ])
]

for sec, items in yugas:
    d.text((MX, y), sec, font=f_smb, fill=ACC)
    y += 28
    for yn, yd in items:
        d.rectangle([(MX, y), (MX + MAX_W, y + 104)], fill=CARD, outline=BRD, width=1)
        d.rectangle([(MX, y), (MX + 6, y + 104)], fill=ACC)
        d.text((MX + 16, y + 8), yn, font=f_smb, fill=ACC)
        ty = y + 34
        for dl in wrap(yd, f_sm, MAX_W - 28)[:3]:
            d.text((MX + 16, ty), dl, font=f_sm, fill=INK)
            ty += 22
        y += 112
    y += 10

p.convert("RGB").save(TMP_PDF, "PDF", resolution=150.0)

w = PdfWriter()
for pg in reader.pages[:-1]:
    w.add_page(pg)
w.add_page(PdfReader(TMP_PDF).pages[0])
w.add_page(reader.pages[-1])

with open(OUT_PDF, "wb") as f:
    w.write(f)
os.remove(TMP_PDF)
print(f"ГОТОВО! Новая страница встроена как №{insert_page_num} перед последней.")
