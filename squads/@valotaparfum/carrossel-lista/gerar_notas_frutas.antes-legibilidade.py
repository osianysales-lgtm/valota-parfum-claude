#!/usr/bin/env python3
"""Molde NOTAS · FRUTA INTEIRA (guia de notas, parte 2) · Valota Parfum · 01/12/2026.

Pedido: "deixa assim, bem amostra as notas e frutas" (ref. @aromaderespeito DgS2ZL0I78W).
Cada nota = foto REAL da fruta/água em TELA CHEIA, viva, sem véu bege; nome da nota grande no meio;
6 frascos (PNG dark-mode Fragrantica) em cartões de VIDRO escuro (3 em cima, 3 embaixo) com nome + marca.
Capa = 5 faixas verticais com as 5 fotos + 1 frasco por nota. Final petróleo com cartão do perfil.

Uso: python3 gerar_notas_frutas.py carrosseis/<nome>/carrossel.json [02,04]
Saída: carrosseis/<nome>/saida/01.png … + 01-feed34.png (prévia da grade 3:4).
"""
import html, json, re, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TWEET = AQUI.parent / "carrossel-tweet"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FF = Path.home() / ".local/bin/ffmpeg"

PET, NOITE, BEGE, AMBAR, AMAR, CREME = "#0F2E33", "#0A1F23", "#F2E8D8", "#D49A4E", "#FFC93C", "#FBF6EE"
W, H = 1080, 1350


def e(t):
    return html.escape(t or "").replace("\n", "<br>")


def rico(t):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(t))


def uri(base, rel):
    return (base / rel).as_uri()


CSS = f"""
@font-face {{ font-family: 'Montserrat'; src: url('{(TWEET / 'fonts/Montserrat-VariableFont_wght.ttf').as_uri()}'); font-weight: 100 900; }}
@font-face {{ font-family: 'Gotham'; src: url('{Path('~/Library/Fonts/Gotham Black.otf').expanduser().as_uri()}'); font-weight: 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: {W}px; height: {H}px; overflow: hidden; font-family: 'Montserrat'; background: {NOITE}; }}
.s {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; color: {CREME}; }}
.foto {{ position: absolute; inset: 0; background-size: cover; filter: saturate(1.22) contrast(1.06) brightness(1.06); }}
.sombra-topo {{ position: absolute; left: 0; right: 0; top: 0; height: 190px;
               background: linear-gradient(180deg, rgba(10,31,35,.62) 0%, rgba(10,31,35,0) 100%); }}
.topo {{ position: absolute; left: 56px; right: 56px; top: 40px; display: flex; justify-content: space-between;
        font-size: 21px; font-weight: 600; letter-spacing: 6px; text-transform: uppercase; z-index: 5;
        text-shadow: 0 2px 12px rgba(0,0,0,.55); }}
.topo b {{ font-weight: 800; }}

/* ---------- frascos direto na foto ---------- */
.fila {{ position: absolute; left: 30px; right: 30px; display: flex; justify-content: space-between; z-index: 3; }}
.fila.cima {{ top: 92px; }} .fila.baixo {{ top: 818px; }}
.item {{ width: 330px; display: flex; flex-direction: column; align-items: center; }}
.item .fr {{ height: 330px; width: 100%; display: flex; align-items: flex-end; justify-content: center; }}
.item .fr img {{ max-height: 318px; max-width: 250px; object-fit: contain;
                filter: drop-shadow(0 4px 6px rgba(0,0,0,.35)) drop-shadow(0 20px 26px rgba(0,0,0,.50)); }}
.tag {{ margin-top: 16px; max-width: 320px; padding: 9px 18px 10px; border-radius: 14px; text-align: center;
       background: rgba(10,31,35,.74); border: 1px solid rgba(255,255,255,.16);
       backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); box-shadow: 0 10px 24px rgba(0,0,0,.28); }}
.tag .nome {{ font-size: 24px; font-weight: 800; line-height: 1.15; text-wrap: balance; }}
.tag .marca {{ margin-top: 4px; font-size: 14px; font-weight: 700; letter-spacing: 4px; text-transform: uppercase; color: {AMBAR}; }}

/* ---------- título no meio ---------- */
.meio {{ position: absolute; left: 0; right: 0; top: 548px; height: 264px; z-index: 4;
        display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.meio::before {{ content: ''; position: absolute; left: 10%; right: 10%; top: 8%; bottom: 8%; z-index: -1;
                background: radial-gradient(ellipse at center, rgba(10,31,35,.55) 0%, rgba(10,31,35,0) 70%); }}
.selo {{ background: {PET}; color: {AMBAR}; font-size: 21px; font-weight: 800; letter-spacing: 9px; padding: 9px 20px 9px 29px;
        border-radius: 6px; box-shadow: 0 8px 22px rgba(0,0,0,.35); }}
.titulo {{ font-family: 'Gotham'; font-size: 138px; line-height: 1; letter-spacing: 2px; text-transform: uppercase; margin-top: 14px; white-space: nowrap;
          text-shadow: 0 4px 6px rgba(0,0,0,.35), 0 10px 40px rgba(0,0,0,.55); }}
.desc {{ margin-top: 14px; font-size: 29px; font-weight: 500; line-height: 1.25; padding: 10px 24px; border-radius: 40px;
        background: rgba(10,31,35,.55); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); text-align: center; max-width: 960px; }}
.desc em {{ font-style: normal; font-weight: 800; color: {AMAR}; }}

/* ---------- capa ---------- */
.faixas {{ position: absolute; inset: 0; display: flex; gap: 4px; background: {CREME}; }}
.faixa {{ flex: 1; position: relative; background-size: cover; filter: saturate(1.25) contrast(1.06) brightness(1.08); }}
.capa .veu-topo {{ position: absolute; left: 0; right: 0; top: 0; height: 700px;
                  background: linear-gradient(180deg, rgba(10,31,35,.95) 0%, rgba(10,31,35,.90) 62%, rgba(10,31,35,0) 100%); }}
.capa .veu-base {{ position: absolute; left: 0; right: 0; bottom: 0; height: 360px;
                  background: linear-gradient(0deg, rgba(10,31,35,.85) 0%, rgba(10,31,35,0) 100%); }}
.capa .pre {{ position: absolute; left: 0; right: 0; top: 112px; text-align: center; font-size: 34px; font-weight: 600; letter-spacing: 12px; text-transform: uppercase; }}
.capa .grande {{ position: absolute; left: 0; right: 0; top: 166px; text-align: center; font-family: 'Gotham'; font-size: 150px; line-height: .92; letter-spacing: -2px; }}
.capa .grande em {{ font-style: normal; display: inline-block; color: {AMAR}; background: {PET}; border: 3px solid rgba(255,201,60,.35);
                   padding: 16px 34px 4px; border-radius: 12px; margin-top: 10px; }}
.capa .apoio {{ position: absolute; left: 90px; right: 90px; top: 506px; text-align: center; font-size: 34px; text-wrap: balance; line-height: 1.3; font-weight: 400; }}
.capa .apoio em {{ font-style: normal; font-weight: 800; color: {AMAR}; }}
.capa .frascos {{ position: absolute; left: 0; right: 0; bottom: 92px; display: flex; gap: 4px; z-index: 3; }}
.capa .frascos div {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; }}
.capa .frascos img {{ max-height: 300px; max-width: 176px; object-fit: contain; filter: drop-shadow(0 16px 18px rgba(0,0,0,.55)); }}
.capa .frascos span {{ margin-top: 22px; font-size: 19px; font-weight: 800; letter-spacing: 4px; text-transform: uppercase; text-shadow: 0 2px 10px rgba(0,0,0,.7); }}

/* ---------- final ---------- */
.fim {{ background: radial-gradient(120% 90% at 20% 0%, #164048 0%, {PET} 45%, {NOITE} 100%); padding: 0 84px; display: flex; flex-direction: column; }}
.fim .rot {{ margin-top: 250px; font-size: 26px; font-weight: 700; letter-spacing: 8px; text-transform: uppercase; color: {AMBAR}; }}
.fim .tit {{ font-family: 'Gotham'; font-size: 92px; line-height: 1.02; margin-top: 26px; letter-spacing: -1px; }}
.fim .tit em {{ font-style: normal; color: {AMBAR}; }}
.fim .apoio {{ font-size: 40px; line-height: 1.32; margin-top: 36px; opacity: .88; }}
.cartao {{ margin: auto 0 70px; background: rgba(251,246,238,.07); border: 1px solid rgba(251,246,238,.14); border-radius: 28px; padding: 30px; }}
.perfil {{ display: flex; align-items: center; gap: 24px; }}
.perfil img {{ width: 104px; height: 104px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 5px {NOITE}, 0 0 0 9px {AMBAR}; }}
.perfil div {{ flex: 1; }}
.perfil b {{ display: block; font-size: 36px; font-weight: 800; }}
.perfil span {{ font-size: 28px; opacity: .7; }}
.seguir {{ background: {AMBAR}; color: {NOITE}; font-weight: 800; font-size: 30px; padding: 18px 40px; border-radius: 14px; }}
.minis {{ display: flex; gap: 12px; margin-top: 26px; }}
.minis img {{ flex: 1; width: 0; height: 300px; object-fit: cover; object-position: top; border-radius: 12px; }}
"""

# encolhe o título da nota até caber em 960 px (BERGAMOTA/AQUÁTICO são compridos)
FIT = """<script>document.querySelectorAll('.titulo').forEach(t=>{let f=138;while(t.scrollWidth>960&&f>60){f-=2;t.style.fontSize=f+'px'}})</script>"""


def topo(direita):
    return f'<div class="sombra-topo"></div><div class="topo"><span><b>Valota Parfum</b> · guia de notas</span><span>{e(direita)}</span></div>'


def card(base, f):
    return (f'<div class="item"><div class="fr"><img src="{uri(base, "frascos/" + f[0])}"></div>'
            f'<div class="tag"><div class="nome">{e(f[1])}</div><div class="marca">{e(f[2])}</div></div></div>')


def capa(c, notas, base):
    faixas = "".join(f'<div class="faixa" style="background-image:url(\'{uri(base, n["foto"])}\');background-position:{n.get("pos_faixa", n.get("pos", "center"))};background-size:{n.get("zoom_faixa", "cover")}"></div>' for n in notas)
    frascos = "".join(f'<div><img src="{uri(base, "frascos/" + arq)}"><span>{e(n["nome"])}</span></div>' for arq, n in zip(c["frascos"], notas))
    return (f'<div class="s capa"><div class="faixas">{faixas}</div><div class="veu-topo"></div><div class="veu-base"></div>{topo("arrasta →")}'
            f'<div class="pre">{e(c["pre"])}</div><div class="grande">{e(c["grande"])}<br><em>{e(c["destaque"])}</em></div>'
            f'<div class="apoio">{rico(c["apoio"])}</div><div class="frascos">{frascos}</div></div>')


def nota(n, i, total, base):
    fs = n["frascos"]
    return (f'<div class="s"><div class="foto" style="background-image:url(\'{uri(base, n["foto"])}\');background-position:{n.get("pos", "center")};background-size:{n.get("zoom", "cover")}"></div>'
            f'{topo(f"{i:02d}/{total:02d}")}'
            f'<div class="fila cima">{"".join(card(base, f) for f in fs[:3])}</div>'
            f'<div class="meio"><div class="selo">NOTA {i:02d}</div><div class="titulo">{e(n["nome"])}</div><div class="desc">{rico(n["desc"])}</div></div>'
            f'<div class="fila baixo">{"".join(card(base, f) for f in fs[3:6])}</div></div>')


def final(f):
    av = (TWEET / "avatar.png").as_uri()
    minis = "".join(f'<img src="{(TWEET / "feed-atual" / f"{k}.png").as_uri()}">' for k in (1, 2, 3))
    return (f'<div class="s fim"><div class="topo"><span><b>Valota Parfum</b> · guia de notas</span><span>fim</span></div>'
            f'<div class="rot">{e(f["rot"])}</div><div class="tit">{rico(f["titulo"])}</div>'
            f'<div class="apoio">{rico(f["apoio"])}</div>'
            f'<div class="cartao"><div class="perfil"><img src="{av}"><div><b>valotaparfum</b><span>Valota Parfum</span></div>'
            f'<span class="seguir">Seguir</span></div><div class="minis">{minis}</div></div></div>')


def main():
    jp = Path(sys.argv[1]).resolve()
    so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    base = jp.parent
    d = json.loads(jp.read_text())
    paginas = [capa(d["capa"], d["notas"], base)]
    for i, n in enumerate(d["notas"], 1):
        paginas.append(nota(n, i, len(d["notas"]), base))
    paginas.append(final(d["final"]))
    saida = base / "saida"
    (saida / "html").mkdir(parents=True, exist_ok=True)
    for i, corpo in enumerate(paginas, 1):
        if so and f"{i:02d}" not in so:
            continue
        h = saida / "html" / f"{i:02d}.html"
        h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{corpo}{FIT}</body></html>')
        png = saida / f"{i:02d}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", f"--window-size={W},{H}", "--virtual-time-budget=4000",
                        f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
        print("  ok", png.name)
    if FF.exists() and (not so or "01" in so):
        subprocess.run([str(FF), "-loglevel", "error", "-y", "-i", str(saida / "01.png"),
                        "-vf", "crop=1012:1350:34:0", str(saida / "01-feed34.png")], check=True)
    print(f"Pronto: {len(paginas)} slides em {saida}")


if __name__ == "__main__":
    main()
