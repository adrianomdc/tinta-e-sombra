"""Curto (teaser do longo de 09/12) — Roanoke: a palavra CROATOAN. Publicação: 09/12/2026 12:00.
Fontes: National Park Service; Encyclopedia Virginia; NCpedia."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Mais de 100 colonos sumiram e deixaram só uma palavra #shorts",
    descricao=("Em 1590, John White voltou à colônia inglesa de Roanoke e não encontrou ninguém. Só a palavra CROATOAN entalhada num poste. "
               "O mistério completo está no vídeo longo de hoje, às 19h, no canal.\n\n"
               "Fontes: National Park Service; Encyclopedia Virginia; NCpedia.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #misterio #roanoke"),
    tags=["história", "roanoke", "croatoan", "colônia perdida", "mistérios", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Mais de cem pessoas sumiram. E deixaram só uma palavra.",
              "Mais de *100 pessoas* sumiram. E deixaram *só uma palavra*.", en="Over 100 people vanished. And left just one word.")
    d.chao(s, 80, 1000, G)
    for k, x in enumerate((180, 360, 540, 720, 900)):
        with s.at(x, G): b.boneco(s, 320 if k % 2 else 360, 'medo', 'baixo', preencher=True)
    s.text("?", 'mao', 200, (540, 500), RED)
    S.append(s)

    s = Scene("Mil quinhentos e oitenta e sete. Famílias inglesas chegam à ilha de Roanoke, na América do Norte. O governador, John White, volta à Inglaterra para buscar suprimentos.",
              "*1587*: famílias inglesas em *Roanoke*. John White volta à Inglaterra.", en="1587: English families at Roanoke. John White sails home.")
    d.chao(s, 80, 1000, G)
    with s.at(700, G - 10): d.navio(s, 420)
    with s.at(260, G): b.boneco(s, 400, 'triste', 'baixo', chapeu='cartola')
    S.append(s)

    s = Scene("Por causa da guerra com a Espanha, ele só consegue voltar três anos depois.",
              "Por causa da guerra com a Espanha, só volta *3 anos depois*.", en="Because of the war with Spain, he returns 3 years later.")
    with s.at(540, G, 1.2): d.calendario(s, 360, '1587-1590')
    S.append(s)

    s = Scene("A vila está vazia. Nenhum corpo. Só uma palavra entalhada num poste: CROATOAN.",
              "Vila vazia. Num poste: *CROATOAN*.", en="Empty village. On a post: CROATOAN.", hit=True)
    d.chao(s, 80, 1000, G)
    with s.at(700, G): d.poste_entalhado(s, 760, 'CROATOAN')
    with s.at(300, G): b.boneco(s, 420, 'surpreso', 'apontar', chapeu='cartola')
    S.append(s)

    s = Scene("Eles tinham combinado: se partissem em perigo, desenhariam uma cruz. Não havia cruz.",
              "Se fosse perigo, haveria *uma cruz*. *Não havia*.", en="Danger meant a cross. There was none.")
    s.s([(540, 450), (540, 950)], 10, RED); s.s([(380, 600), (700, 600)], 10, RED)
    s.s([(330, 420), (750, 980)], 9); s.s([(750, 420), (330, 980)], 9)
    S.append(s)

    S.append(cena_final('short',
        gancho="Para onde eles foram? O mistério completo está no vídeo longo de hoje, às dezenove horas.",
        gancho_leg="Para onde foram? Vídeo longo *hoje às 19h*.",
        gancho_en="Where did they go? Long video today at 7 PM."))
    return S
