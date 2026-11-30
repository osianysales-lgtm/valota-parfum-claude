---
name: avatar-osianyreal
description: Segundo avatar HeyGen "osianyreal" (heygen_avatar_osianyreal no .env); sempre perguntar qual avatar usar
metadata:
  type: feedback
---

Em 09/11/2026 a usuária adicionou um 2º avatar da HeyGen e deu o nome **osianyreal**. Chave no .env da raiz: `heygen_avatar_osianyreal` (o avatar original continua `heygen_avatar_id`). No `squads/@gabriel/squad-editor/tools/avatar.js`, usar `--perfil osianyreal` (lê `heygen_avatar_<nome>`; o `--avatar <look>` passa a valer para os looks desse avatar).

**Why:** ela pediu que, quando falar "osianyreal" ou pedir um vídeo com avatar, eu pergunte qual dos avatares usar, sem presumir.
**How to apply:** quando o formato for avatar (ver [[video-formato-avatar-heygen]]), perguntar com AskUserQuestion: avatar original (heygen_avatar_id) ou osianyreal. Se ela disser "osianyreal", confirmar mesmo assim antes de gastar créditos. Se a chave não estiver no .env, pedir o ID.

**Avatar refeito na HeyGen em 09/11/2026 19:02:** grupo `5298ce2cbd83472fb20dfa26d6362569` ("Osiany Sales"), 2 looks: `edcd5b037ccf449ca8b4036b9d1e2af7` (Photo Avatar, foto retrato) e `eeefd974984d477b929896a66c0c93e0` ("Osiany Sales -- 1", digital_twin, vídeo 720x1280). Se ela não disser qual look, perguntar.

**Voz:** do osianyreal usar só a imagem. A voz é SEMPRE a do ElevenLabs (Elevenlabs_voz_id, ver [[video-squad-voice-sfx]]): gerar a narração com tools/voz.js e passar `--audio narracao.mp3`. Nunca `--roteiro` (que usaria a voz da HeyGen) com esse avatar.

**Looks (09/11/2026):** o grupo osianyreal tem 2 looks. Um é o **Photo Avatar `edcd5b037ccf449ca8b4036b9d1e2af7`**, a selfie com quadro do Van Gogh e cadeira branca: **é este que ela quer**. O outro é um digital twin "Osiany Sales -- 1" (`eeefd974…`), gravado de frente, mostrando as mãos e as tatuagens, que ela NÃO quer. Mandar só o ID do grupo fez a HeyGen usar outra imagem: os avatares do v13 e do primeiro v14 saíram errados, e ela percebeu. **Sempre passar `--avatar edcd5b037ccf449ca8b4036b9d1e2af7`** e conferir um quadro contra o preview do look antes de renderizar.
