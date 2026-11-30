#!/usr/bin/env python3
"""Molde ESTRANHOS (ficha de acordes + notas) · Valota Parfum · 30/11/2026.

Versão Valota Parfum do carrossel "Perfumes estranhos com as notas mais inusitadas" (@lafeeperfumes DgBMxslli2s):
cada perfume em ficha bege → nome (Gotham) + marca, frasco real recortado, barras dos ACORDES PRINCIPAIS
da Fragrantica (largura = força; acorde estranho em caixa petróleo com letra amarela), fileira de fotos
reais das notas (Fragrantica o.<ID>.jpg) e 1 frase curta. Capa bege com fotos das notas estranhas + 7 frascos.
Final petróleo com cartão do perfil (carrossel-tweet/feed-atual).

Uso: python3 gerar_estranhos.py carrosseis/<nome>/carrossel.json [02,04]
Saída: carrosseis/<nome>/saida/01.png … + 01-feed34.png (prévia da grade).
JSON: capa{pre, grande, apoio, bolas[[id, nome]], frascos[]},
      perfumes[{nome, marca, frasco, acordes[[nome, %, estranho?]], notas[[id, nome]], desc, tam_nome?, alt_frasco?}],
      final{rot, titulo, apoio}
`*palavra*` = destaque.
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
.s {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; color: {PET};
     background: radial-gradient(90% 60% at 30% 38%, #F8F1E5 0%, {BEGE} 60%, #E9DCC7 100%); }}
.topo {{ position: absolute; left: 64px; right: 64px; top: 52px; display: flex; justify-content: space-between;
        font-size: 22px; font-weight: 600; letter-spacing: 6px; text-transform: uppercase; z-index: 3; }}
.topo b {{ font-weight: 800; }}
.fio {{ position: absolute; left: 64px; right: 64px; top: 98px; height: 2px; background: {PET}; opacity: .22; }}
.rot {{ font-size: 19px; font-weight: 800; letter-spacing: 6px; text-transform: uppercase; opacity: .55; }}

/* ---------- ficha do perfume ---------- */
.nm {{ position: absolute; left: 64px; right: 64px; top: 138px; font-family: 'Gotham'; line-height: 1; letter-spacing: -1px; }}
.mc {{ position: absolute; left: 66px; top: 0; font-size: 26px; font-weight: 300; letter-spacing: 8px; text-transform: uppercase; }}
.frasco {{ position: absolute; left: 40px; width: 420px; top: 300px; height: 560px; display: flex; align-items: flex-end; justify-content: center; }}
.frasco::after {{ content: ''; position: absolute; bottom: -10px; left: 50%; width: 300px; height: 28px; transform: translateX(-50%);
                 background: radial-gradient(ellipse at center, rgba(15,46,51,.30) 0%, rgba(15,46,51,0) 70%); }}
.frasco img {{ max-width: 400px; object-fit: contain; position: relative; z-index: 1; }}
.acordes {{ position: absolute; left: 500px; right: 64px; top: 318px; }}
.acordes .rot {{ margin-bottom: 18px; }}
.barra {{ height: 50px; margin-bottom: 10px; border-radius: 6px; display: flex; align-items: center; padding: 0 20px;
         font-size: 23px; font-weight: 600; white-space: nowrap; background: rgba(15,46,51,.12); }}
.barra.x {{ background: {PET}; color: {AMAR}; font-weight: 800; letter-spacing: .5px; }}
.notas {{ position: absolute; left: 64px; right: 64px; top: 912px; }}
.notas .rot {{ margin-bottom: 16px; }}
.fila {{ display: flex; gap: 14px; }}
.nt {{ flex: 1; min-width: 0; max-width: 147px; text-align: center; }}
.nt i {{ display: block; width: 100%; aspect-ratio: 1; border-radius: 14px; background-size: cover; background-position: center;
        box-shadow: 0 10px 22px rgba(15,46,51,.16); border: 4px solid {CREME}; }}
.nt span {{ display: block; margin-top: 10px; font-size: 19px; font-weight: 700; line-height: 1.15; }}
.desc {{ position: absolute; left: 64px; right: 64px; bottom: 52px; font-size: 30px; line-height: 1.34; font-weight: 400; text-wrap: balance; }}
.desc em {{ font-style: normal; font-weight: 800; }}

/* ---------- capa ---------- */
.capa .pre {{ position: absolute; left: 0; right: 0; top: 200px; text-align: center; font-size: 66px; font-weight: 300; letter-spacing: 26px; padding-left: 26px; }}
.capa .grande {{ position: absolute; left: 0; right: 0; top: 290px; text-align: center; }}
.capa .grande em {{ font-style: normal; display: inline-block; font-family: 'Gotham'; font-size: 128px; line-height: 1; letter-spacing: -2px;
                    background: {PET}; color: {AMAR}; padding: 22px 36px 12px; border-radius: 12px; box-shadow: 0 20px 44px rgba(10,31,35,.25); }}
.capa .apoio {{ position: absolute; left: 90px; right: 90px; top: 492px; text-align: center; font-size: 38px; line-height: 1.3; font-weight: 400; text-wrap: balance; }}
.capa .apoio em {{ font-style: normal; font-weight: 800; }}
.bolas {{ position: absolute; left: 70px; right: 70px; top: 650px; display: flex; justify-content: space-between; }}
.bola {{ display: flex; flex-direction: column; align-items: center; width: 168px; }}
.bola i {{ width: 150px; height: 150px; border-radius: 50%; background-size: cover; background-position: center; box-shadow: 0 0 0 5px {BEGE}, 0 0 0 8px {PET}; }}
.bola span {{ margin-top: 18px; font-size: 18px; font-weight: 800; letter-spacing: 3px; text-transform: uppercase; text-align: center; line-height: 1.2; }}
.frascos {{ position: absolute; left: 76px; right: 76px; bottom: 64px; height: 390px; display: flex; justify-content: space-between; align-items: flex-end; }}
.frascos img {{ object-fit: contain; filter: drop-shadow(0 14px 16px rgba(15,46,51,.25)); }}

/* ---------- final ---------- */
.fim {{ background: radial-gradient(120% 90% at 20% 0%, #164048 0%, {PET} 45%, {NOITE} 100%); color: {CREME}; padding: 0 84px; display: flex; flex-direction: column; }}
.fim .topo {{ color: {CREME}; }} .fim .fio {{ background: {CREME}; }}
.fim .r {{ margin-top: 250px; font-size: 26px; font-weight: 700; letter-spacing: 8px; text-transform: uppercase; color: {AMBAR}; }}
.fim .titulo {{ font-family: 'Gotham'; font-size: 92px; line-height: 1.02; margin-top: 26px; letter-spacing: -1px; }}
.fim .titulo em {{ font-style: normal; color: {AMBAR}; }}
.fim .apoio {{ font-size: 38px; line-height: 1.32; margin-top: 36px; opacity: .88; }}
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


def topo(direita, sub=" · perfumes estranhos"):
    return (f'<div class="topo"><span><b>Valota Parfum</b>{sub}</span>'
            f'<span>{e(direita)}</span></div><div class="fio"></div>')


def capa(c, base):
    bolas = "".join(f'<div class="bola"><i style="background-image:url(\'{(base / "notas" / f"{i}.jpg").as_uri()}\')"></i>'
                    f'<span>{e(n)}</span></div>' for i, n in c["bolas"])
    fr = "".join(f'<img src="{(base / "frascos" / f).as_uri()}" style="height:{h}px">' for f, h in c["frascos"])
    return (f'<div class="s capa">{topo("arrasta →", "")}<div class="pre">{e(c["pre"])}</div>'
            f'<div class="grande"><em>{e(c["grande"])}</em></div>'
            f'<div class="apoio">{rico(c["apoio"])}</div><div class="bolas">{bolas}</div><div class="frascos">{fr}</div></div>')


def ficha(p, i, total, base):
    nome = p["nome"]
    tam = p.get("tam_nome") or min(86, int(950 / (len(nome) * 0.60)))
    mc_top = 138 + tam + 18
    maxw = max(a[1] for a in p["acordes"])
    barras = "".join(f'<div class="barra{" x" if len(a) > 2 and a[2] else ""}" style="width:{max(38, a[1] / maxw * 100):.0f}%">{e(a[0])}</div>'
                     for a in p["acordes"])
    notas = "".join(f'<div class="nt"><i style="background-image:url(\'{(base / "notas" / f"{nid}.jpg").as_uri()}\')"></i><span>{e(n)}</span></div>'
                    for nid, n in p["notas"])
    alt = p.get("alt_frasco", 540)
    return (f'<div class="s">{topo(f"{i:02d}/{total:02d}")}'
            f'<div class="nm" style="font-size:{tam}px">{e(nome)}</div><div class="mc" style="top:{mc_top}px">{e(p["marca"])}</div>'
            f'<div class="frasco"><img src="{(base / "frascos" / p["frasco"]).as_uri()}" style="max-height:{alt}px"></div>'
            f'<div class="acordes"><div class="rot">Acordes principais</div>{barras}</div>'
            f'<div class="notas"><div class="rot">Notas</div><div class="fila">{notas}</div></div>'
            f'<div class="desc">{rico(p["desc"])}</div></div>')


def final(f):
    av = (TWEET / "avatar.png").as_uri()
    minis = "".join(f'<img src="{(TWEET / "feed-atual" / f"{k}.png").as_uri()}">' for k in (1, 2, 3))
    return (f'<div class="s fim">{topo("fim")}'
            f'<div class="r">{e(f["rot"])}</div><div class="titulo">{rico(f["titulo"])}</div>'
            f'<div class="apoio">{rico(f["apoio"])}</div>'
            f'<div class="cartao"><div class="perfil"><img src="{av}"><div><b>valotaparfum</b><span>Valota Parfum</span></div>'
            f'<span class="seguir">Seguir</span></div><div class="minis">{minis}</div></div></div>')


def main():
    jp = Path(sys.argv[1]).resolve()
    so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    base = jp.parent
    d = json.loads(jp.read_text())
    paginas = [capa(d["capa"], base)]
    for i, p in enumerate(d["perfumes"], 1):
        paginas.append(ficha(p, i, len(d["perfumes"]), base))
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
