"""Motor de vídeo do canal Tinta & Sombra.

Desenho a nanquim traço por traço sobre papel envelhecido, legendas,
narração (Kokoro, voz pm_alex) e trilha ambiente sintetizada.

Formatos:
  'short' -> 1080x1920 (vertical). Área de desenho: x 80..1000, y 260..1200. Legenda em y 1300..1720.
  'longo' -> 1920x1080 (horizontal). Área de desenho: x 160..1760, y 70..820. Legenda em y 850..1060.
"""
import math, random, subprocess, os, json, shutil
from contextlib import contextmanager
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.expanduser('~/.cache/tinta')
FONTS = os.path.join(CACHE, 'fonts')

INK = (26, 26, 26)
RED = (139, 30, 30)
PAPER = (244, 239, 228)   # papel creme claro (estilo doodle)
GOO = (59, 34, 24)      # marrom escuro para manchas/fluidos
SHADE = (59, 47, 47)    # marrom de sombra/vinheta
FPS, SS = 30, 2

FORMATS = {
    'short': dict(W=1080, H=1920, cap_y=1290, cap_h=440, cap_size=70, cap_w=920, cap_lh=80, en_size=44, en_lh=52),
    'longo': dict(W=1920, H=1080, cap_y=848, cap_h=220, cap_size=52, cap_w=1640, cap_lh=58, en_size=36, en_lh=42),
}

def font(kind, size):
    f = {'normal': 'fell.woff', 'italico': 'fell-i.woff', 'sc': 'fellsc.woff', 'mao': 'mao.woff'}[kind]
    return ImageFont.truetype(os.path.join(FONTS, f), size)

# ---------------- geometria ----------------
def resample(pts, step=5):
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(L / step))
        for i in range(1, n + 1):
            out.append((x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n))
    return out

def jitter(pts, seed, amp=1.6):
    r = random.Random(seed)
    ph = [r.uniform(0, 6.28) for _ in range(4)]
    return [(x + amp * math.sin(i * 0.21 + ph[0]) + amp * 0.5 * math.sin(i * 0.53 + ph[1]),
             y + amp * math.sin(i * 0.17 + ph[2]) + amp * 0.5 * math.sin(i * 0.47 + ph[3]))
            for i, (x, y) in enumerate(pts)]

def bez(p0, p1, p2, p3, n=24):
    return [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t**2*p2[0]+t**3*p3[0],
             (1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t**2*p2[1]+t**3*p3[1]) for t in [i/n for i in range(n+1)]]

def arc(cx, cy, rx, ry, a0, a1, n=40):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def circle(cx, cy, r, n=40):
    return arc(cx, cy, r, r, 0, 360, n)

def rect(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]

def wavy(x0, x1, y, amp=6, per=90):
    return [(x, y + amp * math.sin(x / per * 6.28)) for x in range(int(x0), int(x1) + 1, 8)]

def line(x0, y0, x1, y1):
    return [(x0, y0), (x1, y1)]

# ---------------- cena ----------------
class Scene:
    """Uma cena = uma frase narrada + o que é desenhado durante ela.

    narr:    texto falado (números POR EXTENSO, para a voz não tropeçar)
    caption: legenda em português (pode ter algarismos; *palavra* fica vermelha). None = usa narr.
    en:      a mesma legenda em inglês (linha menor, abaixo). Obrigatória em todas as cenas com legenda.
    keep:    True continua o desenho da cena anterior em vez de limpar a página.
    hit:     True toca um impacto grave no início da cena.
    """
    def __init__(self, narr, caption=None, en=None, keep=False, hit=False, min_dur=3.0, pad=1.0):
        self.narr, self.caption, self.en, self.keep, self.hit = narr, caption, en, keep, hit
        self.min_dur, self.pad = min_dur, pad
        self.strokes, self.fills, self.texts = [], [], []
        self._t = [(0.0, 0.0, 1.0)]
        self.dur = None

    @contextmanager
    def at(self, dx=0, dy=0, s=1.0):
        """Desenha um bloco deslocado/escalado: with sc.at(500, 300, 0.6): desenhos.navio(sc, ...)"""
        ox, oy, os_ = self._t[-1]
        self._t.append((ox + dx * os_, oy + dy * os_, os_ * s))
        try:
            yield self
        finally:
            self._t.pop()

    def _map(self, pts):
        dx, dy, s = self._t[-1]
        return [(dx + x * s, dy + y * s) for x, y in pts]

    def s(self, pts, w=4, color=INK):
        """Traço (lista de pontos). w = espessura em px."""
        sc = self._t[-1][2]
        self.strokes.append((self._map(pts), max(1, round(w * (0.5 + 0.5 * sc))), color))
        return self

    def fill(self, poly, color=GOO, alpha=190):
        """Preenchimento que aparece suavemente depois dos traços já feitos até aqui."""
        self.fills.append((self._map(poly), color, alpha, len(self.strokes)))
        return self

    def text(self, txt, kind='sc', size=72, pos=(0, 0), color=INK, anchor='mm'):
        """Texto que surge (fade) depois dos traços já feitos até aqui."""
        self.texts.append((txt, kind, size, self._map([pos])[0], color, anchor, len(self.strokes)))
        return self

# ---------------- render ----------------
def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def make_paper(W, H, seed=7):
    rng = np.random.default_rng(seed)
    base = np.ones((H, W, 3), np.float32) * np.array(PAPER, np.float32)
    n = rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) - 128
    base += (n * 0.35 + rng.normal(0, 4, (H, W)).astype(np.float32))[..., None]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2)
    v = np.clip((d - 0.6) / 0.6, 0, 1) ** 1.8 * 0.38
    base = base * (1 - v[..., None]) + np.array(SHADE, np.float32) * v[..., None]
    return Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')

def _wrap(d, words, fnt, maxw):
    lines, cur = [], []
    for w in words:
        test = ' '.join(x for x, _ in cur + [w])
        if cur and d.textlength(test, font=fnt) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines

def _parse(text):
    words, red = [], False
    for tok in text.split():
        starts = tok.startswith('*')
        r = red or starts
        clean = tok.replace('*', '')
        ends = tok.rstrip('.,;:!?…"»)').endswith('*')
        words.append((clean, r))
        red = r and not ends
    return words

def caption_img(text, fmt, en=None):
    """Legenda bilíngue: português grande (com *destaques* em vermelho) e inglês menor, abaixo."""
    F = FORMATS[fmt]
    img = Image.new('RGBA', (F['W'], F['cap_h']), (0, 0, 0, 0))
    if not text:
        return img
    d = ImageDraw.Draw(img)
    fpt, fen = font('mao', F['cap_size']), font('mao', F['en_size'])
    pt_lines = _wrap(d, _parse(text), fpt, F['cap_w'])
    en_lines = _wrap(d, [(w.replace('*', ''), False) for w in (en or '').split()], fen, F['cap_w']) if en else []
    gap = 10 if en_lines else 0
    total = F['cap_lh'] * len(pt_lines) + gap + F['en_lh'] * len(en_lines)
    y = max(0, (F['cap_h'] - total) // 2)
    for ln in pt_lines:
        x = (F['W'] - d.textlength(' '.join(w for w, _ in ln), font=fpt)) / 2
        for w, r in ln:
            d.text((x, y), w, font=fpt, fill=(RED if r else INK) + (255,))
            x += d.textlength(w + ' ', font=fpt)
        y += F['cap_lh']
    y += gap
    for ln in en_lines:
        t = ' '.join(w for w, _ in ln)
        d.text(((F['W'] - d.textlength(t, font=fen)) / 2, y), t, font=fen, fill=(95, 85, 80, 255))
        y += F['en_lh']
    return img

def nib_cursor(frame, x, y):
    d = ImageDraw.Draw(frame)
    d.line([(x + 30, y - 40), (x + 150, y - 190)], fill=(40, 30, 25), width=16)
    d.polygon([(x, y), (x + 14, y - 34), (x + 36, y - 58), (x + 52, y - 36), (x + 30, y - 12)], fill=INK)
    d.line([(x + 4, y - 4), (x + 30, y - 34)], fill=PAPER, width=2)

def alpha_mul(img, a):
    if a >= 0.999:
        return img
    r, g, b, al = img.split()
    return Image.merge('RGBA', (r, g, b, al.point(lambda v: int(v * a))))

def render_scenes(scenes, fmt, workdir, sample=None):
    """Renderiza cada cena num .mp4 em workdir. sample={indice_cena: [frames]} salva só JPGs para conferir."""
    F = FORMATS[fmt]; W, H = F['W'], F['H']
    paper = make_paper(W, H)
    os.makedirs(workdir, exist_ok=True)
    ink = None
    fills_done, texts_done = [], []
    windows, t_global = [], 0.0
    files = []
    for si, sc in enumerate(scenes):
        if not sc.keep or ink is None:
            ink = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
            fills_done, texts_done = [], []
        prep = []
        for i, (pts, w, color) in enumerate(sc.strokes):
            p = jitter(resample(pts, 5), si * 1000 + i)
            p = [(x * SS, y * SS) for x, y in p]
            segl = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])]
            prep.append([p, w, color, segl, sum(segl), 0])
        total = sum(x[4] for x in prep) or 1.0
        draw_t = min(4.5, sc.dur * 0.62)
        windows.append((t_global + 0.2, t_global + 0.2 + draw_t) if prep else None)
        fill_items = []
        for poly, color, alpha, idx in sc.fills:
            im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(im).polygon(poly, fill=color + (alpha,))
            fill_items.append([im, idx, None])
        text_items = []
        for txt, kind, size, pos, color, anchor, idx in sc.texts:
            im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(im).text(pos, txt, font=font(kind, size), fill=color + (255,), anchor=anchor)
            text_items.append([im, idx, None])
        cap = caption_img(sc.caption if sc.caption is not None else sc.narr, fmt, sc.en)
        nframes = int(round(sc.dur * FPS))
        dr = ImageDraw.Draw(ink)
        want_frames = None if sample is None else set(sample.get(si, []))
        tmp = os.path.join(workdir, f'scene{si:03d}.tmp.mp4')
        final = os.path.join(workdir, f'scene{si:03d}.mp4')
        proc = None
        if sample is None:
            proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                                     '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                                     '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        ink_small, base_cache = None, None
        for fi in range(nframes):
            t = fi / FPS
            prog = ease((t - 0.2) / draw_t) * total
            acc, tip, done, changed = 0.0, None, 0, False
            for st in prep:
                p, w, color, segl, L, drawn = st
                want = max(0.0, min(L, prog - acc))
                if want > 0:
                    k, s_ = 0, 0.0
                    while k < len(segl) and s_ + segl[k] <= want:
                        s_ += segl[k]; k += 1
                    if k > drawn:
                        seg = p[max(0, drawn):k + 1]
                        if len(seg) >= 2:
                            dr.line(seg, fill=color + (255,), width=w * SS, joint='curve')
                            if w >= 4:
                                dr.line([(x + 2.5, y - 1.5) for x, y in seg], fill=color + (255,), width=max(1, w * SS // 3))
                            changed = True
                        st[5] = k
                    if want < L - 1.0:
                        tip = p[min(k, len(p) - 1)]
                if prog >= acc + L - 0.5:
                    done += 1
                acc += L
            for it in fill_items + text_items:
                if done >= it[1] and it[2] is None:
                    it[2] = t
            if proc is None and fi not in want_frames:
                continue
            if changed or ink_small is None:
                ink_small = ink.resize((W, H), Image.BILINEAR)
                base_cache = None
            animating = any(it[2] is not None and t - it[2] < 0.85 for it in fill_items + text_items)
            if base_cache is None or animating:
                frame = paper.copy()
                for im in fills_done:
                    frame.alpha_composite(im)
                for it in fill_items:
                    if it[2] is not None:
                        frame.alpha_composite(alpha_mul(it[0], ease((t - it[2]) / 0.8)))
                frame.alpha_composite(ink_small)
                for im in texts_done:
                    frame.alpha_composite(im)
                for it in text_items:
                    if it[2] is not None:
                        frame.alpha_composite(alpha_mul(it[0], ease((t - it[2]) / 0.6)))
                if not animating:
                    base_cache = frame.copy()
            else:
                frame = base_cache.copy()
            frame.alpha_composite(alpha_mul(cap, ease((t - 0.1) / 0.35)), (0, F['cap_y']))
            if tip is not None:
                nib_cursor(frame, tip[0] / SS, tip[1] / SS)
            if si == len(scenes) - 1 and t > sc.dur - 0.8:
                frame.alpha_composite(Image.new('RGBA', (W, H), (20, 15, 12, int(255 * ease((t - (sc.dur - 0.8)) / 0.8)))))
            if si == 0 and t < 0.4:
                frame.alpha_composite(Image.new('RGBA', (W, H), (20, 15, 12, int(255 * (1 - ease(t / 0.4))))))
            rgb = frame.convert('RGB')
            if proc is not None:
                proc.stdin.write(rgb.tobytes())
            else:
                rgb.save(os.path.join(workdir, f'amostra_c{si}_q{fi}.jpg'), quality=88)
        if proc is not None:
            proc.stdin.close()
            if proc.wait() != 0:
                raise RuntimeError(f'ffmpeg falhou na cena {si}')
            os.replace(tmp, final)
            files.append(final)
        fills_done += [it[0] for it in fill_items]
        texts_done += [it[0] for it in text_items]
        t_global += sc.dur
        print(f'  cena {si + 1}/{len(scenes)} ok', flush=True)
    return files, windows

# ---------------- áudio ----------------
def synth_audio(scenes, windows, narr_wavs, out_wav, sr=44100):
    import soundfile as sf
    durs = [sc.dur for sc in scenes]
    T = sum(durs); n = int(sr * T); t = np.arange(n) / sr
    starts = np.cumsum([0] + durs[:-1])
    rng = np.random.default_rng(3)
    def band(x, lo, hi):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X[(f < lo) | (f > hi)] = 0
        return np.fft.irfft(X, len(x))
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * t / 9)
    drone = (0.5 * np.sin(2 * np.pi * 55 * t) + 0.3 * np.sin(2 * np.pi * 82.4 * t + 1) + 0.15 * np.sin(2 * np.pi * 110.3 * t)) * lfo
    air = band(rng.normal(0, 1, n), 60, 400); air /= np.abs(air).max()
    scr = band(rng.normal(0, 1, n), 2500, 7000); scr /= np.abs(scr).max()
    gate = np.zeros(n)
    flut = np.repeat(rng.uniform(0.2, 1, int(T * 12) + 2), sr // 12 + 1)[:n]
    for wdw in windows:
        if not wdw:
            continue
        i, j = int(wdw[0] * sr), min(n, int(wdw[1] * sr))
        if j - i < sr * 0.4:
            continue
        g = np.ones(j - i); r = int(0.15 * sr); g[:r] = np.linspace(0, 1, r); g[-r:] = np.linspace(1, 0, r); gate[i:j] = g
    hits = np.zeros(n)
    for sc, st in zip(scenes, starts):
        if sc.hit:
            i = int(st * sr); m = min(int(2.5 * sr), n - i); tt = np.arange(m) / sr
            hits[i:i + m] += 0.45 * np.sin(2 * np.pi * (48 - 12 * tt) * tt) * np.exp(-tt * 1.8)
    voice = np.zeros(n)
    for k, (st, wav) in enumerate(zip(starts, narr_wavs)):
        a, vsr = sf.read(wav)
        if a.ndim > 1:
            a = a.mean(axis=1)
        a = np.interp(np.arange(int(len(a) * sr / vsr)) * vsr / sr, np.arange(len(a)), a)
        i = int((st + (0.55 if k == 0 else 0.3)) * sr); j = min(n, i + len(a)); voice[i:j] += a[:j - i]
    voice /= max(1e-6, np.abs(voice).max())
    win = int(0.3 * sr)
    env = np.convolve(np.abs(voice), np.ones(win) / win, 'same')
    duck = 1 - 0.55 * np.clip(env / 0.08, 0, 1)
    music = (0.10 * drone + 0.05 * air + 0.035 * scr * gate * flut) * duck + hits
    mix = 0.85 * voice + 0.6 * music / max(1e-6, np.abs(music).max())
    fade = np.ones(n); fi = int(0.6 * sr); fo = int(1.2 * sr)
    fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
    mix *= fade; mix /= np.abs(mix).max() * 1.05
    sf.write(out_wav, mix.astype(np.float32), sr)

# ---------------- pipeline completo ----------------
def durar(scenes, lens):
    """Duração de cada cena a partir da narração (também usada pela faixa em inglês)."""
    for i, (sc, L) in enumerate(zip(scenes, lens)):
        if i == 0:
            sc.dur = round(L + 1.3, 2)
        elif i == len(scenes) - 1:
            sc.dur = round(L + 2.6, 2)
        else:
            sc.dur = round(max(sc.min_dur, L + sc.pad), 2)

def build_video(scenes, fmt, out_mp4, workdir):
    from . import tts
    os.makedirs(workdir, exist_ok=True)
    wavs, lens = tts.narrate([sc.narr for sc in scenes], workdir)
    durar(scenes, lens)
    print(f'  narração: {sum(lens):.1f}s; vídeo: {sum(sc.dur for sc in scenes):.1f}s', flush=True)
    files, windows = render_scenes(scenes, fmt, workdir)
    lst = os.path.join(workdir, 'lista.txt')
    with open(lst, 'w') as fh:
        fh.writelines(f"file '{os.path.abspath(f)}'\n" for f in files)
    vid = os.path.join(workdir, 'video.mp4'); aud = os.path.join(workdir, 'audio.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
    synth_audio(scenes, windows, wavs, aud)
    tmp = out_mp4 + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', aud, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-14:TP=-1.5', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out_mp4)
    return out_mp4

def build_thumbnail(scene, words, red_word, out_png):
    """Thumbnail 1280x720: o desenho da cena (formato 'longo', reduzido) à esquerda + até 3 palavras grandes à direita."""
    W, H = 1920, 1080
    # Amplia o desenho para ocupar a metade esquerda: em tamanho de miniatura, desenho pequeno some.
    xs = [x for pts, _, _ in scene.strokes for x, _ in pts]; ys = [y for pts, _, _ in scene.strokes for _, y in pts]
    k = min(1080 / max(1, max(xs) - min(xs)), 960 / max(1, max(ys) - min(ys)))
    tx = lambda x, y: (40 + (x - min(xs)) * k + (1080 - (max(xs) - min(xs)) * k) / 2, 60 + (y - min(ys)) * k + (960 - (max(ys) - min(ys)) * k) / 2)
    img = make_paper(W, H, seed=11)
    ink = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(ink)
    fl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for poly, color, alpha, _ in scene.fills:
        ImageDraw.Draw(fl).polygon([tx(x, y) for x, y in poly], fill=color + (min(255, alpha + 60),))
    for i, (pts, w, color) in enumerate(scene.strokes):
        p = [(x * SS, y * SS) for x, y in (tx(*q) for q in jitter(resample(pts, 5), i))]
        d.line(p, fill=color + (255,), width=int((w * 2.6 + 3) * SS), joint='curve')  # traço grosso: legível em 320 px
    img.alpha_composite(fl); img.alpha_composite(ink.resize((W, H), Image.BILINEAR))
    dr = ImageDraw.Draw(img)
    for txt, kind, size, pos, color, anchor, _ in scene.texts:  # textos da cena (ex.: CROATOAN no poste)
        dr.text(tx(*pos), txt, font=font(kind, int(size * k)), fill=color + (255,), anchor=anchor)
    dr.rectangle((1170, 0, 1920, 1080), fill=INK + (255,))  # painel escuro: contraste máximo com o papel
    y = 540 - 115 * len(words)
    for w in words:
        size = 260
        f = font('mao', size)
        while dr.textlength(w.upper(), font=f) > 680 and size > 90:
            size -= 10; f = font('mao', size)
        c = (220, 40, 40) if w == red_word else PAPER
        dr.text((1545, y + 115), w.upper(), font=f, fill=c + (255,), anchor='mm', stroke_width=8, stroke_fill=c + (255,))
        y += 230
    img.convert('RGB').resize((1280, 720), Image.LANCZOS).save(out_png, quality=92)
    return out_png
