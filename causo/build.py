"""Gera os vídeos de uma semana do Causo de Pescador.

  python build.py semanas/2026-12-07.py --amostra [--so NOME]   # quadros de conferência em work/<nome>/
  python build.py semanas/2026-12-07.py [--so NOME]             # out/<nome>.mp4 (+ _thumb.jpg e _capitulos.txt nos longos)
NOME = 2026-12-07_longo_roda-de-causo-1 ou 2026-12-07_curto_lampiao.
"""
import sys, os, importlib.util
from motor import F, render, capa, vozes

def falas_longo(sem, lg):
    out = [F('narr', lg['abertura'], lg['titulo_tela'], lg.get('abertura_en', 'A fishing tall-tale round!'), cena='titulo',
             l1='RODA DE', l2='CAUSO', sub=lg['sub'], prop=sem.CAUSOS[lg['causos'][0]].prop)]
    for i, key in enumerate(lg['causos']):
        c = sem.CAUSOS[key]
        cap = F('narr', f'Causo número {i + 1}: {c.titulo}.', f'Causo nº {i + 1}', c.en, cena='capitulo',
                num=f'CAUSO Nº {i + 1}', nome=c.titulo.upper(), prop=c.prop)
        cap.capitulo = c.titulo
        out += [cap] + c.falas
        if i == 1:
            out.append(F('narr', 'Tá gostando da prosa? Então se inscreve no canal, deixa o joinha e manda esse vídeo pro seu cumpadi pescador!',
                         'Tá gostando? *INSCREVE AÍ!*', 'Enjoying it? Subscribe!', cena='cta'))
    out.append(F('narr', 'E por hoje é só, que o peixe tá esperando. Curte, compartilha e se inscreve, sô! Até a próxima roda de causo.',
                 '', '', cena='fim', l1='ATÉ A PRÓXIMA!', l2='Curte, compartilha e se inscreve!'))
    return out

def falas_curto(sem, sh):
    # sem cartão final: o Short termina na piada e volta pro começo (loop); chamada pra Roda só na descrição
    return [f for f in sem.CAUSOS[sh['causo']].falas if not f.so_longo]

def gancho(titulo):
    """Título do Short vira o texto fixo no alto: sem emoji/#shorts, palavras em CAIXA ALTA em amarelo."""
    t = ''.join(ch for ch in titulo.replace('#shorts', '').replace('…', '...') if ord(ch) < 0x2000).strip()
    return ' '.join(f'*{w}*' if len(w.strip('!?.,…')) > 1 and w.strip('!?.,…').isupper() else w for w in t.split())

def main():
    path = sys.argv[1]; amostra = '--amostra' in sys.argv
    so = sys.argv[sys.argv.index('--so') + 1] if '--so' in sys.argv else None
    spec = importlib.util.spec_from_file_location('semana', path); sem = importlib.util.module_from_spec(spec); spec.loader.exec_module(sem)
    os.makedirs('out', exist_ok=True)
    trabalhos = [(f"{lg['data']}_longo_{lg['slug']}", 'longo', falas_longo(sem, lg), lg) for lg in sem.LONGOS]
    trabalhos += [(f"{sh['data']}_curto_{sh['slug']}", 'short', falas_curto(sem, sh), sh) for sh in sem.SHORTS]
    if '--vozes' in sys.argv:  # gera todas as falas da semana de uma vez, antes dos renders em paralelo
        return vozes([f for t in trabalhos for f in t[2]])
    for nome, fmt, falas, meta in trabalhos:
        if so and so != nome:
            continue
        marcas, T = render(falas, fmt, os.path.join('out', nome + '.mp4'), os.path.join('work', nome), amostra,
                           topo=gancho(meta['titulo']) if fmt == 'short' else None)
        print(f'{nome}: {T:.1f}s' + (' (amostra)' if amostra else ''))
        if fmt == 'longo' and not amostra:
            caps = [(st, getattr(fa, 'capitulo')) for st, fa in marcas if hasattr(fa, 'capitulo')]
            linhas = ['00:00 Abertura'] + [f'{int(st // 60):02d}:{int(st % 60):02d} {nome_c}' for st, nome_c in caps]
            open(os.path.join('out', nome + '_capitulos.txt'), 'w').write('\n'.join(linhas) + '\n')
            th = meta['thumb']
            capa(sem.CAUSOS[th['causo']].falas[th.get('fala', -1)], th['palavras'], th.get('vermelha'), os.path.join('out', nome + '_thumb.jpg'), 'work')

if __name__ == '__main__':
    main()
