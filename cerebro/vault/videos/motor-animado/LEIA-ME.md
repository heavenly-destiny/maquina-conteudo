# Motor de vídeo animado (técnica, não é visual)

Peças prontas para montar vídeo 9:16 em HyperFrames: personagem que troca de expressão, legenda presa à voz, câmera, toque na tela, notificação e mix de filme. Cor, história e formato vêm da referência e da marca de cada pedido.

Precisa de Python com `numpy` e `faster-whisper`, `ffmpeg` e `npx hyperframes`.

## Passo a passo (rode dentro desta pasta)
1. `build/roteiro.py`: a copy aprovada, uma linha por fala, com a emoção.
2. `mkdir -p assets/vo` e gere a voz de cada vídeo em duas tomadas, `assets/vo/c1a.mp3` e `assets/vo/c1b.mp3`. Trocou uma tomada: apague `build/whisper-cache.json`.
3. `python3 build/align.py score` compara as tomadas com o roteiro. `python3 build/align.py pick 1a` escolhe uma e grava o tempo real de cada palavra em `build/c1-vo.json`.
4. `build/c1.txt`: a cena, nas seções TIMES, CSS, HTML, JS e SFX. O arquivo que está aqui é um exemplo mínimo.
5. `python3 build/build.py 1` monta `c1/index.html`. `python3 build/mixcore.py 1` faz a trilha com os efeitos.
6. `cd c1 && npx hyperframes check && npx hyperframes render`.

## O que tem
- `build/lib.html`: `caption`, `peep`, `face`, `blinks`, `breathe`, `camera`, `tap`, `push`, `sheet`, `dm`, `cursor`, `click`, `typer`, `clock`, `confetti`, `hearts`, `sparks`.
- `assets/peeps/`: personagens Open Peeps (CC0), arquivo `personagem-Expressão.svg`.
- `assets/sfx`, `sfx4`, `sfxg`, `music`: efeitos e trilhas.
