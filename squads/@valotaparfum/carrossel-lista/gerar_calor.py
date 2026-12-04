#!/usr/bin/env python3
"""Molde CALOR (frasco + barras de acordes sobre foto da nota) · Valota Parfum · 03/12/2026.

Ref.: carrossel DgGh8xpFidw ("Perfumes para o CALOR do Brasil!"), 11 lâminas.
Igual à ref: capa com bandeja de frascos; 1 perfume por lâmina com foto da nota no fundo, nome no topo,
fio vertical + @ na lateral, frasco à esquerda e barras de acordes saindo de trás do frasco.
Na paleta: fundo da capa em petróleo com brilho âmbar, fotos com véu petróleo, barras na cor da família
olfativa (cartela oficial), texto creme. Árabe leva a pílula LEMBRA O. Fim = lâmina de seguir.

Uso: python3 gerar_calor.py carrosseis/<nome>/carrossel.json [01,03]
"""
import html, json, re, struct, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TWEET = AQUI.parent / "carrossel-tweet"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FF = AQUI.parents[1] / "@gabriel/squad-editor/node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg"

PET, NOITE, LUZ, CREME, AMBAR, AMAR = "#0F2E33", "#0A1F23", "#1A4A52", "#F2E8D8", "#D49A4E", "#FFC93C"
CEDRO, BERG, MENTA, ROSA, PIM, ALG = "#6B4430", "#B8BC5C", "#7DBFB3", "#E6AEB9", "#9C452A", "#DCD6E2"
W, H = 1080, 1350

# acorde -> (cor da família, cor do texto)
FAM = {}
for k in ("cítrico", "verde"): FAM[k] = (BERG, NOITE)
for k in ("aromático", "fresco", "aquático", "marinho", "salgado"): FAM[k] = (MENTA, NOITE)
for k in ("fresco especiado", "especiado quente", "picante suave"): FAM[k] = (PIM, CREME)
for k in ("amadeirado", "patchouli", "terroso", "balsâmico", "defumado", "animálico"): FAM[k] = (CEDRO, CREME)
for k in ("âmbar", "doce", "baunilha"): FAM[k] = (AMBAR, NOITE)
FAM["frutado"] = (AMAR, NOITE)
for k in ("floral", "rosa", "floral branco", "íris", "violeta"): FAM[k] = (ROSA, NOITE)
for k in ("almiscarado", "atalcado", "lavanda", "aldeídico"): FAM[k] = (ALG, NOITE)


def e(t):
    return html.escape(t or "").replace("\n", "<br>")


def rico(t):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(t))


def png_wh(p):
    with open(p, "rb") as f:
        f.read(16)
        return struct.unpack(">II", f.read(8))


CSS = f"""
@font-face {{ font-family: 'Montserrat'; src: url('{(TWEET / 'fonts/Montserrat-VariableFont_wght.ttf').as_uri()}'); font-weight: 100 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: {W}px; height: {H}px; overflow: hidden; font-family: 'Montserrat'; color: {CREME}; }}
.s {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {NOITE}; }}
.foto {{ position: absolute; inset: 0; background-size: cover; filter: brightness(.66) saturate(.92); }}
.veu {{ position: absolute; inset: 0;
       background: linear-gradient(180deg, rgba(10,31,35,.78) 0%, rgba(10,31,35,.18) 26%, rgba(15,46,51,.10) 60%, rgba(10,31,35,.55) 100%),
                   rgba(15,46,51,.22); }}
.fio {{ position: absolute; left: 46px; top: 0; width: 3px; height: 330px; background: {CREME}; opacity: .9; }}
.arroba {{ position: absolute; left: 33px; top: 640px; transform: rotate(-90deg); transform-origin: left top;
          font-size: 29px; font-weight: 800; letter-spacing: 3px; white-space: nowrap; }}
.nm {{ position: absolute; left: 90px; right: 90px; top: 92px; text-align: center; font-size: 58px; font-weight: 800;
      line-height: 1.05; text-transform: uppercase; letter-spacing: .5px; text-shadow: 0 3px 18px rgba(0,0,0,.45); }}
.sub {{ position: absolute; left: 90px; right: 90px; text-align: center; display: flex; justify-content: center; align-items: center;
       gap: 16px; flex-wrap: wrap; }}
.marca {{ font-size: 28px; font-weight: 700; letter-spacing: 4px; text-transform: uppercase; text-shadow: 0 2px 10px rgba(0,0,0,.5); }}
.lembra {{ background: {AMBAR}; color: {NOITE}; font-size: 28px; font-weight: 800; padding: 8px 20px; border-radius: 10px;
          text-transform: uppercase; letter-spacing: .5px; }}
.frasco {{ position: absolute; z-index: 3; filter: drop-shadow(0 26px 34px rgba(0,0,0,.55)); }}
.barras {{ position: absolute; z-index: 2; }}
.barra {{ height: 54px; margin-bottom: 7px; border-radius: 0 12px 12px 0; display: flex; align-items: center; justify-content: center;
         font-size: 29px; font-weight: 700; white-space: nowrap; box-shadow: 0 4px 12px rgba(0,0,0,.25); }}

/* capa */
.capa {{ background: radial-gradient(70% 42% at 50% 72%, rgba(212,154,78,.95) 0%, rgba(212,154,78,.35) 38%, rgba(26,74,82,0) 72%),
                     radial-gradient(120% 80% at 50% 0%, {LUZ} 0%, {PET} 45%, {NOITE} 100%); }}
.perfil-topo {{ position: absolute; top: 58px; left: 0; right: 0; display: flex; justify-content: center; align-items: center; gap: 16px;
               font-size: 32px; font-weight: 700; }}
.perfil-topo img {{ width: 66px; height: 66px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 3px {AMBAR}; }}
.capa h1 {{ position: absolute; top: 190px; left: 40px; right: 40px; text-align: center; font-size: 82px; font-weight: 900; line-height: 1.06;
           text-transform: uppercase; letter-spacing: -1px; text-shadow: 0 4px 24px rgba(0,0,0,.35); }}
.capa h1 em {{ font-style: normal; color: {AMBAR}; }}
.seta {{ position: absolute; top: 418px; left: 50%; transform: translateX(-50%); }}
.bandeja {{ position: absolute; left: 70px; right: 70px; top: 1080px; height: 120px; border-radius: 50%;
           background: radial-gradient(ellipse at 50% 35%, #F7F7F4 0%, #C9CDCD 38%, #7E8889 70%, #3E4748 100%);
           box-shadow: 0 30px 50px rgba(0,0,0,.55), inset 0 -10px 18px rgba(0,0,0,.35); }}
.bandeja::after {{ content: ''; position: absolute; left: 34px; right: 34px; top: 14px; height: 70px; border-radius: 50%;
                  background: radial-gradient(ellipse at 50% 40%, #E9ECEA 0%, #AEB5B6 60%, #8A9394 100%); }}
.fila {{ position: absolute; left: 50px; right: 50px; bottom: {H - 1138}px; display: flex; justify-content: center; align-items: flex-end; gap: 4px; z-index: 2; }}
.fila img {{ filter: drop-shadow(0 14px 16px rgba(0,0,0,.45)); }}

/* fim */
.fim {{ background: radial-gradient(120% 90% at 20% 0%, #164048 0%, {PET} 45%, {NOITE} 100%); padding: 0 84px; display: flex; flex-direction: column; }}
.fim .r {{ margin-top: 250px; font-size: 28px; font-weight: 700; letter-spacing: 8px; text-transform: uppercase; color: {AMBAR}; }}
.fim .titulo {{ font-size: 84px; font-weight: 900; line-height: 1.04; margin-top: 26px; letter-spacing: -1px; }}
.fim .titulo em {{ font-style: normal; color: {AMBAR}; }}
.fim .apoio {{ font-size: 38px; line-height: 1.32; margin-top: 36px; opacity: .9; }}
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

SETA = f"""<svg class="seta" width="230" height="46" viewBox="0 0 230 46"><rect x="2" y="2" width="226" height="42" rx="21" fill="none" stroke="{CREME}" stroke-width="4"/>
<path d="M44 23 H178 M162 11 L182 23 L162 35" fill="none" stroke="{CREME}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


def capa(c, base):
    av = (TWEET / "avatar.png").as_uri()
    imgs = []
    for arq, alt in c["frascos"]:
        p = base / "frascos" / arq
        w, h = png_wh(p)
        hh = alt
        ww = round(w * hh / h)
        imgs.append(f'<img src="{p.as_uri()}" style="height:{hh}px;width:{ww}px">')
    return (f'<div class="s capa"><div class="perfil-topo"><img src="{av}">valotaparfum</div>'
            f'<h1>{rico(c["titulo"])}</h1>{SETA}<div class="bandeja"></div><div class="fila">{"".join(imgs)}</div></div>')


def ficha(p, base):
    foto = (base / "fundos" / p["fundo"]).as_uri()
    fr = base / "frascos" / p["frasco"]
    w, h = png_wh(fr)
    # frasco: cabe em 430 × 720, base em y=1215
    esc = min(720 / h, 430 / w) * p.get("escala", 1)
    fw, fh = round(w * esc), round(h * esc)
    fx = 85 + (450 - fw) // 2
    fy = 1215 - fh
    # barras saem de trás do frasco
    ac = p["acordes"]
    n = len(ac)
    bx = fx + fw - 70
    by = max(fy + 120, 1215 - fh // 2 - (n * 61) // 2 - 30)
    by = min(by, 1300 - n * 61)
    barras = []
    for i, a in enumerate(ac):
        nome, pct = (a if isinstance(a, list) else [a, 100 - i * (55 / max(n - 1, 1))])
        cor, txt = FAM[nome]
        vis = round(170 + 290 * (pct / 100))
        vis = min(vis, W - 40 - bx - 70)
        barras.append(f'<div class="barra" style="width:{vis + 70}px;padding-left:70px;background:{cor};color:{txt}">{e(nome)}</div>')
    nm_linhas = 2 if len(p["nome"]) > 22 else 1
    sub_top = 92 + nm_linhas * 62 + 22
    lembra = f'<span class="lembra">Lembra o {e(p["lembra"])}</span>' if p.get("lembra") else ""
    return (f'<div class="s"><div class="foto" style="background-image:url(\'{foto}\');background-position:{p.get("pos", "center")};background-size:{p.get("zoom", "cover")}"></div>'
            f'<div class="veu"></div><div class="fio"></div><div class="arroba">@VALOTAPARFUM</div>'
            f'<div class="nm">{e(p["nome"])}</div>'
            f'<div class="sub" style="top:{sub_top}px"><span class="marca">{e(p["marca"])}</span>{lembra}</div>'
            f'<div class="barras" style="left:{bx}px;top:{by}px">{"".join(barras)}</div>'
            f'<img class="frasco" src="{fr.as_uri()}" style="left:{fx}px;top:{fy}px;width:{fw}px;height:{fh}px"></div>')


def final(f):
    av = (TWEET / "avatar.png").as_uri()
    minis = "".join(f'<img src="{(TWEET / "feed-atual" / f"{k}.png").as_uri()}">' for k in (1, 2, 3))
    return (f'<div class="s fim"><div class="fio" style="left:46px"></div>'
            f'<div class="r">{e(f["rot"])}</div><div class="titulo">{rico(f["titulo"])}</div>'
            f'<div class="apoio">{rico(f["apoio"])}</div>'
            f'<div class="cartao"><div class="perfil"><img src="{av}"><div><b>valotaparfum</b><span>Valota Parfum</span></div>'
            f'<span class="seguir">Seguir</span></div><div class="minis">{minis}</div></div></div>')


def main():
    jp = Path(sys.argv[1]).resolve()
    so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    base = jp.parent
    d = json.loads(jp.read_text())
    paginas = [capa(d["capa"], base)] + [ficha(p, base) for p in d["perfumes"]] + [final(d["final"])]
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
    print(f"Pronto: {len(paginas)} lâminas em {saida}")


if __name__ == "__main__":
    main()
