"""Cuatro historias estáticas (1080x1920) con la paleta Fuego y las capturas reales."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H = 1080, 1920
BG, MAIN, ACC = (26, 10, 5), (255, 107, 53), (255, 210, 63)
CARD, GLOW, GREY, WHITE = (46, 20, 10), (180, 50, 30), (210, 168, 150), (255, 255, 255)
GREEN = (60, 220, 130)
FD = "/usr/share/fonts/opentype/inter/"
def font(s, w="Bold"): return ImageFont.truetype(f"{FD}InterDisplay-{w}.otf", s)

U = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
HANDLE = "@tuusuario"
CTA = "Escribime INFO por DM"
DISCLAIMER = ["Operaciones reales cerradas el 11/12/2026.",
              "Operar tiene riesgo. Resultados pasados no garantizan ganancias futuras."]

def load(f, box):
    return Image.open(f"{U}/{f}").convert("RGB").crop(box)
SHOTS = {
    "oro": load("2cb1f253-image.jpg", (112, 300, 602, 730)),
    "cad": load("2cb1f253-image.jpg", (112, 958, 602, 1390)),
    "enzo": load("bba031f1-image.jpg", (80, 800, 632, 1075)),
    "chart": load("c9c578ee-image.jpg", (95, 152, 632, 392)),
}

def background(glow_box=(90, 380, 990, 1280), seed=3):
    im = Image.new("RGB", (W, H), BG)
    g = Image.new("RGB", (W, H), BG)
    ImageDraw.Draw(g).ellipse(glow_box, fill=GLOW)
    im = Image.blend(im, g.filter(ImageFilter.GaussianBlur(200)), 0.75).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rnd = random.Random(seed)
    for _ in range(80):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 7)
        a = int(255 * (1 - y / H) * 0.5 + 40)
        d.ellipse((x - r, y - r, x + r, y + r), fill=rnd.choice([MAIN, ACC]) + (a,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))
    return im

def ctext(d, y, t, f, col, x=W / 2):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=col)

def shot(im, width, border=MAIN, radius=26, angle=0):
    s = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    bw = 6
    card = Image.new("RGBA", (s.width + 2 * bw, s.height + 2 * bw), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius + bw, fill=border + (255,))
    m = Image.new("L", s.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s.width - 1, s.height - 1), radius, fill=255)
    card.paste(s, (bw, bw), m)
    pad = 60
    out = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((pad + 10, pad + 22, pad + card.width + 10, pad + card.height + 22), radius, fill=(0, 0, 0, 170))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    out.alpha_composite(card, (pad, pad))
    return out.rotate(angle, resample=Image.BICUBIC, expand=True) if angle else out

def place(base, im, cx, cy):
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def sticker(text, size=52, fill=ACC, col=(30, 12, 5), angle=0):
    f = font(size, "Black")
    w = int(ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(text, font=f))
    im = Image.new("RGBA", (w + 70, size + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.height // 2, fill=fill + (255,))
    d.text((35, 18), text, font=f, fill=col)
    return im.rotate(angle, resample=Image.BICUBIC, expand=True) if angle else im

def cta(base, y):
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((190, y, 890, y + 120), 60, fill=ACC)
    ctext(d, y + 30, CTA, font(50), (30, 12, 5))
    ctext(d, y + 145, HANDLE, font(42), WHITE)

def disclaimer(base, y=1840):
    d = ImageDraw.Draw(base)
    for i, l in enumerate(DISCLAIMER):
        ctext(d, y + i * 30, l, font(24, "Medium"), (170, 130, 115))

def fire(base, cx, cy, size):
    e = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), "\U0001F525", font=e, embedded_color=True)
    im = im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)
    place(base, im, cx, cy)

# 1. Total grande + capturas
def op1():
    b = background((90, 200, 990, 1000)); d = ImageDraw.Draw(b)
    ctext(d, 150, "HOY EN EL EQUIPO", font(54, "Black"), ACC)
    ctext(d, 222, "jueves 11 de diciembre", font(42), GREY)
    ctext(d, 330, "+US$500", font(200, "Black"), MAIN)
    ctext(d, 575, "generados entre los compañeros", font(48), WHITE)
    fire(b, W / 2, 690, 80)
    place(b, shot(SHOTS["oro"], 430, angle=3), 285, 1000)
    place(b, shot(SHOTS["cad"], 430, angle=-3), 795, 1000)
    place(b, sticker("+US$200", 44, angle=6), 250, 790)
    place(b, sticker("+US$224", 44, angle=-5), 830, 790)
    place(b, shot(SHOTS["enzo"], 700), W / 2, 1390)
    place(b, sticker("+US$75 cuenta fondeo", 38, angle=-3), 720, 1255)
    cta(b, 1590)
    disclaimer(b)
    return b

# 2. Collage desordenado
def op2():
    b = background((60, 500, 1020, 1500), seed=9); d = ImageDraw.Draw(b)
    ctext(d, 140, "ASÍ NOS", font(120, "Black"), WHITE)
    ctext(d, 270, "LEVANTAMOS HOY", font(104, "Black"), MAIN)
    fire(b, W / 2, 445, 100)
    place(b, shot(SHOTS["chart"], 760, border=ACC, angle=-3), W / 2, 680)
    place(b, shot(SHOTS["oro"], 440, angle=5), 275, 1110)
    place(b, shot(SHOTS["cad"], 440, angle=-5), 805, 1130)
    place(b, shot(SHOTS["enzo"], 640, border=ACC, angle=2), 560, 1470)
    place(b, sticker("+US$200", 54, angle=-8), 230, 900)
    place(b, sticker("+US$224", 54, angle=7), 860, 930)
    place(b, sticker("+US$75", 54, angle=-5), 200, 1340)
    d.rounded_rectangle((190, 1660, 890, 1780), 60, fill=ACC)
    ctext(d, 1690, CTA, font(50), (30, 12, 5))
    disclaimer(b, 1820)
    return b

# 3. Anoche / hoy
def op3():
    b = background((90, 700, 990, 1600), seed=5); d = ImageDraw.Draw(b)
    d.rounded_rectangle((90, 130, 420, 200), 35, fill=CARD)
    ctext(d, 143, "ANOCHE", font(40, "Black"), GREY, x=255)
    d.text((90, 225), "Activamos 2", font=font(84, "Black"), fill=WHITE)
    d.text((90, 320), "operaciones", font=font(84, "Black"), fill=WHITE)
    place(b, shot(SHOTS["chart"], 800, border=(120, 70, 50)), W / 2, 640)
    # flecha
    d.line((W / 2, 815, W / 2, 870), fill=ACC, width=8)
    d.polygon([(W / 2 - 30, 860), (W / 2 + 30, 860), (W / 2, 900)], fill=ACC)
    d.rounded_rectangle((90, 920, 360, 990), 35, fill=MAIN)
    ctext(d, 933, "HOY", font(40, "Black"), (30, 12, 5), x=225)
    d.text((90, 1010), "Cerradas en", font=font(84, "Black"), fill=WHITE)
    d.text((90, 1105), "ganancia", font=font(84, "Black"), fill=MAIN)
    fire(b, 520, 1155, 80)
    place(b, shot(SHOTS["oro"], 430), 300, 1450)
    place(b, shot(SHOTS["cad"], 430), 780, 1450)
    ctext(d, 1650, "+US$424 en dos operaciones", font(50, "Black"), ACC)
    ctext(d, 1725, HANDLE + "  ·  " + CTA, font(36), WHITE)
    disclaimer(b, 1810)
    return b

# 4. Ticket limpio con detalle de operaciones
def op4():
    b = background((90, 250, 990, 1150), seed=11); d = ImageDraw.Draw(b)
    ctext(d, 150, "RESULTADOS REALES", font(56, "Black"), ACC)
    ctext(d, 225, "DEL EQUIPO · 11 DE DICIEMBRE", font(42), GREY)
    ctext(d, 350, "+US$500,39", font(150, "Black"), MAIN)
    rows = [("XAUUSD", "Oro · Compra", "+US$200,04"),
            ("USDCAD", "Dólar/CAD · Venta", "+US$224,57"),
            ("FONDEO", "Cuenta de Enzo", "+US$75,78")]
    y = 610
    for sym, desc, val in rows:
        d.rounded_rectangle((110, y, 970, y + 150), 34, fill=CARD)
        d.text((160, y + 28), sym, font=font(50, "Black"), fill=WHITE)
        d.text((160, y + 92), desc, font=font(34), fill=GREY)
        w = d.textlength(val, font=font(54, "Black"))
        d.text((920 - w, y + 45), val, font=font(54, "Black"), fill=GREEN)
        y += 175
    ctext(d, y + 10, "Capturas de las cuentas", font(36), GREY)
    place(b, shot(SHOTS["oro"], 280, radius=18, angle=-4), 200, y + 270)
    place(b, shot(SHOTS["cad"], 280, radius=18), W / 2, y + 260)
    place(b, shot(SHOTS["enzo"], 300, radius=18, angle=4), 880, y + 260)
    cta(b, 1620)
    disclaimer(b)
    return b

for i, fn in enumerate([op1, op2, op3, op4], 1):
    fn().convert("RGB").save(f"{OUT}/opcion-{i}.png")

ims = [Image.open(f"{OUT}/opcion-{i}.png").resize((360, 640), Image.LANCZOS) for i in range(1, 5)]
grid = Image.new("RGB", (4 * 360 + 5 * 30, 640 + 120), (235, 235, 235)); gd = ImageDraw.Draw(grid)
for i, im in enumerate(ims):
    x = 30 + i * 390
    gd.text((x, 30), f"Opción {i + 1}", font=font(44), fill=(20, 20, 20))
    grid.paste(im, (x, 100))
grid.save(f"{OUT}/opciones-estaticas.png")
