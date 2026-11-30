# Tinta & Sombra — produção automática

Canal dark de história mundial no YouTube, em vídeos desenhados à mão (nanquim sobre papel envelhecido), narrados pela voz `pm_alex` (Kokoro). Por enquanto **só YouTube**: 7 Shorts por semana (todo dia 12:00) e 3 vídeos longos (seg/qua/sex 19:00), horário de Brasília (America/Sao_Paulo).

Fontes de verdade:
- Guia de produção (Claude Docs): https://claude.ai/artifact/AQAn3uk5foEx33mPUH1dRz — identidade, modelos de roteiro, regras de monetização.
- Calendário (Claude Sheets, aba "Calendário"): https://claude.ai/artifact/Ph9kYajDpptrXxXohiKgsq
- Buffer: organização "My organization" (`6b0dff511fabd9d13497e805`), canal YouTube "Tinta & Sombra" (`6b0e08c78541f09ecbff24fe`). Plano grátis: no máximo 10 posts agendados por vez.

## Preparar
```
bash setup.sh            # bibliotecas, fontes (npm) e modelo de voz (GitHub releases)
```

## Escrever um vídeo
Um arquivo por vídeo em `videos/AAAA-MM-DD_{curto|longo}_slug.py`, no modelo de `videos/2026-12-07_curto_onda-de-melaco.py`:
- `FORMATO = 'short'` (1080x1920) ou `'longo'` (1920x1080).
- `YOUTUBE = dict(titulo=..., descricao=..., tags=[...])` — título até 100 caracteres (Shorts terminam com `#shorts`); descrição com resumo, capítulos (longos: `00:00 Introdução`...), fontes e 3 hashtags.
- `cenas()` devolve uma lista de `Scene(narr, caption, keep=False, hit=False)`:
  - `narr`: o que a voz fala. **Números e datas por extenso** ("mil novecentos e dezenove"). Uma ou duas frases por cena.
  - `caption`: legenda com algarismos; `*palavra*` fica em vermelho (1–2 destaques por cena). `''` = sem legenda.
  - `keep=True` continua o desenho anterior; `hit=True` toca impacto grave (use em viradas, no máximo 3 por vídeo).
  - Desenho: `sc.s(pontos, espessura, cor)`, `sc.fill(poligono, cor, alpha)`, `sc.text(txt, 'sc'|'normal'|'italico', tamanho, (x, y), cor)`; posicione blocos com `with sc.at(x, y, escala): desenhos.navio(sc)`.
  - Biblioteca em `tinta/desenhos.py` (pessoa, soldado, casa, prédio, igreja, castelo, coroa, pirâmide, templo, árvore, montanhas, sol, lua, nuvem, onda, navio, água, tanque_cilindro, carroça, canhão, espada, escudo, pergaminho, livro, ampulheta, bússola, globo, mapa_moldura, costa, seta, régua, vela, túmulo, relógio, avião, tanque_guerra, multidão, chão). Crie desenhos novos à mão quando o tema pedir; se servirem para outros vídeos, acrescente à biblioteca.
  - Áreas: short → desenho em x 80..1000, y 260..1200 (legenda abaixo de 1300). Longo → desenho em x 160..1760, y 70..820 (legenda abaixo de 850).
  - Última cena: `cena_final(FORMATO)`.
- Longos também têm `THUMB = dict(palavras=[até 3], vermelha='uma delas', cena=lambda: Scene(...))`, com o desenho em coordenadas 1920x1080 e à esquerda de x=1150.
- Regras de conteúdo: fatos conferidos em 2+ fontes confiáveis; lendas tratadas como lendas; **nada de violência gráfica** (sugerir com silhueta, sombra, mancha). Shorts 130–150 palavras (≤ 58 s). Longos 1.100–1.200 palavras (7–8 min), ~45–60 cenas, um "loop aberto" a cada 1–2 min.

## Gerar
```
python build.py videos/<arquivo>.py --amostra   # 1 quadro por cena em work/<nome>/ — OLHE antes de renderizar
python build.py videos/<arquivo>.py             # out/<nome>.mp4 (+ out/<nome>_thumb.jpg nos longos)
```
Confira duração (`ffprobe`): Shorts precisam ter menos de 60 s.

## Publicar (só depois do "sim" do usuário para o lote da semana)
1. Suba os arquivos como assets de uma release pública da semana:
   `gh release create semana-AAAA-MM-DD out/*.mp4 out/*_thumb.jpg --repo adrianomdc/tinta-e-sombra --title "Semana AAAA-MM-DD" --notes "Vídeos da semana"`
   URL pública de cada arquivo: `https://github.com/adrianomdc/tinta-e-sombra/releases/download/semana-AAAA-MM-DD/<arquivo>`
2. No Buffer, `create_post` no canal acima com `schedulingType: automatic`, `mode: customScheduled`, `dueAt` em -03:00, `assets: [{video: {url}}]`, `text` = descrição, e `metadata.youtube` = `{type: 'short'|'regularVideo', title, categoryId: '27' (Educação), privacy: 'public', madeForKids: false, isAiGenerated: true}`.
   Antes do "sim", crie os posts com `saveToDraft: true` para o usuário revisar.
3. Marque "Agendado" na coluna Status do calendário.

Nunca publique sem o "sim" explícito do usuário para aquele lote. Nunca apague releases, posts ou linhas do calendário.
