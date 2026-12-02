"""Longo — A Colônia Perdida de Roanoke (1587–1590). Publicação: 09/12/2026 19:00.
Fontes: National Park Service (1587: The Lost Colony; The 1590 voyage; Major theories; Archeology at Fort Raleigh);
Encyclopedia Virginia (Roanoke Colonies); NCpedia (Roanoke Colony); National Geographic (The Lost Colony of Roanoke);
Phys.org / UNC (2012, símbolo de forte sob remendo no mapa de John White).
Checagem: o número de colonos varia (115 a 118). Pedras de Dare e relatos de massacre tratados como não confirmados."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final, cta_meio

FORMATO = 'longo'
YOUTUBE = dict(
    titulo="Por Que Ninguém Achou a Colônia de Roanoke? O Mistério de CROATOAN | Tinta & Sombra",
    descricao=("Em 1590, John White voltou à colônia inglesa de Roanoke e não encontrou ninguém: só a palavra CROATOAN entalhada num poste. "
               "Mais de 100 homens, mulheres e crianças tinham sumido, entre eles a neta dele, Virginia Dare. "
               "Conheça o mistério da colônia perdida, o que os arqueólogos já acharam e por que ele continua sem solução.\n\n"
               "{capitulos}\n\n"
               "Fontes: National Park Service; Encyclopedia Virginia; NCpedia; National Geographic; Universidade da Carolina do Norte.\n\n"
               "Inscreva-se no Tinta & Sombra, curta e compartilhe.\n\n#historia #misterio #roanoke"),
    tags=["história", "roanoke", "colônia perdida", "croatoan", "mistérios da história", "virginia dare", "história em desenho"],
)
G = 800

def white(sc, x, h=440, expr='neutro', pose='baixo', flip=False):
    with sc.at(x, G): b.boneco(sc, h, expr, pose, chapeu='cartola', flip=flip)

def colonos(sc, x0, x1, n, h=300, expr='feliz'):
    for k in range(n):
        x = x0 + (x1 - x0) * k / max(1, n - 1)
        hh = h * (0.7 if k % 3 == 2 else 1)
        with sc.at(x, G): b.boneco(sc, hh, expr, 'baixo' if k % 2 else 'frente', chapeu='cartola' if k % 4 == 0 else None)

def mapa_costa(sc):
    """Mapa da costa da Carolina do Norte: Roanoke e Croatoan."""
    with sc.at(960, 440): d.mapa_moldura(sc, 1200, 700)
    d.costa(sc, [(560, 140), (600, 260), (580, 380), (640, 500), (620, 640), (700, 760)])
    sc.s(bez((900, 160), (960, 300), (990, 420), (1000, 520), 16), 4)          # ilhas-barreira
    sc.s(bez((1000, 540), (1020, 600), (1080, 660), (1200, 700), 16), 4)
    sc.s(arc(860, 380, 30, 50, 0, 360, 20), 4)                                 # Roanoke
    sc.text("ROANOKE", 'mao', 46, (760, 330), RED)
    sc.text("CROATOAN", 'mao', 46, (1180, 620), RED)
    sc.text("ATLÂNTICO", 'mao', 50, (1350, 300))

def cenas():
    S = []
    s = Scene("Essa história quase foi apagada. Agosto de mil quinhentos e noventa. Um homem desembarca numa ilha da América do Norte, procurando a filha, a neta e mais de cem pessoas.",
              "*Agosto de 1590*. Um homem procura a filha, a neta e *mais de 100 pessoas*.", en="August 1590. A man searches for his daughter, his granddaughter and over 100 people.")
    d.chao(s, 160, 1760, G)
    with s.at(1350, G - 10, 1.1): d.navio(s, 380)
    white(s, 650, 460, 'pensativo', 'queixo')
    s.text("1590", 'mao', 110, (960, 150), RED)
    S.append(s)

    s = Scene("A vila está vazia. As casas foram desmontadas. Não há corpos, nem sinais de luta.",
              "A vila está *vazia*. Sem corpos, sem sinais de luta.", en="The village is empty. No bodies, no signs of a fight.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.palicada(s, 900, 260)
    white(s, 400, 400, 'surpreso', 'baixo')
    b.interrogacoes(s, 1250, 300, 1.2, 3)
    S.append(s)

    s = Scene("Só uma palavra, entalhada num poste: CROATOAN.",
              "Só uma palavra, num poste: *CROATOAN*.", en="Just one word, carved on a post: CROATOAN.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(1150, G): d.poste_entalhado(s, 680, 'CROATOAN')
    white(s, 650, 420, 'surpreso', 'apontar')
    S.append(s)

    s = Scene("O que aconteceu com a colônia perdida de Roanoke? E por que, mais de quatrocentos anos depois, ninguém tem certeza?",
              "O que aconteceu com *a colônia perdida de Roanoke*?", en="What happened to the lost colony of Roanoke?")
    with s.at(960, G): b.boneco(s, 520, 'pensativo', 'queixo')
    b.interrogacoes(s, 1220, 220, 1.4, 3)
    S.append(s)

    # ---- contexto ----
    s = Scene("Vamos abrir o mapa. Costa da atual Carolina do Norte. Uma fileira de ilhas estreitas protege o continente do Atlântico.",
              "Costa da atual *Carolina do Norte*: uma fileira de ilhas estreitas.", en="Coast of today's North Carolina: a row of narrow islands.")
    s.capitulo = "Uma ilha no fim do mundo"
    mapa_costa(s)
    S.append(s)

    s = Scene("Entre elas, a ilha de Roanoke. E, mais ao sul, uma ilha chamada Croatoan, onde hoje fica Hatteras.",
              "*Roanoke*. E, mais ao sul, *Croatoan*, a atual Hatteras.", en="Roanoke. And further south, Croatoan, today's Hatteras.", keep=True)
    d.seta(s, 870, 440, 1150, 580)
    S.append(s)

    s = Scene("Ali viviam povos de língua algonquina havia séculos. E, no fim do século dezesseis, a Inglaterra queria o que a Espanha já tinha: colônias no Novo Mundo.",
              "A Inglaterra queria o que a Espanha já tinha: *colônias no Novo Mundo*.", en="England wanted what Spain already had: colonies in the New World.")
    with s.at(960, 430): d.globo(s, 260)
    with s.at(560, G): b.boneco(s, 420, 'malvado', 'apontar', chapeu='coroa')
    with s.at(1400, G): b.boneco(s, 380, 'confiante', 'cintura', chapeu='coroa', flip=True)
    s.text("INGLATERRA", 'mao', 44, (560, 300)); s.text("ESPANHA", 'mao', 44, (1400, 340))
    S.append(s)

    s = Scene("O homem por trás do plano era Sir Walter Raleigh, um favorito da rainha Elizabeth Primeira.",
              "Por trás do plano: *Sir Walter Raleigh*, favorito da rainha *Elizabeth I*.", en="Behind the plan: Sir Walter Raleigh, favorite of Queen Elizabeth I.")
    d.chao(s, 160, 1760, G)
    with s.at(650, G): b.boneco(s, 460, 'confiante', 'frente', chapeu='cartola')
    with s.at(1250, G): b.boneco(s, 480, 'feliz', 'baixo', chapeu='coroa', flip=True)
    S.append(s)

    s = Scene("Em mil quinhentos e oitenta e cinco, uma primeira expedição deixou cento e oito homens em Roanoke. Faltou comida, as relações com os povos locais azedaram, e eles foram embora no ano seguinte.",
              "Em *1585*, 108 homens tentaram. Faltou comida, e eles *foram embora*.", en="In 1585, 108 men tried. Food ran out, and they left.")
    d.chao(s, 160, 1760, G)
    with s.at(500, G): d.casa(s, 260, 200)
    for x in (900, 1080):
        with s.at(x, G): b.boneco(s, 360, 'triste', 'ombros', chapeu='capacete')
    with s.at(1450, G - 10, .9): d.navio(s, 360)
    S.append(s)

    s = Scene("Pouco depois, outra frota deixou quinze homens para guardar o lugar. Ninguém sabia, mas aquilo era um mau presságio.",
              "Outra frota deixou *15 homens* de guarda. Um *mau presságio*.", en="Another fleet left 15 men to guard it. A bad omen.")
    d.chao(s, 160, 1760, G)
    with s.at(700, G): d.multidao(s, 600, 8, 160)
    with s.at(1400, G - 10, .9): d.navio(s, 360)
    s.text("15", 'mao', 120, (700, 360), RED)
    S.append(s)

    # ---- os colonos ----
    s = Scene("Mas Raleigh não desistiu. Em mil quinhentos e oitenta e sete, partiram famílias inteiras: homens, mulheres e crianças. Algo entre cento e quinze e cento e dezoito pessoas.",
              "Em *1587*, famílias inteiras: entre *115 e 118 pessoas*.", en="In 1587, whole families: between 115 and 118 people.")
    s.capitulo = "Os colonos de 1587"
    d.chao(s, 160, 1760, G)
    colonos(s, 300, 1600, 7, 320)
    s.text("115–118", 'mao', 100, (960, 180), RED)
    S.append(s)

    s = Scene("O governador era John White, um artista que já tinha desenhado a região e os povos dali numa viagem anterior.",
              "O governador: *John White*, um artista.", en="The governor: John White, an artist.")
    white(s, 650, 480, 'feliz', 'frente')
    with s.at(1150, 560, 1.2): d.livro(s, 300)
    S.append(s)

    s = Scene("A filha dele, Eleanor, estava grávida, e viajava com o marido, Ananias Dare.",
              "A filha, *Eleanor*, estava grávida. Viajava com o marido, *Ananias Dare*.", en="His daughter, Eleanor, was pregnant. She traveled with her husband, Ananias Dare.")
    d.chao(s, 160, 1760, G)
    with s.at(800, G): b.boneco(s, 400, 'apaixonado', 'abraco_proprio')
    with s.at(1100, G): b.boneco(s, 440, 'feliz', 'baixo', flip=True)
    b.coracao(s, 950, 300, 26)
    S.append(s)

    s = Scene("O destino combinado nem era Roanoke. Era a baía de Chesapeake, mais ao norte. Mas o piloto se recusou a seguir viagem, e deixou todos ali.",
              "O destino era *Chesapeake*. Mas o piloto se recusou a seguir e *deixou todos em Roanoke*.", en="The goal was Chesapeake. But the pilot refused to go on and left them at Roanoke.")
    with s.at(560, G): b.boneco(s, 420, 'bravo', 'cintura', chapeu='bone')
    b.balao(s, 640, 190, 'DAQUI NÃO PASSO!', 54, cauda=(-30, 90))
    with s.at(1300, G - 10): d.navio(s, 420)
    S.append(s)

    s = Scene("E encontraram o forte abandonado. Dos quinze homens deixados ali, nenhum foi encontrado vivo.",
              "O forte estava *abandonado*. Dos 15 homens, *nenhum vivo*.", en="The fort was abandoned. Of the 15 men, none alive.")
    d.chao(s, 160, 1760, G)
    with s.at(900, G): d.palicada(s, 700, 220)
    with s.at(1450, G): d.vela(s, 200)
    colonos(s, 300, 420, 2, 300, 'medo')
    S.append(s)

    s = Scene("Mesmo assim, a vida começou. E em dezoito de agosto de mil quinhentos e oitenta e sete, nasceu Virginia Dare, neta de John White. É lembrada como a primeira criança inglesa nascida nas Américas.",
              "*18/08/1587*: nasce *Virginia Dare*, 1ª criança inglesa nascida nas Américas.", en="Aug 18, 1587: Virginia Dare is born, the first English child born in the Americas.")
    s.s(arc(960, 600, 220, 110, 0, 180, 30) + [(740, 600)], 5)
    s.s([(760, 690), (740, G)], 4); s.s([(1160, 690), (1180, G)], 4)
    s.s(circle(900, 560, 34, 16), 4); b.desenhar_rosto(s, 900, 560, 34, 'dormindo')
    b.zzz(s, 980, 470)
    white(s, 1450, 420, 'apaixonado', 'abraco_proprio', flip=True)
    s.text("18/08/1587", 'mao', 70, (960, 260), RED)
    S.append(s)

    s = Scene("Mas os suprimentos eram poucos. Os colonos pediram que White voltasse à Inglaterra para buscar ajuda. Ele hesitou, mas acabou indo.",
              "Faltavam suprimentos. White *voltou à Inglaterra* para buscar ajuda.", en="Supplies were short. White sailed back to England for help.")
    d.chao(s, 160, 1760, G)
    with s.at(1480, G - 10): d.navio(s, 400)
    white(s, 1150, 420, 'triste', 'baixo', flip=True)
    colonos(s, 300, 800, 4, 300, 'triste')
    S.append(s)

    s = Scene("Antes de partir, combinaram um código. Se mudassem de lugar, escreveriam o destino numa árvore. Se partissem em perigo, desenhariam uma cruz.",
              "O código: o destino entalhado numa árvore. Em perigo, *uma cruz*.", en="The code: the destination carved on a tree. If in danger, a cross.")
    with s.at(600, G): d.arvore(s, 520)
    s.text("DESTINO", 'mao', 50, (600, 200), RED)
    s.text("?", 'mao', 60, (600, 640))
    with s.at(1300, G): d.arvore(s, 520)
    s.s([(1300, 560), (1300, 700)], 6, RED); s.s([(1250, 600), (1350, 600)], 6, RED)
    s.text("PERIGO", 'mao', 50, (1300, 200), RED)
    S.append(s)

    S.append(cta_meio('longo'))

    # ---- a espera ----
    s = Scene("White achava que voltaria em poucos meses. Ele estava enganado.",
              "White achava que voltaria *em poucos meses*. Estava *enganado*.", en="White thought he'd be back in a few months. He was wrong.")
    s.capitulo = "Três anos de espera"
    white(s, 650, 460, 'confiante', 'joinha')
    with s.at(1250, 640): d.ampulheta(s, 340)
    S.append(s)

    s = Scene("Em mil quinhentos e oitenta e oito, a Armada espanhola ameaçou a Inglaterra. Os navios foram retidos para a defesa do país.",
              "Em *1588*, a *Armada espanhola*. Os navios ficaram retidos.", en="In 1588, the Spanish Armada. Ships were held back.", hit=True)
    s.s(wavy(160, 1760, 760, 6, 90), 3)
    for k, x in enumerate((400, 750, 1100, 1450)):
        with s.at(x, 750, .8 + .1 * (k % 2)): d.navio(s, 360)
    s.text("1588", 'mao', 110, (960, 150), RED)
    S.append(s)

    s = Scene("Uma pequena missão de socorro chegou a partir, mas foi atacada no mar e voltou. Do outro lado do oceano, ninguém sabia o que os colonos estavam vivendo.",
              "O socorro foi *atacado no mar* e voltou.", en="The relief mission was attacked at sea and turned back.")
    white(s, 500, 440, 'chorando', 'cabeca')
    s.s(wavy(800, 1760, 600, 8, 80), 3)
    s.text("?", 'mao', 220, (1300, 380), RED)
    S.append(s)

    s = Scene("Passou um ano. Passaram dois. Só em mil quinhentos e noventa White conseguiu lugar num navio rumo à América.",
              "Só em *1590* White conseguiu voltar.", en="Only in 1590 could White return.")
    with s.at(600, G, 1.0): d.calendario(s, 300, '1590')
    with s.at(1250, G - 10): d.navio(s, 460)
    S.append(s)

    # ---- croatoan ----
    s = Scene("Em dezoito de agosto de mil quinhentos e noventa, ele finalmente pisou em Roanoke. Era o dia do terceiro aniversário da neta.",
              "*18 de agosto de 1590*: o dia do *3º aniversário* da neta.", en="August 18, 1590: his granddaughter's 3rd birthday.")
    s.capitulo = "CROATOAN"
    d.chao(s, 160, 1760, G)
    white(s, 600, 460, 'feliz', 'cima')
    for k in range(3):
        with s.at(1150 + k * 110, G - 120, .6): d.vela(s, 200)
    s.s(rect(1080, G - 120, 380, 120), 4)
    S.append(s)

    s = Scene("Não havia ninguém para recebê-lo.", "Não havia *ninguém*.", en="There was no one.", hit=True)
    d.chao(s, 160, 1760, G)
    white(s, 960, 420, 'triste', 'baixo')
    for x in (400, 1500):
        with s.at(x, G): d.arvore(s, 360)
    S.append(s)

    s = Scene("As casas tinham sido desmontadas. Uma paliçada de troncos cercava o lugar vazio.",
              "As casas, *desmontadas*. Uma paliçada cercava o vazio.", en="Houses taken down. A palisade around emptiness.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.palicada(s, 1300, 300)
    S.append(s)

    s = Scene("Numa árvore, três letras: C, R, O.", "Numa árvore, três letras: *CRO*.", en="On a tree, three letters: CRO.")
    with s.at(960, G): d.arvore(s, 640)
    s.text("CRO", 'mao', 80, (960, 640), RED)
    white(s, 500, 400, 'surpreso', 'apontar')
    S.append(s)

    s = Scene("E no poste da entrada, a palavra inteira: CROATOAN. White procurou a cruz combinada. Não havia cruz.",
              "No poste: *CROATOAN*. E *nenhuma cruz*.", en="On the post: CROATOAN. And no cross.")
    d.chao(s, 160, 1760, G)
    with s.at(900, G): d.poste_entalhado(s, 680, 'CROATOAN')
    s.s([(1300, 300), (1300, 560)], 6, RED); s.s([(1210, 380), (1390, 380)], 6, RED)
    s.s([(1180, 270), (1420, 590)], 7); s.s([(1420, 270), (1180, 590)], 7)
    S.append(s)

    s = Scene("Para White, era quase um alívio. A mensagem parecia clara: eles tinham ido para Croatoan, a ilha de Manteo, um aliado dos ingleses.",
              "Para White, a mensagem era clara: foram para *Croatoan*.", en="To White, the message was clear: they went to Croatoan.")
    mapa_costa(s)
    d.seta(s, 870, 440, 1150, 580)
    S.append(s)

    s = Scene("Ele tentou ir até lá. Mas uma tempestade castigou o navio, e os capitães decidiram voltar para casa.",
              "Uma *tempestade* impediu a busca. O navio voltou.", en="A storm stopped the search. The ship turned back.")
    s.s(wavy(160, 1760, 700, 14, 70), 4); s.s(wavy(160, 1760, 740, 10, 90), 3)
    with s.at(960, 690): d.navio(s, 420)
    with s.at(700, 220): d.nuvem(s, 300)
    with s.at(1250, 200): d.nuvem(s, 300)
    s.s([(980, 260), (930, 360), (990, 360), (940, 470)], 5, RED)
    S.append(s)

    s = Scene("John White nunca mais pisou na América. E nunca mais viu a filha nem a neta.",
              "John White *nunca mais* viu a filha nem a neta.", en="John White never saw his daughter or granddaughter again.")
    white(s, 700, 460, 'chorando', 'baixo')
    s.s(rect(1100, 300, 360, 440), 6); s.s(rect(1130, 330, 300, 380), 2)
    S.append(s)

    # ---- hipóteses ----
    s = Scene("Desde então, a pergunta ficou no ar. E as respostas se multiplicaram. A primeira hipótese é a mais simples: os colonos foram para Croatoan e passaram a viver com o povo local.",
              "Hipótese 1: foram para Croatoan e *se misturaram* ao povo local.", en="Theory 1: they went to Croatoan and joined the local people.")
    s.capitulo = "As hipóteses"
    d.chao(s, 160, 1760, G)
    colonos(s, 400, 800, 3, 340)
    for x in (1100, 1300, 1500):
        with s.at(x, G): b.boneco(s, 340, 'feliz', 'frente', flip=True)
    s.text("1", 'mao', 120, (960, 170), RED)
    S.append(s)

    s = Scene("Em Hatteras, arqueólogos acharam objetos europeus daquela época. Mas nenhuma casa ou túmulo que prove a presença dos colonos.",
              "Em Hatteras: *objetos europeus*. Mas nenhuma prova definitiva.", en="At Hatteras: European objects. But no definitive proof.")
    d.chao(s, 160, 1760, G)
    with s.at(600, G): b.boneco(s, 420, 'pensativo', 'queixo', chapeu='bone')
    with s.at(900, G): d.pa(s, 300)
    s.s(rect(1150, 620, 400, 120), 4)
    for x in (1220, 1330, 1450):
        s.s(circle(x, 680, 22, 12), 3)
    S.append(s)

    s = Scene("Um anel achado ali, celebrado como se fosse de ouro, revelou-se de latão em dois mil e dezessete.",
              "Um anel celebrado como *ouro*... era de *latão*.", en="A ring hailed as gold... was brass.")
    s.s(circle(800, 450, 130, 40), 10); s.s(circle(800, 450, 100, 40), 3)
    s.text("OURO?", 'mao', 70, (800, 230)); s.s([(700, 210), (900, 250)], 6, RED)
    s.text("LATÃO, 2017", 'mao', 70, (1350, 450), RED)
    S.append(s)

    s = Scene("A segunda hipótese aponta para o interior. Em dois mil e doze, pesquisadores do Museu Britânico notaram um remendo num mapa de John White. Debaixo dele, havia o símbolo de um forte.",
              "Hipótese 2: sob um *remendo* no mapa de White, o *símbolo de um forte*.", en="Theory 2: under a patch on White's map, the symbol of a fort.", hit=True)
    mapa_costa(s)
    s.s(rect(600, 520, 120, 100), 4); s.fill(rect(600, 520, 120, 100), PAPER, 255)
    s.s([(660, 530), (670, 560), (700, 570), (670, 580), (660, 610), (650, 580), (620, 570), (650, 560), (660, 530)], 4, RED); s.fill([(660, 530), (670, 560), (700, 570), (670, 580), (660, 610), (650, 580), (620, 570), (650, 560), (660, 530)], RED, 200)
    s.text("2", 'mao', 120, (300, 170), RED)
    S.append(s)

    s = Scene("Escavações começaram na região. Há achados, mas nada ligado com certeza aos colonos perdidos.",
              "Há achados, mas *nada com certeza*.", en="There are finds, but nothing certain.")
    d.chao(s, 160, 1760, G)
    with s.at(700, G): b.boneco(s, 420, 'pensativo', 'queixo', chapeu='bone')
    with s.at(1250, G): d.balanca(s, 380)
    S.append(s)

    s = Scene("Há ainda pedras com supostas mensagens de Eleanor, consideradas fraude pela maioria dos estudiosos. E relatos sombrios de que os colonos teriam sido mortos, que nunca foram confirmados.",
              "Pedras com mensagens? *Fraude*. Relatos de massacre? *Nunca confirmados*.", en="Message stones? Fake. Massacre reports? Never confirmed.")
    with s.at(600, G, .7): d.pedra_inscrita(s, 420, 560)
    s.text("FRAUDE?", 'mao', 70, (600, 230), RED)
    with s.at(1300, 560, 1.2): d.pergaminho(s, 300, 260, linhas=4)
    s.text("?", 'mao', 160, (1500, 330), RED)
    S.append(s)

    s = Scene("Quando os ingleses fundaram Jamestown, em mil seiscentos e sete, ainda procuraram os colonos. Não os encontraram.",
              "Em *1607*, os ingleses de Jamestown procuraram. *Nada*.", en="In 1607, the English at Jamestown searched. Nothing.")
    d.chao(s, 160, 1760, G)
    for x in (500, 760):
        with s.at(x, G): b.boneco(s, 380, 'pensativo', 'apontar', chapeu='capacete')
    for x in (1150, 1400, 1650):
        with s.at(x, G): d.arvore(s, 300)
    S.append(s)

    # ---- fechamento ----
    s = Scene("Talvez a palavra CROATOAN nunca tenha sido um enigma. Talvez fosse só um endereço.",
              "Talvez CROATOAN não fosse um enigma. Talvez fosse *um endereço*.", en="Maybe CROATOAN wasn't a riddle. Maybe it was an address.")
    s.capitulo = "Um endereço, não um enigma"
    s.s(rect(660, 300, 600, 360), 5); s.s([(660, 300), (960, 500), (1260, 300)], 4)
    s.text("CROATOAN", 'mao', 80, (960, 580), RED)
    S.append(s)

    s = Scene("Para os ingleses, sumir era morrer. Para os colonos, talvez fosse só sobreviver de outro jeito, com outro povo.",
              "Sumir era morrer? Ou só *sobreviver de outro jeito*?", en="Was vanishing dying? Or surviving another way?")
    d.chao(s, 160, 1760, G)
    s.s([(960, 120), (960, G)], 3)
    with s.at(560, G): d.tumulo(s, 200)
    for x in (1200, 1400, 1600):
        with s.at(x, G): b.boneco(s, 320, 'feliz', 'cima')
    S.append(s)

    s = Scene("E Virginia Dare, a primeira criança inglesa nascida nas Américas, continua sem um fim conhecido. Será que ela cresceu falando outra língua, com outro nome?",
              "*Virginia Dare* cresceu com outro nome, em outra língua?", en="Did Virginia Dare grow up with another name, in another language?")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): b.boneco(s, 300, 'pensativo', 'baixo')
    b.interrogacoes(s, 1100, 380, 1.2, 3)
    S.append(s)

    s = Scene("Na sexta, a noite em que um único homem, diante de um alarme nuclear, decidiu não acreditar na máquina.",
              "*Sexta, 19h*: o homem que *não acreditou* num alarme nuclear.", en="Friday, 7 PM: the man who didn't believe a nuclear alarm.")
    with s.at(1200, G): d.tela_radar(s, 520, [(.3, -.3), (.5, -.1)], 'LANÇAMENTO')
    with s.at(550, G): b.boneco(s, 440, 'pensativo', 'queixo', chapeu='bone')
    S.append(s)

    S.append(cena_final('longo'))
    S[0].capitulo = 'Introdução'
    return S

def _thumb():
    t = Scene("")
    d.chao(t, 60, 1150, 900)
    with t.at(330, 900): b.boneco(t, 560, 'panico', 'cabeca', chapeu='cartola')
    with t.at(820, 900): d.poste_entalhado(t, 760, 'CROATOAN')
    return t

THUMB = dict(palavras=['ELES', 'SUMIRAM'], vermelha='SUMIRAM', cena=_thumb)
