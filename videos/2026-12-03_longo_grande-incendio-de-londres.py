"""Longo — O Grande Incêndio de Londres (1666). Publicação: 03/12/2026 19:00.
Fontes: Museum of London (londonmuseum.org.uk); Royal Museums Greenwich; The Gazette; History.com; British Library (Robert Hubert); Historic Royal Palaces; History Hit."""
import math
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final, cta_meio

FORMATO = 'longo'
YOUTUBE = dict(
    titulo="O Incêndio que Destruiu Londres em 1666 (e o Homem Inocente Executado) | Tinta & Sombra",
    descricao=("Em setembro de 1666, um fogo que começou numa padaria destruiu 13 mil casas e 87 igrejas em Londres. "
               "Oficialmente, só seis pessoas morreram. E um homem inocente foi executado pelo crime.\n\n"
               "{capitulos}\n\n"
               "Fontes: Museum of London; Royal Museums Greenwich; The Gazette; History.com; British Library; Historic Royal Palaces.\n\n"
               "Inscreva-se no Tinta & Sombra, curta e compartilhe.\n\n#historia #londres #curiosidades"),
    tags=["história", "grande incêndio de londres", "1666", "samuel pepys", "robert hubert", "história em desenho"],
)
G = 800

def casario(sc, x0=200, n=7, w=170, alt=(200, 250, 230)):
    for k in range(n):
        with sc.at(x0 + k * (w + 20), G): d.casa(sc, w, alt[k % len(alt)])

def catedral(sc, x, s=1.0):
    with sc.at(x, G, s):
        sc.s(rect(-160, -260, 320, 260), 4)
        sc.s(arc(0, -260, 110, 120, 180, 360, 30), 5)
        sc.s([(0, -380), (0, -440)], 4); sc.s([(-20, -415), (20, -415)], 4)
        for xx in (-110, -40, 40, 110):
            sc.s([(xx, -230), (xx, -40)], 3)

def barril(sc, x, y, s=1.0, rotulo="PÓLVORA"):
    sc.s(arc(x, y - 80 * s, 50 * s, 16 * s, 0, 360, 20), 4)
    sc.s(bez((x - 50 * s, y - 80 * s), (x - 62 * s, y - 40 * s), (x - 62 * s, y - 40 * s), (x - 50 * s, y), 10), 4)
    sc.s(bez((x + 50 * s, y - 80 * s), (x + 62 * s, y - 40 * s), (x + 62 * s, y - 40 * s), (x + 50 * s, y), 10), 4)
    sc.s(arc(x, y, 50 * s, 16 * s, 0, 180, 16), 4)
    sc.text(rotulo, 'mao', int(30 * s), (x, y - 40 * s), RED)

def rio(sc, y=700, x0=160, x1=1760):
    sc.s(wavy(x0, x1, y, 6, 90), 3); sc.s(wavy(x0, x1, y + 40, 6, 80), 2); sc.s(wavy(x0, x1, y + 80, 5, 70), 2)

def bote(sc, x, y, s=1.0):
    sc.s([(x - 90 * s, y - 30 * s), (x - 60 * s, y), (x + 60 * s, y), (x + 90 * s, y - 30 * s), (x - 90 * s, y - 30 * s)], 4)

def cenas():
    S = []
    s = Scene("Dois de setembro de mil seiscentos e sessenta e seis. Uma da manhã. Londres dorme.",
              "2 de setembro de *1666*. Uma da manhã. Londres dorme.", en="September 2, 1666. One in the morning. London is asleep.")
    d.chao(s, 160, 1760, G)
    casario(s, 220, 6, 180)
    catedral(s, 1500, .9)
    with s.at(1650, 160): d.lua(s, 50)
    b.zzz(s, 520, 380)
    s.text("LONDRES, 1666", 'sc', 84, (900, 120))
    S.append(s)

    s = Scene("Numa padaria da rua Pudding Lane, uma faísca escapa do forno.",
              "Numa padaria da rua *Pudding Lane*, uma faísca escapa do forno.", en="In a bakery on Pudding Lane, a spark escapes from the oven.")
    with s.at(960, G): d.casa(s, 700, 520)
    s.s(arc(960, 690, 160, 120, 180, 360, 30) + [(1120, 690), (800, 690)], 5)
    with s.at(960, 685, .4): d.chamas(s, 380, 200)
    b.estrelinha(s, 1080, 560, 16); b.estrelinha(s, 1150, 520, 12)
    s.text("PADARIA", 'mao', 54, (960, 360))
    S.append(s)

    s = Scene("Em cinco dias, essa pequena chama vai destruir quase toda a cidade.",
              "Em *5 dias*, essa chama vai destruir quase toda a cidade.", en="In five days, this small flame will destroy almost the entire city.", hit=True)
    d.chao(s, 160, 1760, G)
    casario(s, 220, 7, 170)
    with s.at(960, G, 1.0): d.chamas(s, 1500, 520)
    S.append(s)

    s = Scene("E o mais estranho: oficialmente, só seis pessoas morreram. E um homem foi executado por um crime que não cometeu.",
              "Oficialmente, só *6 mortes*. E um homem foi executado *por um crime que não cometeu*.",
              en="Officially, only six deaths. And a man was executed for a crime he didn't commit.")
    with s.at(600, G, 1.6): d.pergaminho(s, 300, 300, linhas=6)
    s.text("6", 'mao', 220, (600, 430), RED)
    with s.at(1300, G): b.boneco(s, 460, 'triste', 'baixo')
    b.interrogacoes(s, 1450, 220)
    S.append(s)

    s = Scene("Para entender como uma faísca virou uma catástrofe, a gente precisa olhar para a Londres daquele tempo.",
              "Como uma faísca virou uma *catástrofe*?", en="How did a spark become a catastrophe?")
    with s.at(960, G): b.boneco(s, 520, 'pensativo', 'queixo')
    with s.at(1350, 500, .4): d.chamas(s, 300, 200)
    b.interrogacoes(s, 1200, 200, 1.2, 3)
    S.append(s)

    # ---- a cidade de madeira ----
    s = Scene("Londres era uma cidade de madeira. As casas eram coladas umas nas outras, e os andares de cima quase se tocavam por cima das ruas.",
              "Londres era de *madeira*. Casas coladas, andares de cima quase se tocando.", en="London was made of wood. Houses packed together, upper floors almost touching.")
    s.capitulo = "Uma cidade de madeira"
    d.chao(s, 160, 1760, G)
    for k in range(4):
        x = 380 + k * 340
        s.s([(x - 120, G), (x - 120, 420), (x - 160, 380), (x - 160, 200), (x + 160, 200), (x + 160, 380), (x + 120, 420), (x + 120, G)], 4)
        for yy in (300, 520, 660):
            s.s([(x - 120, yy), (x + 120, yy)], 2)
        s.s([(x - 120, 420), (x + 120, 660)], 2); s.s([(x + 120, 420), (x - 120, 660)], 2)
    S.append(s)

    s = Scene("O verão tinha sido muito seco. E perto do rio, os armazéns guardavam piche, cordas, óleo e conhaque.",
              "Verão seco. Armazéns cheios de *piche, cordas, óleo e conhaque*.", en="A dry summer. Warehouses full of tar, rope, oil and brandy.")
    d.chao(s, 160, 1760, G)
    for x, r in ((500, 'PICHE'), (760, 'ÓLEO'), (1020, 'CONHAQUE')):
        barril(s, x, G, 1.3, r)
    with s.at(1350, G): d.garrafa(s, 260)
    s.s(circle(1560, 700, 90, 30), 4); s.s(circle(1560, 700, 40, 20), 3)
    with s.at(400, 200): d.sol(s, 70)
    S.append(s)

    s = Scene("E naquela noite, um vento forte soprava do leste, empurrando o fogo de casa em casa.",
              "E um *vento forte* empurrava o fogo de casa em casa.", en="And a strong wind pushed the fire from house to house.")
    d.chao(s, 160, 1760, G)
    casario(s, 220, 7, 170)
    for y in (180, 250, 320):
        s.s(bez((200, y), (600, y - 50), (1100, y + 50), (1700, y - 10), 30), 3)
    d.seta(s, 1550, 240, 1720, 230)
    with s.at(500, 600, .5): d.chamas(s, 300, 200)
    with s.at(900, 590, .6): d.chamas(s, 300, 200)
    S.append(s)

    # ---- o prefeito ----
    s = Scene("Logo cedo, chamaram o prefeito de Londres, Thomas Bloodworth. Ele olhou o fogo e não se impressionou.",
              "Chamaram o prefeito, *Thomas Bloodworth*. Ele não se impressionou.", en="They called the Lord Mayor, Thomas Bloodworth. He wasn't impressed.")
    s.capitulo = "O prefeito que voltou a dormir"
    d.chao(s, 160, 1760, G)
    with s.at(1300, G): d.casa(s, 380, 300)
    with s.at(1300, 500, .5): d.chamas(s, 400, 240)
    with s.at(700, G): b.boneco(s, 460, 'confiante', 'cintura', chapeu='cartola')
    S.append(s)

    s = Scene("Segundo os relatos, ele disse que até uma mulher conseguiria apagar aquilo. E voltou para a cama.",
              "Disse que *qualquer um apagaria aquilo*… e voltou para a cama.", en="He said anyone could put it out… and went back to bed.")
    with s.at(560, G): b.boneco(s, 420, 'confiante', 'ombros', chapeu='cartola')
    b.balao(s, 620, 160, 'isso não é nada!', 56, cauda=(-20, 80))
    s.s(rect(1050, 560, 520, 120), 4); s.s(rect(1050, 520, 120, 60), 3)
    with s.at(1300, 600): b.boneco(s, 200, 'dormindo', 'baixo')
    b.zzz(s, 1450, 420)
    S.append(s)

    s = Scene("Ele ainda se recusou a derrubar as casas vizinhas para criar um aceiro. Tinha medo de ter que pagar por elas.",
              "Recusou derrubar as casas vizinhas: tinha medo de *pagar por elas*.", en="He refused to pull down nearby houses: he feared having to pay for them.")
    d.chao(s, 160, 1760, G)
    casario(s, 600, 4, 180)
    with s.at(400, G): b.boneco(s, 420, 'bravo', 'cintura', chapeu='cartola')
    b.balao(s, 420, 160, 'quem vai pagar?', 54, cauda=(0, 80))
    S.append(s)

    s = Scene("Foi um erro terrível. Quando o sol nasceu, o fogo já estava fora de controle.",
              "Quando o sol nasceu, o fogo já estava *fora de controle*.", en="By sunrise, the fire was out of control.", hit=True)
    d.chao(s, 160, 1760, G)
    casario(s, 220, 7, 170)
    with s.at(960, G): d.chamas(s, 1550, 560)
    with s.at(1600, 170): d.sol(s, 50)
    S.append(s)

    # ---- o fogo se espalha ----
    s = Scene("Os moradores formavam correntes com baldes de couro. Mas a água era pouca, e o fogo era rápido demais.",
              "Correntes de *baldes de couro*. Mas o fogo era rápido demais.", en="Chains of leather buckets. But the fire was too fast.")
    s.capitulo = "Londres em chamas"
    d.chao(s, 160, 1760, G)
    for k, x in enumerate((360, 520, 680, 840)):
        with s.at(x, G): b.boneco(s, 300, 'medo' if k % 2 else 'bravo', 'frente')
        with s.at(x + 90, G - 150, .35): d.balde(s, 160)
    with s.at(1350, G): d.casa(s, 380, 320)
    with s.at(1350, 560, .8): d.chamas(s, 500, 340)
    S.append(s)

    s = Scene("Quem podia, fugia pelo rio Tâmisa, em barcos carregados com tudo o que conseguiam salvar.",
              "Quem podia fugia pelo *rio Tâmisa*, em barcos lotados.", en="Those who could fled along the Thames in packed boats.")
    rio(s, 620)
    for x in (500, 900, 1300):
        bote(s, x, 640, 1.2)
        with s.at(x - 20, 610, .5): b.boneco(s, 260, 'medo', 'abraco_proprio')
    with s.at(960, 380, .9): d.chamas(s, 1400, 260, preencher=False)
    S.append(s)

    s = Scene("Um jovem funcionário da Marinha, Samuel Pepys, escrevia tudo num diário. Ele correu até o rei para pedir ajuda.",
              "*Samuel Pepys* anotava tudo num diário. E correu até o *rei*.", en="Samuel Pepys wrote everything in a diary. And he ran to the king.")
    d.chao(s, 160, 1760, G)
    with s.at(600, G): b.boneco(s, 420, 'medo', 'correndo', chapeu='cartola')
    with s.at(1250, G): b.boneco(s, 480, 'surpreso', 'baixo', chapeu='coroa', flip=True)
    with s.at(400, 380, .6): d.livro(s, 300)
    s.text("Carlos II", 'mao', 54, (1250, 140))
    S.append(s)

    s = Scene("O rei Carlos Segundo mandou derrubar tudo o que estivesse no caminho das chamas. Mas já era tarde.",
              "O rei mandou *derrubar tudo* no caminho do fogo. Mas já era tarde.", en="The king ordered everything in the fire's path pulled down. But it was too late.")
    with s.at(700, G): b.boneco(s, 500, 'bravo', 'apontar', chapeu='coroa')
    with s.at(1350, G): d.casa(s, 360, 300)
    with s.at(1350, 560, .7): d.chamas(s, 460, 300)
    d.chao(s, 160, 1760, G)
    S.append(s)

    S.append(cta_meio('longo'))

    s = Scene("No dia quatro, Pepys fez algo curioso: cavou um buraco no jardim e enterrou seu vinho e seu queijo parmesão, um item caríssimo na época.",
              "Pepys *enterrou seu queijo parmesão* e seu vinho no jardim.", en="Pepys buried his Parmesan cheese and his wine in the garden.")
    d.chao(s, 160, 1760, G)
    s.s(arc(1050, G, 260, 90, 0, 180, 30), 4); s.fill(arc(1050, G, 260, 90, 0, 180, 30), GOO, 150)
    s.s(arc(1050, G + 30, 120, 40, 0, 360, 30), 4); s.fill(arc(1050, G + 30, 120, 40, 0, 360, 30), (230, 190, 90), 230)
    with s.at(1250, G): d.garrafa(s, 180)
    with s.at(600, G): b.boneco(s, 420, 'medo', 'frente', chapeu='cartola')
    with s.at(780, G): d.pa(s, 280)
    b.balao(s, 600, 160, 'meu queijo não!', 54, cauda=(0, 80))
    S.append(s)

    s = Scene("O fogo chegava a mais de mil e setecentos graus. A velha catedral de São Paulo ardeu, e o chumbo do telhado derreteu pelas ruas.",
              "Mais de *1.700 °C*. A velha catedral de *São Paulo* ardeu.", en="Over 1,700 °C. Old St Paul's Cathedral burned.", hit=True)
    catedral(s, 960, 1.4)
    with s.at(960, 420, 1.0): d.chamas(s, 700, 360)
    d.chao(s, 160, 1760, G)
    with s.at(1600, G): d.termometro(s, 400, 0.95)
    S.append(s)

    s = Scene("O diário de Pepys descreve uma parede de fogo com mais de um quilômetro e meio de comprimento.",
              "Uma *parede de fogo* com mais de 1,5 km.", en="A wall of fire more than 1.5 km long.")
    rio(s, 680)
    with s.at(960, 640, 1.0): d.chamas(s, 1600, 420)
    with s.at(400, 720, .8): d.livro(s, 280)
    S.append(s)

    # ---- como pararam ----
    s = Scene("Então tentaram algo drástico: explodir casas com pólvora, para abrir buracos que o fogo não conseguisse atravessar.",
              "Solução drástica: *explodir casas com pólvora*.", en="A drastic solution: blowing up houses with gunpowder.")
    s.capitulo = "Pólvora e vento"
    d.chao(s, 160, 1760, G)
    barril(s, 500, G, 1.4); barril(s, 680, G, 1.4)
    with s.at(1250, G): d.casa(s, 380, 300)
    for a in range(0, 360, 30):
        c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
        s.s([(1250 + c * 230, 500 + sn * 180), (1250 + c * 320, 500 + sn * 250)], 4, RED)
    b.grito(s, 1250, 140, 'BUM!', 120, RED)
    S.append(s)

    s = Scene("Os soldados da Torre de Londres abriram esses aceiros. E, finalmente, o vento enfraqueceu.",
              "Os aceiros funcionaram. E, finalmente, o *vento enfraqueceu*.", en="The firebreaks worked. And at last, the wind died down.")
    d.chao(s, 160, 1760, G)
    with s.at(500, G): d.castelo(s, 420, 260)
    with s.at(950, G): b.boneco(s, 360, 'confiante', 'joinha', chapeu='capacete')
    for y in (300, 360):
        s.s([(1200, y), (1500, y)], 2)
    s.s(arc(1350, 520, 160, 80, 180, 360, 20), 3)
    S.append(s)

    s = Scene("No dia seis de setembro, o incêndio acabou. Mas o que sobrou de Londres era só cinza e fumaça.",
              "Em *6 de setembro*, o fogo acabou. Sobraram cinzas.", en="On September 6, the fire was over. Only ashes remained.")
    d.chao(s, 160, 1760, G)
    for x in (380, 640, 900, 1160, 1420):
        s.s([(x - 70, G), (x - 60, G - 140), (x - 20, G - 100), (x + 10, G - 180), (x + 60, G - 90), (x + 70, G)], 4)
        with s.at(x, G - 160, .8): d.fumaca(s, 260)
    S.append(s)

    # ---- o tamanho do estrago ----
    s = Scene("Treze mil e duzentas casas foram destruídas. Oitenta e sete igrejas. Quatro quintos da cidade.",
              "*13.200 casas*, *87 igrejas*: quatro quintos da cidade.", en="13,200 houses, 87 churches: four-fifths of the city.")
    s.capitulo = "O tamanho do estrago"
    s.text("13.200", 'mao', 200, (650, 380), RED)
    s.text("87", 'mao', 200, (1300, 380), RED)
    s.text("casas", 'mao', 60, (650, 540)); s.text("igrejas", 'mao', 60, (1300, 540))
    with s.at(650, G, .6): d.casa(s, 200, 160)
    with s.at(1300, G, .6): d.igreja(s, 140, 220)
    S.append(s)

    s = Scene("Cerca de cem mil pessoas ficaram sem casa. Muitas acamparam nos campos ao redor da cidade.",
              "Cerca de *100 mil pessoas* ficaram sem casa.", en="About 100,000 people were left homeless.")
    d.chao(s, 160, 1760, G)
    for x in (500, 900, 1300):
        s.s([(x - 130, G), (x, G - 200), (x + 130, G), (x - 130, G)], 4)
    with s.at(960, G + 20, 1.4): d.multidao(s, 1000, 12, 120)
    S.append(s)

    s = Scene("E aí vem o mistério: os registros oficiais contam só seis mortes.",
              "O mistério: os registros contam *só 6 mortes*.", en="The mystery: the records list only six deaths.", hit=True)
    with s.at(700, G, 1.6): d.livro(s, 340)
    s.text("6", 'mao', 200, (700, 300), RED)
    with s.at(1350, G): b.boneco(s, 460, 'surpreso', 'rosto')
    S.append(s)

    s = Scene("Os historiadores desconfiam desse número. A morte dos mais pobres, provavelmente, nunca foi anotada. E muitos corpos podem ter virado cinza.",
              "A morte dos mais pobres, provavelmente, *nunca foi anotada*.", en="The deaths of the poor were probably never recorded.")
    with s.at(700, G, 1.6): d.livro(s, 340)
    s.s([(520, 600), (880, 540)], 6, RED)
    with s.at(1300, G): d.vela(s, 260)
    S.append(s)

    # ---- o culpado ----
    s = Scene("Agora, Londres queria um culpado. E muita gente desconfiava dos estrangeiros.",
              "Londres queria *um culpado*. E desconfiava dos estrangeiros.", en="London wanted someone to blame. And it suspected foreigners.")
    s.capitulo = "O culpado inocente"
    d.chao(s, 160, 1760, G)
    for x in (400, 600, 800):
        with s.at(x, G): b.boneco(s, 360, 'bravo', 'apontar')
    with s.at(1350, G): b.boneco(s, 360, 'medo', 'abraco_proprio', flip=True)
    S.append(s)

    s = Scene("Foi quando um relojoeiro francês, Robert Hubert, confessou: tinha sido ele.",
              "Um relojoeiro francês, *Robert Hubert*, confessou: *fui eu*.", en="A French watchmaker, Robert Hubert, confessed: it was me.")
    with s.at(900, G): b.boneco(s, 500, 'neutro', 'baixo')
    b.balao(s, 1180, 200, 'FUI EU!', 80, cauda=(-120, 90))
    with s.at(500, 520): d.relogio(s, 110, 8, 20)
    S.append(s)

    s = Scene("Mas a confissão não fazia sentido. Primeiro, ele disse que tinha começado o fogo em Westminster, onde o incêndio nunca chegou.",
              "A confissão *não fazia sentido*: ele citou um lugar onde o fogo nunca chegou.", en="The confession made no sense: he named a place the fire never reached.")
    with s.at(600, G): b.boneco(s, 460, 'pensativo', 'ombros')
    b.balao(s, 640, 160, 'foi em… Westminster?', 50, cauda=(0, 80))
    s.text("?", 'mao', 220, (1300, 450), RED)
    S.append(s)

    s = Scene("Depois, mudou a história várias vezes. Mesmo assim, foi condenado. Em outubro de mil seiscentos e sessenta e seis, Robert Hubert foi executado.",
              "Mudou a história várias vezes. Mesmo assim, foi *executado* em outubro de 1666.", en="He changed his story many times. Even so, he was executed in October 1666.", hit=True)
    with s.at(700, G): d.balanca(s, 460)
    with s.at(1150, 560, 1.3): d.martelo_juiz(s)
    with s.at(1500, G): d.vela(s, 220)
    S.append(s)

    s = Scene("Só depois se descobriu algo assustador: Hubert chegou a Londres de navio dois dias depois de o fogo começar.",
              "Depois se descobriu: Hubert chegou a Londres *2 dias depois* do início do fogo.", en="Later it emerged: Hubert arrived in London two days after the fire began.")
    with s.at(700, 760): d.agua(s, 800, 2)
    with s.at(700, 740): d.navio(s, 420)
    with s.at(1350, 700): d.calendario(s, 260, '+2 DIAS')
    S.append(s)

    s = Scene("Ele não podia ter começado o incêndio. Até hoje, ninguém sabe ao certo por que confessou.",
              "Ele *não podia* ter começado o fogo. Por que confessou?", en="He couldn't have started the fire. Why did he confess?")
    with s.at(960, G): b.boneco(s, 500, 'triste', 'baixo')
    b.interrogacoes(s, 1200, 220, 1.3, 3)
    S.append(s)

    # ---- o que ficou ----
    s = Scene("Londres foi reconstruída, agora com tijolo e pedra. E o arquiteto Christopher Wren ergueu uma nova catedral de São Paulo, que existe até hoje.",
              "Londres renasceu em *tijolo e pedra*. E ganhou a nova catedral de *São Paulo*.", en="London was rebuilt in brick and stone. And got a new St Paul's Cathedral.")
    s.capitulo = "O que ficou"
    d.chao(s, 160, 1760, G)
    catedral(s, 960, 1.5)
    for x in (300, 1600):
        s.s(rect(x - 100, G - 260, 200, 260), 4)
        for yy in range(G - 230, G, 40):
            s.s([(x - 100, yy), (x + 100, yy)], 1)
    S.append(s)

    s = Scene("Perto de Pudding Lane, construíram uma coluna gigante, o Monumento. A altura dela é igual à distância até a padaria onde tudo começou.",
              "O *Monumento*: sua altura é igual à distância até a padaria.", en="The Monument: its height equals the distance to the bakery.")
    d.chao(s, 160, 1760, G)
    s.s(rect(500, 160, 80, 640), 4); s.s(rect(470, 120, 140, 40), 4)
    with s.at(540, 120, .3): d.chamas(s, 160, 120)
    with s.at(1350, G): d.casa(s, 260, 220)
    s.text("PADARIA", 'mao', 40, (1350, 520))
    d.seta(s, 620, G - 40, 1180, G - 40)
    d.regua(s, 430, 120, G)
    S.append(s)

    s = Scene("E mais de trezentos anos depois, os padeiros de Londres colocaram uma placa em Pudding Lane admitindo que o fogo começou na padaria de um deles.",
              "Mais de *300 anos depois*, os padeiros de Londres admitiram a culpa.", en="Over 300 years later, London's bakers admitted the blame.")
    d.chao(s, 160, 1760, G)
    with s.at(1000, G): d.placa(s, 320, 180)
    with s.at(500, G): b.boneco(s, 420, 'triste', 'baixo', chapeu='bone')
    b.balao(s, 520, 170, 'foi mal…', 60, cauda=(0, 80))
    S.append(s)

    s = Scene("Uma faísca num forno, um prefeito que voltou a dormir, e um homem inocente na forca. Assim Londres queimou.",
              "Uma faísca, um prefeito dorminhoco e um *inocente condenado*.", en="A spark, a sleepy mayor and an innocent man condemned.")
    with s.at(450, 600, .5): d.chamas(s, 300, 200)
    with s.at(960, G): b.boneco(s, 360, 'dormindo', 'baixo', chapeu='cartola')
    with s.at(1450, G): b.boneco(s, 360, 'triste', 'baixo')
    S.append(s)

    S.append(cena_final('longo'))
    S[0].capitulo = 'Introdução'
    return S

def _thumb():
    t = Scene("")
    d.chao(t, 60, 1150, 900)
    for k in range(4):
        with t.at(160 + k * 250, 900): d.casa(t, 200, 240)
    with t.at(560, 900, 1.0): d.chamas(t, 1000, 520)
    return t

THUMB = dict(palavras=['LONDRES', 'EM', 'CHAMAS'], vermelha='CHAMAS', cena=_thumb)
