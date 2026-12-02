"""Curto (2º corte do longo de 09/12) — O forte escondido no mapa de John White. Publicação: 10/12/2026 12:00.
Fontes: Phys.org / UNC (2012, 'Early map of Virginia reveals plans for a fort'); National Geographic; National Park Service."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Um remendo num mapa de 400 anos escondia uma pista de Roanoke #shorts",
    descricao=("Em 2012, pesquisadores do Museu Britânico examinaram um mapa desenhado por John White, o governador da colônia perdida de Roanoke. "
               "Debaixo de um remendo, havia o símbolo de um forte no interior. Seria para lá que os colonos foram? "
               "O vídeo completo já está no canal.\n\n"
               "Fontes: Universidade da Carolina do Norte; National Geographic; National Park Service.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #misterio #roanoke"),
    tags=["história", "roanoke", "colônia perdida", "mapa", "mistérios", "shorts"],
)
G = 1150

def mapa(s):
    with s.at(540, 720): d.mapa_moldura(s, 860, 760)
    d.costa(s, [(260, 420), (300, 560), (270, 700), (330, 860), (310, 1000)])
    s.s(bez((640, 420), (700, 600), (720, 760), (760, 960), 16), 4)
    s.s(arc(520, 640, 26, 44, 0, 360, 20), 4)
    s.text("ROANOKE", 'mao', 40, (520, 560), RED)

def cenas():
    S = []
    s = Scene("Este mapa tem mais de quatrocentos anos. Foi desenhado por John White, o governador da colônia perdida de Roanoke.",
              "Um mapa de *mais de 400 anos*, desenhado por *John White*.", en="A map over 400 years old, drawn by John White.")
    mapa(s)
    S.append(s)

    s = Scene("Em mil quinhentos e noventa, White voltou à colônia e não achou ninguém. Só a palavra CROATOAN num poste.",
              "Em *1590*, a colônia estava vazia. Só *CROATOAN* num poste.", en="In 1590, the colony was empty. Just CROATOAN on a post.")
    d.chao(s, 80, 1000, G)
    with s.at(700, G): d.poste_entalhado(s, 720, 'CROATOAN')
    with s.at(300, G): b.boneco(s, 420, 'triste', 'baixo', chapeu='cartola')
    S.append(s)

    s = Scene("Em dois mil e doze, pesquisadores do Museu Britânico examinaram o mapa contra a luz. E notaram dois remendos de papel.",
              "Em *2012*, examinaram o mapa *contra a luz*: havia *remendos*.", en="In 2012, they held the map to the light: there were patches.")
    mapa(s)
    s.s(rect(300, 780, 130, 110), 4); s.fill(rect(300, 780, 130, 110), PAPER, 255)
    S.append(s)

    s = Scene("Debaixo de um deles, havia o símbolo de um forte, no interior do continente.",
              "Debaixo de um deles: o *símbolo de um forte*.", en="Under one of them: the symbol of a fort.", hit=True)
    mapa(s)
    s.s([(365, 790), (376, 824), (410, 835), (376, 846), (365, 880), (354, 846), (320, 835), (354, 824), (365, 790)], 5, RED)
    s.fill([(365, 790), (376, 824), (410, 835), (376, 846), (365, 880), (354, 846), (320, 835), (354, 824), (365, 790)], RED, 200)
    d.seta(s, 500, 660, 400, 800)
    S.append(s)

    s = Scene("Seria para lá que os colonos foram? Escavações acharam objetos, mas nada provado. O mistério continua.",
              "Os colonos foram *para lá*? Ainda *ninguém provou*.", en="Did the colonists go there? No one has proved it.")
    d.chao(s, 80, 1000, G)
    with s.at(300, G): b.boneco(s, 420, 'pensativo', 'queixo', chapeu='bone')
    with s.at(560, G): d.pa(s, 300)
    b.interrogacoes(s, 760, 640, 1.3, 3)
    S.append(s)

    S.append(cena_final('short',
        gancho="O mistério completo da colônia de Roanoke já está no canal.",
        gancho_leg="O vídeo completo *já está no canal*!",
        gancho_en="The full video is already on the channel!"))
    return S
