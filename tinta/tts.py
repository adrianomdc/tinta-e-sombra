"""Narração com Kokoro (código aberto, Apache 2.0), voz pm_alex, português do Brasil."""
import os, hashlib
from .engine import CACHE

MODEL = os.path.join(CACHE, 'kokoro-v1.0.onnx')
VOICES = os.path.join(CACHE, 'voices-v1.0.bin')
VOICE, SPEED = 'pm_alex', 0.92
_k = None

def _kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(MODEL, VOICES)
    return _k

def narrate(texts, workdir, voice=VOICE, speed=SPEED, lang='pt-br'):
    import soundfile as sf
    wavs, lens = [], []
    for i, t in enumerate(texts):
        # o nome inclui o hash do texto: editar a narração de uma cena gera o áudio de novo
        path = os.path.join(workdir, f'narr{i:03d}_{hashlib.md5((voice + str(speed) + t).encode()).hexdigest()[:8]}.wav')
        if not os.path.exists(path):
            a, sr = _kokoro().create(t, voice=voice, speed=speed, lang=lang)
            sf.write(path, a, sr)
        info = sf.info(path)
        wavs.append(path); lens.append(info.frames / info.samplerate)
    return wavs, lens
