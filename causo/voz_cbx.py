"""Gera falas com o Chatterbox Multilingual (roda no venv ~/.cache/tinta/cbx).
Uso: cbx/bin/python voz_cbx.py job.json   — job = [[texto, ref_wav, saida_wav], ...]"""
import json, sys, zlib
import numpy as np, torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

job = json.load(open(sys.argv[1]))
m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
for i, (texto, ref, saida) in enumerate(job):
    melhor = None
    for k in range(4):  # o modelo às vezes corta a fala ou arrasta/inventa no fim: refaz com outra semente
        torch.manual_seed(zlib.crc32(texto.encode()) + k)  # mesma fala, mesmo áudio
        w = m.generate(texto, language_id='pt', audio_prompt_path=ref, exaggeration=0.6, cfg_weight=0.4)
        a = w[0].numpy()
        on = np.flatnonzero(np.abs(a) > 0.02)  # corta silêncio das pontas
        a = a[max(on[0] - 1200, 0):on[-1] + 2400] if len(on) else a
        cps = len(texto) / (len(a) / m.sr)  # fala normal: ~10–16 caracteres por segundo
        if melhor is None or abs(cps - 13) < abs(melhor[1] - 13): melhor = (a, cps)
        if 9.5 <= cps <= 17: break
    a = melhor[0]
    ta.save(saida + '.tmp.wav', torch.from_numpy(a)[None], m.sr)
    import os; os.replace(saida + '.tmp.wav', saida)
    print(f'{i + 1}/{len(job)}', flush=True)
