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
/* LEGIBILIDADE (01/12): todo texto ≥ 26–28 px e sempre sobre placa escura firme (nada de branco direto na foto) */
.sombra-topo {{ display: none; }}
.topo {{ position: absolute; left: 30px; right: 30px; top: 26px; display: flex; justify-content: space-between; align-items: center;
        font-size: 26px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; z-index: 5; }}
.topo span {{ background: rgba(10,31,35,.92); padding: 10px 18px 9px; border-radius: 12px; box-shadow: 0 6px 18px rgba(0,0,0,.3); }}
.topo b {{ font-weight: 900; }}

/* ---------- frascos direto na foto ---------- */
.fila {{ position: absolute; left: 20px; right: 20px; display: flex; justify-content: space-between; z-index: 3; }}
.fila.cima {{ top: 96px; }} .fila.baixo {{ top: 834px; }}
.item {{ width: 340px; display: flex; flex-direction: column; align-items: center; }}
.item .fr {{ height: 296px; width: 100%; display: flex; align-items: flex-end; justify-content: center; }}
.item .fr img {{ max-height: 290px; max-width: 236px; object-fit: contain;
                filter: drop-shadow(0 4px 6px rgba(0,0,0,.35)) drop-shadow(0 20px 26px rgba(0,0,0,.50)); }}
.tag {{ margin-top: 12px; max-width: 340px; padding: 10px 16px 11px; border-radius: 14px; text-align: center;
       background: rgba(10,31,35,.93); border: 2px solid rgba(212,154,78,.55); box-shadow: 0 10px 24px rgba(0,0,0,.35); }}
.tag .nome {{ font-size: 29px; font-weight: 800; line-height: 1.12; text-wrap: balance; color: #FFFFFF; }}
.tag .marca {{ margin-top: 5px; font-size: 22px; font-weight: 800; letter-spacing: 2px; text-transform: uppercase; color: #F0B866; }}

/* ---------- título no meio ---------- */
.meio {{ position: absolute; left: 40px; right: 40px; top: 586px; height: 236px; z-index: 4;
        display: flex; flex-direction: column; align-items: center; justify-content: center;
        background: rgba(10,31,35,.90); border: 2px solid rgba(212,154,78,.45); border-radius: 26px; box-shadow: 0 14px 40px rgba(0,0,0,.4); }}
.selo {{ color: #F0B866; font-size: 26px; font-weight: 800; letter-spacing: 8px; }}
.titulo {{ font-family: 'Gotham'; font-size: 120px; line-height: 1; letter-spacing: 2px; text-transform: uppercase; margin-top: 6px; white-space: nowrap; color: #FFFFFF; }}
.desc {{ margin-top: 10px; font-size: 30px; font-weight: 600; line-height: 1.25; text-align: center; max-width: 960px; color: #FFFFFF; }}
.desc em {{ font-style: normal; font-weight: 800; color: {AMAR}; }}

/* ---------- capa ---------- */
.faixas {{ position: absolute; inset: 0; display: flex; gap: 4px; background: {CREME}; }}
.faixa {{ flex: 1; position: relative; background-size: cover; filter: saturate(1.25) contrast(1.06) brightness(1.08); }}
.capa .veu-topo {{ position: absolute; left: 0; right: 0; top: 0; height: 700px;
                  background: linear-gradient(180deg, rgba(10,31,35,.97) 0%, rgba(10,31,35,.95) 82%, rgba(10,31,35,0) 100%); }}
.capa .veu-base {{ position: absolute; left: 0; right: 0; bottom: 0; height: 360px;
                  background: linear-gradient(0deg, rgba(10,31,35,.85) 0%, rgba(10,31,35,0) 100%); }}
.capa .pre {{ position: absolute; left: 0; right: 0; top: 112px; text-align: center; font-size: 34px; font-weight: 600; letter-spacing: 12px; text-transform: uppercase; }}
.capa .grande {{ position: absolute; left: 0; right: 0; top: 166px; text-align: center; font-family: 'Gotham'; font-size: 150px; line-height: .92; letter-spacing: -2px; }}
.capa .grande em {{ font-style: normal; display: inline-block; color: {AMAR}; background: {PET}; border: 3px solid rgba(255,201,60,.35);
                   padding: 16px 34px 4px; border-radius: 12px; margin-top: 10px; }}
.capa .apoio {{ position: absolute; left: 90px; right: 90px; top: 506px; text-align: center; font-size: 34px; text-wrap: balance; line-height: 1.3; font-weight: 600; font-size: 37px; color: #FFFFFF; }}
.capa .apoio em {{ font-style: normal; font-weight: 800; color: {AMAR}; }}
.capa .frascos {{ position: absolute; left: 0; right: 0; bottom: 92px; display: flex; gap: 4px; z-index: 3; }}
.capa .frascos div {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; }}
.capa .frascos img {{ max-height: 300px; max-width: 176px; object-fit: contain; filter: drop-shadow(0 16px 18px rgba(0,0,0,.55)); }}
.capa .frascos span {{ margin-top: 18px; font-size: 26px; font-weight: 800; letter-spacing: 0; text-transform: uppercase; color: #FFFFFF;
                      background: rgba(10,31,35,.93); border: 2px solid rgba(212,154,78,.5); padding: 7px 8px 6px; border-radius: 10px; }}

/* ---------- final ---------- */
.fim {{ background: radial-gradient(120% 90% at 20% 0%, #164048 0%, {PET} 45%, {NOITE} 100%); padding: 0 84px; display: flex; flex-direction: column; }}
.fim .rot {{ margin-top: 250px; font-size: 29px; font-weight: 700; letter-spacing: 8px; text-transform: uppercase; color: {AMBAR}; }}
.fim .tit {{ font-family: 'Gotham'; font-size: 92px; line-height: 1.02; margin-top: 26px; letter-spacing: -1px; }}
.fim .tit em {{ font-style: normal; color: {AMBAR}; }}
.fim .apoio {{ font-size: 40px; line-height: 1.32; margin-top: 36px; font-weight: 500; }}
.cartao {{ margin: auto 0 70px; background: rgba(251,246,238,.07); border: 1px solid rgba(251,246,238,.14); border-radius: 28px; padding: 30px; }}
.perfil {{ display: flex; align-items: center; gap: 24px; }}
.perfil img {{ width: 104px; height: 104px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 5px {NOITE}, 0 0 0 9px {AMBAR}; }}
.perfil div {{ flex: 1; }}
.perfil b {{ display: block; font-size: 36px; font-weight: 800; }}
.perfil span {{ font-size: 28px; opacity: .85; }}
.seguir {{ background: {AMBAR}; color: {NOITE}; font-weight: 800; font-size: 30px; padding: 18px 40px; border-radius: 14px; }}
.minis {{ display: flex; gap: 12px; margin-top: 26px; }}
.minis img {{ flex: 1; width: 0; height: 300px; object-fit: cover; object-position: top; border-radius: 12px; }}
"""

# encolhe o título da nota até caber em 960 px (BERGAMOTA/AQUÁTICO são compridos)
FIT = """<script>document.querySelectorAll('.titulo').forEach(t=>{let f=120;while(t.scrollWidth>930&&f>60){f-=2;t.style.fontSize=f+'px'}})</script>"""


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
