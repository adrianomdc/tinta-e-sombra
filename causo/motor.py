"""Motor do canal Causo de Pescador: desenho animado colorido (personagens originais), Shorts e vídeos longos.

O mundo é desenhado sempre nas mesmas coordenadas (palco ~1080 de largura, chão da canoa em y≈1180);
a câmera de cada formato decide o enquadramento. Um causo escrito uma vez vira Short (vertical) e parte da Roda de Causo (horizontal).
"""
import os, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from tinta import tts

FORMATOS = {'short': (1080, 1920), 'longo': (1920, 1080)}
FPS, SS, SR = 30, 2, 24000
FONT = os.path.expanduser('~/.cache/tinta/fonts/LuckiestGuy.ttf')
PRETO = (25, 20, 30)
AMARELO, BRANCO = (255, 220, 40), (255, 255, 255)
VOZ = {'narr': 'pf_dora', 'tonho': 'pm_santa', 'bene': 'pm_alex'}

class F:
    """Uma fala = uma cena. quem: narr | tonho | bene. Opções da cena em **o (ver conversa())."""
    def __init__(self, quem, texto, leg, en='', cena='conversa', L=False, **o):
        self.quem, self.texto, self.leg, self.en, self.cena, self.so_longo, self.o = quem, texto, leg, en, cena, L, o

class C:
    """Um causo: título, objeto-símbolo e falas (L=True marca as que só entram no vídeo longo)."""
    def __init__(self, titulo, en, prop, falas):
        self.titulo, self.en, self.prop, self.falas = titulo, en, prop, falas

# ------------------------------------------------------------------ tela e câmera
CAM = {'short': {'largo': (1.05, 1.15, 540, 1000), 'meio': (1.2, 1.32, 560, 930), 'tonho': (1.45, 1.6, 400, 930),
                 'bene': (1.45, 1.6, 720, 930), 'obj': (1.15, 1.3, 760, 820), 'fixo': (1, 1, 540, 960)},
       'longo': {'largo': (0.95, 1.0, 540, 880), 'meio': (1.05, 1.12, 560, 860), 'tonho': (1.25, 1.35, 400, 840),
                 'bene': (1.25, 1.35, 720, 840), 'obj': (1.05, 1.15, 700, 800), 'fixo': (1, 1, 540, 960)}}

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

class Tela:
    def __init__(self, fmt, base, k=1.0, cx=540, cy=960):
        self.W, self.H = FORMATOS[fmt]; self.fmt = fmt
        self.im = base.copy(); self.d = ImageDraw.Draw(self.im); self.k, self.cx, self.cy = k, cx, cy
    def m(self, x, y): return (((x - self.cx) * self.k + self.W / 2) * SS, ((y - self.cy) * self.k + self.H / 2) * SS)
    def p(self, pts): return [self.m(x, y) for x, y in pts]
    def w(self, lw): return max(1, int(lw * self.k * SS))
    def poly(self, pts, fill, lw=6):
        self.d.polygon(self.p(pts), fill=fill, outline=PRETO if lw else None, width=self.w(lw) if lw else 0)
    def elip(self, cx, cy, rx, ry, fill, lw=6):
        x0, y0 = self.m(cx - abs(rx), cy - abs(ry)); x1, y1 = self.m(cx + abs(rx), cy + abs(ry))
        self.d.ellipse([x0, y0, x1, y1], fill=fill, outline=PRETO if lw else None, width=self.w(lw) if lw else 0)
    def linha(self, pts, lw=6, cor=PRETO):
        self.d.line(self.p(pts), fill=cor, width=self.w(lw), joint='curve')
    def ret(self, x0, y0, x1, y1, fill, lw=6):
        a, b = self.m(x0, y0); c, d = self.m(x1, y1)
        self.d.rectangle([min(a, c), min(b, d), max(a, c), max(b, d)], fill=fill, outline=PRETO if lw else None, width=self.w(lw) if lw else 0)
    def texto(self, xy, s, tam, cor=BRANCO, borda=10, anchor='mm'):
        f = ImageFont.truetype(FONT, max(8, int(tam * self.k * SS)))
        self.d.text(self.m(*xy), s, font=f, fill=cor, stroke_width=self.w(borda), stroke_fill=PRETO, anchor=anchor)
    def elip_s(self, cx, cy, rx, ry, cor, lw=6, brilho=True):
        """Elipse com sombreado de desenho animado: lado de baixo/direita mais escuro, brilho no alto à esquerda."""
        rx, ry = abs(rx), abs(ry)
        self.elip(cx, cy, rx, ry, esc(cor), 0)
        self.elip(cx - 0.1 * rx, cy - 0.12 * ry, 0.88 * rx, 0.86 * ry, cor, 0)
        if brilho: self.elip(cx - 0.42 * rx, cy - 0.48 * ry, 0.2 * rx, 0.11 * ry, clr(cor), 0)
        if lw: self.elip(cx, cy, rx, ry, None, lw)
    def poly_s(self, pts, cor, lw=6):
        """Polígono (convexo) com sombreado: mesma forma encolhida para o alto/esquerda na cor base."""
        mx = sum(p[0] for p in pts) / len(pts); my = sum(p[1] for p in pts) / len(pts)
        w = max(p[0] for p in pts) - min(p[0] for p in pts); h = max(p[1] for p in pts) - min(p[1] for p in pts)
        self.poly(pts, esc(cor), 0)
        self.poly([(mx + (px - mx) * 0.88 - 0.05 * w, my + (py - my) * 0.9 - 0.05 * h) for px, py in pts], cor, 0)
        if lw: self.d.polygon(self.p(pts), outline=PRETO, width=self.w(lw))
    def tela_texto(self, xy, s, tam, cor=BRANCO, borda=10, anchor='mm'):
        """Texto em coordenadas da tela (fora da câmera)."""
        f = ImageFont.truetype(FONT, int(tam * SS))
        self.d.text((xy[0] * SS, xy[1] * SS), s, font=f, fill=cor, stroke_width=borda * SS, stroke_fill=PRETO, anchor=anchor)
    def final(self):
        return self.im.reduce(SS)

def esc(c, k=0.74): return tuple(int(v * k) for v in c)
def clr(c, k=0.45): return tuple(int(v + (255 - v) * k) for v in c)

def ceu(fmt, noite=False):
    W, H = FORMATOS[fmt]
    c0, c1 = ((20, 30, 80), (70, 60, 130)) if noite else ((110, 195, 255), (200, 240, 255))
    a = np.linspace(0, 1, H * SS)[:, None, None]
    return Image.fromarray(np.broadcast_to((np.array(c0) * (1 - a) + np.array(c1) * a).astype(np.uint8), (H * SS, W * SS, 3)).copy())

def arco(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def raios(t, f, cores=((255, 200, 40), (255, 140, 40)), giro=0.8):
    """Fundo de raios girando, em coordenadas de tela (abertura de desenho clássico)."""
    W, H = t.W * SS, t.H * SS; cx, cy = W / 2, H * (0.42 if t.fmt == 'short' else 0.5); R = 2 * max(W, H)
    t.d.rectangle([0, 0, W, H], fill=cores[0])
    for k in range(0, 24, 2):
        a0, a1 = math.radians(k * 15 + f * giro), math.radians((k + 1) * 15 + f * giro)
        t.d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=cores[1])

# ------------------------------------------------------------------ cenário
def sol(t, x, y, f):
    for r, c in ((150, (255, 240, 170)), (118, (255, 228, 120))): t.elip(x, y, r, r, c, 0)  # brilho
    for k in range(12):
        a = math.radians(k * 30 + f * 2)
        t.linha([(x + 100 * math.cos(a), y + 100 * math.sin(a)), (x + 145 * math.cos(a), y + 145 * math.sin(a))], 10, (255, 190, 40))
    t.elip_s(x, y, 80, 80, (255, 215, 50))
    t.elip(x - 25, y - 10, 9, 12, PRETO, 0); t.elip(x + 25, y - 10, 9, 12, PRETO, 0)
    t.elip(x - 45, y + 18, 14, 9, (255, 160, 120), 0); t.elip(x + 45, y + 18, 14, 9, (255, 160, 120), 0)
    t.linha(arco(x, y + 5, 35, 20, 160), 6)

def lua(t, x, y, f):
    t.elip(x, y, 75, 75, (250, 245, 200)); t.elip(x + 35, y - 20, 62, 62, (40, 45, 100), 0)
    for k, (sx, sy) in enumerate(((-500, 380), (-250, 260), (60, 420), (260, 300), (-650, 520), (420, 560), (-80, 230))):
        if (f // 8 + k) % 5: t.elip(x + sx, y + sy - 100, 5, 5, (255, 255, 230), 0)

def nuvem(t, x, y, s=1.0):
    for lw, d in ((5, 5), (0, 0)):
        for dx, dy, r in ((0, 0, 55), (60, -25, 60), (120, 0, 50), (60, 15, 55)):
            t.elip(x + dx * s, y + dy * s, (r - d) * s, (r - d) * s * 0.8, BRANCO, lw)

def ondas(t, f, noite=False):
    for j, y in enumerate(range(1170, 2400, 100)):
        x0 = (f * (2 + j % 3) + j * 137) % 260
        for x in range(-900 + int(x0), 2000, 260):  # traços de brilho que andam, mais curtos ao longe
            t.linha([(x, y), (x + 60 + j * 4, y)], 5, (70, 100, 170) if noite else (190, 235, 255))

def arvore(t, x, y, s, noite=False):
    t.ret(x - 12 * s, y - 70 * s, x + 12 * s, y, (120, 80, 45), 5)
    c = (40, 95, 60) if noite else (70, 160, 70)
    for dx, dy, r in ((-40, -110, 55), (40, -110, 55), (0, -160, 65)): t.elip_s(x + dx * s, y + dy * s, r * s, r * s * 0.9, c, 5, brilho=False)

def paisagem(t, f, noite=False):
    longe = (60, 70, 120) if noite else (150, 185, 225)
    t.poly([(-900, 1000), (-300, 720), (60, 880), (420, 640), (760, 860), (1100, 680), (2000, 900), (2000, 1080), (-900, 1080)], longe, 0)
    verde = ((40, 90, 60), (30, 70, 50)) if noite else ((110, 195, 85), (75, 165, 70))
    t.poly([(-900, 1000), (180, 780), (420, 940), (640, 760), (900, 910), (1300, 780), (2000, 900), (2000, 1080), (-900, 1080)], verde[0], 6)
    t.poly([(180, 780), (420, 940), (300, 1080), (60, 1080)], esc(verde[0], 0.86), 0)  # face na sombra dos morros
    t.poly([(640, 760), (900, 910), (820, 1080), (560, 1080)], esc(verde[0], 0.86), 0)
    for x, y, sc in ((-120, 985, 0.8), (40, 990, 0.65), (930, 975, 0.75), (1090, 985, 0.9), (1300, 990, 0.7)): arvore(t, x, y, sc, noite)
    t.poly([(-900, 1040), (260, 960), (560, 1030), (820, 965), (2000, 1010), (2000, 1100), (-900, 1100)], verde[1], 6)
    agua = (20, 50, 110) if noite else (45, 150, 215)
    for k, y in enumerate(range(1080, 2600, 260)): t.ret(-900, y, 2000, y + 260, esc(agua, 1 - 0.07 * k), 0)  # mais funda embaixo
    t.linha([(-900, 1080), (2000, 1080)], 8)
    for x in (-300, 40, 95, 990, 1040, 1400):  # taboas
        t.linha([(x, 1120), (x + 10, 930)], 7, (70, 120, 40)); t.elip(x + 11, 950, 12, 34, (130, 80, 40), 4)
    if noite: lua(t, 880, 440, f)
    else: sol(t, 880, 440, f); nuvem(t, -200 + (f * 0.6) % 1600, 330, 0.9); nuvem(t, 400 + (f * 0.3) % 900, 520, 0.6)
    ondas(t, f, noite)

def canoa(t, cx, cy):
    t.elip(cx, cy + 130, 450, 28, (35, 120, 185), 0)  # reflexo na água
    t.poly_s([(cx - 420, cy), (cx + 420, cy), (cx + 330, cy + 115), (cx - 330, cy + 115)], (175, 100, 50), 8)
    t.ret(cx - 425, cy - 14, cx + 425, cy + 8, (130, 70, 35), 6)  # borda
    for x in (-250, 0, 250): t.linha([(cx + x, cy + 30), (cx + x, cy + 108)], 5, (120, 65, 30))
    for k in range(3): t.linha([(cx - 360 + k * 30, cy + 50 + k * 22), (cx + 360 - k * 30, cy + 50 + k * 22)], 3, (150, 85, 40))  # tábuas

# ------------------------------------------------------------------ personagens (originais)
def chapeu(t, x, y, cor):
    t.elip(x, y, 150, 34, cor, 7)
    t.poly([(x - 85, y - 5), (x - 70, y - 105), (x + 70, y - 105), (x + 85, y - 5)], cor, 7)
    t.ret(x - 82, y - 32, x + 82, y - 8, (200, 60, 50), 5)

def pessoa(t, x, y, nome, f, boca=0.0, olho='normal', braco='vara', emo=None):
    """Tonho (barrigudo, camisa vermelha, bigode) ou Bené (magro, camisa azul). (x, y) = cintura."""
    tonho = nome == 'tonho'
    pele, camisa = ((240, 175, 130), (230, 70, 60)) if tonho else ((200, 140, 95), (60, 120, 220))
    y -= 18 * boca + 4 * math.sin(f / 14 + (0 if tonho else 2))  # quica quando fala + respira
    if tonho:
        t.elip_s(x, y - 70, 120, 135, camisa, 7)
        for k in (-60, 0, 60): t.linha([(x + k, y - 195), (x + k, y + 55)], 4, (170, 40, 40))
    else:
        t.poly_s([(x - 90, y - 200), (x + 90, y - 200), (x + 105, y + 40), (x - 105, y + 40)], camisa, 7)
        t.poly([(x - 35, y - 200), (x, y - 160), (x + 35, y - 200)], BRANCO, 5)  # gola
        t.linha([(x, y - 190), (x, y + 30)], 4, (40, 80, 170))
    def braco_(pts):
        t.linha(pts, 26); t.linha(pts, 16, camisa)
    if braco == 'vara':
        braco_([(x - 80, y - 150), (x + 40, y - 70), (x + 120, y - 120)]); t.elip(x + 125, y - 125, 26, 26, pele, 6)
        t.linha([(x + 125, y - 125), (x + 290, y - 430)], 12, (110, 70, 30))
        t.linha([(x + 290, y - 430), (x + 300, y + 70)], 3, (240, 240, 240))
    elif braco == 'alto':
        for s in (-1, 1):
            braco_([(x + s * 90, y - 160), (x + s * 160, y - 260), (x + s * 140, y - 360)]); t.elip(x + s * 140, y - 370, 28, 28, pele, 6)
    elif braco == 'cintura':
        for s in (-1, 1): braco_([(x + s * 95, y - 160), (x + s * 175, y - 90), (x + s * 110, y - 40)])
    elif braco == 'aponta':  # aponta para o lado oposto ao do corpo (para o colega/objeto)
        s = 1 if tonho else -1
        braco_([(x + s * 90, y - 160), (x + s * 200, y - 200), (x + s * 300, y - 230)]); t.elip(x + s * 305, y - 232, 26, 26, pele, 6)
        braco_([(x - s * 95, y - 160), (x - s * 175, y - 90), (x - s * 110, y - 40)])
    elif braco == 'segura':  # mãos à frente segurando um objeto
        for s in (-1, 1): braco_([(x + s * 90, y - 160), (x + s * 120, y - 60), (x + s * 40, y - 80)])
    hx, hy = x + 10 * math.sin(f / 9) + 14 * boca * math.sin(f / 2.5), y - 330  # cabeça balança mais ao falar
    t.elip(hx - 120, hy + 5, 22, 32, pele, 6); t.elip(hx + 120, hy + 5, 22, 32, pele, 6)
    t.elip_s(hx, hy, 120, 115, pele, 7)
    for s_ in (-1, 1): t.elip(hx + s_ * 72, hy + 35, 24, 14, clr((235, 110, 110), 0.25), 0)  # bochecha
    pisca = (f % 97) < 3
    for s in (-1, 1):
        ex = hx + s * 45
        if pisca or olho == 'fechado':
            t.linha([(ex - 26, hy - 20), (ex + 26, hy - 20)], 7)
            continue
        ry = 40 if olho == 'arregalado' else 30
        t.elip(ex, hy - 25, 28, ry, BRANCO, 6)
        t.elip(ex + (-8 if olho == 'desconfiado' else 6), hy - 18, 11, 13, PRETO, 0)
        if olho == 'desconfiado':
            t.ret(ex - 30, hy - 62, ex + 30, hy - 28, pele, 0); t.linha([(ex - 30, hy - 30), (ex + 30, hy - 28)], 7)
        if olho == 'bravo':
            t.linha([(ex - 32, hy - 70), (ex + 32, hy - 50)] if s < 0 else [(ex - 32, hy - 50), (ex + 32, hy - 70)], 9)
    t.elip(hx + 8, hy + 20, 38, 30, (225, 110, 100) if tonho else (180, 100, 70), 6)
    if tonho:
        t.poly([(hx - 70, hy + 55), (hx, hy + 40), (hx + 70, hy + 55), (hx + 45, hy + 70), (hx, hy + 58), (hx - 45, hy + 70)], (90, 60, 40), 5)
    if boca > 0.06:  # boca abre na medida da voz (antes só abria acima de 0.15 e ficava travada)
        b = min(1.0, boca)
        t.elip(hx + 5, hy + 80 + 6 * b, 30 + 10 * b, 8 + 32 * b, (120, 20, 30), 6)
        top = hy + 80 + 6 * b - (8 + 32 * b)
        if b > 0.3: t.ret(hx - 13, top + 5, hx + 23, top + 5 + 11 * b, BRANCO, 0)  # dentes de cima
        t.elip(hx + 5, hy + 90 + 20 * b, 16 + 4 * b, 4 + 9 * b, (230, 90, 100), 0)
    elif emo in ('bravo', 'triste'):
        t.linha(arco(hx + 5, hy + 110, 40, 210, 330), 7)
    else:
        t.linha(arco(hx + 5, hy + 55, 40, 30, 150), 7)
    chapeu(t, hx, hy - 85, (240, 200, 70) if tonho else (200, 170, 90))
    if emo == 'bravo':
        for k in range(3): t.elip(hx - 60 + k * 60, hy - 220 - ((f * 6 + k * 40) % 120), 26, 22, (235, 235, 235), 5)
    if emo == 'suor':
        t.poly([(hx + 110, hy - 70), (hx + 95, hy - 35), (hx + 125, hy - 35)], (150, 210, 255), 5)
    if emo == 'risada':
        t.texto((hx + 150, hy - 160 - 10 * math.sin(f / 3)), 'HA HA!', 46, AMARELO, 7)
    if emo == 'apaixonado':
        for k in range(2): coracao(t, hx - 60 + k * 120, hy - 200 - (f * 3 + k * 50) % 90, 0.6)
    if emo == 'zzz':
        t.texto((hx + 140, hy - 150 - (f * 2) % 80), 'Z z z', 44, BRANCO, 6)

def coracao(t, x, y, s=1.0):
    t.poly([(x, y + 40 * s)] + arco(x - 22 * s, y, 24 * s, 135, 320, 10) + arco(x + 22 * s, y, 24 * s, 220, 405, 10), (230, 50, 80), 4)

# ------------------------------------------------------------------ objetos (props); (x, y) = centro, s = escala
def p_peixe(t, x, y, s, f, cor=(190, 205, 215), rabo=(230, 60, 50), ang=0):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    t.poly([R(100, 0), R(190, -60 + 10 * math.sin(f / 3)), R(190, 60 + 10 * math.sin(f / 3))], rabo, 6)
    t.poly([R(120 * math.cos(math.radians(a)), 55 * math.sin(math.radians(a))) for a in range(0, 360, 15)], cor, 7)
    t.poly([R(-10, -50), R(40, -95), R(60, -45)], rabo, 5)
    x0, y0 = R(-70, -12); t.elip(x0, y0, 20 * s, 20 * s, BRANCO, 5); t.elip(x0 - 4 * s, y0, 8 * s, 9 * s, PRETO, 0)
    t.linha([R(-120, 10), R(-95, 20)], 6)

def p_lambari(t, x, y, s, f): p_peixe(t, x, y, s, f)
def p_dourado(t, x, y, s, f): p_peixe(t, x, y, s, f, (250, 180, 40), (240, 120, 30))
def p_sardinha(t, x, y, s, f): p_peixe(t, x, y, s, f, (150, 170, 200), (90, 110, 160))

def p_lampiao(t, x, y, s, f, aceso=True):
    if aceso:
        g = 1 + 0.06 * math.sin(f / 2)
        for r, c in ((230, (255, 245, 170)), (170, (255, 230, 120)), (120, (255, 210, 80))): t.elip(x, y + 20 * s, r * s * g, r * s * g, c, 0)
    t.ret(x - 70 * s, y - 120 * s, x + 70 * s, y - 95 * s, (90, 90, 100), 6)
    t.linha(arco(x, y - 125 * s, 45 * s, 180, 360), 7)
    t.poly([(x - 60 * s, y - 95 * s), (x + 60 * s, y - 95 * s), (x + 75 * s, y + 90 * s), (x - 75 * s, y + 90 * s)], (255, 250, 200) if aceso else (170, 190, 200), 7)
    if aceso:
        fl = 1 + 0.15 * math.sin(f * 1.3)
        t.poly([(x, y - 40 * s * fl), (x + 28 * s, y + 30 * s), (x, y + 55 * s), (x - 28 * s, y + 30 * s)], (255, 140, 30), 5)
    t.ret(x - 85 * s, y + 90 * s, x + 85 * s, y + 130 * s, (90, 90, 100), 6)

def p_lampiao_apagado(t, x, y, s, f): p_lampiao(t, x, y, s, f, False)

def p_cobra(t, x, y, s, f):
    pts = [(x + (i - 10) * 22 * s, y + 35 * s * math.sin(i / 2.2 + f / 5)) for i in range(21)]
    t.linha(pts, 44 * s + 8); t.linha(pts, 44 * s, (80, 170, 60))
    hx, hy = pts[-1]; t.elip(hx + 20 * s, hy, 45 * s, 32 * s, (80, 170, 60), 6)
    t.elip(hx + 30 * s, hy - 12 * s, 9 * s, 11 * s, BRANCO, 4); t.elip(hx + 32 * s, hy - 10 * s, 4 * s, 6 * s, PRETO, 0)
    if (f // 6) % 2: t.linha([(hx + 62 * s, hy + 4 * s), (hx + 95 * s, hy + 4 * s), (hx + 105 * s, hy - 6 * s)], 4, (220, 40, 40))

def p_sapo(t, x, y, s, f):
    t.elip(x, y, 80 * s, 55 * s, (110, 190, 70), 7)
    for d in (-1, 1):
        t.elip(x + d * 40 * s, y - 50 * s, 26 * s, 26 * s, (110, 190, 70), 6); t.elip(x + d * 40 * s, y - 52 * s, 13 * s, 15 * s, BRANCO, 4)
        t.elip(x + d * 42 * s, y - 50 * s, 6 * s, 8 * s, PRETO, 0)
    t.linha(arco(x, y - 5 * s, 45 * s, 20, 160), 6)

def p_garrafa(t, x, y, s, f):
    t.poly([(x - 35 * s, y - 40 * s), (x + 35 * s, y - 40 * s), (x + 38 * s, y + 110 * s), (x - 38 * s, y + 110 * s)], (200, 230, 210), 7)
    t.ret(x - 14 * s, y - 110 * s, x + 14 * s, y - 40 * s, (200, 230, 210), 6); t.ret(x - 16 * s, y - 125 * s, x + 16 * s, y - 108 * s, (150, 90, 40), 5)
    t.ret(x - 33 * s, y + 10 * s, x + 33 * s, y + 70 * s, (250, 240, 200), 4); t.texto((x, y + 40 * s), 'PINGA', 22 * s, (200, 60, 50), 2)

def p_tatu(t, x, y, s, f):
    t.elip(x, y, 110 * s, 65 * s, (170, 150, 130), 7)
    for k in range(-3, 4): t.linha(arco(x + k * 28 * s, y + 80 * s, 120 * s, 250, 290, 6), 4)
    t.poly([(x + 100 * s, y - 10 * s), (x + 170 * s, y + 15 * s), (x + 100 * s, y + 35 * s)], (190, 170, 150), 6)
    t.elip(x + 125 * s, y + 8 * s, 6 * s, 7 * s, PRETO, 0)
    t.poly([(x - 100 * s, y + 10 * s), (x - 190 * s, y + 30 * s), (x - 100 * s, y + 35 * s)], (190, 170, 150), 5)
    for k in (-50, 50): t.linha([(x + k * s, y + 55 * s), (x + k * s + 10 * math.sin(f / 2) * s, y + 85 * s)], 12, (150, 130, 110))

def p_relogio(t, x, y, s, f):
    t.elip(x, y, 80 * s, 80 * s, (240, 200, 60), 8); t.elip(x, y, 62 * s, 62 * s, BRANCO, 5)
    t.ret(x - 15 * s, y - 100 * s, x + 15 * s, y - 80 * s, (240, 200, 60), 5)
    a = math.radians(f * 12)
    t.linha([(x, y), (x + 45 * s * math.sin(a), y - 45 * s * math.cos(a))], 5); t.linha([(x, y), (x + 30 * s, y)], 6)
    if (f // 8) % 2: t.texto((x + 120 * s, y - 70 * s), 'TIC TAC', 34 * s, AMARELO, 5)

def p_trator(t, x, y, s, f):
    t.ret(x - 140 * s, y - 60 * s, x + 80 * s, y + 40 * s, (230, 70, 50), 7); t.ret(x - 40 * s, y - 150 * s, x + 60 * s, y - 60 * s, (240, 240, 240), 7)
    t.ret(x + 80 * s, y - 120 * s, x + 95 * s, y - 60 * s, (80, 80, 80), 5)
    for cx_, r in ((x - 90 * s, 70 * s), (x + 60 * s, 45 * s)):
        t.elip(cx_, y + 50 * s, r, r, (50, 50, 50), 7); t.elip(cx_, y + 50 * s, r * 0.4, r * 0.4, (240, 200, 60), 4)
    for k in range(3): t.elip(x + 90 * s, y - 150 * s - k * 40 * s - (f * 4) % 40, 18 * s, 14 * s, (200, 200, 200), 4)

def p_navio(t, x, y, s, f):
    t.poly([(x - 260 * s, y), (x + 260 * s, y), (x + 210 * s, y + 90 * s), (x - 210 * s, y + 90 * s)], (90, 100, 120), 7)
    t.ret(x - 120 * s, y - 110 * s, x + 80 * s, y, BRANCO, 7)
    t.ret(x - 20 * s, y - 190 * s, x + 30 * s, y - 110 * s, (220, 60, 50), 6)
    for k in range(3): t.elip(x - 80 * s + k * 60 * s, y - 55 * s, 15 * s, 15 * s, (150, 210, 255), 4)

def p_mosquito(t, x, y, s, f):
    asa = 30 * math.sin(f * 2.5)
    for d in (-1, 1): t.elip(x + d * 60 * s, y - 70 * s - asa * s, 70 * s, 35 * s, (220, 240, 255), 5)
    t.elip(x, y, 90 * s, 45 * s, (80, 80, 90), 7); t.elip(x - 100 * s, y - 10 * s, 40 * s, 38 * s, (80, 80, 90), 6)
    t.elip(x - 112 * s, y - 20 * s, 14 * s, 16 * s, (230, 60, 50), 4)
    t.linha([(x - 135 * s, y), (x - 230 * s, y + 40 * s)], 6)
    for k in (-50, 0, 50): t.linha([(x + k * s, y + 35 * s), (x + k * s - 20 * s, y + 120 * s), (x + k * s - 40 * s, y + 140 * s)], 5)

def p_gelo(t, x, y, s, f, letras='UAI'):
    for i, ch in enumerate(letras):
        cx_ = x + (i - (len(letras) - 1) / 2) * 120 * s; cy_ = y + 8 * math.sin(f / 6 + i) * s
        t.ret(cx_ - 50 * s, cy_ - 50 * s, cx_ + 50 * s, cy_ + 50 * s, (200, 235, 255), 6)
        t.texto((cx_, cy_), ch, 60 * s, (60, 120, 200), 4)

def p_foto(t, x, y, s, f):
    t.ret(x - 150 * s, y - 110 * s, x + 150 * s, y + 110 * s, (150, 90, 40), 8); t.ret(x - 125 * s, y - 85 * s, x + 125 * s, y + 85 * s, (200, 235, 255), 5)
    p_peixe(t, x, y, 0.75 * s, f)

def p_jacare(t, x, y, s, f):
    t.poly([(x - 220 * s, y), (x + 120 * s, y - 40 * s), (x + 260 * s, y - 10 * s), (x + 260 * s, y + 20 * s), (x + 120 * s, y + 30 * s), (x - 220 * s, y + 20 * s)], (70, 140, 60), 7)
    for k in range(6): t.poly([(x - 180 * s + k * 50 * s, y - 15 * s), (x - 160 * s + k * 50 * s, y - 40 * s), (x - 140 * s + k * 50 * s, y - 18 * s)], (70, 140, 60), 4)
    t.elip(x + 130 * s, y - 45 * s, 18 * s, 16 * s, BRANCO, 4); t.elip(x + 133 * s, y - 45 * s, 7 * s, 9 * s, PRETO, 0)
    for k in range(5): t.poly([(x + 160 * s + k * 20 * s, y + 5 * s), (x + 170 * s + k * 20 * s, y + 18 * s), (x + 180 * s + k * 20 * s, y + 5 * s)], BRANCO, 2)

def p_boi(t, x, y, s, f):
    t.elip(x, y, 150 * s, 85 * s, BRANCO, 7)
    t.elip(x - 40 * s, y - 20 * s, 40 * s, 30 * s, (60, 50, 50), 0); t.elip(x + 60 * s, y + 20 * s, 30 * s, 22 * s, (60, 50, 50), 0)
    hx = x + 170 * s; t.elip(hx, y - 50 * s, 60 * s, 55 * s, BRANCO, 7)
    for d in (-1, 1): t.linha([(hx + d * 40 * s, y - 95 * s), (hx + d * 75 * s, y - 135 * s)], 10, (230, 220, 190))
    t.elip(hx + 20 * s, y - 15 * s, 40 * s, 25 * s, (240, 170, 170), 5); t.elip(hx + 20 * s, y + 8 * s, 14 * s, 14 * s, None, 4)
    t.elip(hx - 15 * s, y - 65 * s, 9 * s, 11 * s, PRETO, 0)
    for k in (-100, -40, 40, 100): t.linha([(x + k * s, y + 70 * s), (x + k * s, y + 150 * s)], 14)

def p_frigideira(t, x, y, s, f):
    t.linha([(x + 90 * s, y), (x + 240 * s, y - 20 * s)], 16, (60, 60, 60))
    t.elip(x, y, 110 * s, 40 * s, (70, 70, 80), 7); t.elip(x, y - 5 * s, 90 * s, 28 * s, (240, 200, 80), 0)
    for k in range(3): t.elip(x - 50 * s + k * 50 * s, y - 60 * s - (f * 3 + k * 20) % 50, 12 * s, 10 * s, (230, 230, 230), 3)

def p_viola(t, x, y, s, f):
    t.elip(x, y + 40 * s, 80 * s, 70 * s, (200, 130, 60), 7); t.elip(x, y - 50 * s, 60 * s, 55 * s, (200, 130, 60), 7)
    t.elip(x, y + 10 * s, 22 * s, 22 * s, PRETO, 0); t.ret(x - 12 * s, y - 260 * s, x + 12 * s, y - 80 * s, (120, 70, 30), 5)
    for k in range(2): t.texto((x + 110 * s + k * 50 * s, y - 120 * s - (f * 3 + k * 40) % 90), '♪', 50 * s, PRETO, 0)

def p_cachorro(t, x, y, s, f):
    t.linha([(x - 110 * s, y - 20 * s), (x - 170 * s, y - 80 * s + 25 * math.sin(f / 2) * s)], 18 * s + 6, (190, 130, 70))  # rabo abanando
    t.elip(x, y, 120 * s, 60 * s, (190, 130, 70), 7)
    for k in (-80, -30, 40, 90): t.linha([(x + k * s, y + 40 * s), (x + k * s, y + 120 * s)], 16 * s + 4, (190, 130, 70))
    hx, hy = x + 130 * s, y - 70 * s
    t.elip(hx, hy, 60 * s, 55 * s, (190, 130, 70), 7); t.elip(hx + 55 * s, hy + 15 * s, 35 * s, 25 * s, (220, 180, 130), 5)
    t.elip(hx + 85 * s, hy + 5 * s, 12 * s, 10 * s, PRETO, 0); t.elip(hx + 10 * s, hy - 15 * s, 9 * s, 11 * s, PRETO, 0)
    t.elip(hx - 40 * s, hy + 10 * s, 22 * s, 45 * s, (130, 80, 40), 5)
    if (f // 5) % 2: t.elip(hx + 60 * s, hy + 45 * s, 14 * s, 18 * s, (230, 90, 100), 4)  # língua

def p_nota(t, x, y, s, f):
    t.ret(x - 130 * s, y - 65 * s, x + 130 * s, y + 65 * s, (150, 210, 150), 7); t.ret(x - 110 * s, y - 45 * s, x + 110 * s, y + 45 * s, (190, 235, 190), 4)
    t.texto((x, y), 'R$ 10', 60 * s, (40, 110, 50), 4)

def p_minhoca(t, x, y, s, f):
    pts = [(x + (i - 8) * 24 * s, y + 30 * s * math.sin(i / 1.8 + f / 4)) for i in range(17)]
    t.linha(pts, 40 * s + 8); t.linha(pts, 40 * s, (240, 140, 150))
    hx, hy = pts[-1]
    t.elip(hx + 10 * s, hy, 30 * s, 28 * s, (240, 140, 150), 6)
    for d in (-1, 1): t.elip(hx + 14 * s + d * 12 * s, hy - 8 * s, 8 * s, 10 * s, BRANCO, 3); t.elip(hx + 16 * s + d * 12 * s, hy - 6 * s, 4 * s, 5 * s, PRETO, 0)

def p_guarda_chuva(t, x, y, s, f, virado=True):
    v = -1 if virado else 1  # virado = de boca pra cima, enchendo de peixe
    t.poly([(x - 170 * s, y)] + arco(x, y, 170 * s, 180, 360, 20) if v == 1 else [(x - 170 * s, y)] + arco(x, y, 170 * s, 180, 0, 20), (230, 60, 50), 7)
    t.linha([(x, y), (x, y + v * 200 * s)], 10); t.linha(arco(x + 25 * s, y + v * 200 * s, 25 * s, 0, 180 * v), 10)
    if virado:
        for k in range(3): p_peixe(t, x - 80 * s + k * 80 * s, y - 40 * s - (k % 2) * 30 * s, 0.35 * s, f + k * 7)

def p_escama(t, x, y, s, f):
    t.poly([(x - 200 * s, y + 60 * s)] + arco(x, y + 60 * s, 200 * s, 180, 360, 24), (200, 215, 225), 8)
    for r in (150, 100, 50): t.linha(arco(x, y + 60 * s, r * s, 190, 350, 16), 5, (140, 160, 180))
    t.elip(x - 80 * s, y - 60 * s, 30 * s, 14 * s, BRANCO, 0)

def p_nuvem(t, x, y, s, f): nuvem(t, x - 60 * s + 20 * math.sin(f / 15) * s, y, s)

def p_pena(t, x, y, s, f):
    a = math.radians(-30 + 15 * math.sin(f / 3)); ca, sa = math.cos(a), math.sin(a)
    R = lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    t.poly([R(160 * math.cos(math.radians(k)), 40 * math.sin(math.radians(k))) for k in range(0, 360, 15)], (250, 250, 240), 6)
    t.linha([R(-200, 0), R(150, 0)], 6)

def p_peixe_rei(t, x, y, s, f):
    p_dourado(t, x, y, s, f)
    t.poly([(x - 120 * s, y - 50 * s), (x - 110 * s, y - 130 * s), (x - 85 * s, y - 85 * s), (x - 65 * s, y - 140 * s), (x - 45 * s, y - 85 * s),
            (x - 20 * s, y - 130 * s), (x - 15 * s, y - 50 * s)], (255, 215, 40), 6)
    if (f // 6) % 2: explosao(t, x + 150 * s, y - 120 * s, 35 * s)  # brilho mágico

# --- semana 21/12/2026
def p_lua(t, x, y, s, f, fase=1.0):
    for r, c in ((150, (255, 250, 210)), (120, (255, 245, 190))): t.elip(x, y, r * s * (1 + 0.04 * math.sin(f / 4)), r * s, c, 0)
    t.elip_s(x, y, 100 * s, 100 * s, (255, 240, 160), 6)
    for dx, dy, r in ((-30, -20, 16), (35, 25, 12), (10, 50, 9)): t.elip(x + dx * s, y + dy * s, r * s, r * s, (235, 215, 130), 0)

def p_bota(t, x, y, s, f):
    c = (130, 80, 40)
    t.poly_s([(x - 50 * s, y - 120 * s), (x + 30 * s, y - 120 * s), (x + 35 * s, y + 20 * s), (x + 110 * s, y + 40 * s), (x + 115 * s, y + 90 * s), (x - 55 * s, y + 90 * s)], c, 7)
    t.ret(x - 60 * s, y + 80 * s, x + 120 * s, y + 100 * s, (60, 40, 25), 5)
    for k in range(3): t.elip(x + (20 - 40 * k) * s, y + 110 * s + (f * 3 + k * 20) % 60, 7 * s, 9 * s, (150, 210, 255), 3)  # pingando

def p_peixe_etiqueta(t, x, y, s, f):
    t.linha([(x - 20 * s, y - 50 * s), (x + 20 * s, y - 150 * s)], 3)
    p_peixe(t, x, y, s, f, (230, 225, 210), (200, 190, 170))
    t.ret(x - 10 * s, y - 220 * s, x + 170 * s, y - 140 * s, BRANCO, 5)
    t.texto((x + 80 * s, y - 180 * s), 'R$ 12,90', 34 * s, (220, 50, 40), 2)

def p_celular(t, x, y, s, f):
    tr = 6 * math.sin(f * 2) * s if (f // 10) % 2 else 0
    t.ret(x - 60 * s + tr, y - 110 * s, x + 60 * s + tr, y + 110 * s, (40, 40, 50), 7)
    t.ret(x - 48 * s + tr, y - 90 * s, x + 48 * s + tr, y + 80 * s, (120, 200, 255), 3)
    t.elip(x + tr, y + 95 * s, 8 * s, 8 * s, (90, 90, 100), 2)
    if (f // 10) % 2: t.texto((x + 130 * s, y - 120 * s), 'TRIM!', 50 * s, AMARELO, 6)

def p_senha(t, x, y, s, f):
    t.ret(x - 90 * s, y - 120 * s, x + 90 * s, y + 120 * s, (250, 245, 225), 7)
    t.texto((x, y - 70 * s), 'SENHA', 40 * s, (60, 60, 60), 2); t.texto((x, y + 20 * s), '40', 110 * s, (220, 50, 40), 4)
    for k in range(4): t.linha([(x - 90 * s + k * 60 * s, y + 120 * s), (x - 60 * s + k * 60 * s, y + 135 * s), (x - 30 * s + k * 60 * s, y + 120 * s)], 5)

def p_fila(t, x, y, s, f):
    for k in range(3): p_peixe(t, x - 170 * s + k * 170 * s, y + 10 * math.sin(f / 4 + k) * s, 0.45 * s, f + k * 9, *(((250, 180, 40), (240, 120, 30)) if k == 1 else ()))

def p_dourado_pescador(t, x, y, s, f):
    t.linha([(x - 60 * s, y - 20 * s), (x - 200 * s, y - 260 * s)], 8, (120, 70, 30))
    t.linha([(x - 200 * s, y - 260 * s), (x - 250 * s, y + 60 * s + 15 * math.sin(f / 5) * s)], 2)
    p_dourado(t, x, y, s, f)
    t.elip(x - 30 * s, y - 60 * s, 110 * s, 18 * s, (230, 200, 120), 5); t.poly_s([(x - 80 * s, y - 60 * s), (x - 60 * s, y - 120 * s), (x + 10 * s, y - 120 * s), (x + 20 * s, y - 60 * s)], (230, 200, 120), 5)

def p_bau(t, x, y, s, f):
    a = 10 + 8 * math.sin(f / 4)  # tampa abrindo e fechando
    t.ret(x - 140 * s, y - 30 * s, x + 140 * s, y + 100 * s, (150, 90, 40), 7)
    t.poly([(x - 140 * s, y - 30 * s), (x + 140 * s, y - 30 * s), (x + 130 * s, y - 100 * s - a * s), (x - 130 * s, y - 100 * s - a * s)], (170, 105, 50), 7)
    for k in (-90, 90): t.ret(x + (k - 12) * s, y - 100 * s, x + (k + 12) * s, y + 100 * s, (240, 200, 60), 4)
    t.ret(x - 22 * s, y - 40 * s, x + 22 * s, y + 10 * s, (240, 200, 60), 5)

def p_bilhete(t, x, y, s, f):
    a = math.radians(5 * math.sin(f / 6)); R = lambda px, py: (x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s)
    t.poly([R(-130, -90), R(130, -90), R(130, 90), R(-130, 90)], (255, 250, 220), 6)
    for k in range(4): t.linha([R(-100, -50 + k * 33), R(100 - (60 if k == 3 else 0), -50 + k * 33)], 4, (90, 110, 200))

def p_peixe_oculos(t, x, y, s, f):
    p_peixe(t, x, y, s, f, (90, 160, 90), (230, 120, 40))
    for dx in (-85, -40): t.elip(x + dx * s, y - 12 * s, 24 * s, 20 * s, (30, 30, 40), 5)
    t.linha([(x - 62 * s, y - 14 * s), (x - 63 * s, y - 14 * s)], 5); t.linha([(x - 16 * s, y - 14 * s), (x + 20 * s, y - 20 * s)], 5)
    for k in range(8):
        ang = math.radians(k * 45 + f * 2); t.linha([(x + 150 * s + 70 * s * math.cos(ang), y - 170 * s + 70 * s * math.sin(ang)), (x + 150 * s + 95 * s * math.cos(ang), y - 170 * s + 95 * s * math.sin(ang))], 7, (255, 200, 40))
    t.elip_s(x + 150 * s, y - 170 * s, 55 * s, 55 * s, (255, 210, 50), 6)

def p_anel(t, x, y, s, f):
    t.elip(x, y, 80 * s, 80 * s, (240, 200, 60), 9); t.elip(x, y, 58 * s, 58 * s, None, 6)
    t.elip(x, y - 78 * s, 26 * s, 22 * s, (200, 240, 255), 5)
    if (f // 6) % 2: explosao(t, x + 70 * s, y - 100 * s, 25 * s)

def p_chave(t, x, y, s, f):
    t.elip(x - 80 * s, y, 45 * s, 45 * s, (200, 200, 210), 7); t.elip(x - 80 * s, y, 15 * s, 15 * s, (120, 200, 255), 4)
    t.ret(x - 35 * s, y - 12 * s, x + 110 * s, y + 12 * s, (200, 200, 210), 6)
    for k in (60, 95): t.ret(x + (k - 8) * s, y + 12 * s, x + (k + 8) * s, y + 40 * s, (200, 200, 210), 5)

def p_controle(t, x, y, s, f):
    t.ret(x - 45 * s, y - 130 * s, x + 45 * s, y + 130 * s, (60, 60, 70), 7)
    t.elip(x, y - 90 * s, 18 * s, 18 * s, (230, 60, 50), 4)
    for r in range(3):
        for c in range(2): t.elip(x + (c * 40 - 20) * s, y - 30 * s + r * 50 * s, 12 * s, 12 * s, (200, 200, 210), 3)

def p_guarda_chuva_peixe(t, x, y, s, f):
    p_peixe(t, x + 10 * s, y + 160 * s, 0.6 * s, f, (120, 110, 100), (90, 80, 70))
    p_guarda_chuva(t, x, y - 20 * s + 6 * math.sin(f / 5) * s, s, f, virado=False)

def p_peixe_velho(t, x, y, s, f):
    t.linha([(x - 30 * s, y + 40 * s), (x - 40 * s, y + 220 * s)], 10, (120, 70, 30)); t.linha(arco(x - 10 * s, y + 40 * s, 22 * s, 180, 360, 8), 10, (120, 70, 30))
    p_peixe(t, x, y, s, f, (170, 180, 170), (140, 150, 140))
    t.poly([(x - 120 * s, y + 15 * s), (x - 70 * s, y + 30 * s), (x - 110 * s, y + 150 * s + 10 * math.sin(f / 5) * s)], BRANCO, 5)  # barba
    for k in range(3): t.ret(x - 128 * s + k * 14 * s, y + 2 * s, x - 116 * s + k * 14 * s, y + 18 * s, BRANCO, 2)  # dentadura

def p_placa(t, x, y, s, f):
    t.ret(x - 10 * s, y + 60 * s, x + 10 * s, y + 260 * s, (120, 120, 130), 5)
    t.elip(x, y, 110 * s, 110 * s, (230, 50, 40), 8); t.elip(x, y, 82 * s, 82 * s, BRANCO, 0)
    t.texto((x, y - 10 * s), '40', 80 * s, PRETO, 0); t.texto((x, y + 50 * s), 'km/h', 26 * s, PRETO, 0)
    if (f // 5) % 2: explosao(t, x + 120 * s, y - 110 * s, 40 * s, BRANCO); t.texto((x + 120 * s, y - 110 * s), 'FLASH', 22 * s, PRETO, 0)

def p_pao_de_queijo(t, x, y, s, f):
    for k, (dx, dy) in enumerate(((-70, 20), (70, 20), (0, -50))):
        t.elip_s(x + dx * s, y + dy * s, 62 * s, 55 * s, (245, 200, 110), 6)
        t.elip(x + dx * s - 10 * s, y + dy * s - 15 * s, 14 * s, 8 * s, (255, 235, 170), 0)
    for k in range(3): t.linha([(x + (k - 1) * 50 * s, y - 120 * s - (f * 3 + k * 25) % 50), (x + (k - 1) * 50 * s + 12 * s, y - 150 * s - (f * 3 + k * 25) % 50)], 6, (230, 230, 230))

def p_corda(t, x, y, s, f):
    for k in range(5): t.elip(x - 80 * s + k * 40 * s, y + 6 * math.sin(f / 4 + k) * s, 30 * s, 45 * s, (220, 180, 110), 6)
    t.linha([(x + 100 * s, y), (x + 180 * s, y + 70 * s)], 12, (220, 180, 110))


PROPS = {n[2:]: fn for n, fn in globals().items() if n.startswith('p_')}

def explosao(t, x, y, r, cor=AMARELO):
    pts = [(x + (r if i % 2 == 0 else r * 0.62) * math.cos(math.radians(i * 15)), y + (r if i % 2 == 0 else r * 0.62) * math.sin(math.radians(i * 15))) for i in range(24)]
    t.poly(pts, cor, 8)

def balao(t, x, y, w, h):
    t.elip(x, y, w, h, BRANCO, 7)
    t.elip(x - w * 0.5, y + h + 30, 26, 20, BRANCO, 6); t.elip(x - w * 0.7, y + h + 85, 15, 12, BRANCO, 5)

# ------------------------------------------------------------------ cenas
def objeto(t, f, u, ob):
    """ob = dict(p='nome', x, y, s=1, anim=None|'sobe'|'pula'|'pop'|'cresce'|'encolhe'|'treme'|'voa')."""
    x, y, s, an = ob.get('x', 860), ob.get('y', 700), ob.get('s', 1.0), ob.get('anim')
    if an == 'sobe':
        k = ease(u / 0.6); y = y + 450 * (1 - k)
        if k < 0.98: t.elip(x, 1110, 90, 22, (190, 230, 255), 5)
    elif an == 'pula':
        y -= 260 * abs(math.sin(math.pi * (u * 2)))
    elif an == 'pop':
        k = ease(u * 4); explosao(t, x, y, 170 * k * s); s *= 0.3 + 0.7 * k
    elif an == 'cresce':
        s *= 0.4 + 0.9 * ease(u)
    elif an == 'encolhe':
        s *= max(0.1, 1 - 0.9 * ease(u))
    elif an == 'treme':
        x += 8 * math.sin(f * 2.3)
    elif an == 'voa':
        x += 160 * math.sin(f / 12); y += 40 * math.sin(f / 5)
    else:
        y += 8 * math.sin(f / 7)
    PROPS[ob['p']](t, x, y, s, f)

def conversa(t, f, u, b, quem, o):
    """Opções: noite, tonho/bene=dict(olho, braco, emo), obj=dict(...)|[dict], balao='prop' (acima de quem fala),
    fx='?'|'!', canoa=False (sem canoa), gente=False (sem os compadres)."""
    noite = o.get('noite', False)
    paisagem(t, f, noite)
    by = 1180 + 12 * math.sin(f / 10)
    for nome, x in (('tonho', 300), ('bene', 760)) if o.get('gente', True) else ():
        st = dict(o.get(nome, {})); st.setdefault('braco', 'vara')
        pessoa(t, x, by + 10, nome, f + (0 if nome == 'tonho' else 30), b if quem == nome else 0.0, **st)
    if o.get('canoa', True): canoa(t, 540, by)
    obs = o.get('obj', [])
    for ob in ([obs] if isinstance(obs, dict) else obs): objeto(t, f, u, ob)
    if o.get('balao'):
        bx = 330 if quem != 'bene' else 760
        balao(t, bx + 40, 470, 250, 160)
        objeto(t, f, u, dict(p=o['balao'], x=bx + 40, y=470, s=o.get('balao_s', 0.55), anim=o.get('balao_anim')))
    fx = o.get('fx')
    if fx in ('?', '!'):
        for k in range(3): t.texto((440 + k * 70, 560 - ((f * 2 + k * 30) % 60)), fx, 80, BRANCO, 9)

def titulo(t, f, u, b, quem, o):
    raios(t, f)
    W, H = t.W, t.H; cy = H * (0.36 if t.fmt == 'short' else 0.4)
    s = 0.6 + 0.4 * ease(u * 4) + 0.03 * math.sin(f / 4)
    t.tela_texto((W / 2, cy - 90 * s), o.get('l1', 'CAUSO DE'), 110 * s, BRANCO, 14)
    t.tela_texto((W / 2, cy + 50 * s), o.get('l2', 'PESCADOR'), 150 * s, (230, 60, 50), 16)
    if o.get('sub'): t.tela_texto((W / 2, cy + 190), o['sub'], 64, AMARELO, 10)
    if o.get('prop') and t.fmt == 'short':
        t.k, t.cx, t.cy = 0.8, 540, 960
        PROPS[o['prop']](t, 540, 960 + (400 if t.fmt == 'short' else 360) / 0.8 * 0.6, 0.9, f)

def capitulo(t, f, u, b, quem, o):
    raios(t, f, ((120, 200, 255), (80, 160, 240)), 0.5)
    W, H = t.W, t.H; cy = H * (0.3 if t.fmt == 'short' else 0.28)
    t.tela_texto((W / 2, cy), o.get('num', ''), 70, AMARELO, 10)
    t.tela_texto((W / 2, cy + 110), o.get('nome', ''), 96 if t.fmt == 'short' else 104, BRANCO, 13)
    t.k, t.cx, t.cy = 1.0, 540, 960
    PROPS[o['prop']](t, 540, 960 + (180 if t.fmt == 'short' else 120), 1.1 + 0.05 * math.sin(f / 4), f)

def cta(t, f, u, b, quem, o):
    raios(t, f)
    t.k, t.cx, t.cy = (0.9, 540, 1100) if t.fmt == 'short' else (0.75, 540, 900)
    pessoa(t, 300, 1180, 'tonho', f, 0, braco='alto', emo='risada'); pessoa(t, 780, 1180, 'bene', f + 40, 0, braco='alto')
    W, H = t.W, t.H; y0 = H * (0.18 if t.fmt == 'short' else 0.16)
    s = 1 + 0.05 * math.sin(f / 3)
    t.tela_texto((W / 2, y0), o.get('l1', 'INSCREVE AÍ, SÔ!'), 92 * s, BRANCO, 13)
    t.tela_texto((W / 2, y0 + 110), o.get('l2', 'Curte e manda pro cumpadi!'), 56, AMARELO, 8)
    bx, by_ = W / 2, H * (0.62 if t.fmt == 'short' else 0.82)
    t.d.rectangle([(bx - 220) * SS, (by_ - 55) * SS, (bx + 220) * SS, (by_ + 55) * SS], fill=(230, 40, 40), outline=PRETO, width=8 * SS)
    t.tela_texto((bx, by_), 'INSCREVER', 64, BRANCO, 6)

CENAS = {'conversa': conversa, 'titulo': titulo, 'capitulo': capitulo, 'cta': cta, 'fim': cta}

def camera(fmt, fala, u):
    if fala.cena != 'conversa':
        return CAM[fmt]['fixo'][0], 540, 960
    perto = {'tonho': 'tonho', 'bene': 'bene'}.get(fala.quem, 'largo')
    pre = fala.o.get('cam') or ('meio' if fala.o.get('obj') or fala.o.get('balao') else perto)  # objeto em cena: não fecha no rosto
    k0, k1, cx, cy = CAM[fmt][pre]
    return k0 + (k1 - k0) * ease(u), cx, cy

def legenda(t, txt, en, topo_y=None, tam=None):
    """Legenda em português (grande; *trecho* em amarelo) e, menor, em inglês. Com topo_y: texto preso no alto (gancho do Short)."""
    W, H = t.W, t.H
    tam, larg = (tam or 78, 940) if t.fmt == 'short' else (tam or 62, 1600)
    f = ImageFont.truetype(FONT, tam * SS)
    palavras = []
    for i, p in enumerate(txt.split('*')):
        for w in p.split():
            if palavras and w[0] in ',.!?' and not p.startswith(' '):
                palavras[-1] = (palavras[-1][0] + w, palavras[-1][1])  # pontuação gruda na palavra anterior
            else:
                palavras.append((w, AMARELO if i % 2 else BRANCO))
    linhas, cur = [], []
    for w in palavras:
        if cur and f.getlength(' '.join(x for x, _ in cur + [w])) > larg * SS:
            linhas.append(cur); cur = [w]
        else:
            cur.append(w)
    linhas.append(cur)
    base = 1560 if t.fmt == 'short' else H - 150
    y = topo_y if topo_y is not None else base - tam * 1.2 * (len(linhas) - 1) - (0 if t.fmt == 'short' else 20)
    for ln in linhas:
        x = (W * SS - f.getlength(' '.join(w for w, _ in ln))) / 2
        for w, c in ln:
            t.d.text((x, y * SS), w, font=f, fill=c, stroke_width=11 * SS, stroke_fill=PRETO, anchor='lm'); x += f.getlength(w + ' ')
        y += tam * 1.2
    if en:
        t.tela_texto((W / 2, y + (8 if t.fmt == 'short' else 0)), en, 42 if t.fmt == 'short' else 36, (210, 235, 255), 7)

# ------------------------------------------------------------------ áudio
def pluck(freq, dur):
    n = int(SR * dur); p = max(2, int(SR / freq))
    buf = np.random.default_rng(int(freq)).uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.996 * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out

def trilha(T):
    """Viola dedilhada (baixo + acorde), G-C-D-G a 112 bpm."""
    n = int(SR * T); mus = np.zeros(n + SR * 2); beat = 60 / 112
    acordes = [(98, (196, 247, 294)), (131, (262, 330, 392)), (147, (294, 370, 440)), (98, (196, 247, 294))]
    cache = {}
    nota = lambda fq, d: cache.setdefault((fq, d), pluck(fq, d))
    i, tt = 0, 0.0
    while tt < T:
        baixo, acorde = acordes[(i // 4) % 4]; st = int(tt * SR)
        if i % 2 == 0:
            x = nota(baixo, 0.9); mus[st:st + len(x)] += 0.55 * x[:len(mus) - st]
        else:
            for k, fq in enumerate(acorde):
                x = nota(fq, 0.5); o = st + int(k * 0.012 * SR); mus[o:o + len(x)] += 0.28 * x[:len(mus) - o]
        i += 1; tt += beat
    return mus[:n] / (np.abs(mus).max() + 1e-9)

def efeito(tipo):
    tt = np.arange(int(SR * 0.6)) / SR; rng = np.random.default_rng(7)
    if tipo == 'boing':
        return 0.6 * np.sin(2 * np.pi * (300 + 500 * np.exp(-tt * 6)) * tt * (1 + 0.15 * np.sin(2 * np.pi * 9 * tt))) * np.exp(-tt * 4)
    if tipo == 'splash':
        return 0.5 * rng.normal(0, 1, len(tt)) * np.exp(-tt * 7)
    if tipo == 'sopro':
        return 0.35 * rng.normal(0, 1, len(tt)) * np.sin(np.pi * tt / tt[-1])
    if tipo == 'buzina':
        return 0.4 * np.sign(np.sin(2 * np.pi * 220 * tt)) * np.exp(-tt * 3)
    return np.zeros(1)

# ------------------------------------------------------------------ voz
CACHE_VOZ = os.path.expanduser('~/.cache/tinta/voz')
CBX = os.path.expanduser('~/.cache/tinta/cbx/bin/python')
REF = "Era uma vez um pescador muito contador de história. Todo domingo ele ia pro rio com o cumpadi, e voltava com um causo novo pra contar na venda."

def vozes(falas):
    """Um wav por fala, no Chatterbox, com o timbre Kokoro de cada personagem como molde. Cache compartilhado entre vídeos."""
    import hashlib, json, subprocess
    os.makedirs(CACHE_VOZ, exist_ok=True)
    refs = {}
    for v in set(VOZ.values()):
        d = os.path.join(CACHE_VOZ, 'ref_' + v); os.makedirs(d, exist_ok=True)
        refs[v] = tts.narrate([REF], d, v, 0.95)[0][0]
    saidas, job = [], []
    for fa in falas:
        v = VOZ[fa.quem]
        p = os.path.join(CACHE_VOZ, hashlib.md5((v + fa.texto).encode()).hexdigest()[:12] + '.wav')
        if not os.path.exists(p) and p not in {j[2] for j in job}: job.append([fa.texto, refs[v], p])
        saidas.append(p)
    for i in range(0, len(job), 15):  # lotes pequenos: o processo do modelo cresce na memória com o tempo
        jf = os.path.join(CACHE_VOZ, f'job_{os.getpid()}.json'); json.dump(job[i:i + 15], open(jf, 'w'))
        subprocess.run([CBX, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voz_cbx.py'), jf], check=True)
    return saidas

# ------------------------------------------------------------------ montagem
def render(falas, fmt, saida, work, amostra=False, topo=None):
    """Gera o vídeo (ou quadros de amostra). Devolve [(início_s, fala)] para capítulos.
    Short: fala já no 1º quadro, pausas curtas, termina logo após a última fala (loop) e mostra `topo` (gancho) no alto o tempo todo."""
    curto = fmt == 'short'
    ini, gap, fim_ = (0.1, 0.3, 0.5) if curto else (1.0, 0.6, 1.8)
    import soundfile as sf
    os.makedirs(work, exist_ok=True)
    audios = []
    for w in vozes(falas):
        a, sr = sf.read(w)
        if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        audios.append(a)
    durs = [len(a) / SR + (ini if i == 0 else gap) + (1.6 if fa.cena in ('capitulo',) else 0) for i, (a, fa) in enumerate(zip(audios, falas))]
    durs[-1] += fim_
    starts = np.cumsum([0] + durs[:-1]); T = float(sum(durs))
    voz = np.zeros(int(SR * T) + SR)
    for i, (st, a) in enumerate(zip(starts, audios)):
        o = int((st + (min(0.6, ini) if i == 0 else min(0.25, gap / 2))) * SR); voz[o:o + len(a)] += a
    hop = SR // FPS
    env = np.array([np.sqrt(np.mean(voz[k * hop:(k + 1) * hop] ** 2)) for k in range(int(T * FPS) + 2)])
    env = np.clip(env / (np.percentile(env[env > 0], 90) + 1e-9), 0, 1)
    env = np.convolve(env, [0.25, 0.5, 0.25], mode='same')  # boca sem tremido quadro a quadro
    mus = trilha(T)
    duck = np.convolve(np.repeat(np.where(env > 0.05, 0.12, 0.35), hop)[:len(mus)], np.ones(2400) / 2400, mode='same')
    mix = voz[:len(mus)] + mus * duck
    for st, d, fa in zip(starts, durs, falas):
        if fa.o.get('sfx'):
            x = efeito(fa.o['sfx']); o = int((st + fa.o.get('sfx_t', 0.3) * d) * SR); mix[o:o + len(x)] += x[:max(0, len(mix) - o)]
    mix = mix / np.abs(mix).max() * 0.9
    wav = os.path.join(work, 'mix.wav'); sf.write(wav, mix, SR)
    bases = {n: ceu(fmt, n) for n in (False, True)}
    def quadro(fa, fr, u):
        k, cx, cy = camera(fmt, fa, u)
        if curto and fa is falas[-1] and fa.cena == 'conversa':  # piada final: zoom seco + tremida curta
            k *= 1 + 0.14 * ease(min(1.0, u * 8)); a = max(0.0, 1 - u * 5)
            cx += 14 * a * math.sin(fr * 2.1); cy += 10 * a * math.cos(fr * 2.7)
        t = Tela(fmt, bases[bool(fa.o.get('noite'))], k, cx, cy)
        b = float(env[min(fr, len(env) - 1)]) if fa.quem != 'narr' else 0.0
        CENAS[fa.cena](t, fr, u, b, fa.quem, fa.o)
        if fa.cena == 'conversa':
            t.k, t.cx, t.cy = 1.0, 540, 960
            legenda(t, fa.leg, fa.en)
        if topo and curto:
            t.k, t.cx, t.cy = 1.0, 540, 960
            legenda(t, topo, '', topo_y=230, tam=84)
        return t.final()
    if amostra:
        for i, (st, d, fa) in enumerate(zip(starts, durs, falas)):
            quadro(fa, int((st + 0.7 * d) * FPS), 0.7).save(os.path.join(work, f'amostra{i:02d}.png'))
        return list(zip(starts, falas)), T
    W, H = FORMATOS[fmt]
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
                           '-af', 'loudnorm=I=-14:TP=-1.5', '-c:a', 'aac', '-b:a', '192k', '-shortest', saida], stdin=subprocess.PIPE)
    k = 0
    for st, d, fa in zip(starts, durs, falas):
        nf = int(round((st + d) * FPS)) - k
        for j in range(nf):
            ff.stdin.write(quadro(fa, k + j, j / max(1, nf - 1)).tobytes())
        k += nf
    ff.stdin.close(); ff.wait()
    return list(zip(starts, falas)), T

def capa(falas_thumb, palavras, vermelha, saida, work):
    """Capa 1280x720 de um longo: cena da roda + palavras grandes."""
    fa = falas_thumb
    t = Tela('longo', ceu('longo', bool(fa.o.get('noite'))), 1.15, 620, 800)
    CENAS[fa.cena](t, 40, 0.9, 0.7, fa.quem, fa.o)
    t.k, t.cx, t.cy = 1, 540, 960
    y = 150
    for w in palavras:
        t.tela_texto((1440, y), w.upper(), 150, (230, 60, 50) if w == vermelha else AMARELO, 16); y += 170
    t.final().resize((1280, 720), Image.LANCZOS).save(saida, quality=92)
