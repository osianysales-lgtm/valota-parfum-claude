#!/bin/bash
# Abre o Controle de Conteúdo da Valota Parfum. O servidor fica rodando em segundo plano.
cd "$(dirname "$0")"
if ! curl -s -o /dev/null --max-time 1 http://127.0.0.1:8765/api/estado; then
  nohup "/Library/Frameworks/Python.framework/Versions/3.15/bin/python3" servidor.py --sem-navegador > dados/servidor.log 2>&1 &
  for i in $(seq 1 30); do curl -s -o /dev/null --max-time 1 http://127.0.0.1:8765/api/estado && break; sleep 0.3; done
fi
open http://valotaparfum.localhost:8765
