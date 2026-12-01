"""Longo — Joshua Norton, o Imperador dos Estados Unidos. Publicação: 05/12/2026 19:00.
Fontes: SF Museum (sfmuseum.org); KQED; Mental Floss; HistoryNet; American Heritage; Time; SF Chronicle; Find a Grave."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final, cta_meio

FORMATO = 'longo'
YOUTUBE = dict(
    titulo="O Homem Falido que se Declarou Imperador dos EUA (e a Cidade Acreditou) | Tinta & Sombra",
    descricao=("Em 1859, Joshua Norton, um comerciante falido, se proclamou Imperador dos Estados Unidos. "
               "São Francisco entrou na brincadeira: a polícia batia continência, comerciantes aceitavam seu dinheiro, "
               "e até 30 mil pessoas foram ao seu funeral. E ele previu a Ponte da Baía.\n\n"
               "{capitulos}\n\n"
               "Fontes: San Francisco Museum; KQED; Mental Floss; HistoryNet; American Heritage; Time.\n\n"
               "Inscreva-se no Tinta & Sombra, curta e compartilhe.\n\n#historia #sanfrancisco #curiosidades"),
    tags=["história", "imperador norton", "são francisco", "personagens históricos", "ponte da baía", "história em desenho"],
)
G = 800

def norton(sc, x, h=460, expr='confiante', pose='baixo', flip=False):
    with sc.at(x, G): b.boneco(sc, h, expr, pose, chapeu='coroa', flip=flip)

def cenas():
    S = []
    s = Scene("São Francisco, mil oitocentos e oitenta. Milhares de pessoas lotam as ruas para o funeral de um homem que não tinha dinheiro algum.",
              "*São Francisco, 1880*. Milhares lotam as ruas para o funeral de um homem *sem dinheiro*.",
              en="San Francisco, 1880. Thousands fill the streets for the funeral of a penniless man.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G - 40): d.tumulo(s, 200)
    with s.at(960, G + 40, 1.8): d.multidao(s, 900, 13, 110)
    s.text("SÃO FRANCISCO, 1880", 'sc', 76, (960, 120))
    S.append(s)

    s = Scene("Ele não era rico, nem político, nem general. Mas todos o chamavam de Sua Majestade.",
              "Não era rico, nem político. Mas todos o chamavam de *Sua Majestade*.", en="Not rich, not a politician. But everyone called him Your Majesty.")
    norton(s, 960, 520, 'feliz', 'cima')
    b.estrelinha(s, 700, 250); b.estrelinha(s, 1230, 300); b.estrelinha(s, 1300, 180, 10)
    S.append(s)

    s = Scene("Esta é a história de Joshua Norton, o homem que se declarou Imperador dos Estados Unidos. E da cidade que resolveu entrar no jogo.",
              "Joshua Norton, o *Imperador dos Estados Unidos*. E a cidade que entrou no jogo.", en="Joshua Norton, Emperor of the United States. And the city that played along.")
    norton(s, 700, 480, 'confiante', 'cintura')
    with s.at(1250, G, 1.5): d.jornal(s, 300, 400, 'NORTON I')
    S.append(s)

    # ---- fortuna ----
    s = Scene("Joshua Norton nasceu na Inglaterra, em mil oitocentos e dezoito, e cresceu na África do Sul.",
              "Norton nasceu na *Inglaterra* em 1818 e cresceu na *África do Sul*.", en="Norton was born in England in 1818 and grew up in South Africa.")
    s.capitulo = "Da fortuna à falência"
    with s.at(960, 450): d.globo(s, 300)
    s.s(circle(900, 300, 14, 10), 5, RED); s.s(circle(1010, 640, 14, 10), 5, RED)
    d.seta(s, 905, 320, 1000, 615)
    S.append(s)

    s = Scene("Em mil oitocentos e quarenta e nove, chegou a São Francisco, no meio da Corrida do Ouro.",
              "Em *1849*, chegou a São Francisco, em plena *Corrida do Ouro*.", en="In 1849, he arrived in San Francisco during the Gold Rush.")
    d.chao(s, 160, 1760, G)
    with s.at(560, G): b.boneco(s, 380, 'risada', 'cima', chapeu='bone')
    with s.at(760, G): d.pa(s, 260)
    for x, y in ((1150, 760), (1230, 740), (1310, 770), (1200, 700)):
        s.s(circle(x, y, 26, 14), 4); s.fill(circle(x, y, 26, 14), (220, 180, 70), 230)
    with s.at(1500, 760, .8): d.navio(s, 360)
    S.append(s)

    s = Scene("Ele era bom de negócios. Em poucos anos, juntou uma fortuna de duzentos e cinquenta mil dólares, uma quantia enorme na época.",
              "Em poucos anos, juntou *250 mil dólares*: uma fortuna na época.", en="Within a few years, he had amassed $250,000, a fortune back then.")
    with s.at(700, G): b.boneco(s, 460, 'confiante', 'joinha', chapeu='cartola')
    s.text("$250.000", 'mao', 150, (1300, 400), RED)
    S.append(s)

    s = Scene("Então veio a grande aposta. Em mil oitocentos e cinquenta e três, o arroz estava caríssimo na cidade, e Norton tentou comprar todo o estoque.",
              "Em *1853*, o arroz estava caro. Norton tentou comprar *todo o estoque*.", en="In 1853, rice was expensive. Norton tried to buy the entire supply.")
    for k in range(4):
        x = 1050 + k * 150
        s.s([(x - 60, G), (x - 70, G - 150), (x, G - 190), (x + 70, G - 150), (x + 60, G), (x - 60, G)], 4)
        s.text("ARROZ", 'mao', 30, (x, G - 80))
    with s.at(600, G): b.boneco(s, 460, 'risada', 'apontar', chapeu='cartola')
    d.chao(s, 160, 1760, G)
    S.append(s)

    s = Scene("Mas, logo depois, navios carregados de arroz chegaram ao porto. E o preço despencou.",
              "Mas navios carregados de arroz chegaram. O *preço despencou*.", en="But ships full of rice arrived. The price crashed.", hit=True)
    with s.at(500, 700): d.agua(s, 600, 2)
    with s.at(420, 690, .8): d.navio(s, 340)
    with s.at(700, 700, .7): d.navio(s, 340)
    s.s([(1050, 250), (1250, 330), (1400, 300), (1650, 700)], 6, RED)
    s.s([(1630, 650), (1650, 700), (1600, 690)], 6, RED)
    S.append(s)

    s = Scene("Norton perdeu tudo. Passou anos brigando na Justiça, e terminou falido.",
              "Norton *perdeu tudo* e terminou falido.", en="Norton lost everything and ended up bankrupt.")
    with s.at(800, G): b.boneco(s, 460, 'chorando', 'ombros', chapeu='cartola')
    with s.at(1300, G): d.balanca(s, 380)
    S.append(s)

    s = Scene("E então, ele sumiu. Por um tempo, ninguém soube onde estava.", "Então, ele *sumiu*.", en="Then, he vanished.")
    d.chao(s, 160, 1760, G)
    with s.at(1100, G): b.boneco(s, 400, 'triste', 'correndo', chapeu='cartola')
    for k in range(3):
        s.s([(1300 + k * 40, 440 + k * 60), (1450 + k * 40, 440 + k * 60)], 3)
    s.text("?", 'mao', 200, (600, 450), RED)
    S.append(s)

    # ---- a proclamação ----
    s = Scene("Até que, em dezessete de setembro de mil oitocentos e cinquenta e nove, ele entrou na redação do jornal San Francisco Bulletin com uma carta.",
              "Em *17 de setembro de 1859*, ele entrou num jornal com uma carta.", en="On September 17, 1859, he walked into a newspaper office with a letter.")
    s.capitulo = "O nascimento de um imperador"
    d.chao(s, 160, 1760, G)
    with s.at(1250, G): d.predio(s, 460, 600)
    s.text("BULLETIN", 'mao', 70, (1250, 280))
    with s.at(600, G): b.boneco(s, 420, 'confiante', 'frente', chapeu='cartola')
    s.s(rect(800, 520, 90, 60), 3)
    S.append(s)

    s = Scene("A carta dizia que, a pedido da maioria dos cidadãos, ele se proclamava Imperador destes Estados Unidos.",
              "Ele se proclamava *Imperador destes Estados Unidos*.", en="He proclaimed himself Emperor of these United States.", hit=True)
    norton(s, 960, 560, 'confiante', 'cima')
    b.grito(s, 960, 120, 'NORTON I', 110, RED)
    S.append(s)

    s = Scene("O editor achou aquilo tão divertido que publicou. E assim nasceu Norton Primeiro.",
              "O editor achou divertido e *publicou*. Nascia *Norton I*.", en="The editor found it amusing and printed it. Norton I was born.")
    with s.at(560, G): b.boneco(s, 420, 'risada', 'baixo')
    with s.at(1200, G, 1.6): d.jornal(s, 300, 400, 'NORTON I')
    S.append(s)

    s = Scene("Poucas semanas depois, o imperador decretou o fim do Congresso americano.",
              "Semanas depois, o imperador decretou o *fim do Congresso*.", en="Weeks later, the emperor abolished Congress.")
    with s.at(700, G, 1.8): d.pergaminho(s, 320, 300, linhas=6)
    s.s(circle(900, 700, 50, 30), 5, RED); s.fill(circle(900, 700, 50, 30), RED, 190)
    norton(s, 1350, 440, 'bravo', 'apontar', flip=True)
    S.append(s)

    s = Scene("Depois, ele chegou a mandar o exército ir até Washington para tirar os políticos de lá.",
              "Ele mandou o *exército* tirar os políticos de Washington.", en="He ordered the army to remove the politicians from Washington.")
    d.chao(s, 160, 1760, G)
    for k in range(4):
        with s.at(900 + k * 180, G): d.soldado(s, 300)
    norton(s, 450, 440, 'bravo', 'apontar')
    S.append(s)

    s = Scene("E acrescentou ao próprio nome um novo título: Protetor do México.",
              "E ganhou um novo título: *Protetor do México*.", en="And he added a new title: Protector of Mexico.")
    norton(s, 700, 480, 'confiante', 'cintura')
    with s.at(1250, 640): d.escudo(s, 260)
    s.text("MÉXICO", 'mao', 60, (1250, 220))
    S.append(s)

    s = Scene("É claro que ninguém em Washington obedeceu. Mas em São Francisco, aconteceu algo que ninguém esperava.",
              "Washington ignorou. Mas em São Francisco, aconteceu *algo inesperado*.", en="Washington ignored him. But in San Francisco, something unexpected happened.")
    with s.at(960, G): b.boneco(s, 500, 'pensativo', 'queixo')
    b.interrogacoes(s, 1200, 220, 1.3, 3)
    S.append(s)

    S.append(cta_meio('longo'))

    # ---- a cidade entra no jogo ----
    s = Scene("A cidade entrou na brincadeira. Os jornais publicavam os decretos do imperador, e o povo adorava.",
              "A cidade entrou na brincadeira. Os jornais publicavam *os decretos*.", en="The city played along. Newspapers printed his decrees.")
    s.capitulo = "A cidade entra no jogo"
    with s.at(560, G, 1.4): d.jornal(s, 300, 400, 'DECRETO')
    with s.at(1100, G): b.boneco(s, 360, 'risada', 'cima')
    with s.at(1400, G): b.boneco(s, 340, 'feliz', 'frente', flip=True)
    S.append(s)

    s = Scene("Ele andava pelas ruas de uniforme militar, com uma espada, inspecionando calçadas, bondes e obras.",
              "Andava de *uniforme e espada*, inspecionando calçadas e bondes.", en="He walked in uniform with a sword, inspecting sidewalks and streetcars.")
    d.chao(s, 160, 1760, G)
    norton(s, 700, 480, 'confiante', 'apontar')
    with s.at(560, G, .9): d.espada(s, 240)
    s.s(rect(1050, 500, 420, 220), 4); s.s(circle(1130, 730, 30, 16), 4); s.s(circle(1390, 730, 30, 16), 4)
    s.s([(1050, 500), (1260, 380), (1470, 500)], 3)
    S.append(s)

    s = Scene("Restaurantes e teatros não cobravam nada dele. Alguns até guardavam um lugar para Sua Majestade.",
              "Restaurantes e teatros *não cobravam* do imperador.", en="Restaurants and theaters let the emperor in for free.")
    s.s(rect(900, 560, 600, 30), 4); s.s([(980, 590), (980, G)], 4); s.s([(1420, 590), (1420, G)], 4)
    norton(s, 700, 460, 'risada', 'frente')
    s.s(arc(1200, 545, 90, 30, 180, 360, 20) + [(1110, 545)], 4)
    S.append(s)

    s = Scene("Uma gráfica imprimiu o dinheiro do império. E muitos comerciantes aceitavam aquelas notas como se fossem de verdade.",
              "O império tinha *dinheiro próprio*. E comerciantes aceitavam.", en="The empire had its own money. And shops accepted it.")
    with s.at(700, 520, 1.6): d.nota_dinheiro(s, 300, '50 CENTS')
    with s.at(1350, G): b.boneco(s, 420, 'feliz', 'joinha')
    S.append(s)

    s = Scene("Em mil oitocentos e sessenta e sete, um policial novato prendeu o imperador, dizendo que ele era louco.",
              "Em *1867*, um policial prendeu o imperador por *loucura*.", en="In 1867, a rookie policeman arrested the emperor for insanity.", hit=True)
    for x in range(1050, 1500, 60):
        s.s([(x, 300), (x, G)], 4)
    s.s([(1020, 300), (1530, 300)], 5)
    norton(s, 1270, 380, 'triste', 'baixo')
    with s.at(600, G): b.boneco(s, 420, 'bravo', 'apontar', chapeu='bone')
    S.append(s)

    s = Scene("A cidade ficou furiosa. Os jornais protestaram contra a prisão do seu imperador.",
              "A cidade ficou *furiosa*. Os jornais protestaram.", en="The city was furious. The newspapers protested.")
    d.chao(s, 160, 1760, G)
    for x in (450, 700, 950, 1200, 1450):
        with s.at(x, G): b.boneco(s, 340, 'bravo', 'cima')
    b.grito(s, 960, 160, 'SOLTEM O IMPERADOR!', 80, RED)
    S.append(s)

    s = Scene("O chefe de polícia soltou Norton e pediu desculpas em público. A partir daí, os policiais batiam continência quando ele passava.",
              "A polícia *pediu desculpas*. E passou a *bater continência* para ele.", en="The police apologized. And officers began saluting him.")
    d.chao(s, 160, 1760, G)
    norton(s, 600, 460, 'feliz', 'baixo')
    for x in (1050, 1300, 1550):
        with s.at(x, G): b.boneco(s, 400, 'feliz', 'continencia', chapeu='bone', flip=True)
    S.append(s)

    s = Scene("E o imperador, generoso, concedeu o perdão imperial ao policial que o prendeu.",
              "E o imperador deu o *perdão imperial* ao policial.", en="And the emperor granted the officer an imperial pardon.")
    norton(s, 650, 460, 'confiante', 'frente')
    with s.at(1250, G): b.boneco(s, 400, 'triste', 'baixo', chapeu='bone', flip=True)
    with s.at(950, 500, .9): d.pergaminho(s, 260, 180, linhas=3)
    S.append(s)

    # ---- a profecia ----
    s = Scene("Mas nem todos os decretos eram loucura. Em mil oitocentos e setenta e dois, Norton ordenou a construção de uma ponte ligando São Francisco a Oakland.",
              "Em *1872*, Norton ordenou uma *ponte* entre São Francisco e Oakland.", en="In 1872, Norton ordered a bridge between San Francisco and Oakland.")
    s.capitulo = "O louco que previu o futuro"
    norton(s, 450, 440, 'confiante', 'apontar')
    s.s(wavy(700, 1760, 700, 6, 90), 3); s.s(wavy(700, 1760, 740, 6, 80), 2)
    s.s([(800, 680), (1650, 680)], 4, RED)
    s.text("SÃO FRANCISCO", 'mao', 40, (820, 620)); s.text("OAKLAND", 'mao', 40, (1640, 620))
    S.append(s)

    s = Scene("Riram dele, mais uma vez. Uma ponte daquele tamanho parecia impossível.",
              "Riram dele. A ponte parecia *impossível*.", en="People laughed. The bridge seemed impossible.")
    d.chao(s, 160, 1760, G)
    for x in (500, 800, 1100, 1400):
        with s.at(x, G): b.boneco(s, 360, 'risada', 'baixo')
    b.grito(s, 950, 160, 'HAHAHA!', 100)
    S.append(s)

    s = Scene("Em mil novecentos e trinta e seis, a ponte da baía foi inaugurada, praticamente no lugar que ele tinha indicado.",
              "Em *1936*, a ponte foi inaugurada, quase onde *ele indicou*.", en="In 1936, the Bay Bridge opened, almost where he had pointed.", hit=True)
    s.s(wavy(160, 1760, 760, 6, 90), 3); s.s(wavy(160, 1760, 800, 6, 80), 2)
    with s.at(360, 760): d.ponte_suspensa(s, 1200, 520)
    s.text("1936", 'mao', 110, (1650, 200), RED)
    S.append(s)

    s = Scene("Ele também pediu um túnel por baixo da baía. Esse túnel existe hoje, e foi aberto quase cem anos depois do decreto.",
              "Ele também pediu um *túnel*. Ele existe hoje, quase *100 anos* depois.", en="He also asked for a tunnel. It exists today, almost 100 years later.")
    s.s(wavy(160, 1760, 420, 6, 90), 3)
    s.fill(wavy(160, 1760, 420, 6, 90) + [(1760, 560), (160, 560)], (140, 160, 170), 90)
    s.s([(160, 560), (1760, 560)], 3)
    s.s(rect(300, 620, 1320, 120), 5)
    s.s(rect(600, 650, 300, 60), 3); s.s(rect(960, 650, 300, 60), 3)
    S.append(s)

    # ---- morte e funeral ----
    s = Scene("Na noite de oito de janeiro de mil oitocentos e oitenta, Norton desmaiou numa esquina da cidade, debaixo de chuva, e morreu ali mesmo.",
              "Em *8 de janeiro de 1880*, Norton caiu numa esquina, sob a chuva, e morreu.", en="On January 8, 1880, Norton collapsed on a street corner in the rain and died.")
    s.capitulo = "O último desfile"
    d.chao(s, 160, 1760, G)
    for x in range(200, 1760, 70):
        s.s([(x, 120 + (x % 3) * 40), (x - 20, 180 + (x % 3) * 40)], 2)
    s.s([(900, G - 20), (1250, G - 20)], 5); s.s(circle(1290, G - 40, 40, 20), 4)
    with s.at(1280, G - 45, .35): pass
    s.s(arc(1290, G - 90, 50, 20, 180, 360, 10), 4, RED)
    with s.at(500, G): d.vela(s, 220)
    S.append(s)

    s = Scene("Ele morreu pobre, como viveu seus últimos vinte anos. Um clube de empresários pagou o caixão.",
              "Morreu *pobre*. Empresários pagaram o caixão.", en="He died poor. Businessmen paid for the coffin.")
    with s.at(700, G): d.tumulo(s, 220)
    with s.at(1250, G): b.boneco(s, 420, 'triste', 'baixo', chapeu='cartola')
    S.append(s)

    s = Scene("E no funeral, segundo os jornais da época, entre dez mil e trinta mil pessoas foram se despedir. Numa cidade de cerca de duzentos mil habitantes.",
              "De *10 a 30 mil pessoas* no funeral. Numa cidade de 200 mil.", en="10,000 to 30,000 people at the funeral. In a city of 200,000.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(960, G + 30, 2.0): d.multidao(s, 760, 14, 100)
    s.text("30.000", 'mao', 140, (960, 220), RED)
    S.append(s)

    s = Scene("No túmulo, até hoje, está escrito: Norton Primeiro, Imperador dos Estados Unidos e Protetor do México.",
              "No túmulo: *Norton I, Imperador dos Estados Unidos e Protetor do México*.", en="On his grave: Norton I, Emperor of the United States and Protector of Mexico.")
    s.s([(700, G), (700, 330)] + arc(960, 330, 260, 200, 180, 360, 30) + [(1220, G)], 5)
    d.chao(s, 400, 1520, G)
    s.text("NORTON I", 'sc', 70, (960, 380))
    s.text("Imperador dos EUA", 'mao', 40, (960, 460))
    s.text("Protetor do México", 'mao', 40, (960, 520))
    S.append(s)

    s = Scene("Um imperador sem império, sem exército e sem dinheiro. Mas com uma cidade inteira do seu lado.",
              "Sem império, sem exército, sem dinheiro. Mas com *uma cidade inteira* do seu lado.", en="No empire, no army, no money. But a whole city on his side.")
    d.chao(s, 160, 1760, G)
    norton(s, 960, 480, 'feliz', 'cima')
    for x in (450, 650, 1270, 1470):
        with s.at(x, G): b.boneco(s, 320, 'risada', 'cima')
    S.append(s)

    s = Scene("Talvez Norton fosse louco. Ou talvez São Francisco só tenha decidido ser gentil com ele.",
              "Talvez fosse louco. Ou talvez a cidade só tenha escolhido *ser gentil*.", en="Maybe he was mad. Or maybe the city simply chose to be kind.")
    norton(s, 960, 520, 'feliz', 'baixo')
    b.coracao(s, 1250, 300, 30); b.coracao(s, 700, 260, 24)
    S.append(s)

    S.append(cena_final('longo'))
    S[0].capitulo = 'Introdução'
    return S

def _thumb():
    t = Scene("")
    d.chao(t, 60, 1150, 900)
    with t.at(560, 900): b.boneco(t, 700, 'confiante', 'cima', chapeu='coroa')
    return t

THUMB = dict(palavras=['IMPERADOR', 'DOS', 'EUA?!'], vermelha='EUA?!', cena=_thumb)
