#!/usr/bin/env python3
"""Controle de Conteúdo da Valota Parfum: servidor local (só roda no seu Mac).

Uso:  python3 servidor.py        → abre http://valotaparfum.localhost:8765 no navegador
Os dados ficam em dados/plano.json, com backup automático em dados/backups/.
Só usa a biblioteca padrão do Python, então não precisa instalar nada.
"""
import json
import os
import shutil
import subprocess
import sys
import threading
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
APP = BASE / "app"
DADOS = BASE / "dados" / "plano.json"
BACKUPS = BASE / "dados" / "backups"
# pasta das squads da Valota Parfum (roteiros, direção de arte)
SQUADS = Path("/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum")
SCRIPT_CAPA = SQUADS / "direcao-de-arte" / "proxima-capa.py"
MD_CTAS = SQUADS / "copy-viral-perfumes" / "conhecimento" / "ctas.md"
sys.path.insert(0, str(BASE))
PORTA = 8765
NOME = "valotaparfum.localhost"  # endereço com nome: http://valotaparfum.localhost:8765
MAX_BACKUPS = 40
TRAVA = threading.Lock()

CAMPOS_EDITAVEIS = {
    "data", "hora", "slot", "formato", "pilar", "titulo", "angulo", "perfumes",
    "capa", "cta", "status", "plataforma", "tags", "roteiro", "link_tiktok",
    "link_ig", "metricas", "notas", "feedlog", "status_antes", "cta_tipo", "cta_slide", "serie",
}


def ler():
    with open(DADOS, encoding="utf-8") as f:
        return json.load(f)


def salvar(estado):
    BACKUPS.mkdir(parents=True, exist_ok=True)
    if DADOS.exists():
        agora = datetime.now()
        shutil.copy2(DADOS, BACKUPS / f"plano-{agora:%Y%m%d-%H%M%S-%f}.json")
        antigos = sorted(BACKUPS.glob("plano-2*.json"))
        for velho in antigos[:-MAX_BACKUPS]:
            velho.unlink()
        # 1 cópia por dia (a primeira do dia), guardada por 90 dias
        diaria = BACKUPS / f"dia-{agora:%Y-%m-%d}.json"
        if not diaria.exists():
            shutil.copy2(DADOS, diaria)
            for velho in sorted(BACKUPS.glob("dia-*.json"))[:-90]:
                velho.unlink()
    tmp = DADOS.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(estado, f, ensure_ascii=False, indent=1)
    os.replace(tmp, DADOS)


def novo_id(estado):
    return max((p["id"] for p in estado["posts"]), default=0) + 1


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, codigo, obj):
        corpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def _corpo(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def _origem_ok(self):
        origem = self.headers.get("Origin")
        return origem in (None, f"http://127.0.0.1:{PORTA}", f"http://localhost:{PORTA}", f"http://{NOME}:{PORTA}")

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    # ---------- GET ----------
    def do_GET(self):
        if self.path.startswith("/api/estado"):
            with TRAVA:
                return self._json(200, ler())
        caminho = self.path.split("?")[0]
        if caminho == "/":
            caminho = "/index.html"
        alvo = (APP / caminho.lstrip("/")).resolve()
        if not str(alvo).startswith(str(APP)) or not alvo.is_file():
            self.send_error(404)
            return
        tipos = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
                 ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml", ".png": "image/png"}
        dados = alvo.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", tipos.get(alvo.suffix, "application/octet-stream"))
        self.send_header("Content-Length", str(len(dados)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(dados)

    # ---------- POST (criar / registrar no feed-log / config) ----------
    def do_POST(self):
        if not self._origem_ok():
            return self._json(403, {"erro": "origem não permitida"})
        corpo = self._corpo()
        with TRAVA:
            estado = ler()
            if self.path == "/api/posts":
                post = {k: v for k, v in corpo.items() if k in CAMPOS_EDITAVEIS}
                post.setdefault("status", "ideia")
                post.setdefault("metricas", {})
                post.setdefault("tags", [])
                post.setdefault("plataforma", "IG+TT")
                post["id"] = novo_id(estado)
                estado["posts"].append(post)
                salvar(estado)
                return self._json(200, post)
            if self.path == "/api/config":
                estado["config"].update(corpo)
                salvar(estado)
                if "cta_lib" in corpo:
                    try:
                        import ctas
                        MD_CTAS.write_text(ctas.markdown(corpo["cta_lib"]), encoding="utf-8")
                    except Exception as e:  # o controle continua funcionando mesmo se o .md falhar
                        print("Aviso: não atualizei o ctas.md da squad:", e)
                return self._json(200, estado["config"])
            if self.path.startswith("/api/feedlog/"):
                pid = int(self.path.rsplit("/", 1)[1])
                post = next((p for p in estado["posts"] if p["id"] == pid), None)
                if not post:
                    return self._json(404, {"erro": "post não encontrado"})
                if post.get("feedlog"):
                    return self._json(409, {"erro": "este post já está no feed-log"})
                if not SCRIPT_CAPA.exists():
                    return self._json(500, {"erro": f"não achei {SCRIPT_CAPA}"})
                formato = "carrossel" if post.get("formato") == "CAR" else "reel"
                cmd = [sys.executable, str(SCRIPT_CAPA), "--registrar", post.get("capa") or "D2",
                       post.get("titulo", "")[:80], "--formato", formato,
                       "--data", post.get("data") or datetime.now().strftime("%Y-%m-%d"), "--sem-html"]
                r = subprocess.run(cmd, capture_output=True, text=True, cwd=SCRIPT_CAPA.parent)
                if r.returncode != 0:
                    return self._json(500, {"erro": (r.stderr or r.stdout).strip()[-400:]})
                post["feedlog"] = True
                salvar(estado)
                return self._json(200, {"ok": True, "saida": r.stdout.strip()[-400:]})
        return self._json(404, {"erro": "rota desconhecida"})

    # ---------- PUT (editar) ----------
    def do_PUT(self):
        if not self._origem_ok():
            return self._json(403, {"erro": "origem não permitida"})
        if not self.path.startswith("/api/posts/"):
            return self._json(404, {"erro": "rota desconhecida"})
        pid = int(self.path.rsplit("/", 1)[1])
        corpo = self._corpo()
        with TRAVA:
            estado = ler()
            post = next((p for p in estado["posts"] if p["id"] == pid), None)
            if not post:
                return self._json(404, {"erro": "post não encontrado"})
            for k, v in corpo.items():
                if k in CAMPOS_EDITAVEIS:
                    post[k] = v
            if corpo.get("status") == "postado" and not post.get("postado_em"):
                post["postado_em"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            salvar(estado)
            return self._json(200, post)

    # ---------- DELETE ----------
    def do_DELETE(self):
        if not self._origem_ok():
            return self._json(403, {"erro": "origem não permitida"})
        if not self.path.startswith("/api/posts/"):
            return self._json(404, {"erro": "rota desconhecida"})
        pid = int(self.path.rsplit("/", 1)[1])
        with TRAVA:
            estado = ler()
            antes = len(estado["posts"])
            estado["posts"] = [p for p in estado["posts"] if p["id"] != pid]
            if len(estado["posts"]) == antes:
                return self._json(404, {"erro": "post não encontrado"})
            salvar(estado)
            return self._json(200, {"ok": True})


def main():
    if not DADOS.exists():
        print("Ainda não existe dados/plano.json. Rode antes:  python3 gerar_plano.py")
        sys.exit(1)
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", PORTA), Handler)
    except OSError:
        print(f"O controle já está aberto em http://{NOME}:{PORTA}")
        if "--sem-navegador" not in sys.argv:
            webbrowser.open(f"http://{NOME}:{PORTA}")
        return
    url = f"http://{NOME}:{PORTA}"
    print(f"Controle de Conteúdo Valota Parfum rodando em {url}")
    print("Para fechar: feche esta janela ou aperte Ctrl+C.")
    if "--sem-navegador" not in sys.argv:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
