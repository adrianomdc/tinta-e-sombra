"""Foto de perfil (800x800) e capa do canal (2560x1440) no estilo dos episódios."""
import math
from PIL import Image, ImageDraw, ImageFont
import causo as C

def raios(d, w, h, cx, cy, cores=((255, 200, 40), (255, 140, 40)), n=24):
    d.rectangle([0, 0, w, h], fill=cores[0])
    for k in range(0, n, 2):
        a0, a1 = math.radians(k * 360 / n), math.radians((k + 1) * 360 / n)
        R = 3 * max(w, h)
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=cores[1])

def personagem(nome, braco='alto', boca=0.0, olho='normal'):
    """Recorta o personagem de um quadro 1080x1920 com fundo transparente."""
    t = C.Tela(Image.new('RGB', (C.W * C.SS, C.H * C.SS), (0, 255, 0)))
    C.pessoa(t, 540, 1300, nome, 40, boca, olho=olho, braco=braco)
    im = t.final().convert('RGBA'); px = im.load()
    a = Image.new('L', im.size, 0); ap = a.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, _ = px[x, y]
            if not (g > 200 and r < 80 and b < 80): ap[x, y] = 255
    im.putalpha(a)
    return im.crop(im.getbbox())

def texto(d, xy, s, tam, cor, borda):
    f = ImageFont.truetype(C.FONT, tam)
    d.text(xy, s, font=f, fill=cor, stroke_width=borda, stroke_fill=C.PRETO, anchor='mm')

# foto de perfil: Tonho sorrindo sobre os raios
p = Image.new('RGB', (800, 800)); d = ImageDraw.Draw(p); raios(d, 800, 800, 400, 400)
t = personagem('tonho', 'vara', 0.0)
cab = t.crop((0, 0, t.width, int(t.height * 0.62)))
cab = cab.resize((int(cab.width * 640 / cab.height), 640), Image.LANCZOS)
p.paste(cab, ((800 - cab.width) // 2, 110), cab)
p.save('out/perfil.png')

# capa: título no centro (área segura 1546x423), os dois compadres nas laterais
b = Image.new('RGB', (2560, 1440)); d = ImageDraw.Draw(b); raios(d, 2560, 1440, 1280, 720)
for nome, x in (('tonho', 330), ('bene', 2230)):
    im = personagem(nome, 'alto', 0.6, 'arregalado')
    im = im.resize((int(im.width * 760 / im.height), 760), Image.LANCZOS)
    b.paste(im, (x - im.width // 2, 1440 - 760 + 60), im)
texto(d, (1280, 640), 'CAUSO DE PESCADOR', 170, (230, 60, 50), 16)
texto(d, (1280, 800), 'Toda semana uma lorota novinha, sô!', 64, (255, 255, 255), 9)
b.save('out/capa.png')
print('ok')
