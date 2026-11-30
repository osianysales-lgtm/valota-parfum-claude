#!/bin/zsh
# Limpa o áudio inteiro do vídeo gravado: ruído (perfil tirado de um trecho de silêncio) + eco da sala (expansor rápido) + EQ.
# Uso: limpar_audio.sh <video> <saida.wav> <silencio_ini> <silencio_fim>
# Medido no v108: eco de -26,5 → -45 dB abaixo da fala, ruído -58 → -80 dB, sem perder palavra (versão "t2").
# Mais forte (threshold 0.028, ratio 6) já come "o"/finais de palavra: NÃO usar.
ffmpeg -v error -y -i "$1" -vn -ac 1 -ar 48000 -af "highpass=f=90,asendcmd=c='$3 afftdn sn start; $4 afftdn sn stop',afftdn=nr=24:nf=-55:tn=1:nt=w,adeclick=w=55:o=75,\
equalizer=f=250:t=q:w=1.1:g=-3,equalizer=f=480:t=q:w=1.4:g=-2.5,equalizer=f=3400:t=q:w=1.3:g=2.5,equalizer=f=8500:t=h:w=0.7:g=-1.5,\
agate=threshold=0.020:ratio=4:range=0.12:attack=2:release=70:knee=3" -c:a pcm_s16le "$2"
