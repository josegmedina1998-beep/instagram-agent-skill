"""Historia animada de ganancias, paleta "Fuego".

Uso: python3 animar.py datos.json salida.mp4
"""
import json, math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"

BG = (26, 10, 5)
MAIN = (255, 107, 53)
ACC = (255, 210, 63)
CARD = (46, 20, 10)
GLOW = (180, 50, 30)
GREY = (210, 168, 150)
WHITE = (255, 255, 255)

_fonts = {}
def font(size):
    if size not in _fonts:
        _fonts[size] = ImageFont.truetype(FONT, size)
    return _fonts[size]

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease_out(t):
    return 1 - (1 - t) ** 3

def back_out(t, s=1.9):
    t -= 1
    return t * t * ((s + 1) * t + s) + 1

def prog(t, start, dur):
    return clamp((t - start) / dur)

def money(n, moneda):
    return f"{moneda}{int(round(n)):,}".replace(",", ".")

def glow_layer():
    g = Image.new("RGB", (W, H), BG)
    ImageDraw.Draw(g).ellipse((90, 480, 990, 1380), fill=GLOW)
    return g.filter(ImageFilter.GaussianBlur(190))

def text_img(text, size, color):
    f = font(size)
    l, t, r, b = f.getbbox(text)
    im = Image.new("RGBA", (r - l + 20, b - t + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - l, 10 - t), text, font=f, fill=color)
    return im

def paste_center(base, im, cx, cy, scale=1.0, alpha=1.0):
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

class Embers:
    def __init__(self, n=70, seed=7):
        rnd = random.Random(seed)
        self.p = [dict(x=rnd.uniform(0, W), y0=rnd.uniform(0, H + 400),
                       v=rnd.uniform(90, 260), r=rnd.uniform(3, 9),
                       sway=rnd.uniform(15, 50), ph=rnd.uniform(0, 6.28),
                       c=rnd.choice([MAIN, ACC, (255, 150, 60)])) for _ in range(n)]

    def draw(self, d, t):
        for p in self.p:
            y = (p["y0"] - p["v"] * t) % (H + 400) - 200
            x = p["x"] + math.sin(t * 1.5 + p["ph"]) * p["sway"]
            life = clamp(y / H)  # se apagan al subir
            a = int(230 * life * (0.6 + 0.4 * math.sin(t * 6 + p["ph"])))
            r = p["r"] * (0.5 + 0.5 * life)
            d.ellipse((x - r, y - r, x + r, y + r), fill=p["c"] + (max(a, 0),))

def render(data, out):
    moneda = data.get("moneda", "$")
    total = data["total"]
    items = data["items"][:4]
    dur = data.get("duracion", 8.0)
    glow = glow_layer()
    base = Image.new("RGB", (W, H), BG)
    embers = Embers()

    title = text_img(data.get("titulo", "RESULTADOS REALES"), 50, ACC)
    sub = text_img(data.get("subtitulo", "DEL EQUIPO"), 46, GREY)
    caption = text_img(data.get("bajada", "generados entre todos"), 58, WHITE)
    cta_text = data.get("cta", "Escribime INFO por DM")
    handle = data.get("usuario")

    card_y0 = 1120
    step = 150 if len(items) <= 3 else 125
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                           "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
                           "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    frames = int(dur * FPS)
    for i in range(frames):
        t = i / FPS
        # fondo con brillo que late; se enciende fuerte cuando el contador termina
        flare = math.exp(-((t - 2.6) ** 2) / 0.08) * 0.35
        pulse = 0.5 + 0.12 * math.sin(t * 3.2) + flare * prog(t, 0.3, 1)
        fr = Image.blend(base, glow, clamp(pulse * prog(t, 0, 0.8))).convert("RGBA")
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        embers.draw(ImageDraw.Draw(layer), t)
        fr.alpha_composite(layer)
        d = ImageDraw.Draw(fr)

        # títulos bajan
        p = ease_out(prog(t, 0.1, 0.6))
        paste_center(fr, title, W / 2, 275 - 40 * (1 - p), alpha=p)
        p2 = ease_out(prog(t, 0.3, 0.6))
        paste_center(fr, sub, W / 2, 345 - 40 * (1 - p2), alpha=p2)

        # contador
        pc = prog(t, 0.6, 2.0)
        val = total * ease_out(pc)
        pop = 1.0
        if t > 2.6:
            pop = 1 + 0.14 * math.sin(math.pi * prog(t, 2.6, 0.35))
        num_size = 210 if len(money(total, moneda)) <= 7 else 170
        num = text_img(money(val, moneda), num_size, MAIN)
        paste_center(fr, num, W / 2, 800, scale=pop * (0.85 + 0.15 * ease_out(prog(t, 0.6, 0.4))),
                     alpha=prog(t, 0.6, 0.25))
        pcap = ease_out(prog(t, 2.5, 0.5))
        paste_center(fr, caption, W / 2, 990 + 30 * (1 - pcap), alpha=pcap)

        # tarjetas entran desde la derecha
        for k, it in enumerate(items):
            pk = prog(t, 2.9 + k * 0.25, 0.55)
            if pk <= 0:
                continue
            off = (1 - back_out(pk, 1.2)) * 900
            y = card_y0 + k * step
            card = Image.new("RGBA", (800, 120), (0, 0, 0, 0))
            cd = ImageDraw.Draw(card)
            cd.rounded_rectangle((0, 0, 799, 119), 30, fill=CARD + (255,))
            cd.text((50, 35), it["nombre"], font=font(44), fill=GREY)
            v = "+" + money(it["monto"], moneda)
            w = cd.textlength(v, font=font(52))
            cd.text((750 - w, 30), v, font=font(52), fill=MAIN)
            fr.alpha_composite(card, (int(140 + off), y))

        # botón CTA con rebote y luego latido
        cta_y = card_y0 + len(items) * step + 70
        pb = prog(t, 4.3, 0.5)
        if pb > 0:
            s = back_out(pb) * (1 + 0.04 * math.sin((t - 4.8) * 6) * (t > 4.8))
            btn = Image.new("RGBA", (700, 120), (0, 0, 0, 0))
            bd = ImageDraw.Draw(btn)
            bd.rounded_rectangle((0, 0, 699, 119), 60, fill=ACC + (255,))
            w = bd.textlength(cta_text, font=font(50))
            bd.text(((700 - w) / 2, 30), cta_text, font=font(50), fill=(30, 12, 5))
            paste_center(fr, btn, W / 2, cta_y + 60, scale=s)
            if handle:
                ph = prog(t, 4.8, 0.5)
                paste_center(fr, text_img(handle, 44, WHITE), W / 2, cta_y + 190, alpha=ph)

        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()

if __name__ == "__main__":
    with open(sys.argv[1]) as fh:
        render(json.load(fh), sys.argv[2])
