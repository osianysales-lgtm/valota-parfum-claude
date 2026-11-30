---
name: legenda-pov-contorno-fino
description: Legenda estilo TikTok "Pov:" em cima do vídeo gravado — contorno preto fino (4 px), não grosso
metadata:
  type: feedback
---
Legenda estilo TikTok (branca + contorno preto) por cima de vídeo gravado: Arial Bold 66 px em 1080x1920, contorno preto **4 px**, centralizada em y=330 (dentro dos 860 px úteis).

**Why:** em 30/11/2026 ("legenda esse.mov") o contorno de 7 px ficou "muito grosso, brusco"; ela achou o de 3 px fino demais e aprovou o de 4 px (previa2).

**How to apply:** usar ffmpeg drawtext com borderw=4 nesse tipo de legenda; o .mov do iPhone vem em 4K com rotação 90, o ffmpeg já gira sozinho (nunca usar hflip, ver [[video-sem-espelhar]]). Ligado a [[letras-zona-segura-reels]].

**Legenda da fala (vídeo gravado):** quando ela manda legendar o vídeo, é TAMBÉM a fala dela, não só a frase do topo. Transcrever com faster-whisper "medium" (venv em squads/@gabriel/squad-editor/.venv-whisper) + revisar nomes de perfume. Estilo aprovado = SUTIL: Arial regular (sem negrito) 54 px, contorno 2.2 + sombra leve, centro em y=1420; a versão em negrito 62 px ela achou pesada.
