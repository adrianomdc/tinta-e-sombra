"""Longo — A Guerra dos Emus (Austrália, 1932). Publicação: 07/12/2026 19:00.
Fontes: Britannica (Emu War); National Geographic (The bizarre story of when Australia went to war with emus);
Scientific American (The Great Emu War); Australian Geographic (Looking back: Australia's Emu Wars).
Checagem: as contagens de aves abatidas divergem entre as fontes (tratadas como incertas); os 986 abates são a alegação de Meredith."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final, cta_meio

FORMATO = 'longo'
YOUTUBE = dict(
    titulo="A Guerra dos Emus: o Exército que Perdeu para Aves (Austrália, 1932) | Tinta & Sombra",
    descricao=("Em 1932, a Austrália mandou soldados com metralhadoras contra cerca de 20 mil emus que devoravam o trigo de ex-combatentes. "
               "O que era para ser uma operação rápida virou piada no mundo inteiro. Conheça a Guerra dos Emus: os números, as trapalhadas "
               "e por que as aves venceram.\n\n"
               "{capitulos}\n\n"
               "Fontes: Britannica; National Geographic; Scientific American; Australian Geographic.\n\n"
               "Inscreva-se no Tinta & Sombra, curta e compartilhe.\n\n#historia #curiosidades #guerradosemus"),
    tags=["história", "guerra dos emus", "emu war", "austrália", "eventos bizarros", "história em desenho", "curiosidades históricas"],
)
G = 800

def soldado(sc, x, h=380, expr='confiante', pose='baixo', flip=False):
    with sc.at(x, G): b.boneco(sc, h, expr, pose, chapeu='capacete', flip=flip)

def fazendeiro(sc, x, h=380, expr='triste', pose='baixo', flip=False):
    with sc.at(x, G): b.boneco(sc, h, expr, pose, chapeu='bone', flip=flip)

def trigo(sc, x0, x1, y=G, h=90, comido=False):
    for x in range(int(x0), int(x1), 34):
        hh = h * (0.35 if comido and (x // 34) % 2 else 1)
        sc.s([(x, y), (x + 6, y - hh)], 3)
        if not (comido and (x // 34) % 2):
            sc.s(circle(x + 7, y - hh - 10, 7, 8), 2)

def emus(sc, x0, x1, n, h=200, olhar='normal', flip=False, correndo=False):
    for k in range(n):
        x = x0 + (x1 - x0) * k / max(1, n - 1)
        with sc.at(x, G): d.emu(sc, h * (0.85 + 0.15 * ((k * 7) % 3) / 2), flip=flip, olhar=olhar, correndo=correndo)

def cenas():
    S = []
    s = Scene("Essa história quase foi apagada. Em mil novecentos e trinta e dois, o exército da Austrália declarou guerra. Contra aves.",
              "Em *1932*, o exército da Austrália declarou guerra. *Contra aves*.", en="In 1932, Australia's army declared war. On birds.")
    d.chao(s, 160, 1760, G)
    soldado(s, 560, 440, 'bravo', 'apontar')
    with s.at(1300, G): d.emu(s, 520, flip=True, olhar='debochado')
    s.text("1932", 'mao', 110, (960, 160), RED)
    S.append(s)

    s = Scene("Metralhadoras, milhares de balas e um major de artilharia. Do outro lado, vinte mil emus.",
              "Metralhadoras e milhares de balas. Do outro lado, *20 mil emus*.", en="Machine guns and thousands of bullets. On the other side, 20,000 emus.")
    d.chao(s, 160, 1760, G)
    with s.at(450, G): d.metralhadora(s, 380)
    emus(s, 950, 1700, 6, 230, flip=True)
    s.text("20.000", 'mao', 110, (1320, 220), RED)
    S.append(s)

    s = Scene("Parecia uma luta impossível de perder. Mas o que aconteceu depois virou piada no mundo inteiro.",
              "Parecia impossível perder. Mas virou *piada no mundo inteiro*.", en="It seemed impossible to lose. But it became a worldwide joke.", hit=True)
    d.chao(s, 160, 1760, G)
    soldado(s, 700, 460, 'surpreso', 'cabeca')
    b.interrogacoes(s, 880, 260, 1.2, 3)
    with s.at(1300, G): d.emu(s, 460, flip=True, olhar='debochado')
    b.balao(s, 1430, 200, 'HÁ!', 70, cauda=(-60, 80))
    S.append(s)

    s = Scene("Como um exército moderno conseguiu perder para aves que nem voam? Para entender, precisamos voltar alguns anos.",
              "Como um exército perdeu para aves que *nem voam*?", en="How did an army lose to birds that can't even fly?")
    with s.at(960, G): b.boneco(s, 500, 'pensativo', 'queixo')
    b.interrogacoes(s, 1200, 230, 1.3, 3)
    S.append(s)

    # ---- contexto ----
    s = Scene("Depois da Primeira Guerra Mundial, a Austrália deu terras a milhares de ex-soldados no oeste do país. Eram mais de cinco mil.",
              "Após a *1ª Guerra*, mais de *5 mil ex-soldados* ganharam terras no oeste.", en="After WWI, over 5,000 ex-soldiers were given land in the west.")
    s.capitulo = "Soldados que viraram fazendeiros"
    d.chao(s, 160, 1760, G)
    for k, x in enumerate((420, 700, 980)):
        with s.at(x, G): b.boneco(s, 360, 'feliz', 'continencia' if k == 1 else 'baixo', chapeu='capacete')
    with s.at(1450, G): d.casa(s, 300, 220)
    d.seta(s, 1100, 500, 1260, 560)
    S.append(s)

    s = Scene("Era a recompensa pela guerra: trocar o fuzil pelo arado. Muitos foram plantar trigo numa região seca, a meio caminho entre Perth e Kalgoorlie.",
              "Trocaram o fuzil pelo arado e foram *plantar trigo*.", en="They swapped rifles for plows and planted wheat.")
    d.chao(s, 160, 1760, G)
    fazendeiro(s, 560, 420, 'feliz', 'joinha')
    trigo(s, 850, 1700)
    with s.at(1500, 230): d.sol(s, 70)
    S.append(s)

    s = Scene("Mas a terra era ruim. E, em mil novecentos e vinte e nove, veio a Grande Depressão. O preço do trigo despencou.",
              "A terra era ruim. Em *1929*, veio a Depressão. O trigo *despencou*.", en="The land was poor. In 1929 came the Depression. Wheat prices crashed.")
    fazendeiro(s, 550, 420, 'triste', 'ombros')
    s.s([(900, 250), (1100, 360), (1250, 330), (1600, 700)], 6, RED)
    s.s([(1560, 650), (1600, 700), (1545, 700)], 6, RED)
    s.text("TRIGO $", 'mao', 70, (1100, 200))
    S.append(s)

    s = Scene("O governo prometeu ajuda. Mas os subsídios nunca chegaram. Muitos já tinham abandonado a terra, e os que ficaram estavam por um fio.",
              "O governo prometeu ajuda. Os subsídios *nunca chegaram*.", en="The government promised help. The subsidies never came.")
    fazendeiro(s, 1200, 420, 'triste', 'baixo', flip=True)
    with s.at(600, 560, 1.4): d.pergaminho(s, 260, 260, linhas=5)
    s.text("PROMESSA", 'mao', 60, (600, 230))
    s.s([(470, 420), (730, 700)], 7, RED); s.s([(730, 420), (470, 700)], 7, RED)
    S.append(s)

    # ---- a invasão ----
    s = Scene("E então, em mil novecentos e trinta e dois, chegou um inimigo que ninguém esperava.",
              "Em *1932*, chegou um inimigo *inesperado*.", en="In 1932, an unexpected enemy arrived.")
    s.capitulo = "A invasão dos emus"
    d.chao(s, 160, 1760, G)
    trigo(s, 900, 1700)
    with s.at(500, G): d.emu(s, 520, olhar='bravo')
    S.append(s)

    s = Scene("Os emus. A segunda maior ave do mundo, com quase dois metros de altura. Não voa, mas corre muito.",
              "O *emu*: quase *2 metros* de altura. Não voa, mas *corre muito*.", en="The emu: almost 2 meters tall. Can't fly, but runs fast.")
    d.chao(s, 160, 1760, G)
    with s.at(700, G): d.emu(s, 640)
    d.regua(s, 1000, 160, G)
    s.text("~1,8 m", 'mao', 70, (1150, 480), RED)
    with s.at(1400, G): b.boneco(s, 420, 'surpreso', 'baixo', flip=True)
    S.append(s)

    s = Scene("Naquele ano, a seca piorou tudo. Depois da época de reprodução, os emus migravam do interior em direção ao litoral. E encontraram no caminho um banquete: o trigo dos ex-soldados.",
              "Na migração, os emus acharam um banquete: *o trigo* dos ex-soldados.", en="During migration, the emus found a feast: the veterans' wheat.")
    d.chao(s, 160, 1760, G)
    trigo(s, 200, 1700, comido=True)
    emus(s, 400, 1500, 5, 260)
    S.append(s)

    s = Scene("Eram cerca de vinte mil aves. Comiam as plantações, pisoteavam o que sobrava e derrubavam as cercas.",
              "Cerca de *20 mil aves*: comiam, pisoteavam e *derrubavam cercas*.", en="About 20,000 birds: eating, trampling and breaking fences.")
    d.chao(s, 160, 1760, G)
    for x in range(200, 900, 120):
        s.s([(x, G), (x, G - 160)], 4)
    s.s([(200, G - 120), (560, G - 120)], 3); s.s([(640, G - 30), (880, G - 140)], 3)
    emus(s, 1000, 1650, 4, 280, flip=True, olhar='debochado')
    fazendeiro(s, 400, 360, 'bravo', 'cintura')
    S.append(s)

    s = Scene("Os fazendeiros eram ex-soldados. E fizeram o que soldados fazem: pediram reforços.",
              "Eles eram ex-soldados. E pediram *reforços*.", en="They were ex-soldiers. So they called for backup.")
    fazendeiro(s, 700, 440, 'bravo', 'apontar')
    b.balao(s, 1250, 260, 'MANDEM O EXÉRCITO!', 60, cauda=(-200, 90))
    S.append(s)

    s = Scene("Uma comitiva foi falar com o ministro da Defesa, George Pearce. E pediu metralhadoras.",
              "Foram ao ministro da Defesa, *George Pearce*, pedir *metralhadoras*.", en="They asked Defence Minister George Pearce for machine guns.")
    d.chao(s, 160, 1760, G)
    for x in (450, 650):
        fazendeiro(s, x, 380, 'bravo', 'frente')
    with s.at(1300, G): b.boneco(s, 440, 'pensativo', 'queixo', chapeu='cartola', flip=True)
    S.append(s)

    s = Scene("E o ministro disse sim. Seria uma operação rápida, e ainda serviria de treino de tiro para os soldados.",
              "O ministro *disse sim*. Seria rápido, e ainda serviria de *treino*.", en="The minister said yes. It would be quick, and good target practice.")
    with s.at(960, G): b.boneco(s, 520, 'confiante', 'joinha', chapeu='cartola')
    b.estrelinha(s, 1250, 250); b.estrelinha(s, 680, 300)
    S.append(s)

    S.append(cta_meio('longo'))

    # ---- metralhadoras ----
    s = Scene("No comando, o major Meredith, da artilharia. Com ele, dois soldados, duas metralhadoras Lewis e dez mil balas.",
              "O *major Meredith*, 2 soldados, 2 metralhadoras e *10 mil balas*.", en="Major Meredith, 2 soldiers, 2 machine guns and 10,000 rounds.")
    s.capitulo = "Metralhadoras contra aves"
    d.chao(s, 160, 1760, G)
    soldado(s, 450, 480, 'confiante', 'cintura')
    soldado(s, 750, 380, 'feliz', 'continencia')
    soldado(s, 980, 380, 'feliz', 'continencia')
    with s.at(1450, G): d.metralhadora(s, 420)
    s.text("10.000", 'mao', 100, (1450, 330), RED)
    S.append(s)

    s = Scene("No dia dois de novembro de mil novecentos e trinta e dois, eles chegaram ao distrito de Campion. A guerra dos emus tinha começado.",
              "*2 de novembro de 1932*: começa a *Guerra dos Emus*.", en="November 2, 1932: the Emu War begins.", hit=True)
    with s.at(960, 440): d.mapa_moldura(s, 1100, 680)
    with s.at(960, 450): d.australia(s, 760)
    s.s(circle(732, 412, 14, 10), 5, RED); s.fill(circle(732, 412, 14, 10), RED, 255)
    s.text("CAMPION", 'mao', 54, (732, 360), RED)
    s.text("AUSTRÁLIA", 'mao', 60, (1060, 470))
    S.append(s)

    s = Scene("Logo no primeiro dia, avistaram cerca de cinquenta emus. Mas as aves estavam longe demais.",
              "No 1º dia, *50 emus*. Mas estavam *longe demais*.", en="On day one, 50 emus. But they were too far away.")
    d.chao(s, 160, 1760, G)
    soldado(s, 400, 420, 'pensativo', 'queixo')
    emus(s, 1100, 1650, 6, 120, flip=True)
    S.append(s)

    s = Scene("Quando os soldados se aproximaram, os emus fizeram algo que ninguém tinha previsto: se espalharam em pequenos grupos, cada um para um lado.",
              "Os emus *se espalharam* em pequenos grupos, cada um para um lado.", en="The emus scattered in small groups, each one in a different direction.")
    d.chao(s, 160, 1760, G)
    with s.at(500, G): d.emu(s, 260, flip=True, correndo=True)
    with s.at(960, G): d.emu(s, 280, correndo=True)
    with s.at(1450, G): d.emu(s, 260, correndo=True)
    d.seta(s, 960, 400, 1250, 300); d.seta(s, 900, 400, 600, 300); d.seta(s, 960, 380, 960, 200)
    S.append(s)

    s = Scene("Era impossível acertar. Dois dias depois, eles prepararam uma emboscada perto de uma represa.",
              "Dois dias depois, uma *emboscada* perto de uma represa.", en="Two days later, an ambush near a dam.")
    d.chao(s, 160, 1760, G)
    s.s(arc(1350, G, 320, 60, 180, 360, 30), 4); s.fill(arc(1350, G, 320, 60, 180, 360, 30), (120, 140, 150), 120)
    with s.at(620, G): d.metralhadora(s, 360)
    soldado(s, 300, 360, 'malvado', 'cintura')
    S.append(s)

    s = Scene("Cerca de mil emus vieram beber água. Os soldados esperaram. E abriram fogo.",
              "Cerca de *mil emus* vieram beber água. Os soldados *abriram fogo*.", en="About a thousand emus came to drink. The soldiers opened fire.")
    d.chao(s, 160, 1760, G)
    with s.at(400, G): d.metralhadora(s, 360)
    emus(s, 1000, 1700, 6, 220, flip=True)
    b.grito(s, 700, 300, 'RA-TA-TA!', 90, RED)
    S.append(s)

    s = Scene("Depois de uma dúzia de aves, a metralhadora travou. E o resto do bando fugiu.",
              "Depois de *uma dúzia* de aves, a metralhadora *travou*.", en="After about a dozen birds, the gun jammed.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(600, G): d.metralhadora(s, 360)
    b.grito(s, 600, 330, 'CLEC!', 100)
    soldado(s, 330, 420, 'panico', 'cabeca')
    emus(s, 1100, 1700, 4, 240, correndo=True)
    S.append(s)

    s = Scene("O major teve outra ideia: prender uma metralhadora num caminhão e perseguir as aves.",
              "Outra ideia: *metralhadora no caminhão*!", en="Another idea: a machine gun on a truck!")
    d.chao(s, 160, 1760, G)
    with s.at(850, G): d.caminhao(s, 560)
    with s.at(790, G - 225, .55): d.metralhadora(s, 360)
    soldado(s, 330, 400, 'confiante', 'apontar')
    with s.at(1450, G): d.emu(s, 300, correndo=True)
    S.append(s)

    s = Scene("Não funcionou. No terreno esburacado, o caminhão não alcançava os emus. E quem tentava atirar mal conseguia mirar.",
              "O caminhão *não alcançava* os emus. E ninguém conseguia *mirar*.", en="The truck couldn't catch the emus. And no one could aim.")
    d.chao(s, 160, 1760, G)
    with s.at(560, G): d.caminhao(s, 500, inclinado=-8)
    b.grito(s, 560, 300, 'TUM! TUM!', 80)
    with s.at(1300, G): d.emu(s, 300, correndo=True, olhar='debochado')
    with s.at(1600, G): d.emu(s, 260, correndo=True)
    S.append(s)

    s = Scene("Um observador contou que cada bando tinha um líder: uma ave enorme, de penas escuras, que vigiava enquanto as outras comiam.",
              "Cada bando tinha um *líder*: uma ave enorme, *de vigia*.", en="Each flock had a leader: a huge bird keeping watch.")
    d.chao(s, 160, 1760, G)
    with s.at(1100, G): d.emu(s, 580, olhar='bravo')
    emus(s, 400, 800, 3, 180)
    trigo(s, 300, 900, h=60, comido=True)
    S.append(s)

    s = Scene("Em menos de uma semana, os soldados já tinham disparado cerca de dois mil e quinhentos tiros. Quantas aves morreram? As fontes não concordam: talvez algumas dezenas, talvez duzentas.",
              "Em menos de uma semana: *2.500 tiros*. Aves abatidas? *Ninguém sabe ao certo*.", en="In under a week: 2,500 rounds. Birds killed? No one knows for sure.")
    with s.at(700, 640, 1.2): d.pergaminho(s, 360, 300, linhas=4)
    s.text("2.500", 'mao', 120, (1300, 330), RED)
    s.text("30? 50? 200?", 'mao', 70, (1300, 520))
    soldado(s, 1650, 300, 'triste', 'ombros', flip=True)
    S.append(s)

    # ---- a retirada ----
    s = Scene("Os jornais adoraram a história, e o país inteiro riu. O caso chegou ao Parlamento.",
              "Os jornais *adoraram*. O caso chegou ao *Parlamento*.", en="The papers loved it. The case reached Parliament.")
    s.capitulo = "A retirada"
    with s.at(560, G, 1.5): d.jornal(s, 300, 400, 'EMUS 1 x 0')
    for x in (1100, 1350, 1600):
        with s.at(x, G): b.boneco(s, 320, 'risada', 'baixo', chapeu='cartola')
    S.append(s)

    s = Scene("Um parlamentar perguntou se haveria medalhas para quem lutou nessa guerra. A resposta: as medalhas deveriam ir para os emus, que tinham vencido todos os rounds até ali.",
              "Medalhas? *Para os emus*, que venceram *todos os rounds*.", en="Medals? For the emus, who had won every round.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.emu(s, 520, olhar='debochado')
    s.s(circle(1090, 520, 38, 20), 5, RED); s.fill(circle(1090, 520, 38, 20), RED, 255)
    b.estrelinha(s, 1090, 520, 16)
    s.s([(1060, 485), (1040, 430)], 4, RED); s.s([(1120, 485), (1140, 430)], 4, RED)
    with s.at(500, G): b.boneco(s, 400, 'risada', 'apontar', chapeu='cartola')
    S.append(s)

    s = Scene("No dia oito de novembro, menos de uma semana depois do início, o exército recuou.",
              "Em *8 de novembro*, o exército *recuou*.", en="On November 8, the army withdrew.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(500, G): b.boneco(s, 400, 'chorando', 'correndo', chapeu='capacete', flip=True)
    with s.at(1200, G): d.emu(s, 420, olhar='debochado')
    with s.at(1500, G): d.emu(s, 360, flip=True)
    S.append(s)

    # ---- segundo round ----
    s = Scene("Mas a história não acabou aí. Os emus continuaram invadindo as fazendas. E os fazendeiros voltaram a pedir ajuda.",
              "Mas os emus *continuaram* invadindo. E os fazendeiros pediram ajuda *de novo*.", en="But the emus kept invading. And the farmers asked for help again.")
    s.capitulo = "O segundo round"
    d.chao(s, 160, 1760, G)
    trigo(s, 200, 900, comido=True)
    emus(s, 300, 800, 3, 220)
    fazendeiro(s, 1350, 440, 'chorando', 'cabeca', flip=True)
    S.append(s)

    s = Scene("Poucos dias depois, o major Meredith estava de volta ao campo, com as mesmas metralhadoras.",
              "Dias depois, o *major Meredith voltou*.", en="Days later, Major Meredith was back.")
    d.chao(s, 160, 1760, G)
    soldado(s, 650, 480, 'bravo', 'cintura')
    with s.at(1150, G): d.metralhadora(s, 380)
    b.balao(s, 700, 170, 'ROUND 2!', 70, cauda=(0, 90))
    S.append(s)

    s = Scene("Desta vez, foi mais longe. A campanha durou até dez de dezembro. E Meredith fez as contas.",
              "Desta vez, durou até *10 de dezembro*. E Meredith *fez as contas*.", en="This time, it lasted until December 10. And Meredith did the math.")
    with s.at(600, G, 1.0): d.calendario(s, 300, 'DEZ 10')
    soldado(s, 1250, 460, 'pensativo', 'queixo', flip=True)
    S.append(s)

    s = Scene("Segundo ele, novecentas e oitenta e seis aves abatidas. Cerca de dez balas para cada emu. Números que muitos historiadores ainda contestam.",
              "Segundo ele: *986 aves*. Cerca de *10 balas* por emu. Números *contestados*.", en="By his count: 986 birds. About 10 bullets per emu. Disputed numbers.")
    s.text("986?", 'mao', 150, (700, 330), RED)
    s.text("10 balas = 1 emu", 'mao', 70, (700, 560))
    with s.at(1350, G): d.emu(s, 460, olhar='debochado')
    S.append(s)

    s = Scene("E as plantações? Continuaram sendo invadidas. Os vinte mil emus mal sentiram a guerra.",
              "E as plantações? *Continuaram* sendo invadidas.", en="And the crops? They kept getting raided.")
    d.chao(s, 160, 1760, G)
    trigo(s, 200, 1700, comido=True)
    emus(s, 300, 1600, 7, 220)
    S.append(s)

    s = Scene("Anos depois, o próprio Meredith comparou as aves a tanques de guerra: segundo ele, elas encaravam metralhadoras com a invulnerabilidade de tanques.",
              "Meredith: elas encaravam metralhadoras com a *invulnerabilidade de tanques*.", en="Meredith: they faced machine guns with the invulnerability of tanks.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(700, G): d.emu(s, 520, olhar='bravo')
    with s.at(1350, G - 40, .9): d.tanque_guerra(s, 420)
    s.text("=", 'mao', 140, (1030, 560), RED)
    S.append(s)

    # ---- quem venceu ----
    s = Scene("O problema dos emus acabou sendo enfrentado de outro jeito: com recompensas pagas aos próprios fazendeiros, munição e cercas.",
              "A solução veio de outro jeito: *recompensas*, munição e cercas.", en="The fix came another way: bounties, ammo and fences.")
    s.capitulo = "Quem venceu?"
    d.chao(s, 160, 1760, G)
    fazendeiro(s, 600, 440, 'confiante', 'joinha')
    with s.at(1250, 560, 1.2): d.nota_dinheiro(s, 300, 'RECOMPENSA', topo='GOVERNO')
    S.append(s)

    s = Scene("Só em seis meses de mil novecentos e trinta e quatro, foram pagas cerca de cinquenta e sete mil recompensas. Bem mais que o exército conseguiu.",
              "Em 6 meses de *1934*: cerca de *57 mil* recompensas.", en="In 6 months of 1934: about 57,000 bounties.")
    s.text("57.000", 'mao', 150, (960, 330), RED)
    soldado(s, 1450, 360, 'triste', 'ombros', flip=True)
    fazendeiro(s, 500, 380, 'feliz', 'joinha')
    S.append(s)

    s = Scene("Mas a imagem que ficou foi outra: um exército com metralhadoras, derrotado por aves que nem sabem voar.",
              "Ficou a imagem: um exército *derrotado* por aves que *nem voam*.", en="The image that stuck: an army defeated by flightless birds.")
    d.chao(s, 160, 1760, G)
    with s.at(1000, G): d.emu(s, 600, olhar='debochado')
    b.coracao(s, 1300, 260, 26)
    with s.at(450, G): b.boneco(s, 340, 'chorando', 'ombros', chapeu='capacete')
    S.append(s)

    s = Scene("Hoje, o emu aparece no brasão da Austrália, ao lado do canguru. O inimigo de mil novecentos e trinta e dois virou símbolo nacional.",
              "Hoje, o emu está no *brasão da Austrália*, ao lado do canguru.", en="Today, the emu is on Australia's coat of arms, next to the kangaroo.")
    with s.at(1150, 560): d.escudo(s, 300)
    with s.at(600, G): d.emu(s, 460)
    s.text("AUSTRÁLIA", 'mao', 60, (960, 160))
    b.estrelinha(s, 1250, 300); b.estrelinha(s, 1300, 500, 10)
    S.append(s)

    s = Scene("Talvez a lição seja esta: nem todo problema se resolve com força. Às vezes, quem conhece o terreno vence. Mesmo que seja uma ave.",
              "Nem todo problema se resolve com *força*. Às vezes, vence quem *conhece o terreno*.", en="Not every problem is solved by force. Sometimes, whoever knows the land wins.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.emu(s, 560)
    with s.at(1450, 240): d.sol(s, 80)
    S.append(s)

    s = Scene("Na quarta-feira, um mistério de verdade: mais de cem pessoas que desapareceram e deixaram só uma palavra entalhada num poste.",
              "Na *quarta, 19h*: mais de 100 pessoas sumiram e deixaram *só uma palavra*.", en="Wednesday, 7 PM: over 100 people vanished, leaving a single word.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.poste_entalhado(s, 600, 'CROATOAN')
    b.interrogacoes(s, 1150, 250, 1.3, 3)
    S.append(s)

    S.append(cena_final('longo'))
    S[0].capitulo = 'Introdução'
    return S

def _thumb():
    t = Scene("")
    d.chao(t, 60, 1150, 900)
    with t.at(330, 900): b.boneco(t, 520, 'panico', 'cabeca', chapeu='capacete')
    with t.at(800, 900): d.emu(t, 760, flip=True, olhar='bravo')
    return t

THUMB = dict(palavras=['GUERRA', 'CONTRA', 'EMUS'], vermelha='EMUS', cena=_thumb)
