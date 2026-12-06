# Tinta & Sombra — produção automática

Canal dark de história mundial no YouTube, em vídeos desenhados à mão no estilo **doodle**: bonecos de palito expressivos (cabeça grande e redonda, rosto com emoção, balões de fala, onomatopeias), traço de nanquim preto sobre papel creme, com vermelho só para destaques. Narração pela voz `pm_alex` (Kokoro). Por enquanto **só YouTube**.

## Agenda (horário de Brasília, America/Sao_Paulo)
- **3 vídeos longos por semana**, às 19:00 — segunda, quarta e sexta (na semana de estreia, 01–06/12: terça, quinta e sábado).
- **7 Shorts por semana**, às 12:00, todo dia. **Todo Short é um resumo/corte de um longo da mesma semana**:
  - no dia do longo: Short-teaser (resumo + gancho "vídeo longo hoje às 19h");
  - nos outros dias: um 2º corte, com outro ângulo da mesma história + gancho "o vídeo completo já está no canal".
  - Com 3 longos e 7 Shorts: cada longo gera 2 Shorts, e o 7º é um 3º corte do longo mais forte da semana.

Fontes de verdade:
- Guia de produção (Claude Docs): https://claude.ai/artifact/AQAn3uk5foEx33mPUH1dRz
- Calendário (Claude Sheets, aba "Calendário"): https://claude.ai/artifact/Ph9kYajDpptrXxXohiKgsq
- Buffer: organização "My organization" (`6b0dff511fabd9d13497e805`), canal YouTube "Tinta & Sombra" (`6b0e08c78541f09ecbff24fe`). Plano grátis: no máximo 10 posts agendados por vez.

## Preparar
```
bash setup.sh            # bibliotecas, fontes (npm) e modelo de voz (GitHub releases)
```

## Escrever um vídeo
Um arquivo por vídeo em `videos/AAAA-MM-DD_{curto|longo}_slug.py`. Modelos: `videos/2026-12-01_longo_onda-de-melaco.py` e `videos/2026-12-01_curto_onda-de-melaco.py`.
- `FORMATO = 'short'` (1080x1920) ou `'longo'` (1920x1080).
- `YOUTUBE = dict(titulo=..., descricao=..., tags=[...])`. Título até 100 caracteres (Shorts terminam com `#shorts`). Nos longos, a descrição tem `{capitulos}`, trocado pelo conteúdo de `out/<nome>_capitulos.txt` gerado no build. Descrição sempre com fontes, a chamada "Inscreva-se, curta e compartilhe" e 3 hashtags.
- `cenas()` devolve uma lista de `Scene(narr, caption, en=..., keep=False, hit=False)`:
  - `narr`: o que a voz fala. **Números e datas por extenso**. Uma ou duas frases por cena.
  - `caption`: legenda em **português** (grande), com algarismos; `*palavra*` fica em vermelho (1–2 destaques).
  - `en`: a mesma legenda em **inglês** (menor, abaixo). Obrigatória em toda cena com legenda.
  - `keep=True` continua o desenho anterior; `hit=True` = impacto grave (viradas; no máximo ~6 num longo, 2 num Short).
  - Nos longos, marque a cena que abre cada capítulo com `sc.capitulo = 'Título'` (5 a 8 capítulos).
- **Estilo dos desenhos** (`tinta/bonecos.py`): use bonecos em quase toda cena, mostrando a emoção do momento.
  - `with sc.at(x, chão): bonecos.boneco(sc, altura, rosto, pose, chapeu=..., flip=..., corte=...)`
  - rostos: feliz, risada, medo, panico, surpreso, triste, chorando, bravo, pensativo, neutro, dormindo, malvado, confiante, apaixonado, nojo
  - poses: baixo, cima, cintura, apontar, cabeca, rosto, ombros, joinha, correndo, queixo, frente, abraco_proprio, sentado, continencia
  - chapéus: capacete, coroa, cartola, bone. `corte` = corpo afundado/atrás de algo.
  - `bonecos.balao(sc, x, y, 'TEXTO', tamanho, cauda=(dx, dy))`, `bonecos.grito(...)` (ex.: 'SOCORRO!', 'POP!'), `interrogacoes`, `gota`, `tremor`, `zzz`, `coracao`, `estrelinha`.
  - Objetos e cenários em `tinta/desenhos.py` (casa, prédio, igreja, castelo, coroa, pirâmide, templo, árvore, montanhas, sol, lua, nuvem, onda, navio, água, tanque_cilindro, tanque_aberto, tanque_pintado, carroça, canhão, espada, escudo, pergaminho, livro, ampulheta, bússola, globo, mapa_moldura, costa, seta, régua, vela, túmulo, relógio, avião, tanque_guerra, multidão, chão, chamas, fumaça, balde, jornal, cartola, pedra_inscrita, muralha, cápsula, terra_arco, termômetro, telefone_antigo, dinamite, balança, martelo_juiz, garrafa, placa, campo_beisebol, calendário, pá, trem_elevado, caminhão, barco_bombeiro, ponte_suspensa, nota_dinheiro). Crie desenhos novos quando o tema pedir e, se forem reutilizáveis, acrescente à biblioteca.
  - Áreas: short → desenho em x 80..1000, y 260..1200 (chão em 1150). Longo → x 160..1760, y 70..820 (chão em 800).
- **Chamadas para o canal** (obrigatórias):
  - Longos: `cta_meio('longo')` por volta de 1/3 do roteiro e `cena_final('longo')` no fim (bordão + curtir, compartilhar, inscrever).
  - Shorts: terminam com `cena_final('short', gancho=..., gancho_leg=..., gancho_en=...)`, com o gancho para o longo (ver agenda).
- Longos também têm `THUMB = dict(palavras=[até 3], vermelha='uma delas', cena=função)`, com o desenho em coordenadas 1920x1080 à esquerda de x=1150 (um boneco expressivo ajuda muito).
- Regras de conteúdo: fatos conferidos em 2+ fontes confiáveis (listadas na docstring e na descrição); lendas tratadas como lendas; **nada de violência gráfica** (sugerir com túmulo, vela, silhueta). Shorts: 5 cenas contando o encerramento, ~60–80 palavras, **30–40 s** (gancho forte no 1º segundo). Longos: 35–45 cenas, ~900–1.150 palavras (5–8 min), um "loop aberto" a cada 1–2 min.

## Gerar
```
python build.py videos/<arquivo>.py --amostra   # 1 quadro por cena em work/<nome>/ — OLHE antes de renderizar
python build.py videos/<arquivo>.py             # out/<nome>.mp4 (+ _thumb.jpg e _capitulos.txt nos longos)
```
Confira a duração (`ffprobe`): Shorts < 60 s; longos entre 5 e 8 min. Um longo leva ~10 min para renderizar, um Short ~1,5 min.

## Publicar (rascunhos sempre; agendar só depois do "sim" do usuário para o lote)
Releases do GitHub NÃO funcionam nesta sessão. Use um branch de mídia por semana:
```
mkdir /tmp/midia && cd /tmp/midia && git init -q -b midia-AAAA-MM-DD
git remote add origin https://github.com/adrianomdc/tinta-e-sombra
cp <repo>/out/*.mp4 <repo>/out/*_thumb.jpg . && git add -A && git commit -m "Mídia da semana AAAA-MM-DD" && git push origin midia-AAAA-MM-DD
```
(AAAA-MM-DD = segunda-feira da semana. Se o branch já existir, clone-o com `git clone -b midia-AAAA-MM-DD --depth 1 ...`, acrescente os arquivos e dê push normal.) Link público:
`https://raw.githubusercontent.com/adrianomdc/tinta-e-sombra/midia-AAAA-MM-DD/<arquivo>` — confira com `curl -sI` (HTTP 200). Arquivos < 95 MB (o build.py recomprime acima disso).

No Buffer, `create_post` no canal acima com `saveToDraft: true`, `schedulingType: automatic`, `mode: customScheduled`,
`dueAt` em -03:00, `assets: [{video: {url}}]`, `text` = descrição (com os capítulos nos longos), e
`metadata.youtube` = `{type: 'short'|'regularVideo', title, categoryId: '27', privacy: 'public', madeForKids: false, isAiGenerated: true}`.
Antes de criar, confira com `list_posts` se já existe post no mesmo horário: se existir um rascunho, atualize-o com `edit_post` em vez de criar outro.
O Buffer não envia thumbnail personalizada para o YouTube nem preenche o "Vídeo relacionado" dos Shorts: depois de publicados, no YouTube Studio, envie a thumb dos longos e ligue cada Short ao seu longo (pelo navegador do app, com a conta do usuário, ou avise o usuário com o link do `_thumb.jpg`).
Títulos dos longos sem "| Tinta & Sombra" no fim.

## Inglês (EUA e países de língua inglesa)
Para cada vídeo, escreva `videos/<nome>_en.txt` (seções `# title`, `# description` com `{capitulos}` nos longos, `# chapters`, `# narration` com uma linha por cena, na ordem de `cenas()`, incluindo CTA e encerramento; adaptação natural, não tradução literal; no inglês o canal é "Ink and Shadow"). Depois do build:
```
python en.py videos/<arquivo>.py [caminho/do/video.mp4]   # out/<nome>_en.mp3, _en.srt e _en.txt, no tempo exato das cenas
```
Se avisar velocidade acima de ~1,15 numa cena, encurte a frase e rode de novo. Envie os três arquivos para `en/` no branch de mídia da semana.

## Pós-publicação (no YouTube Studio, pelo navegador do app, no mesmo dia)
Para cada vídeo que foi ao ar: (1) longo: enviar a capa `_thumb.jpg`; (2) Legendas → definir idioma Português (Brasil) se pedir → Adicionar idioma "Inglês" → Título e descrição de `_en.txt` → Legendas: Enviar arquivo "com marcação de tempo" com `_en.srt` → Publicar; (3) se os Recursos avançados estiverem ativos: faixa de áudio `_en.mp3` em Inglês e o "Vídeo relacionado" de cada Short apontando para o seu longo. O seletor de arquivo do Studio é preenchido por JavaScript (fetch do arquivo no raw.githubusercontent + DataTransfer), sem abrir a janela do sistema.
Quando o usuário responder "sim" ao lote, os rascunhos são agendados (status "Agendado" no calendário).

Nunca publique nem agende sem o "sim" explícito do usuário para aquele lote. Nunca apague branches, posts ou linhas do calendário.
