"""Longo — Stanislav Petrov e o falso alarme nuclear de 1983. Publicação: 11/12/2026 19:00.
Fontes: Britannica (Stanislav Petrov); History.com (Nuclear attack warning, Petrov); VOA (Petrov dies at 77);
The Register (obituário, 2017); Wilson Center (Project RYaN); Forden, Podvig e Postol (False alarm, nuclear danger); APS News (2026).
Checagem: fontes divergem sobre a base americana indicada, por isso o roteiro diz "uma base americana"."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final, cta_meio

FORMATO = 'longo'
YOUTUBE = dict(
    titulo="O Homem Que Evitou a 3ª Guerra Mundial: Stanislav Petrov e o Alarme de 1983 | Tinta & Sombra",
    descricao=("Em 26 de setembro de 1983, o sistema de alerta soviético mostrou cinco mísseis nucleares americanos a caminho. "
               "O tenente-coronel Stanislav Petrov tinha poucos minutos para decidir. Ele apostou que era defeito. "
               "Conheça a história do homem que evitou uma guerra nuclear e passou anos no anonimato.\n\n"
               "{capitulos}\n\n"
               "Fontes: Britannica; History.com; VOA; The Register; Wilson Center; Forden, Podvig e Postol (Science & Global Security).\n\n"
               "Inscreva-se no Tinta & Sombra, curta e compartilhe.\n\n#historia #guerrafria #curiosidades"),
    tags=["história", "stanislav petrov", "guerra fria", "1983", "alarme nuclear", "personagens históricos", "história em desenho"],
)
G = 800

def petrov(sc, x, h=460, expr='neutro', pose='baixo', flip=False):
    with sc.at(x, G): b.boneco(sc, h, expr, pose, chapeu='bone', flip=flip)

def painel(sc, pontos=(), texto=None, x=1250):
    with sc.at(x, G): d.tela_radar(sc, 560, pontos, texto)

def cenas():
    S = []
    s = Scene("Essa história quase foi apagada. Vinte e seis de setembro de mil novecentos e oitenta e três, pouco depois da meia-noite. Num bunker perto de Moscou, uma sirene dispara.",
              "*26 de setembro de 1983*, meia-noite. Num bunker perto de Moscou, *uma sirene dispara*.", en="September 26, 1983, midnight. In a bunker near Moscow, a siren goes off.")
    petrov(s, 600, 460, 'surpreso', 'baixo')
    painel(s, [(.3, -.3)])
    b.grito(s, 900, 180, 'UÉÉÉÉ!', 90, RED)
    S.append(s)

    s = Scene("Na tela, uma palavra: lançamento. Um míssil nuclear americano teria acabado de sair do chão.",
              "Na tela: *LANÇAMENTO*. Um míssil nuclear americano.", en="On screen: LAUNCH. An American nuclear missile.", hit=True)
    painel(s, [(.3, -.3)], 'LANÇAMENTO', 1000)
    with s.at(450, G): d.missil(s, 420, RED)
    S.append(s)

    s = Scene("O homem diante da tela tem poucos minutos para decidir o que dizer aos chefes. E se ele estiver errado?",
              "Ele tem *poucos minutos* para decidir. E se estiver *errado*?", en="He has a few minutes to decide. What if he's wrong?")
    petrov(s, 700, 480, 'medo', 'rosto')
    b.gota(s, 800, 330)
    with s.at(1300, 450): d.relogio(s, 170, 12, 5)
    S.append(s)

    s = Scene("Esta é a história de Stanislav Petrov. O homem que talvez tenha evitado uma guerra nuclear. E que quase ninguém conhece.",
              "*Stanislav Petrov*: o homem que talvez tenha *evitado uma guerra nuclear*.", en="Stanislav Petrov: the man who may have prevented a nuclear war.")
    petrov(s, 960, 520, 'pensativo', 'baixo')
    with s.at(1450, 430): d.globo(s, 200)
    S.append(s)

    # ---- contexto ----
    s = Scene("Para entender o peso daquela noite, vamos abrir o mapa da Guerra Fria. De um lado, os Estados Unidos. Do outro, a União Soviética.",
              "A *Guerra Fria*: Estados Unidos de um lado, União Soviética do outro.", en="The Cold War: the United States on one side, the Soviet Union on the other.")
    s.capitulo = "1983, o ano mais tenso"
    s.s([(960, 120), (960, G)], 4, RED)
    with s.at(560, G): b.boneco(s, 440, 'bravo', 'cintura', chapeu='cartola')
    with s.at(1360, G): b.boneco(s, 440, 'bravo', 'cintura', chapeu='bone', flip=True)
    s.text("EUA", 'mao', 70, (560, 160)); s.text("URSS", 'mao', 70, (1360, 160))
    S.append(s)

    s = Scene("Os dois lados tinham milhares de ogivas nucleares. E viviam sob uma lógica assustadora: quem atacasse primeiro receberia uma resposta devastadora.",
              "Milhares de *ogivas* dos dois lados. Quem atacasse primeiro, *seria atingido também*.", en="Thousands of warheads on both sides. Whoever struck first would be hit back.")
    for x in (300, 400, 500, 1420, 1520, 1620):
        with s.at(x, G): d.missil(s, 300)
    d.seta(s, 650, 400, 1270, 400); d.seta(s, 1270, 480, 650, 480)
    S.append(s)

    s = Scene("Por isso, cada minuto de aviso valia ouro. E cada alarme falso podia ser fatal.",
              "Cada minuto de aviso valia ouro. Cada *alarme falso* podia ser *fatal*.", en="Every minute of warning was gold. Every false alarm could be fatal.")
    with s.at(960, 430): d.relogio(s, 240, 11, 58)
    S.append(s)

    s = Scene("E mil novecentos e oitenta e três foi um ano especialmente tenso. Desde mil novecentos e oitenta e um, a KGB procurava sinais de um ataque surpresa do Ocidente.",
              "Desde *1981*, a KGB procurava sinais de um *ataque surpresa*.", en="Since 1981, the KGB had been looking for signs of a surprise attack.")
    with s.at(700, G): b.boneco(s, 460, 'malvado', 'queixo', chapeu='cartola')
    with s.at(1250, 600, 1.3): d.pergaminho(s, 300, 260, linhas=4)
    s.text("SECRETO", 'mao', 60, (1250, 330), RED)
    S.append(s)

    s = Scene("No dia primeiro de setembro, um caça soviético derrubou um avião de passageiros sul-coreano, o voo zero zero sete. As duzentas e sessenta e nove pessoas a bordo morreram.",
              "1º de setembro: o voo *KAL 007* é derrubado. *269 mortos*.", en="September 1: flight KAL 007 is shot down. 269 dead.", hit=True)
    with s.at(700, 380): d.aviao(s, 460)
    with s.at(1350, G): d.vela(s, 260)
    s.text("269", 'mao', 110, (1350, 230), RED)
    S.append(s)

    s = Scene("O mundo reagiu com fúria. E Moscou se sentia cercada. Menos de quatro semanas depois, chegou a noite de vinte e seis de setembro.",
              "O mundo reagiu com *fúria*. Menos de 4 semanas depois, veio *26 de setembro*.", en="The world reacted with fury. Less than 4 weeks later came September 26.")
    with s.at(600, G, 1.4): d.jornal(s, 300, 400, 'FÚRIA')
    with s.at(1300, G, 1.0): d.calendario(s, 320, '26 SET')
    S.append(s)

    # ---- os mísseis ----
    s = Scene("O bunker se chamava Serpukhov quinze. Dali, oficiais acompanhavam uma rede de satélites de alerta chamada Oko, que quer dizer olho.",
              "O bunker *Serpukhov-15* vigiava os satélites *Oko*: \"olho\" em russo.", en="The Serpukhov-15 bunker monitored the Oko satellites: \"eye\" in Russian.")
    s.capitulo = "Cinco mísseis na tela"
    with s.at(1250, 260): d.satelite(s, 360)
    s.s([(1250, 330), (700, 560)], 2); s.s([(1250, 330), (760, 560)], 2)
    s.s(rect(400, 560, 600, 240), 5); s.fill(rect(400, 560, 600, 240), (200, 195, 185), 120)
    s.text("SERPUKHOV-15", 'mao', 50, (700, 680))
    d.chao(s, 160, 1760, 560)
    S.append(s)

    s = Scene("A missão do Oko era ver o brilho de um míssil subindo nos Estados Unidos e avisar Moscou na hora.",
              "Missão: ver o *brilho de um míssil* subindo nos EUA.", en="Mission: spot the glow of a missile rising in the US.")
    with s.at(500, 300): d.satelite(s, 300)
    with s.at(1250, G): d.missil(s, 380, RED)
    s.s([(560, 340), (1220, 560)], 2, RED)
    for k in range(5):
        s.s([(1250 - 40 + k * 20, G + 10), (1250 - 60 + k * 30, G + 40)], 3)
    S.append(s)

    s = Scene("Naquela noite, quem estava de plantão era o tenente-coronel Stanislav Petrov, de quarenta e quatro anos. Ele nem deveria estar ali: cobria o turno de um colega.",
              "De plantão: o tenente-coronel *Petrov*, 44 anos. Ele *cobria o turno* de um colega.", en="On duty: Lt. Col. Petrov, 44. He was covering for a colleague.")
    petrov(s, 800, 460, 'neutro', 'sentado')
    s.s([(600, G - 190), (1000, G - 190)], 4)
    with s.at(1350, 400): d.relogio(s, 140, 12, 15)
    S.append(s)

    s = Scene("Petrov conhecia bem o sistema. Sabia que ele era novo, e ainda cheio de problemas.",
              "Petrov sabia: o sistema era *novo* e cheio de *problemas*.", en="Petrov knew: the system was new and full of problems.")
    petrov(s, 650, 460, 'pensativo', 'queixo')
    with s.at(1250, 560): d.livro(s, 360)
    b.interrogacoes(s, 1250, 280, 1.0, 2)
    S.append(s)

    s = Scene("Então o alarme toca. O computador indica um lançamento vindo de uma base americana. O nível de confiança, segundo a máquina, é alto.",
              "O alarme toca: *lançamento* de uma base americana. Confiança: *alta*.", en="The alarm sounds: launch from a US base. Confidence: high.")
    painel(s, [(.3, -.3)], 'LANÇAMENTO', 1150)
    petrov(s, 500, 440, 'surpreso', 'cabeca')
    S.append(s)

    s = Scene("E então, mais um alerta. E outro. Em pouco tempo, a máquina indica cinco mísseis a caminho.",
              "Mais um. E outro. *Cinco mísseis* a caminho.", en="Another one. And another. Five missiles inbound.", hit=True)
    painel(s, [(.3, -.3), (.45, -.15), (.15, -.45), (.55, -.4), (.35, -.55)], 'x5', 1150)
    petrov(s, 500, 440, 'panico', 'cabeca')
    b.gota(s, 620, 330)
    S.append(s)

    S.append(cta_meio('longo'))

    s = Scene("Pelo protocolo, ele devia avisar os superiores. A informação subiria rapidamente, até os líderes soviéticos.",
              "Pelo protocolo, ele devia *avisar os superiores*.", en="Protocol said: report up the chain.")
    with s.at(450, 560, 1.3): d.telefone_antigo(s, 1.0)
    for k, x in enumerate((850, 1150, 1450)):
        with s.at(x, G - k * 120): b.boneco(s, 300, 'bravo', 'baixo', chapeu='cartola' if k == 2 else 'bone')
    d.seta(s, 600, 500, 1450, 200)
    S.append(s)

    s = Scene("E, com um ataque nuclear supostamente em andamento, a pressão por uma resposta seria enorme.",
              "Com um suposto ataque em andamento, a pressão por *revidar* seria enorme.", en="With an attack supposedly underway, the pressure to retaliate would be huge.")
    with s.at(700, G): d.missil(s, 400)
    with s.at(900, G): d.missil(s, 400)
    with s.at(1300, G): b.boneco(s, 460, 'bravo', 'apontar', chapeu='cartola', flip=True)
    S.append(s)

    # ---- a decisão ----
    s = Scene("Petrov tinha poucos minutos. Ele contaria depois que, para ele, as chances eram meio a meio.",
              "Poucos minutos. Para ele, as chances eram *meio a meio*.", en="A few minutes. To him, the odds were fifty-fifty.")
    s.capitulo = "A decisão"
    petrov(s, 650, 460, 'medo', 'abraco_proprio')
    s.s(circle(1250, 420, 160, 40), 5)
    s.fill(arc(1250, 420, 158, 158, 90, 270, 30), INK, 230)
    s.text("50%", 'mao', 70, (1250, 660), RED)
    S.append(s)

    s = Scene("Era decidir sozinho em quem acreditar: na máquina, ou no próprio raciocínio.",
              "Em quem acreditar: *na máquina* ou *no próprio raciocínio*?", en="Who to believe: the machine or his own reasoning?")
    painel(s, [(.3, -.3)], None, 500)
    petrov(s, 1350, 460, 'pensativo', 'queixo', flip=True)
    s.text("?", 'mao', 200, (930, 400), RED)
    S.append(s)

    s = Scene("Primeiro: se os Estados Unidos quisessem atacar, não lançariam só cinco mísseis. Um primeiro ataque viria com centenas, para destruir tudo de uma vez.",
              "1. Um ataque de verdade teria *centenas* de mísseis, não *5*.", en="1. A real attack would have hundreds of missiles, not 5.")
    for k in range(5):
        with s.at(300 + k * 70, G): d.missil(s, 220, RED)
    for k in range(24):
        with s.at(900 + (k % 12) * 70, G - (k // 12) * 250): d.missil(s, 200)
    s.text("5", 'mao', 100, (440, 330), RED)
    S.append(s)

    s = Scene("Segundo: os radares em terra, que veriam os mísseis minutos depois, não confirmavam nada.",
              "2. Os *radares em terra* não confirmavam nada.", en="2. Ground radars confirmed nothing.")
    painel(s, [], 'RADAR: NADA', 960)
    S.append(s)

    s = Scene("Terceiro: o sistema era novo. E coisas novas falham.",
              "3. O sistema era *novo*. E coisas novas *falham*.", en="3. The system was new. And new things fail.")
    petrov(s, 600, 460, 'confiante', 'apontar')
    painel(s, [(.3, -.3)], 'DEFEITO?', 1250)
    S.append(s)

    s = Scene("Não havia como provar nada. Só havia aquele telefone. E Petrov tomou a decisão.",
              "Não havia como provar. Só havia *aquele telefone*.", en="There was no proof. Only that phone.")
    with s.at(960, 560, 1.8): d.telefone_antigo(s, 1.0)
    S.append(s)

    s = Scene("Ele pegou o telefone e relatou ao comando que era um alarme falso. Um defeito no sistema.",
              "Ele relatou: *alarme falso*. Defeito no sistema.", en="He reported: false alarm. A system malfunction.", hit=True)
    petrov(s, 700, 480, 'confiante', 'rosto')
    b.balao(s, 1250, 260, 'ALARME FALSO!', 70, cauda=(-260, 100))
    S.append(s)

    s = Scene("Depois, só restava esperar. Se ele estivesse errado, as bombas cairiam sem nenhum aviso.",
              "Só restava *esperar*. Se estivesse errado, *nenhum aviso*.", en="All he could do was wait. If wrong, no warning at all.")
    petrov(s, 600, 440, 'medo', 'abraco_proprio')
    with s.at(1250, 420): d.relogio(s, 200, 12, 20)
    b.gota(s, 700, 310)
    S.append(s)

    s = Scene("Cada minuto parecia uma hora. Os minutos passaram. Nada caiu.",
              "Os minutos passaram. *Nada caiu*.", en="The minutes passed. Nothing fell.")
    d.chao(s, 160, 1760, G)
    for x, w, h in ((400, 140, 260), (580, 120, 340), (760, 160, 220), (1150, 140, 300), (1350, 120, 240)):
        with s.at(x, G): d.predio(s, w, h)
    with s.at(1550, 220): d.lua(s, 70)
    S.append(s)

    s = Scene("Ele estava certo.", "Ele estava *certo*.", en="He was right.", hit=True)
    petrov(s, 960, 540, 'feliz', 'cima')
    b.estrelinha(s, 700, 250); b.estrelinha(s, 1250, 280); b.estrelinha(s, 1300, 170, 10)
    S.append(s)

    # ---- causa ----
    s = Scene("Mais tarde se descobriu a causa: a luz do sol, batendo em nuvens muito altas, enganou os sensores dos satélites. O sistema confundiu o reflexo com o brilho de um foguete.",
              "A causa: *luz do sol* refletida em *nuvens altas* enganou os satélites.", en="The cause: sunlight reflected off high clouds fooled the satellites.")
    s.capitulo = "Reflexos no céu"
    with s.at(350, 220): d.sol(s, 90)
    with s.at(960, 600): d.nuvem(s, 420)
    with s.at(1500, 220): d.satelite(s, 300)
    d.seta(s, 450, 260, 900, 520); d.seta(s, 1000, 520, 1440, 280)
    S.append(s)

    s = Scene("Pesquisadores ocidentais estudaram o caso. Perto do equinócio, o satélite, o sol e uma região de bases de mísseis americanas ficavam alinhados de um jeito traiçoeiro.",
              "Perto do *equinócio*, sol, satélite e bases ficavam *alinhados*.", en="Near the equinox, sun, satellite and bases lined up.")
    with s.at(300, 300): d.sol(s, 70)
    with s.at(960, 300): d.satelite(s, 260)
    with s.at(1500, 560): d.globo(s, 200)
    s.s([(380, 300), (1500, 540)], 3, RED)
    S.append(s)

    # ---- herói esquecido ----
    s = Scene("E Petrov? Não ganhou medalha. Primeiro foi elogiado. Depois, foi repreendido por falhas no registro daquela noite.",
              "Medalha? Não. Petrov foi *repreendido* por falhas no registro.", en="A medal? No. Petrov was reprimanded over the logbook.")
    s.capitulo = "Um herói esquecido"
    petrov(s, 650, 460, 'triste', 'baixo')
    with s.at(1250, 560, 1.4): d.livro(s, 300)
    s.s([(1120, 420), (1380, 640)], 7, RED)
    S.append(s)

    s = Scene("Reconhecer um herói também significaria admitir que o sistema tinha falhado. E isso ninguém queria.",
              "Um herói significaria admitir que *o sistema falhou*.", en="A hero would mean admitting the system failed.")
    with s.at(700, G): b.boneco(s, 460, 'malvado', 'cintura', chapeu='cartola')
    with s.at(1250, 600, 1.2): d.pergaminho(s, 300, 260, linhas=4)
    s.text("SEGREDO", 'mao', 60, (1250, 330), RED)
    S.append(s)

    s = Scene("No ano seguinte, ele deixou o exército. E o perigo não tinha acabado: em novembro de mil novecentos e oitenta e três, um exercício militar da OTAN deixou Moscou ainda mais desconfiada.",
              "Em *novembro de 1983*, um exercício da OTAN deixou Moscou *ainda mais desconfiada*.", en="In November 1983, a NATO exercise made Moscow even more suspicious.")
    with s.at(600, G): d.tanque_guerra(s, 400)
    with s.at(1300, G): b.boneco(s, 440, 'medo', 'abraco_proprio', chapeu='cartola', flip=True)
    b.interrogacoes(s, 1450, 250, 1.0, 2)
    S.append(s)

    s = Scene("A história de Petrov ficou em segredo por quinze anos. Só veio a público em mil novecentos e noventa e oito, com as memórias de um general soviético.",
              "O segredo durou *15 anos*. Só veio a público em *1998*.", en="The secret lasted 15 years. It came out in 1998.")
    with s.at(700, 560, 1.3): d.livro(s, 320)
    s.text("1998", 'mao', 120, (1350, 380), RED)
    S.append(s)

    s = Scene("Aí vieram as homenagens: prêmios internacionais, entre eles o Prêmio da Paz de Dresden, em dois mil e treze. E um documentário: O Homem Que Salvou o Mundo.",
              "Vieram prêmios e um documentário: *O Homem Que Salvou o Mundo*.", en="Awards followed, and a film: The Man Who Saved the World.")
    petrov(s, 700, 460, 'feliz', 'baixo')
    s.s(circle(1250, 450, 90, 30), 5, RED); s.fill(circle(1250, 450, 90, 30), RED, 200)
    b.estrelinha(s, 1250, 450, 30)
    s.s([(1200, 370), (1170, 250)], 5, RED); s.s([(1300, 370), (1330, 250)], 5, RED)
    S.append(s)

    s = Scene("Mas ele recusava o título de herói. Dizia que só estava no lugar certo, na hora certa, fazendo o próprio trabalho.",
              "Ele recusava o título de herói: *\"Só fiz o meu trabalho\"*.", en="He refused the hero title: \"I just did my job.\"")
    petrov(s, 960, 500, 'neutro', 'ombros')
    S.append(s)

    s = Scene("Stanislav Petrov morreu em maio de dois mil e dezessete, aos setenta e sete anos, perto de Moscou. A notícia só se espalhou meses depois. Quase em silêncio, como tudo naquela noite.",
              "Petrov morreu em *2017*, aos 77 anos. A notícia levou *meses* para se espalhar.", en="Petrov died in 2017, aged 77. The news took months to spread.")
    with s.at(800, G): d.tumulo(s, 260)
    with s.at(1150, G): d.vela(s, 220)
    S.append(s)

    # ---- fechamento ----
    s = Scene("Ninguém sabe o que teria acontecido se ele tivesse confirmado o alerta. Talvez nada. Talvez tudo.",
              "Se ele tivesse confirmado? Talvez nada. *Talvez tudo*.", en="If he had confirmed it? Maybe nothing. Maybe everything.")
    s.capitulo = "A máquina e o bom senso"
    d.chao(s, 160, 1760, G)
    s.s([(960, 460), (560, 220)], 4); s.s([(960, 460), (1360, 220)], 4, RED)
    s.text("NADA", 'mao', 60, (520, 180)); s.text("TUDO", 'mao', 60, (1400, 180), RED)
    with s.at(960, G): b.boneco(s, 300, 'pensativo', 'queixo', chapeu='bone')
    S.append(s)

    s = Scene("Hoje, cada vez mais sistemas decidem sozinhos, cada vez mais rápido. Petrov deixa uma pergunta: quando a máquina diz uma coisa e o bom senso diz outra, quem você escolhe ouvir?",
              "Quando a máquina diz uma coisa e o bom senso diz outra, *quem você ouve*?", en="When the machine says one thing and common sense another, who do you listen to?")
    painel(s, [(.3, -.3)], None, 560)
    petrov(s, 1400, 440, 'pensativo', 'queixo', flip=True)
    s.text("VS", 'mao', 110, (1050, 430), RED)
    S.append(s)

    s = Scene("Às vezes, coragem não é agir. É esperar. Petrov não apertou botão nenhum. E foi isso que fez a diferença.",
              "Às vezes, coragem é *não apertar o botão*.", en="Sometimes, courage is not pressing the button.")
    s.s(circle(960, 520, 160, 40), 6); s.fill(circle(960, 520, 160, 40), RED, 230)
    s.s(rect(740, 690, 440, 60), 5)
    petrov(s, 1450, 420, 'confiante', 'cintura', flip=True)
    S.append(s)

    s = Scene("Na segunda, o exército falso de tanques infláveis que ajudou a enganar Hitler.",
              "*Segunda, 19h*: o exército de *tanques infláveis* que enganou Hitler.", en="Monday, 7 PM: the inflatable tank army that fooled Hitler.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.tanque_guerra(s, 560)
    with s.at(1500, G): b.boneco(s, 380, 'risada', 'apontar', chapeu='capacete', flip=True)
    b.grito(s, 960, 300, 'PSSSS...', 80, RED)
    S.append(s)

    S.append(cena_final('longo'))
    S[0].capitulo = 'Introdução'
    return S

def _thumb():
    t = Scene("")
    with t.at(330, 900): b.boneco(t, 560, 'panico', 'cabeca', chapeu='bone')
    with t.at(820, 900): d.tela_radar(t, 520, [(.3, -.3), (.5, -.1), (.1, -.5)], None)
    return t

THUMB = dict(palavras=['ALARME', 'NUCLEAR'], vermelha='NUCLEAR', cena=_thumb)
