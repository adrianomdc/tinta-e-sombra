"""Esboço de vídeo vertical 'Quiz Bíblico' (TikTok): 5 perguntas (2 fáceis, 2 médias, 1 difícil),
4 alternativas, contagem de 5 s, revela a certa. Narradora (Kokoro pf_dora) lê tudo o que aparece;
o tempo do vídeo segue a fala. Música e efeitos sintetizados aqui (originais).
Uso: python quiz/esboco.py  ->  quiz/esboco.mp4   (modelo Kokoro: bash setup.sh)"""
import math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from tinta import tts

W, H, FPS, SR = 1080, 1920, 30, 44100
AQUI = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(AQUI, 'work')
F = lambda n: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', n)
VOZ, VEL = 'pf_dora', 1.1

PERGUNTAS = [  # (nível, pergunta, alternativas, índice certo, referência)
    ('FÁCIL', 'Quem construiu a arca para escapar do dilúvio?', ['Moisés', 'Noé', 'Abraão', 'Davi'], 1, 'Gênesis 6:14'),
    ('FÁCIL', 'Quantos dias Jesus jejuou no deserto?', ['7 dias', '12 dias', '40 dias', '3 dias'], 2, 'Mateus 4:2'),
    ('MÉDIA', 'Qual era a profissão de Mateus antes de seguir Jesus?', ['Cobrador de impostos', 'Pescador', 'Carpinteiro', 'Pastor de ovelhas'], 0, 'Mateus 9:9'),
    ('MÉDIA', 'Quem foi jogado na cova dos leões?', ['Jonas', 'Elias', 'José', 'Daniel'], 3, 'Daniel 6:16'),
    ('DIFÍCIL', 'Quantos anos viveu Matusalém?', ['969 anos', '930 anos', '777 anos', '950 anos'], 0, 'Gênesis 5:27'),
]
EXTENSO = {'7': 'sete', '12': 'doze', '40': 'quarenta', '3': 'três', '969': 'novecentos e sessenta e nove',
           '930': 'novecentos e trinta', '777': 'setecentos e setenta e sete', '950': 'novecentos e cinquenta'}
ORDEM = ['um', 'dois', 'três', 'quatro', 'cinco']
LETRA_FALADA = ['A', 'Bê', 'Cê', 'Dê']
COR_NIVEL = {'FÁCIL': (46, 204, 113), 'MÉDIA': (243, 156, 18), 'DIFÍCIL': (231, 76, 60)}
OURO, BRANCO, ROXO = (255, 205, 60), (255, 255, 255), (52, 28, 110)

def falado(s): return re.sub(r'\d+', lambda m: EXTENSO[m.group()], s)

# ---------- linha do tempo guiada pela narração ----------
def voz(txt):
    os.makedirs(WORK, exist_ok=True)
    import soundfile as sf
    (w,), _ = tts.narrate([txt], WORK, voice=VOZ, speed=VEL)
    a, sr = sf.read(w)
    som = np.flatnonzero(np.abs(a) > 0.02); a = a[max(0, som[0] - 800):som[-1] + 1600]  # corta silêncio das pontas
    return np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)

FALAS = []  # (início em s, áudio)
def diz(txt, t):
    a = voz(txt); FALAS.append((t, a)); return t + len(a) / SR

c = 0.2
INTRO_T = [c]; c = diz('Olá!', c) + 0.15
INTRO_T.append(c); c = diz('Vamos testar seus conhecimentos bíblicos?', c) + 0.15
INTRO_T.append(c); c = diz('Serão apenas cinco perguntas.', c) + 0.5
SEG = []  # por pergunta: t0, fim, início de cada alternativa, início da contagem (tudo relativo a t0)
for i, (nivel, perg, alts, certa, ref) in enumerate(PERGUNTAS):
    t0 = c; c = diz(f'Pergunta {ORDEM[i]}. {nivel.capitalize()}. {falado(perg)}', c + 0.1) + 0.3
    alt_t = []
    for j, a in enumerate(alts): alt_t.append(c - t0); c = diz(f'{LETRA_FALADA[j]}: {falado(a)}.', c) + 0.15
    conta0 = c + 0.25 - t0
    c = diz(f'Resposta certa: letra {LETRA_FALADA[certa]}, {falado(alts[certa])}!', t0 + conta0 + 5.15) + 0.7
    SEG.append((t0, c, alt_t, conta0))
OUTRO0 = c
OUTRO_T = [c + 0.1]; c = diz('Quantas você acertou?', c + 0.1) + 0.15
OUTRO_T.append(c); c = diz('Comenta aqui embaixo, e segue pra mais quiz!', c) + 0.8
T = c

ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
def back(x):  # ease-out com leve passada (efeito "pulo")
    x = min(1, max(0, x)); k = 1.7; return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2

# fundo: degradê roxo + raios dourados girando + brilhos subindo
yy = np.linspace(0, 1, H)[:, None, None]
BASE = Image.fromarray((np.array([30, 14, 70]) * (1 - yy) + np.array([90, 30, 140]) * yy).repeat(W, 1).astype(np.uint8))
CLARO = Image.fromarray(np.clip(np.asarray(BASE).astype(int) + 28, 0, 255).astype(np.uint8))
BRILHOS = np.random.default_rng(7).random((40, 3))

def fundo(t):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); cx, cy, r = W / 2, H * 0.42, 2200
    for k in range(12):
        a = t * 0.25 + k * math.pi / 6
        d.polygon([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * math.cos(a + 0.18), cy + r * math.sin(a + 0.18))], fill=255)
    im = Image.composite(CLARO, BASE, m); d = ImageDraw.Draw(im)
    for x, y, s in BRILHOS:
        py = (y * H - t * (40 + 80 * s)) % H; rr = 2 + 4 * s
        d.ellipse((x * W - rr, py - rr, x * W + rr, py + rr), fill=(255, 230, 150))
    return im

def quebra(d, txt, f, larg):
    linhas, cur = [], ''
    for w in txt.split():
        if d.textlength((cur + ' ' + w).strip(), font=f) > larg: linhas.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return linhas + [cur]

def texto(d, xy, s, f, cor=BRANCO, anc='mm', borda=6):
    d.text(xy, s, font=f, fill=cor, anchor=anc, stroke_width=borda, stroke_fill=(20, 8, 45))

def check(d, cx, cy, s, cor):
    d.line([(cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.7)], fill=cor, width=int(s * 0.35), joint='curve')

def quadro(t):
    im = fundo(t); d = ImageDraw.Draw(im)
    if t < SEG[0][0]:  # chamada
        if t < INTRO_T[1]:
            texto(d, (W / 2, 820), 'Olá!', F(int(200 * back((t - INTRO_T[0]) / 0.4)) + 1), OURO, borda=10)
            return im
        k = back((t - INTRO_T[1]) / 0.45)
        texto(d, (W / 2, 560), 'QUIZ', F(int(230 * k) + 1), OURO, borda=10)
        texto(d, (W / 2, 780), 'BÍBLICO', F(int(170 * k) + 1), BRANCO, borda=10)
        for n, l in enumerate(('Vamos testar seus', 'conhecimentos bíblicos?')): texto(d, (W / 2, 990 + 75 * n), l, F(58))
        if t >= INTRO_T[2]:
            k = back((t - INTRO_T[2]) / 0.4)
            texto(d, (W / 2, 1250), 'Serão apenas 5 perguntas!', F(int(60 * k) + 1), OURO)
        return im
    if t >= OUTRO0:
        k = back((t - OUTRO_T[0]) / 0.45)
        texto(d, (W / 2, 700), 'QUANTAS', F(int(150 * k) + 1), OURO, borda=10)
        texto(d, (W / 2, 870), 'VOCÊ ACERTOU?', F(int(110 * k) + 1), BRANCO, borda=10)
        if t >= OUTRO_T[1]:
            texto(d, (W / 2, 1060), 'Comenta aqui embaixo!', F(56))
            texto(d, (W / 2, 1160), 'Segue pra mais quiz!', F(48), OURO)
        return im
    i = max(n for n, sg in enumerate(SEG) if t >= sg[0]); t0, _, alt_t, conta0 = SEG[i]; s = t - t0
    nivel, perg, alts, certa, ref = PERGUNTAS[i]
    # progresso (5 bolinhas) e selo de nível
    for j in range(5):
        x = W / 2 + (j - 2) * 70; c = OURO if j < i else (BRANCO if j == i else (110, 80, 170))
        d.ellipse((x - 18, 190 - 18, x + 18, 190 + 18), fill=c)
    texto(d, (W / 2, 290), f'PERGUNTA {i + 1}/5', F(50))
    pw = d.textlength(nivel, font=F(44)) + 60
    d.rounded_rectangle((W / 2 - pw / 2, 340, W / 2 + pw / 2, 410), 35, fill=COR_NIVEL[nivel])
    texto(d, (W / 2, 376), nivel, F(44), borda=0)
    # pergunta (entra com "pop")
    k = back(s / 0.45); f = F(66); ls = quebra(d, perg, f, 860)
    caixa = Image.new('RGBA', (920, 90 * len(ls) + 70), (0, 0, 0, 0)); dc = ImageDraw.Draw(caixa)
    dc.rounded_rectangle((0, 0, caixa.width - 1, caixa.height - 1), 40, fill=(255, 255, 255, 235))
    for n, l in enumerate(ls): dc.text((460, 35 + 45 + 90 * n), l, font=f, fill=ROXO, anchor='mm')
    if k > 0.02:
        cz = caixa.resize((max(1, int(caixa.width * k)), max(1, int(caixa.height * k))))
        im.paste(cz, (int(W / 2 - cz.width / 2), int(620 - cz.height / 2)), cz)
    # contagem: anel que esvazia + número; depois a referência
    rest = 5 - (s - conta0); cy = 870
    if s >= conta0:
        if rest > 0:
            c = COR_NIVEL['FÁCIL'] if rest > 3 else (COR_NIVEL['MÉDIA'] if rest > 1.5 else COR_NIVEL['DIFÍCIL'])
            pulso = 1 + 0.12 * max(0, 1 - ((s - conta0) % 1) * 4)
            d.ellipse((W / 2 - 85, cy - 85, W / 2 + 85, cy + 85), fill=(25, 10, 55))
            d.arc((W / 2 - 85, cy - 85, W / 2 + 85, cy + 85), -90, -90 + 360 * rest / 5, fill=c, width=16)
            texto(d, (W / 2, cy), str(math.ceil(rest)), F(int(90 * pulso)), borda=0)
        else:
            texto(d, (W / 2, cy), ref, F(46), OURO)
    # alternativas: cada uma desliza da direita quando a narradora a lê
    for j, a in enumerate(alts):
        e = back((s - alt_t[j] + 0.1) / 0.4)
        if e <= 0: continue
        x0 = 110 + (1 - e) * 900; y0 = 1010 + j * 140; x1 = x0 + 860
        fundo_c, letra_c, txt_c, esc = BRANCO, ROXO, ROXO, 0
        if rest <= 0:
            u = s - conta0 - 5
            if j == certa: fundo_c, letra_c, txt_c = COR_NIVEL['FÁCIL'], (20, 110, 60), BRANCO; esc = 14 * math.sin(min(1, u / 0.35) * math.pi)
            else: fundo_c, letra_c, txt_c = (150, 135, 180), (110, 95, 140), (225, 220, 235)
        d.rounded_rectangle((x0 - esc, y0 - esc, x1 + esc, y0 + 115 + esc), 58, fill=fundo_c, outline=(20, 8, 45), width=5)
        d.ellipse((x0 + 12, y0 + 12, x0 + 103, y0 + 103), fill=letra_c)
        texto(d, (x0 + 57, y0 + 58), 'ABCD'[j], F(52), BRANCO, borda=0)
        texto(d, (x0 + 135, y0 + 58), a, F(52), txt_c, anc='lm', borda=0)
        if rest <= 0 and j == certa: check(d, x1 - 60, y0 + 58, 26, BRANCO)
    return im

# ---------- áudio: narração + jingle original em Dó maior (I–V–vi–IV), 112 bpm, tique-taque e "plim" ----------
def nota(m, dur, tipo='sino', vol=0.3):
    n = int(SR * dur); tt = np.arange(n) / SR; fq = 440 * 2 ** ((m - 69) / 12)
    if tipo == 'sino': w = np.sin(2 * np.pi * fq * tt) + 0.35 * np.sin(2 * np.pi * 2 * fq * tt) + 0.15 * np.sin(2 * np.pi * 3 * fq * tt); env = np.exp(-tt * 5)
    else: w = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * fq * tt)); env = np.exp(-tt * 3)
    return w * env * np.minimum(1, tt * 200) * vol

def soma(buf, x, t):
    o = int(t * SR); buf[o:o + len(x)] += x[:max(0, len(buf) - o)]

def audio():
    mus = np.zeros(int(SR * (T + 1))); b = 60 / 112
    acordes = [48, 43, 45, 41]  # C G Am F (graves)
    tema = [64, 67, 69, 67, 64, 62, 60, 62, 64, 67, 72, 71, 69, 67, 64, 67,   # melodia original, 2 compassos por linha
            65, 69, 72, 69, 67, 64, 62, 64, 65, 64, 62, 60, 62, 64, 67, 72]
    k = 0
    while k * b < T:
        soma(mus, nota(acordes[int(k // 4) % 4], b * 0.9, 'baixo', 0.35), k * b)
        for e in range(2):
            soma(mus, nota(tema[int(k * 2 + e) % len(tema)], b * 0.5, 'sino', 0.16), k * b + e * b / 2)
            soma(mus, np.random.default_rng(int(k * 2 + e)).normal(0, 1, 1500) * np.exp(-np.arange(1500) / 200) * 0.05, k * b + e * b / 2 + b / 4)  # chimbal
        k += 1
    fx, vz = np.zeros_like(mus), np.zeros_like(mus)
    for t, a in FALAS: soma(vz, a, t)
    for i, (t0, _, _, conta0) in enumerate(SEG):
        soma(fx, np.random.default_rng(i).normal(0, 1, 9000) * np.sin(np.linspace(0, np.pi, 9000)) * 0.12, t0)  # "vush" de entrada
        for sec in range(5): soma(fx, nota(96 if sec >= 2 else 91, 0.08, 'sino', 0.35 if sec >= 2 else 0.25), t0 + conta0 + sec)  # tique
        for n_, m in enumerate((84, 88, 91, 96)): soma(fx, nota(m, 0.6, 'sino', 0.3), t0 + conta0 + 5 + n_ * 0.07)  # plim da certa
    # música abaixa sob a voz e na contagem (pro tique aparecer)
    g = np.where(np.abs(vz) > 0.01, 0.3, 1.0)
    for t0, _, _, conta0 in SEG: g[int((t0 + conta0) * SR):int((t0 + conta0 + 5) * SR)] = 0.55
    g = np.convolve(g, np.ones(8820) / 8820, mode='same')
    mix = vz / (np.abs(vz).max() + 1e-9) + 0.5 * mus * g + fx; mix = mix / np.abs(mix).max() * 0.9
    caminho = os.path.join(WORK, 'mix.wav')
    with wave.open(caminho, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return caminho

if __name__ == '__main__':
    wav = audio(); saida = os.path.join(AQUI, 'esboco.mp4')
    for nome, t in (('ola', INTRO_T[0] + 0.5), ('capa', INTRO_T[2] + 0.6), ('contagem', SEG[0][0] + SEG[0][3] + 2.2),
                    ('resposta', SEG[0][0] + SEG[0][3] + 5.6), ('dificil', SEG[4][0] + SEG[4][3] + 5.6)):
        quadro(t).save(os.path.join(AQUI, f'quadro_{nome}.png'))
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
                           '-af', 'loudnorm=I=-14:TP=-1.5', '-c:a', 'aac', '-b:a', '192k', '-shortest', saida], stdin=subprocess.PIPE)
    for fr in range(int(T * FPS)): ff.stdin.write(quadro(fr / FPS).convert('RGB').tobytes())
    ff.stdin.close(); assert ff.wait() == 0
    print(saida, f'{T:.1f}s')
