"""Generate the project cover (1200x630 PNG) for the Pong repo."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630

# Background: vertical night gradient
base = Image.new("RGB", (W, H))
px = base.load()
for y in range(H):
    t = y / (H - 1)
    r = int(7 + (14 - 7) * t)
    g = int(11 + (24 - 11) * t)
    b = int(20 + (52 - 20) * t)
    for x in range(W):
        px[x, y] = (r, g, b)
img = base.convert("RGBA")

# Soft radial glows
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse((260, 40, 940, 560), fill=(77, 208, 225, 45))
gd.ellipse((780, 260, 1300, 760), fill=(255, 138, 101, 35))
glow = glow.filter(ImageFilter.GaussianBlur(130))
img = Image.alpha_composite(img, glow)

# Faint grid
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gr = ImageDraw.Draw(grid)
for x in range(0, W, 60):
    gr.line((x, 0, x, H), fill=(255, 255, 255, 6), width=1)
for y in range(0, H, 60):
    gr.line((0, y, W, y), fill=(255, 255, 255, 6), width=1)
img = Image.alpha_composite(img, grid)

# Court
court = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(court)
cd.rounded_rectangle((620, 148, 1140, 482), radius=28, fill=(10, 17, 32, 255),
                     outline=(34, 58, 100, 255), width=3)
for y in range(178, 452, 30):
    cd.rectangle((597, y, 603, y + 16), fill=(28, 46, 76, 255))
img = Image.alpha_composite(img, court)

# Paddle glow
pglow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
pg = ImageDraw.Draw(pglow)
pg.rounded_rectangle((646, 232, 678, 400), radius=16, fill=(77, 208, 225, 200))
pg.rounded_rectangle((1082, 232, 1114, 400), radius=16, fill=(255, 138, 101, 200))
pglow = pglow.filter(ImageFilter.GaussianBlur(20))
img = Image.alpha_composite(img, pglow)

# Paddles + ball
d = ImageDraw.Draw(img)
d.rounded_rectangle((656, 240, 668, 392), radius=6, fill=(140, 242, 252, 255))
d.rounded_rectangle((1092, 240, 1104, 392), radius=6, fill=(255, 176, 148, 255))
d.ellipse((870, 294, 900, 324), fill=(255, 255, 255, 255))
ballglow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(ballglow).ellipse((850, 272, 922, 346), fill=(255, 255, 255, 120))
ballglow = ballglow.filter(ImageFilter.GaussianBlur(16))
img = Image.alpha_composite(img, ballglow)
d = ImageDraw.Draw(img)
d.ellipse((874, 298, 896, 320), fill=(255, 255, 255, 255))

# Fonts
title_font = ImageFont.truetype("/c/Windows/Fonts/segoeuib.ttf", 112)
ar_font = ImageFont.truetype("/c/Windows/Fonts/segoeui.ttf", 42)
badge_font = ImageFont.truetype("/c/Windows/Fonts/segoeui.ttf", 23)
micro_font = ImageFont.truetype("/c/Windows/Fonts/segoeui.ttf", 19)
name_font = ImageFont.truetype("/c/Windows/Fonts/segoeuib.ttf", 44)

# Text glow layer
tg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
td = ImageDraw.Draw(tg)
td.text((94, 62), "PONG", font=title_font, fill=(120, 242, 252, 255))
td.text((100, 190), "بينغ بونغ", font=ar_font, fill=(160, 180, 210, 255))
td.text((98, 500), "Created by", font=micro_font, fill=(120, 140, 170, 255))
td.text((94, 528), "Mohamed Khamis", font=name_font, fill=(230, 240, 255, 255))
td.text((1140, 586), "Python  •  PyWebView  •  Windows 11", font=micro_font,
        fill=(120, 140, 170, 255), anchor="ra")
tg = tg.filter(ImageFilter.GaussianBlur(10))
img = Image.alpha_composite(img, tg)

# Crisp texts
d = ImageDraw.Draw(img)
d.text((94, 62), "PONG", font=title_font, fill=(140, 244, 255, 255))
d.text((100, 190), "بينغ بونغ", font=ar_font, fill=(175, 195, 225, 255))

# Badge
d.rounded_rectangle((96, 252, 424, 300), radius=24, fill=(14, 27, 50, 235),
                    outline=(77, 208, 225, 140), width=2)
d.text((118, 260), "لعبة مكتبية  •  EXE", font=badge_font, fill=(159, 232, 242, 255))

d.text((98, 500), "Created by", font=micro_font, fill=(130, 150, 180, 255))
d.text((94, 528), "Mohamed Khamis", font=name_font, fill=(240, 246, 255, 255))
d.text((1140, 586), "Python  •  PyWebView  •  Windows 11", font=micro_font,
       fill=(120, 140, 170, 255), anchor="ra")

# Vignette
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
for i in range(60):
    a = int(120 * (1 - i / 60) ** 2)
    vd.rectangle((i, i, W - 1 - i, H - 1 - i), outline=(0, 0, 0, a), width=1)
img = Image.alpha_composite(img, vig)

import os
os.makedirs("docs", exist_ok=True)
img.convert("RGB").save("docs/cover.png", "PNG")
print("saved docs/cover.png", img.size)
