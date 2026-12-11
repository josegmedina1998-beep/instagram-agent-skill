"""Historia combinada: "Así nos levantamos hoy" + "Anoche / Hoy"."""
import sys
sys.argv = [sys.argv[0], sys.argv[1], "."]
exec(open("estaticas.py").read().split("for i, fn in enumerate")[0])

def combinada():
    b = background((60, 700, 1020, 1700), seed=9); d = ImageDraw.Draw(b)
    ctext(d, 95, "ASÍ NOS", font(104, "Black"), WHITE)
    ctext(d, 205, "LEVANTAMOS HOY", font(96, "Black"), MAIN)
    fire(b, W / 2, 370, 84)

    # ANOCHE
    d.rounded_rectangle((90, 440, 330, 505), 32, fill=CARD)
    ctext(d, 451, "ANOCHE", font(38, "Black"), GREY, x=210)
    d.text((355, 440), "activamos 2 operaciones", font=font(50, "Black"), fill=WHITE)
    place(b, shot(SHOTS["chart"], 820, border=ACC, angle=-2), W / 2, 735)

    # flecha
    d = ImageDraw.Draw(b)
    d.line((W / 2, 935, W / 2, 990), fill=ACC, width=8)
    d.polygon([(W / 2 - 28, 982), (W / 2 + 28, 982), (W / 2, 1018)], fill=ACC)

    # HOY
    d.rounded_rectangle((90, 1040, 250, 1105), 32, fill=MAIN)
    ctext(d, 1051, "HOY", font(38, "Black"), (30, 12, 5), x=170)
    d.text((275, 1040), "cerradas en ganancia", font=font(50, "Black"), fill=WHITE)
    fire(b, 275 + d.textlength("cerradas en ganancia", font=font(50, "Black")) + 45, 1068, 60)

    place(b, shot(SHOTS["oro"], 430, angle=4), 280, 1395)
    place(b, shot(SHOTS["cad"], 430, angle=-4), 800, 1405)
    place(b, shot(SHOTS["enzo"], 600, border=ACC, angle=2), 560, 1710)
    place(b, sticker("+US$200", 50, angle=-8), 215, 1210)
    place(b, sticker("+US$224", 50, angle=7), 870, 1220)
    place(b, sticker("+US$75", 50, angle=-5), 190, 1615)
    return b

combinada().convert("RGB").save("historia-combinada.png")
