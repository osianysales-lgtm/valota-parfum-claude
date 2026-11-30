#!/usr/bin/env python3
"""Molde LAUDO (exame de laboratório moderno) · Valota Parfum · 27/11/2026.

Pouco texto: 1 frase grande + 1 linha curta + medidor de gravidade por slide.
Paleta Petróleo & Âmbar: slides alternam petróleo (texto creme, âmbar) e bege
(texto petróleo; destaque em caixa petróleo com letra amarela, nunca âmbar no bege).

Uso: python3 gerar_laudo.py carrosseis/<nome>/carrossel.json
Saída: carrosseis/<nome>/saida/01.png … + 01-feed34.png (prévia da grade).
"""
import html, json, shutil, subprocess, sys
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
    """*palavra* = destaque (âmbar no escuro, caixa petróleo/amarelo no bege)."""
    import re
    return re.sub(r"\*(.+?)\*", r'<em>\1</em>', e(t))


CSS = f"""
@font-face {{ font-family: 'Montserrat'; src: url('{(TWEET / 'fonts/Montserrat-VariableFont_wght.ttf').as_uri()}'); font-weight: 100 900; }}
@font-face {{ font-family: 'Gotham'; src: url('{Path('~/Library/Fonts/Gotham Black.otf').expanduser().as_uri()}'); font-weight: 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: {W}px; height: {H}px; overflow: hidden; font-family: 'Montserrat'; }}
.s {{ position: relative; width: {W}px; height: {H}px; padding: 70px 84px; display: flex; flex-direction: column; overflow: hidden; }}
.dark {{ background: radial-gradient(120% 90% at 20% 0%, #164048 0%, {PET} 45%, {NOITE} 100%); color: {CREME}; }}
.light {{ background: {BEGE}; color: {PET}; }}
/* barra de laudo */
.topo {{ display: flex; justify-content: space-between; align-items: center; font-size: 25px; font-weight: 600; letter-spacing: 5px; text-transform: uppercase; opacity: .75; }}
.topo b {{ font-weight: 800; }}
.linha {{ height: 2px; background: currentColor; opacity: .18; margin-top: 26px; }}
/* número gigante vazado */
.num {{ font-family: 'Gotham'; font-size: 380px; line-height: .8; margin-top: 80px; color: transparent; letter-spacing: -6px; }}
.dark .num {{ -webkit-text-stroke: 3px {AMBAR}; }}
.light .num {{ -webkit-text-stroke: 3px {PET}; }}
.rot {{ font-size: 26px; font-weight: 700; letter-spacing: 8px; text-transform: uppercase; margin-top: 40px; }}
.dark .rot {{ color: {AMBAR}; }}
.titulo {{ font-weight: 900; font-size: 102px; line-height: 1.02; letter-spacing: -2px; margin-top: 18px; }}
.apoio {{ font-weight: 400; font-size: 46px; line-height: 1.3; margin-top: 34px; opacity: .85; }}
.dark em {{ font-style: normal; color: {AMBAR}; }}
.light em {{ font-style: normal; background: {PET}; color: {AMAR}; padding: 0 14px; border-radius: 10px; }}
/* medidor */
.med {{ margin-top: auto; }}
.med-top {{ display: flex; justify-content: space-between; align-items: baseline; font-size: 25px; font-weight: 700; letter-spacing: 6px; text-transform: uppercase; }}
.nivel {{ font-size: 30px; letter-spacing: 3px; font-weight: 900; padding: 8px 18px; border-radius: 8px; }}
.dark .nivel {{ background: {AMBAR}; color: {NOITE}; }}
.light .nivel {{ background: {PET}; color: {AMAR}; }}
.barras {{ display: flex; gap: 12px; margin-top: 22px; }}
.barras i {{ flex: 1; height: 22px; border-radius: 11px; }}
.dark .barras i {{ background: rgba(251,246,238,.14); }}
.dark .barras i.on {{ background: {AMBAR}; box-shadow: 0 0 24px rgba(212,154,78,.45); }}
.light .barras i {{ background: rgba(15,46,51,.12); }}
.light .barras i.on {{ background: {PET}; }}
/* capa */
.capa .tag {{ align-self: flex-start; margin-top: 110px; border: 2px solid {AMBAR}; color: {AMBAR}; border-radius: 100px; padding: 12px 30px; font-size: 26px; font-weight: 700; letter-spacing: 6px; }}
.capa .grande {{ font-family: 'Gotham'; font-size: 206px; line-height: .86; letter-spacing: -5px; margin-top: 46px; }}
.capa .fino {{ font-weight: 200; font-size: 100px; letter-spacing: 15px; margin-top: 18px; text-transform: uppercase; }}
.carimbo {{ align-self: flex-end; margin: 70px 10px 0 0; transform: rotate(-8deg); border: 7px solid {AMAR}; color: {AMAR}; border-radius: 18px; padding: 10px 30px 4px; font-family: 'Gotham'; font-size: 104px; letter-spacing: 5px; padding: 16px 40px 8px; }}
.carimbo small {{ display: block; font-family: 'Montserrat'; font-weight: 700; font-size: 20px; letter-spacing: 5px; text-align: center; margin: -2px 0 8px; }}
.capa .apoio {{ margin-top: auto; font-size: 50px; }}
.arrasta {{ margin-top: 56px; display: flex; justify-content: space-between; font-size: 25px; font-weight: 700; letter-spacing: 6px; text-transform: uppercase; opacity: .7; }}
/* final */
.fim .rot {{ margin-top: 120px; }}
.fim .titulo {{ font-size: 84px; }}
.cartao {{ margin-top: auto; background: rgba(251,246,238,.07); border: 1px solid rgba(251,246,238,.14); border-radius: 28px; padding: 30px; }}
.perfil {{ display: flex; align-items: center; gap: 24px; }}
.perfil img {{ width: 104px; height: 104px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 5px {NOITE}, 0 0 0 9px {AMBAR}; }}
.perfil div {{ flex: 1; }}
.perfil b {{ display: block; font-size: 36px; font-weight: 800; }}
.perfil span {{ font-size: 28px; opacity: .7; }}
.seguir {{ background: {AMBAR}; color: {NOITE}; font-weight: 800; font-size: 30px; padding: 18px 40px; border-radius: 14px; }}
.minis {{ display: flex; gap: 12px; margin-top: 26px; }}
.minis img {{ flex: 1; width: 0; height: 300px; object-fit: cover; object-position: top; border-radius: 12px; }}
"""


def topo(i, total):
    return (f'<div class="topo"><span><b>Valota Parfum</b> · exame olfativo</span><span>{i:02d}/{total:02d}</span></div>'
            '<div class="linha"></div>')


def medidor(n, nivel):
    barras = "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(5))
    return (f'<div class="med"><div class="med-top"><span>Gravidade</span><span class="nivel">{e(nivel)}</span></div>'
            f'<div class="barras">{barras}</div></div>')


def capa(c):
    return (f'<div class="s dark capa">{topo(0, 0).replace("00/00", "laudo")}'
            f'<div class="tag">{e(c["tag"])}</div><div class="grande">{e(c["grande"])}</div>'
            f'<div class="fino">{e(c["fino"])}</div>'
            f'<div class="carimbo">{e(c["carimbo"])}</div>'
            f'<div class="apoio">{rico(c["apoio"])}</div>'
            f'<div class="arrasta"><span>@valotaparfum</span><span>arrasta →</span></div></div>')


def sintoma(s, i, total, tema):
    return (f'<div class="s {tema}">{topo(i, total)}<div class="num">{i:02d}</div>'
            f'<div class="rot">Sintoma</div><div class="titulo">{rico(s["titulo"])}</div>'
            f'<div class="apoio">{rico(s["apoio"])}</div>{medidor(s["n"], s["nivel"])}</div>')


def final(f, base):
    av = (TWEET / "avatar.png").as_uri()
    minis = "".join(f'<img src="{(TWEET / "feed-atual" / f"{k}.png").as_uri()}">' for k in (1, 2, 3))
    return (f'<div class="s dark fim">{topo(0, 0).replace("00/00", "conclusão")}'
            f'<div class="rot">{e(f["rot"])}</div><div class="titulo">{rico(f["titulo"])}</div>'
            f'<div class="apoio">{rico(f["apoio"])}</div>'
            f'<div class="cartao"><div class="perfil"><img src="{av}"><div><b>valotaparfum</b><span>Valota Parfum</span></div>'
            f'<span class="seguir">Seguir</span></div><div class="minis">{minis}</div></div></div>')


def main():
    jp = Path(sys.argv[1]).resolve()
    base = jp.parent
    d = json.loads(jp.read_text())
    sint = d["sintomas"]
    paginas = [capa(d["capa"])]
    for i, s in enumerate(sint, 1):
        paginas.append(sintoma(s, i, len(sint), "light" if i % 2 == 0 else "dark"))
    paginas.append(final(d["final"], base))
    saida = base / "saida"
    if saida.exists():
        shutil.rmtree(saida)
    (saida / "html").mkdir(parents=True)
    for i, corpo in enumerate(paginas, 1):
        h = saida / "html" / f"{i:02d}.html"
        h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{corpo}</body></html>')
        png = saida / f"{i:02d}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={W},{H}", "--virtual-time-budget=3000", f"--screenshot={png}", h.as_uri()],
                       check=True, capture_output=True)
        print("  ok", png.name)
    if FF.exists():  # prévia da grade (miolo 3:4)
        subprocess.run([str(FF), "-loglevel", "error", "-y", "-i", str(saida / "01.png"),
                        "-vf", "crop=1012:1350:34:0", str(saida / "01-feed34.png")], check=True)
    print(f"Pronto: {len(paginas)} slides em {saida}")


if __name__ == "__main__":
    main()
