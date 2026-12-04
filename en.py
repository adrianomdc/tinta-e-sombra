"""Faixa de áudio em inglês para um vídeo já renderizado (YouTube: "Áudio em vários idiomas").

  python en.py videos/<arquivo>.py      -> out/<nome>_en.mp3 (+ out/<nome>_en.txt com título e descrição em inglês)

Lê videos/<nome>_en.txt:
  # title
  <título em inglês>
  # description
  <descrição em inglês; {capitulos} vira os capítulos com os nomes em inglês do bloco # chapters>
  # chapters            (só nos longos; um nome por linha, na ordem dos capítulos)
  # narration
  <uma linha por cena, na mesma ordem de cenas(), incluindo CTA e encerramento>
O tempo de cada cena vem dos arquivos work/<nome>/sceneNNN.mp4 do vídeo publicado, então a faixa casa com o vídeo.
"""
import sys, os, re, subprocess, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tinta import engine, tts

VOICE, SPEED, LANG = 'am_michael', 1.0, 'en-us'

def secoes(path):
    out, cur = {}, None
    for ln in open(path, encoding='utf-8').read().splitlines():
        m = re.match(r'#\s*(title|description|chapters|narration)\s*$', ln)
        if m:
            cur = m.group(1); out[cur] = []
        elif cur:
            out[cur].append(ln)
    return {k: '\n'.join(v).strip() for k, v in out.items()}

def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True, check=True).stdout)

path = sys.argv[1]
nome = os.path.splitext(os.path.basename(path))[0]
spec = importlib.util.spec_from_file_location(nome, path); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
scenes = mod.cenas()
sec = secoes(os.path.join('videos', nome + '_en.txt'))
linhas = [l.strip() for l in sec['narration'].splitlines() if l.strip()]
assert len(linhas) == len(scenes), f'{len(linhas)} linhas em inglês para {len(scenes)} cenas'
work = os.path.join('work', nome)
arqs = [os.path.join(work, f'scene{i:03d}.mp4') for i in range(len(scenes))]
if all(map(os.path.exists, arqs)):
    for sc, f in zip(scenes, arqs):
        sc.dur = dur(f)
else:  # vídeo renderizado em outra sessão: refaz a narração em português (determinística) só para medir as cenas
    os.makedirs(work, exist_ok=True)
    engine.durar(scenes, tts.narrate([sc.narr for sc in scenes], work)[1])

enw = os.path.join(work, 'en'); os.makedirs(enw, exist_ok=True)
wavs, lens = tts.narrate(linhas, enw, VOICE, SPEED, LANG)
for i, (sc, L) in enumerate(zip(scenes, lens)):
    folga = sc.dur - (0.55 if i == 0 else 0.3) - 0.25
    if L > folga:  # fala mais rápido só nessa cena para não invadir a próxima
        sp = SPEED * L / folga
        os.makedirs(os.path.join(enw, f'r{i}'), exist_ok=True)
        while True:  # a velocidade do Kokoro não é linear: sobe até caber
            sp = min(1.4, sp + 0.04)
            w, l2 = tts.narrate([linhas[i]], os.path.join(enw, f'r{i}'), VOICE, round(sp, 2), LANG)
            if l2[0] <= folga or sp >= 1.4:
                break
        wavs[i], lens[i] = w[0], l2[0]
        print(f'  cena {i}: {L:.1f}s em {sc.dur:.1f}s -> velocidade {sp:.2f}' + ('  (AINDA LONGA: encurte a frase)' if l2[0] > folga else ''))

wav = os.path.join(enw, 'audio_en.wav')
engine.synth_audio(scenes, [], wavs, wav)  # shortcut: sem o ruído de pena das janelas de desenho; bem discreto na mixagem
mp3 = os.path.join('out', nome + '_en.mp3')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5', '-c:a', 'libmp3lame', '-b:a', '192k', mp3], check=True)
v = next((p for p in (os.path.join('out', nome + '.mp4'), *sys.argv[2:]) if os.path.exists(p)), '')
if os.path.exists(v):
    assert abs(dur(mp3) - dur(v)) < 0.5, f'áudio {dur(mp3):.1f}s x vídeo {dur(v):.1f}s'

ts = lambda s: f'{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d},{int(s % 1 * 1000):03d}'
st, srt = 0.0, []
for i, (sc, L, txt) in enumerate(zip(scenes, lens, linhas)):
    a = st + (0.55 if i == 0 else 0.3)
    srt.append(f'{i + 1}\n{ts(a)} --> {ts(min(a + L, st + sc.dur))}\n{txt}\n')
    st += sc.dur
open(os.path.join('out', nome + '_en.srt'), 'w', encoding='utf-8').write('\n'.join(srt))

desc = sec.get('description', '')
if '{capitulos}' in desc:
    t, pt = 0.0, []
    for sc in scenes:
        if getattr(sc, 'capitulo', None):
            pt.append(f"{int(t // 60):02d}:{int(t % 60):02d}")
        t += sc.dur
    if pt and pt[0] != '00:00':
        pt.insert(0, '00:00')
    en = [l.strip() for l in sec.get('chapters', '').splitlines() if l.strip()]
    assert len(en) == len(pt), f'{len(en)} capítulos em inglês para {len(pt)}'
    desc = desc.replace('{capitulos}', '\n'.join(p + ' ' + e for p, e in zip(pt, en)))
open(os.path.join('out', nome + '_en.txt'), 'w', encoding='utf-8').write(sec['title'] + '\n\n' + desc + '\n')
print('ok:', mp3, f'{dur(mp3):.1f}s')
