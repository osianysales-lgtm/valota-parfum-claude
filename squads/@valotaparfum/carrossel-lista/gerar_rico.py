#!/usr/bin/env python3
"""Molde "Quer ter cheiro de... HOMEM LISO / RICO / MILIONÁRIO" · Valota Parfum · 03/12/2026.

Ref.: instagram.com/p/DgdrDRqmAEE (@leperfumaria.br), 5 lâminas: liso → "Ou" → rico → "Ou" → milionário.
Igual à ref: chamada no topo, fileira de frascos, rótulo grande no meio com emoji, fileira de frascos.
Na paleta: fundo petróleo com luz no centro (no lugar da selfie da ref), Montserrat, emoji Apple sem contorno,
cor do rótulo sobe de nível (creme → âmbar → dourado).

Uso: python3 gerar_rico.py carrosseis/<nome>/carrossel.json
"""
import base64, html, json, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TWEET = AQUI.parent / "carrossel-tweet"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PET, NOITE, LUZ, CREME, AMBAR, AMAR = "#0F2E33", "#0A1F23", "#1A4A52", "#F2E8D8", "#D49A4E", "#FFC93C"
W, H = 1080, 1350

COR = {
    "creme": f"color:{CREME}",
    "ambar": f"color:{AMBAR}",
    "ouro": f"background:linear-gradient(180deg,{AMAR} 0%,{AMBAR} 100%);-webkit-background-clip:text;color:transparent",
}


def uri(p: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()


def fundo() -> str:
    grao = ("data:image/svg+xml;base64," + base64.b64encode(
        b"<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence "
        b"type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix "
        b"values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .05 0'/></filter><rect width='100%' height='100%' "
        b"filter='url(#n)'/></svg>").decode())
    return (f"background:radial-gradient(ellipse 70% 55% at 50% 52%, {LUZ} 0%, {PET} 55%, {NOITE} 100%);"
            f"" ), grao


def fileira(frascos, base: Path, larg_slot: int, alt: int) -> str:
    itens = []
    for f in frascos:
        img = base / f"{f['arq']}.png"
        esc = f.get("esc", 1.0)
        itens.append(
            f"<div class='slot' style='width:{larg_slot}px;height:{alt}px'>"
            f"<img src='{uri(img)}' style='max-width:{int(larg_slot*0.92*esc)}px;max-height:{int(alt*esc)}px'>"
            f"<i class='sombra'></i></div>")
    return "<div class='fila'>" + "".join(itens) + "</div>"


def lamina(l, base: Path) -> str:
    bg, grao = fundo()
    foto = ""
    if l.get("foto"):
        fp = base.parents[1] / l["foto"]
        foto = (f"<div class='foto' style=\"background-image:url('{uri(fp)}');background-position:{l.get('foto_pos', 'center')};"
                f"opacity:{l.get('foto_op', 0.3)}\"></div><div class='veu'></div>")
    css_base = f"""
@font-face {{ font-family:'Montserrat'; src:url('{(TWEET / 'fonts/Montserrat-VariableFont_wght.ttf').as_uri()}'); font-weight:100 900; }}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;{bg};font-family:'Montserrat';position:relative}}
.grao{{position:absolute;inset:0;background:url("{grao}");opacity:1;pointer-events:none}}
.vinheta{{position:absolute;inset:0;box-shadow:inset 0 0 220px 40px rgba(5,18,21,.75);pointer-events:none}}
.foto{{position:absolute;inset:-20px;background-size:cover;filter:blur(2px) saturate(.9)}}
.veu{{position:absolute;inset:0;background:radial-gradient(ellipse 75% 60% at 50% 50%, rgba(15,46,51,.35) 0%, rgba(10,31,35,.7) 100%)}}
.emo{{font-family:'Apple Color Emoji';font-size:.78em;-webkit-text-fill-color:initial;color:initial;margin-left:.18em;vertical-align:.04em}}
"""
    if l["tipo"] == "ou":
        corpo = f"<div class='ou'>{html.escape(l['texto'])}</div>"
        css = css_base + f".ou{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:{CREME};font-weight:900;font-size:150px;letter-spacing:-2px}}"
    else:
        n_cima, n_baixo = len(l["cima"]), len(l["baixo"])
        css = css_base + f"""
.topo{{position:absolute;top:120px;left:0;right:0;text-align:center;color:{CREME};font-weight:800;font-size:76px;letter-spacing:-1px}}
.zona{{position:absolute;left:40px;right:40px;display:flex;justify-content:center}}
.fila{{display:flex;justify-content:center;align-items:flex-end}}
.slot{{position:relative;display:flex;align-items:flex-end;justify-content:center}}
.slot img{{position:relative;z-index:2;filter:drop-shadow(0 18px 22px rgba(0,0,0,.45))}}
.sombra{{position:absolute;bottom:-14px;left:18%;right:18%;height:26px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0));z-index:1}}
.rotulo{{position:absolute;top:{l.get('rot_y', 690)}px;left:0;right:0;text-align:center;font-weight:900;font-size:{l.get('rot_tam', 118)}px;letter-spacing:-2px;line-height:1}}
.rotulo .txt{{{COR[l.get('cor', 'creme')]}}}
"""
        corpo = (f"<div class='topo'>{html.escape(l['topo'])}</div>"
                 f"<div class='zona' style='top:265px'>{fileira(l['cima'], base, int(1000/max(n_cima,4)) if n_cima>=4 else 300, 360)}</div>"
                 f"<div class='rotulo'><span class='txt'>{html.escape(l['rotulo'])}</span><span class='emo'>{l.get('emoji','')}</span></div>"
                 f"<div class='zona' style='top:870px'>{fileira(l['baixo'], base, int(1000/max(n_baixo,4)), 360)}</div>")
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{foto}{corpo}<div class='vinheta'></div><div class='grao'></div></body></html>"


def main():
    cfg_path = Path(sys.argv[1]).resolve()
    cfg = json.loads(cfg_path.read_text())
    pasta = cfg_path.parent
    base = pasta / cfg.get("frascos", "frascos/final")
    saida = pasta / "saida"; saida.mkdir(exist_ok=True)
    tmp = pasta / ".html"; tmp.mkdir(exist_ok=True)
    so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    for i, l in enumerate(cfg["laminas"], 1):
        nome = f"{i:02d}"
        if so and nome not in so:
            continue
        h = tmp / f"{nome}.html"; h.write_text(lamina(l, base))
        png = saida / f"{nome}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={W},{H}", f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
        print(png)


if __name__ == "__main__":
    main()
