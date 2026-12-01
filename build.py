"""Gera um vídeo a partir de um roteiro em videos/*.py.

  python build.py videos/2026-12-07_curto_onda-de-melaco.py            -> out/<nome>.mp4 (+ out/<nome>_thumb.jpg nos longos)
  python build.py videos/<arquivo>.py --amostra                         -> quadros JPG de conferência em work/<nome>/

O roteiro define: FORMATO ('short' | 'longo'), cenas() -> lista de Scene,
e (nos longos) THUMB = dict(palavras=[...], vermelha='...', cena=<função que devolve uma Scene em coordenadas 1920x1080, desenho à esquerda de x=1150>).
"""
import sys, os, importlib.util, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tinta import engine

path = sys.argv[1]
nome = os.path.splitext(os.path.basename(path))[0]
spec = importlib.util.spec_from_file_location(nome, path)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
fmt = mod.FORMATO
scenes = mod.cenas()
work = os.path.join('work', nome); os.makedirs('out', exist_ok=True)
t0 = time.time()
if '--amostra' in sys.argv:
    from tinta import tts
    os.makedirs(work, exist_ok=True)
    _, lens = tts.narrate([s.narr for s in scenes], work)
    for s, L in zip(scenes, lens): s.dur = max(s.min_dur, L + s.pad)
    engine.render_scenes(scenes, fmt, work, sample={i: [int(max(0.5, s.dur - 1.2) * 30)] for i, s in enumerate(scenes)})
    print('amostras em', work)
else:
    out = engine.build_video(scenes, fmt, os.path.join('out', nome + '.mp4'), work)
    if os.path.getsize(out) > 95e6:
        import subprocess
        tmp = out + '.small.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '27',
                        '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', tmp], check=True)
        os.replace(tmp, out)
    print('vídeo:', out, f'{os.path.getsize(out) / 1e6:.1f} MB')
    # capítulos: marque a cena que abre cada capítulo com sc.capitulo = 'Título'
    t, caps = 0.0, []
    for s in scenes:
        if getattr(s, 'capitulo', None):
            caps.append(f"{int(t // 60):02d}:{int(t % 60):02d} {s.capitulo}")
        t += s.dur
    if caps:
        if not caps[0].startswith('00:00'):
            caps.insert(0, '00:00 Introdução')
        open(os.path.join('out', nome + '_capitulos.txt'), 'w').write('\n'.join(caps) + '\n')
        print('capítulos:', ' | '.join(caps))
    if getattr(mod, 'THUMB', None):
        t = mod.THUMB
        print('thumb:', engine.build_thumbnail(t['cena'](), t['palavras'], t.get('vermelha'), os.path.join('out', nome + '_thumb.jpg')))
print(f'tempo: {time.time() - t0:.0f}s')
