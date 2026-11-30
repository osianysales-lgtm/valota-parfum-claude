#!/usr/bin/env python3
"""Molde NOTAS (guia de notas olfativas) · Valota Parfum · 28/11/2026.

Versão profissional do carrossel "notas de perfumes árabes" (@aromaderespeito):
foto REAL da nota no topo, título em caixa petróleo, e 6 frascos REAIS (Fragrantica,
recortados) com nome + marca legíveis em grade 3×2 sobre o bege.
Capa bege (5 notas em círculo + frascos), final petróleo com cartão do perfil.

Uso: python3 gerar_notas.py carrosseis/<nome>/carrossel.json [02,04]
Saída: carrosseis/<nome>/saida/01.png … + 01-feed34.png (prévia da grade).
JSON: capa{pre, grande, destaque, apoio, frascos[]}, notas[{nome, desc, foto, pos, frascos[[arq, nome, marca]]}], final{rot, titulo, apoio}
"""
import html, json, re, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TWEET = AQUI.parent / "carrossel-tweet"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FF = AQUI.parents[1] / "@gabriel/squad-editor/node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg"

PET, NOITE, BEGE, AMBAR, AMAR, CREME = "#0F2E33", "#0A1F23", "#F2E8D8", "#D49A4E", "#FFC93C", "#FBF6EE"
W, H = 1080, 1350


def e(t):
    return html.escape(t or "").replace("\n", "<br>")


def rico(t):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(t))


CSS = f"""
@font-face {{ font-family: 'Montserrat'; src: url('{(TWEET / 'fonts/Montserrat-VariableFont_wght.ttf').as_uri()}'); font-weight: 100 900; }}
@font-face {{ font-family: 'Gotham'; src: url('{Path('~/Library/Fonts/Gotham Black.otf').expanduser().as_uri()}'); font-weight: 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: {W}px; height: {H}px; overflow: hidden; font-family: 'Montserrat'; }}
.s {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {BEGE}; color: {PET}; }}
.topo {{ position: absolute; left: 64px; right: 64px; top: 52px; display: flex; justify-content: space-between;
        font-size: 22px; font-weight: 600; letter-spacing: 6px; text-transform: uppercase; z-index: 3; }}
.topo b {{ font-weight: 800; }}
.topo.claro {{ color: {CREME}; text-shadow: 0 2px 14px rgba(0,0,0,.45); }}
.fio {{ position: absolute; left: 64px; right: 64px; top: 98px; height: 2px; background: currentColor; opacity: .25; z-index: 3; }}
.topo.claro + .fio {{ background: {CREME}; opacity: .45; }}

/* ---------- slide de nota ---------- */
.foto {{ position: absolute; left: 0; top: 0; width: {W}px; height: 560px; background-size: cover; z-index: 1; filter: saturate(1.18) contrast(1.04);
        -webkit-mask-image: linear-gradient(180deg, #000 0%, #000 68%, transparent 100%); }}
.fundo {{ position: absolute; left: 0; right: 0; top: 330px; bottom: 0; background-size: cover; filter: saturate(1.25); }}
.veu {{ position: absolute; left: 0; right: 0; top: 330px; bottom: 0;
       background: linear-gradient(180deg, rgba(242,232,216,.35) 0%, rgba(242,232,216,.74) 26%, rgba(242,232,216,.78) 100%); }}
.capa .fundo {{ top: 0; }} .capa .veu {{ top: 0; background: linear-gradient(180deg, rgba(242,232,216,.90) 0%, rgba(242,232,216,.86) 55%, rgba(242,232,216,.70) 100%); }}
.foto::after {{ content: ''; position: absolute; inset: 0;
               background: linear-gradient(180deg, rgba(10,31,35,.55) 0%, rgba(10,31,35,0) 30%); }}
.selo {{ position: absolute; left: 64px; top: 384px; background: {PET}; color: {CREME}; padding: 24px 44px 28px; border-radius: 6px;
        box-shadow: 0 18px 40px rgba(10,31,35,.28); z-index: 2; }}
.selo small {{ display: block; color: {AMBAR}; font-size: 22px; font-weight: 700; letter-spacing: 9px; margin-bottom: 8px; }}
.selo b {{ font-family: 'Gotham'; font-weight: 900; font-size: 84px; line-height: .95; letter-spacing: 1px; text-transform: uppercase; }}
.desc {{ z-index: 2; position: absolute; left: 64px; right: 64px; top: 572px; font-size: 31px; line-height: 1.32; text-wrap: balance; font-weight: 400; }}
.desc em {{ font-style: normal; font-weight: 800; }}
.grade {{ z-index: 2; position: absolute; left: 40px; right: 40px; top: 666px; display: grid; grid-template-columns: repeat(3, 1fr); row-gap: 34px; }}
.item {{ display: flex; flex-direction: column; align-items: center; text-align: center; }}
.frasco {{ position: relative; height: 232px; width: 100%; display: flex; align-items: flex-end; justify-content: center; }}
.frasco::after {{ content: ''; position: absolute; bottom: -8px; left: 50%; width: 170px; height: 20px; transform: translateX(-50%);
                 background: radial-gradient(ellipse at center, rgba(15,46,51,.28) 0%, rgba(15,46,51,0) 70%); }}
.frasco img {{ max-height: 232px; max-width: 230px; object-fit: contain; position: relative; z-index: 1; }}
.nome {{ margin-top: 22px; font-size: 22px; font-weight: 800; line-height: 1.18; padding: 0 8px; }}
.marca {{ font-size: 14px; font-weight: 600; letter-spacing: 4px; text-transform: uppercase; opacity: .62; margin-top: 7px; }}

/* ---------- capa ---------- */
.capa .pre {{ position: absolute; left: 64px; top: 196px; font-size: 34px; font-weight: 600; letter-spacing: 11px; text-transform: uppercase; }}
.capa .grande {{ position: absolute; left: 56px; top: 250px; font-family: 'Gotham'; font-size: 212px; line-height: .9; letter-spacing: -4px; }}
.capa .grande em {{ font-style: normal; display: inline-block; background: {PET}; color: {AMAR}; padding: 14px 30px 0; border-radius: 10px; margin-top: 12px; }}
.capa .apoio {{ position: absolute; left: 64px; right: 64px; top: 742px; font-size: 38px; line-height: 1.3; font-weight: 400; }}
.capa .apoio em {{ font-style: normal; font-weight: 800; }}
.bolas {{ position: absolute; left: 52px; right: 52px; top: 850px; display: flex; justify-content: space-between; }}
.bola {{ display: flex; flex-direction: column; align-items: center; width: 180px; }}
.bola i {{ width: 160px; height: 160px; border-radius: 50%; background-size: cover; box-shadow: 0 0 0 5px {BEGE}, 0 0 0 8px {PET}; }}
.bola span {{ margin-top: 20px; font-size: 20px; font-weight: 800; letter-spacing: 4px; text-transform: uppercase; }}
.fila {{ position: absolute; left: 40px; right: 40px; bottom: 56px; height: 230px; display: flex; justify-content: space-between; align-items: flex-end; }}
.fila img {{ max-height: 230px; max-width: 150px; object-fit: contain; filter: drop-shadow(0 12px 14px rgba(15,46,51,.22)); }}

/* ---------- final ---------- */
.fim {{ background: radial-gradient(120% 90% at 20% 0%, #164048 0%, {PET} 45%, {NOITE} 100%); color: {CREME}; padding: 0 84px; display: flex; flex-direction: column; }}
.fim .rot {{ margin-top: 250px; font-size: 26px; font-weight: 700; letter-spacing: 8px; text-transform: uppercase; color: {AMBAR}; }}
.fim .titulo {{ font-family: 'Gotham'; font-size: 92px; line-height: 1.02; margin-top: 26px; letter-spacing: -1px; }}
.fim .titulo em {{ font-style: normal; color: {AMBAR}; }}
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


def fundo(d, base):
    if not d.get("fundo"):
        return ""
    return (f'<div class="fundo" style="background-image:url(\'{(base / d["fundo"]).as_uri()}\');'
            f'background-position:{d.get("pos_fundo", "center")};background-size:{d.get("zoom_fundo", "cover")}"></div><div class="veu"></div>')


def topo(direita, claro=False):
    return (f'<div class="topo{" claro" if claro else ""}"><span><b>Valota Parfum</b> · guia de notas</span>'
            f'<span>{e(direita)}</span></div><div class="fio"></div>')


def capa(c, base):
    bolas = "".join(f'<div class="bola"><i style="background-image:url(\'{(base / n["foto"]).as_uri()}\');background-position:{n.get("pos_bola", n.get("pos", "center"))};background-size:{n.get("zoom_bola", "cover")}"></i>'
                    f'<span>{e(n["nome"])}</span></div>' for n in c["_notas"])
    fila = "".join(f'<img src="{(base / "frascos" / f).as_uri()}">' for f in c["frascos"])
    return (f'<div class="s capa">{fundo(c, base)}{topo("arrasta →")}<div class="pre">{e(c["pre"])}</div>'
            f'<div class="grande">{e(c["grande"])}<br><em>{e(c["destaque"])}</em></div>'
            f'<div class="apoio">{rico(c["apoio"])}</div><div class="bolas">{bolas}</div><div class="fila">{fila}</div></div>')


def nota(n, i, total, base):
    itens = "".join(f'<div class="item"><div class="frasco"><img src="{(base / "frascos" / f[0]).as_uri()}"></div>'
                    f'<div class="nome">{e(f[1])}</div><div class="marca">{e(f[2])}</div></div>' for f in n["frascos"])
    return (f'<div class="s">{fundo(n, base)}{topo(f"{i:02d}/{total:02d}", claro=True)}'
            f'<div class="foto" style="background-image:url(\'{(base / n["foto"]).as_uri()}\');background-position:{n.get("pos", "center")};background-size:{n.get("zoom", "cover")}"></div>'
            f'<div class="selo"><small>NOTA {i:02d}</small><b>{e(n["nome"])}</b></div>'
            f'<div class="desc">{rico(n["desc"])}</div><div class="grade">{itens}</div></div>')


def final(f):
    av = (TWEET / "avatar.png").as_uri()
    minis = "".join(f'<img src="{(TWEET / "feed-atual" / f"{k}.png").as_uri()}">' for k in (1, 2, 3))
    return (f'<div class="s fim">{topo("fim")}'
            f'<div class="rot">{e(f["rot"])}</div><div class="titulo">{rico(f["titulo"])}</div>'
            f'<div class="apoio">{rico(f["apoio"])}</div>'
            f'<div class="cartao"><div class="perfil"><img src="{av}"><div><b>valotaparfum</b><span>Valota Parfum</span></div>'
            f'<span class="seguir">Seguir</span></div><div class="minis">{minis}</div></div></div>')


def main():
    jp = Path(sys.argv[1]).resolve()
    so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    base = jp.parent
    d = json.loads(jp.read_text())
    d["capa"]["_notas"] = d["notas"]
    paginas = [capa(d["capa"], base)]
    for i, n in enumerate(d["notas"], 1):
        paginas.append(nota(n, i, len(d["notas"]), base))
    paginas.append(final(d["final"]))
    saida = base / "saida"
    (saida / "html").mkdir(parents=True, exist_ok=True)
    for i, corpo in enumerate(paginas, 1):
        if so and f"{i:02d}" not in so:
            continue
        h = saida / "html" / f"{i:02d}.html"
        h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{corpo}</body></html>')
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
