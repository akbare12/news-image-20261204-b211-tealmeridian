import math
from PIL import Image, ImageDraw, ImageFont
W = H = 1024
TEAL = (10, 74, 78); DARK = (18, 34, 44); BG = (238, 244, 240)
PAPER = (255, 255, 252); MAROON = (146, 32, 44); GOLD = (216, 164, 65)
INK = (30, 34, 40); GREY = (100, 108, 112); GREEN = (22, 122, 96)
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = lambda s: ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", s)
SANS = lambda s: ImageFont.truetype(FD + "DejaVuSans.ttf", s)
BOLD = lambda s: ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", s)
COND = lambda s: ImageFont.truetype(
    "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf", s)
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
def wrap(text, font, width):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width: cur = trial
        else: out.append(cur); cur = word
    if cur: out.append(cur)
    return out
def pill(x, y, label):
    w = d.textlength(label, font=COND(10)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], 7,
                        fill=MAROON if label == "CLAIM" else GREEN)
    d.text((x + w / 2, y + 7), label, font=COND(10), fill="white", anchor="mm")
    return w
def scene(kind, x, y, w, h, base):
    layer = Image.new("RGB", (w, h), base); g = ImageDraw.Draw(layer)
    if kind == "city":
        g.ellipse([w - 58, 8, w - 24, 42], fill=(238, 230, 205))
        for i, bh in enumerate([.45, .75, .55, .85, .5, .65]):
            bx = 10 + i * (w - 20) // 6
            g.rectangle([bx, h - bh * h, bx + w // 9, h], fill=(34, 52, 72))
            for wy in range(int(h - bh * h) + 8, h - 8, 15):
                g.rectangle([bx + 6, wy, bx + 13, wy + 7], fill=(252, 216, 130))
        for i in range(6):
            cx = 22 + i * (w - 44) // 5
            g.rectangle([cx, h - 15, cx + 5, h - 2], fill=(246, 241, 226))
            g.ellipse([cx, h - 22, cx + 5, h - 14], fill=GOLD)
    elif kind == "mount":
        g.ellipse([16, 10, 54, 48], fill=(250, 206, 92))
        g.polygon([(0, h), (w * .4, h * .15), (w * .72, h)], fill=(44, 104, 78))
        g.polygon([(w * .45, h), (w * .78, h * .3), (w, h)], fill=(30, 82, 62))
        g.polygon([(w * .34, h * .3), (w * .4, h * .15), (w * .47, h * .32)], fill="white")
    elif kind == "bars":
        for i, v in enumerate([.8, .68, .74, .55, .6, .3]):
            bx = 18 + i * (w - 36) // 6
            g.rectangle([bx, h - 12 - v * (h - 24), bx + w // 10, h - 12],
                        fill=MAROON if i == 5 else (64, 116, 150))
        g.line([12, h - 12, w - 12, h - 12], fill=INK, width=3)
        g.line([26, 18, w - 34, h - 36], fill=MAROON, width=5)
    elif kind == "ship":
        g.rectangle([0, h - 24, w, h], fill=(26, 92, 128))
        for i in range(6):
            wx = 6 + i * w // 6
            g.arc([wx, h - 32, wx + 34, h - 10], 180, 360, fill=(195, 228, 242), width=3)
        g.polygon([(28, h - 26), (w - 30, h - 26), (w - 54, h - 46), (50, h - 46)],
                  fill=(54, 60, 72))
        g.rectangle([w // 2 - 7, 8, w // 2 + 7, h - 30], fill=(96, 102, 114))
        g.polygon([(w // 2 + 14, 6), (w // 2 + 52, 26), (w // 2 + 12, 30)], fill=MAROON)
        g.ellipse([w - 62, 6, w - 30, 38], fill=(242, 172, 82))
    elif kind == "chart":
        for i in range(4):
            gy = 10 + i * (h - 20) // 3
            g.line([10, gy, w - 10, gy], fill=(208, 212, 208))
        pts = [(16, 16), (w * .3, 28), (w * .5, 20), (w * .7, h - 30), (w - 18, h - 14)]
        g.line(pts, fill=MAROON, width=5)
        for px, py in pts: g.ellipse([px - 5, py - 5, px + 5, py + 5], fill=DARK)
    elif kind == "bank":
        g.polygon([(14, h // 3), (w // 2, 4), (w - 14, h // 3)], fill=TEAL)
        for i in range(5):
            cx = 24 + i * (w - 48) // 4
            g.rectangle([cx, h // 3 + 4, cx + 12, h - 10], fill=(242, 238, 226))
        g.rectangle([10, h - 8, w - 10, h - 3], fill=TEAL)
    elif kind == "sun":
        cx, cy = w // 2, h // 2 - 4
        g.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(246, 162, 42))
        for a in range(8):
            g.line([cx + 30 * math.cos(a * .785), cy + 30 * math.sin(a * .785),
                    cx + 42 * math.cos(a * .785), cy + 42 * math.sin(a * .785)],
                   fill=(246, 162, 42), width=4)
        g.rectangle([0, h - 12, w, h], fill=(216, 168, 100))
    elif kind == "volcano":
        g.polygon([(12, h), (w // 2 - 15, h * .4), (w // 2 + 15, h * .4), (w - 12, h)],
                  fill=(96, 72, 64))
        g.polygon([(w // 2 - 7, h * .4), (w // 2 + 7, h * .4), (w // 2 + 20, h - 14),
                   (w // 2 + 3, h - 14)], fill=(228, 94, 42))
        for i, r in enumerate([15, 23, 31]):
            cx = w // 2 + i * 13
            g.ellipse([cx - r, i * 3, cx + r, i * 3 + r], fill=(152, 154, 158))
    img.paste(layer, (x, y))
# left rail
d.rectangle([0, 0, 150, H], fill=(233, 221, 192))
d.rectangle([150, 0, 157, H], fill=GOLD)
rail = Image.new("RGBA", (760, 90), (0, 0, 0, 0)); rg = ImageDraw.Draw(rail)
rg.text((380, 45), "FRIDAY · WORLD NEWS IN ONE IMAGE", font=COND(34),
        fill=(10, 74, 78), anchor="mm")
img.paste(rail.rotate(90, expand=True), (28, 120), rail.rotate(90, expand=True))
d = ImageDraw.Draw(img)
d.text((75, 928), "4 DEC", font=SERIF(34), fill=TEAL, anchor="mm")
d.text((75, 962), "2026", font=SERIF(34), fill=MAROON, anchor="mm")
d.text((75, 990), "29 STORIES", font=COND(15), fill=TEAL, anchor="mm")
# header right of rail
d.text((176, 16), "4 December 2026", font=SERIF(46), fill=DARK)
d.text((1006, 24), "13 PICTURED\n6 CONTINENTS", font=COND(17), fill=TEAL,
       anchor="ra", spacing=3)
d.rectangle([157, 78, W, 106], fill=MAROON)
d.text((590, 92), "KYIV 13 · PAPUA 62 · INDIA 6.00% · JOBS -6,000 · KOSPI -5.01% · HORMUZ CLAIM",
       font=COND(16), fill="white", anchor="mm")
def hero(x, y, w, h, num, kind, kick, head, deck, why, src, status, chip, base, big=False):
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=PAPER, outline=(196, 208, 200))
    sh = 128 if big else 58
    scene(kind, x + 8, y + 8, w - 16, sh, base)
    d.ellipse([x + 14, y + 14, x + 46, y + 46], fill=MAROON)
    d.text((x + 30, y + 30), str(num), font=BOLD(17), fill="white", anchor="mm")
    cw = d.textlength(chip, font=COND(13)) + 14
    d.rounded_rectangle([x + w - 8 - cw, y + sh - 14, x + w - 8, y + sh + 8], 6, fill=DARK)
    d.text((x + w - 8 - cw / 2, y + sh - 3), chip, font=COND(13), fill="white", anchor="mm")
    ty = y + sh + 16
    d.text((x + 14, ty), kick, font=COND(13), fill=MAROON)
    d.multiline_text((x + 14, ty + 18), head, font=SERIF(23 if big else 20),
                     fill=DARK, spacing=3)
    yy = ty + (82 if big else 46)
    for line in wrap(deck, SANS(12), w - 28)[:(2 if big else 1)]:
        d.text((x + 14, yy), line, font=SANS(12), fill=INK); yy += 15
    d.text((x + 14, y + h - 34), why, font=BOLD(11), fill=TEAL)
    d.text((x + 14, y + h - 18), src, font=SANS(10), fill=GREY)
    pill(x + w - 14 - (d.textlength(status, font=COND(10)) + 12), y + h - 30, status)
hero(170, 116, 452, 302, 1, "city", "UKRAINE · WAR", "Kyiv mourns 13;\npower at 700 MW",
     "Mayor declared Friday a day of mourning; city at times had 700 MW of 1,600 MW needed.",
     "WHY: grief and grid strain, same day.", "Reuters · SRN", "CONFIRMED",
     "13 MOURNED", (196, 212, 230), big=True)
hero(634, 116, 376, 146, 2, "mount", "INDONESIA · PAPUA", "Papua toll 62, 11,111 displaced",
     "Police: 62 + 2 in Kendari, 69 hurt; unrest 1-2 Dec.",
     "WHY: displacement scale grows.", "Reuters · AP", "OFFICIAL", "62 DEAD", (188, 222, 198))
hero(634, 272, 376, 146, 3, "bank", "INDIA · RATES", "India raises rates to 6.00%",
     "RBI +50bp, MPC 5-1; October inflation 6.09%.",
     "WHY: tightening into hot inflation.", "RBI · Reuters", "OFFICIAL", "6.00%", (234, 224, 198))
# KPI strip
kpis = [("13", "KYIV MOURNED"), ("62", "PAPUA DEAD"), ("6.00%", "INDIA RBI"),
        ("-6,000", "US JOBS"), ("-5.01%", "KOSPI"), ("10 km", "SHIVELUCH")]
for i, (num, lab) in enumerate(kpis):
    x = 170 + i * 141
    d.rounded_rectangle([x, 428, x + 134, 472], 8, fill=DARK)
    d.text((x + 67, 431), num, font=SERIF(20), fill=GOLD, anchor="ma")
    d.text((x + 67, 464), lab, font=COND(11), fill="white", anchor="mm")
cards = [
 ("bars", "UNITED STATES · JOBS", "US payrolls fall\n6,000 in November", "Vs +90,000 forecast; jobless 4.0%.", "Reuters · BLS", "OFFICIAL", (228, 234, 242)),
 ("ship", "IRAN · HORMUZ", "Hormuz tanker hits\nclaimed, F-16 down", "IRGC claim unverified independently.", "AP · Arab News", "CLAIM", (192, 220, 234)),
 ("chart", "MARKETS · AI", "AI selloff: KOSPI\n-5.01%, Nvidia -7.8%", "Nasdaq -2.4%; OpenAI ~$50bn flat.", "WSJ · Reuters", "REPORTED", (242, 228, 222)),
 ("city", "RUSSIA · SAROV", "Sarov blast kills 5;\nradiation normal", "Thu-night blast disclosed Friday.", "Reuters · AP", "OFFICIAL", (216, 222, 234)),
 ("bank", "SOUTH KOREA · COURTS", "Yoon sentence cut\n30 to 23 years", "Seoul appeal, drone case.", "Reuters · Yonhap", "CONFIRMED", (228, 234, 216)),
 ("mount", "SOUTH AMERICA · TRADE", "Mercosur leaders\nmeet in Montevideo", "Milei-Lula trade tension.", "Reuters · CNA", "CONFIRMED", (200, 228, 210)),
 ("sun", "AUSTRALIA · HEAT", "Sydney hits\n41.7°C Friday", "Heat peak marked the day.", "Wire reports", "REPORTED", (252, 232, 198)),
 ("bank", "UNITED STATES · COURTS", "Bolton sentenced\nto 6 months", "Final sentence Friday.", "Reuters · AP", "CONFIRMED", (234, 228, 212)),
 ("volcano", "RUSSIA · VOLCANO", "Shiveluch plume\nrises 10 km", "Ash column reported Friday.", "Wire reports", "REPORTED", (232, 218, 208)),
 ("ship", "TUNISIA · MIGRANTS", "Tunisia migrant\ndeaths reach 23", "Friday toll reported.", "Wire reports", "REPORTED", (198, 226, 230)),
]
for i, (kind, kick, head, deck, src, status, base) in enumerate(cards):
    x = 170 + (i % 5) * 170; y = 482 + (i // 5) * 132
    d.rounded_rectangle([x, y, x + 162, y + 124], 8, fill=PAPER, outline=(196, 208, 200))
    scene(kind, x + 6, y + 6, 150, 38, base)
    d.ellipse([x + 10, y + 10, x + 34, y + 34], fill=MAROON)
    d.text((x + 22, y + 22), str(i + 4), font=BOLD(13), fill="white", anchor="mm")
    d.text((x + 9, y + 48), kick, font=COND(9), fill=MAROON)
    d.multiline_text((x + 9, y + 60), head, font=BOLD(13), fill=DARK, spacing=2)
    yy = y + 94
    for line in wrap(deck, SANS(9), 144)[:2]:
        d.text((x + 9, yy), line, font=SANS(9), fill=INK); yy += 11
    d.text((x + 9, y + 114), src, font=SANS(8), fill=GREY)
    pill(x + 162 - 7 - (d.textlength(status, font=COND(9)) + 12), y + 108, status)
also = [
 "OECD lifts 2026 world growth to 3.2%", "EU duties on China tyres 23.9-24.0%",
 "Abby Choi ex-husband jailed for life", "Ethiopia constitution effective 8 Dec",
 "Paris shadow-fleet talks, ~40 nations", "Estonia warns it could close Baltic",
 "Trump: Putin not expected at G20", "Japan weighs ¥70tn defence budget",
 "France backs Tesla assisted driving", "EU banks plan €500m defence fund",
 "Tesla ships China driving upgrade", "Kioxia plans US listing, buyback",
 "Sensex +0.52% to 83,796.94", "Brent ~$93, gold ~$3,735 snapshot",
 "Verstappen fastest FP1, 1:26.381", "Chess match drawn 5½-3½ Friday",
]
d.rounded_rectangle([170, 756, 632, 950], 10, fill=PAPER, outline=(196, 208, 200))
d.text((186, 766), "ALSO ON FRIDAY · 14-29", font=COND(16), fill=TEAL)
for i, item in enumerate(also):
    col, row = divmod(i, 8)
    x = 186 + col * 228; y = 794 + row * 19
    d.text((x, y), str(i + 14), font=BOLD(11), fill=MAROON)
    d.text((x + 26, y), item, font=SANS(10), fill=INK)
# map dark panel
d.rounded_rectangle([644, 756, 1010, 950], 10, fill=DARK)
d.text((660, 766), "WHERE IT HAPPENED", font=COND(15), fill=GOLD)
land = (86, 140, 110)
for poly in [[(664, 822), (712, 802), (744, 818), (736, 850), (698, 862), (670, 848)],
             [(712, 870), (738, 876), (732, 922), (708, 934), (702, 894)],
             [(788, 812), (824, 802), (840, 824), (818, 838), (790, 832)],
             [(796, 844), (836, 840), (844, 888), (818, 920), (798, 884)],
             [(844, 806), (940, 798), (980, 828), (944, 872), (870, 868), (846, 838)],
             [(918, 890), (966, 884), (982, 914), (936, 928), (918, 910)]]:
    d.polygon(poly, fill=land)
pins = [(838, 824), (958, 882), (892, 862), (700, 834), (852, 850), (936, 840),
        (896, 812), (942, 850), (726, 902), (952, 908), (688, 848), (920, 808), (814, 854)]
for i, (px, py) in enumerate(pins):
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=MAROON if i < 3 else GOLD,
              outline="white", width=2)
    d.text((px, py), str(i + 1), font=BOLD(10), fill="white", anchor="mm")
d.text((660, 930), "Pins match card numbers 1-13", font=SANS(10), fill=(210, 218, 220))
d.rectangle([157, 960, W, H], fill=(24, 28, 36))
d.text((172, 968), "DATE CHECK: 3 Dec leads left out — Huang Senate, Kim train, González Caracas, Nepal 3,915.",
       font=BOLD(12), fill=(255, 226, 164))
d.text((172, 988), "OFFICIAL authority · CONFIRMED verified · REPORTED media · CLAIM unverified. Illustrations, not photos.",
       font=SANS(11), fill=(232, 234, 238))
img.save("entry.png", optimize=True)
print("saved entry.png")
