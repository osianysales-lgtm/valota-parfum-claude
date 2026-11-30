#!/usr/bin/env python3
"""Molde GUIA DA LINHA (fundo de notas · petróleo) · Valota Parfum · 30/11/2026.

Versão carrossel do v106 "Guia rápido da linha Club de Nuit": 1 par por slide (frasco árabe grande à esquerda,
grife menor à direita com chip "LEMBRA O"), fundo de fotos reais das notas do par espalhadas e desfocadas,
fileira "NOTAS EM COMUM" (só notas que os DOIS têm na Fragrantica). Capa com 1 LINHA, 15 GRIFES / ESCONDIDAS
+ leque de frascos; slide do Aventus com os 3 Intense Man; final com o print do grupo do WhatsApp + cartão do perfil.

Uso: python3 gerar_guia_linha.py carrosseis/<nome>/carrossel.json [02,05]
Pasta do carrossel: frascos/<chave>.png (recortes) · notas/<chave>.png (recortes) · grupo.png
Saída: carrosseis/<nome>/saida/01.png … + 01-feed34.png (prévia da grade).
`*palavra*` = destaque amarelo.
"""
import html, json, random, re, struct, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TWEET = AQUI.parent / "carrossel-tweet"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FF = AQUI.parents[1] / "@gabriel/squad-editor/node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg"

PET, NOITE, PET2, BEGE, AMBAR, AMAR, CREME = "#0F2E33", "#0A1F23", "#1A4A52", "#F2E8D8", "#D49A4E", "#FFC93C", "#FBF6EE"
W, H = 1080, 1350


def e(t):
    return html.escape(t or "").replace("\n", "<br>")


def rico(t):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(t))


def ar(p):
    """largura/altura lida do cabeçalho do PNG."""
    with open(p, "rb") as f:
        f.read(16)
        w, h = struct.unpack(">II", f.read(8))
    return w / h


def caixa(p, hmax, wmax):
    a = ar(p)
    h = hmax
    if h * a > wmax:
        h = wmax / a
    return round(h * a), round(h)


CSS = f"""
@font-face {{ font-family: 'Montserrat'; src: url('{(TWEET / 'fonts/Montserrat-VariableFont_wght.ttf').as_uri()}'); font-weight: 100 900; }}
@font-face {{ font-family: 'Gotham'; src: url('{Path('~/Library/Fonts/Gotham Black.otf').expanduser().as_uri()}'); font-weight: 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: {W}px; height: {H}px; overflow: hidden; font-family: 'Montserrat'; background: {NOITE}; }}
.s {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; color: {CREME};
     background: radial-gradient(80% 60% at 50% 42%, {PET2} 0%, {PET} 52%, {NOITE} 100%); }}
.nt {{ position: absolute; transform: translate(-50%, -50%); object-fit: contain; pointer-events: none; }}
.veu {{ position: absolute; inset: 0; background: radial-gradient(62% 50% at 50% 50%, rgba(15,46,51,.78) 0%, rgba(15,46,51,.45) 60%, rgba(10,31,35,.15) 100%); }}
.z {{ position: absolute; inset: 0; z-index: 2; }}
.topo {{ position: absolute; left: 64px; right: 64px; top: 50px; display: flex; justify-content: space-between;
        font-size: 21px; font-weight: 600; letter-spacing: 6px; text-transform: uppercase; opacity: .8; }}
.topo b {{ font-weight: 800; }}
.chip {{ display: inline-block; background: {AMBAR}; color: {NOITE}; font-size: 22px; font-weight: 800; letter-spacing: 4px;
        padding: 9px 22px 8px; border-radius: 40px; text-transform: uppercase; }}
.cab {{ position: absolute; left: 0; right: 0; top: 118px; text-align: center; }}
.linha {{ margin-top: 22px; font-size: 30px; font-weight: 700; letter-spacing: 14px; padding-left: 14px; color: {AMBAR}; }}
.var {{ font-family: 'Gotham'; line-height: 1; margin-top: 10px; letter-spacing: -1px; white-space: nowrap; }}
.fr {{ position: absolute; filter: drop-shadow(0 26px 30px rgba(0,0,0,.45)); }}
.fr.card {{ border-radius: 16px; filter: drop-shadow(0 20px 26px rgba(0,0,0,.5)); }}
.sombra {{ position: absolute; height: 34px; transform: translateX(-50%);
          background: radial-gradient(ellipse at center, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 70%); }}
.verbo {{ position: absolute; transform: translateX(-50%); white-space: nowrap; background: {CREME}; color: {PET};
         font-size: 22px; font-weight: 800; letter-spacing: 3px; padding: 9px 20px 8px; border-radius: 40px; }}
.verbo::after {{ content: ''; position: absolute; left: 50%; bottom: -9px; margin-left: -9px; border: 9px solid transparent; border-bottom: 0; border-top-color: {CREME}; }}
.grife {{ position: absolute; text-align: center; transform: translateX(-50%); width: 400px; }}
.grife b {{ display: block; font-family: 'Gotham'; font-weight: 900; font-size: 34px; line-height: 1.06; color: {AMAR}; text-wrap: balance; }}
.grife span {{ display: block; margin-top: 10px; font-size: 21px; font-weight: 700; letter-spacing: 4px; color: {CREME}; opacity: .85; }}
.notas {{ position: absolute; left: 60px; right: 60px; bottom: 54px; text-align: center; }}
.notas .rot {{ font-size: 21px; font-weight: 800; letter-spacing: 7px; color: {AMBAR}; margin-bottom: 18px; padding-left: 7px; }}
.fila {{ display: flex; justify-content: center; gap: 18px; }}
.bola {{ width: 196px; text-align: center; }}
.bola i {{ display: block; width: 128px; height: 128px; margin: 0 auto; border-radius: 50%; background: rgba(251,246,238,.10) center / 84% no-repeat;
          box-shadow: inset 0 0 0 2px rgba(212,154,78,.55); }}
.bola span {{ display: block; margin-top: 12px; font-size: 21px; font-weight: 800; letter-spacing: 1.5px; white-space: nowrap; }}

/* capa */
.capa .t {{ position: absolute; left: 0; right: 0; top: 150px; text-align: center; font-family: 'Gotham'; font-size: 118px; line-height: 1; letter-spacing: -2px; }}
.capa .t em {{ font-style: normal; color: {AMAR}; }}
.capa .cx {{ position: absolute; left: 0; right: 0; top: 410px; text-align: center; }}
.capa .cx span {{ display: inline-block; font-family: 'Gotham'; font-size: 96px; line-height: 1; color: {AMAR}; background: {NOITE};
                 padding: 22px 40px 14px; border-radius: 14px; box-shadow: 0 0 0 3px rgba(212,154,78,.6), 0 24px 50px rgba(0,0,0,.45); }}
.capa .ap {{ position: absolute; left: 130px; right: 130px; top: 580px; text-align: center; font-size: 34px; line-height: 1.3; font-weight: 500; text-wrap: balance; }}
.capa .ap em {{ font-style: normal; font-weight: 800; color: {AMAR}; }}

/* aventus */
.av .t {{ position: absolute; left: 0; right: 0; top: 118px; text-align: center; font-family: 'Gotham'; font-size: 84px; line-height: 1; }}
.av .sub {{ position: absolute; left: 0; right: 0; top: 214px; text-align: center; font-size: 30px; font-weight: 600; }}
.av .sub b {{ color: {AMAR}; font-weight: 800; }}
.selo {{ position: absolute; width: 132px; height: 132px; border-radius: 50%; background: {AMAR}; color: {NOITE}; font-family: 'Gotham';
        font-size: 56px; display: flex; align-items: center; justify-content: center; transform: rotate(-12deg); box-shadow: 0 14px 30px rgba(0,0,0,.4); }}
.rot3 {{ position: absolute; transform: translateX(-50%); text-align: center; width: 300px; font-size: 24px; font-weight: 800; letter-spacing: 3px; line-height: 1.15; }}
.rot3 small {{ display: block; font-size: 19px; font-weight: 600; letter-spacing: 3px; opacity: .7; margin-bottom: 4px; }}

/* final */
.fim .t {{ position: absolute; left: 90px; right: 90px; top: 150px; text-align: center; font-family: 'Gotham'; font-size: 78px; line-height: 1.06; text-wrap: balance; }}
.fim .t em {{ font-style: normal; color: {AMAR}; }}
.fim .ap {{ position: absolute; left: 120px; right: 120px; top: 420px; text-align: center; font-size: 34px; line-height: 1.32; font-weight: 500; text-wrap: balance; }}
.print {{ position: absolute; left: 50%; top: 545px; width: 460px; transform: translateX(-50%) rotate(-2deg); border-radius: 22px;
         box-shadow: 0 0 0 6px {CREME}, 0 30px 60px rgba(0,0,0,.5); }}
.pil {{ position: absolute; left: 0; right: 0; top: 960px; text-align: center; }}
.pil span {{ display: inline-block; background: {AMAR}; color: {NOITE}; font-size: 30px; font-weight: 800; letter-spacing: 3px; padding: 14px 34px 12px; border-radius: 50px; }}
.cartao {{ position: absolute; left: 110px; right: 110px; bottom: 70px; background: rgba(251,246,238,.07); border: 1px solid rgba(251,246,238,.16);
          border-radius: 26px; padding: 26px 30px; display: flex; align-items: center; gap: 24px; }}
.cartao img {{ width: 100px; height: 100px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 4px {NOITE}, 0 0 0 8px {AMBAR}; }}
.cartao div {{ flex: 1; }}
.cartao b {{ display: block; font-size: 34px; font-weight: 800; }}
.cartao div span {{ font-size: 26px; opacity: .72; }}
.seguir {{ background: {AMBAR}; color: {NOITE}; font-weight: 800; font-size: 28px; padding: 16px 36px; border-radius: 14px; }}
"""

# (x, y, tamanho, camada) · 0 = atrás nítida e apagada · 1 = meio · 2 = frente grande desfocada
SLOTS = [(120, 300, 170, 0), (960, 290, 160, 0), (90, 690, 190, 0), (995, 650, 170, 0), (150, 1010, 160, 0), (935, 1000, 170, 0),
         (300, 520, 130, 0), (800, 470, 140, 0),
         (60, 470, 260, 1), (1030, 880, 250, 1), (70, 1250, 260, 1), (1010, 1260, 250, 1),
         (-30, 120, 480, 2), (1110, 1330, 500, 2)]


def fundo(notas, semente, base):
    rng = random.Random(semente)
    off = rng.randrange(len(notas))
    espelha = rng.random() < .5
    out = []
    for j, (x, y, s, d) in enumerate(SLOTS):
        if d == 2 and espelha:
            x = W - x
        n = notas[(j + off) % len(notas)]
        s = round(s * rng.uniform(.88, 1.12))
        x += rng.randint(-25, 25)
        y += rng.randint(-25, 25)
        op, bl = {0: (.30, 1.2), 1: (.42, 4), 2: (.38, 11)}[d]
        out.append(f'<img class="nt" src="{(base / "notas" / f"{n}.png").as_uri()}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;'
                   f'opacity:{op};filter:blur({bl}px);transform:translate(-50%,-50%) rotate({rng.randint(-25, 25)}deg)">')
    return "".join(out) + '<div class="veu"></div>'


def frasco(base, chave, cx, chao, hmax, wmax, card=False):
    p = base / "frascos" / f"{chave}.png"
    w, h = caixa(p, hmax, wmax)
    return (f'<div class="sombra" style="left:{cx}px;top:{chao - 18}px;width:{round(w * 1.1)}px"></div>'
            f'<img class="fr{" card" if card else ""}" src="{p.as_uri()}" style="left:{cx - w / 2:.0f}px;top:{chao - h}px;width:{w}px;height:{h}px">'), w, h


def fila_notas(base, notas, rot="NOTAS EM COMUM"):
    bolas = "".join(f'<div class="bola"><i style="background-image:url(\'{(base / "notas" / f"{k}.png").as_uri()}\')"></i><span>{e(n)}</span></div>'
                    for k, n in notas)
    return f'<div class="notas"><div class="rot">{e(rot)}</div><div class="fila">{bolas}</div></div>'


def topo(direita):
    return f'<div class="topo"><span><b>Valota Parfum</b> · guia</span><span>{e(direita)}</span></div>'


def capa(c, base, total):
    fan = c["frascos"]
    n = len(fan)
    mid = n // 2
    imgs = ""
    # desenha de fora pra dentro (o do meio por cima)
    ordem = sorted(range(n), key=lambda i: -abs(i - mid))
    for i in ordem:
        dist = abs(i - mid)
        h_, _, _ = frasco(base, fan[i], 540 + (i - mid) * 122, 1275 - dist * 12, 530 - dist * 62, 225)
        imgs += f'<div style="position:absolute;inset:0;z-index:{10 - dist}">{h_}</div>'
    return (f'<div class="s capa">{fundo(c["notas"], 1, base)}<div class="z">{topo("arrasta →")}'
            f'<div class="t">{e(c["l1"])}<br><em>{e(c["num"])}</em> {e(c["l2"])}</div>'
            f'<div class="cx"><span>{e(c["caixa"])}</span></div><div class="ap">{rico(c["apoio"])}</div>{imgs}</div></div>')


def par(p, i, total, base):
    cat, armaf, var, grife, nome, marca, verbo, notas = p
    tam = min(118, int(900 / (len(var) * 0.72)))
    f1, _, _ = frasco(base, armaf, 320, 1000, 600, 450)
    f2, w2, h2 = frasco(base, grife, 790, 860, 380, 290)
    topo_g = 860 - h2
    return (f'<div class="s">{fundo([k for k, _ in notas], i + 7, base)}<div class="z">{topo("")}'
            f'<div class="cab"><span class="chip">{e(cat)} · {i:02d}/17</span><div class="linha">CLUB DE NUIT</div>'
            f'<div class="var" style="font-size:{tam}px">{e(var)}</div></div>'
            f'{f1}{f2}<div class="verbo" style="left:790px;top:{topo_g - 66}px">{e(verbo)}</div>'
            f'<div class="grife" style="left:790px;top:884px"><b>{e(nome)}</b><span>{e(marca)}</span></div>'
            f'{fila_notas(base, notas)}</div></div>')


def aventus(a, i, total, base):
    fa, wa, ha = frasco(base, "aventus", 540, 640, 340, 300)
    trio = ""
    for j, (k, rot) in enumerate(a["trio"]):
        cx = 220 + j * 320
        f, _, _ = frasco(base, k, cx, 1000, 300, 230)
        trio += f + f'<div class="rot3" style="left:{cx}px;top:1016px"><small>INTENSE MAN</small>{e(rot)}</div>'
    return (f'<div class="s av">{fundo([k for k, _ in a["notas"]], 99, base)}<div class="z">{topo("")}'
            f'<div class="t">O MAIS COPIADO</div><div class="sub">3 versões do Club de Nuit lembram o <b>AVENTUS</b> da Creed</div>'
            f'{fa}<div class="selo" style="left:{540 + wa / 2 + 10:.0f}px;top:{640 - ha + 30}px">3X</div>{trio}'
            f'{fila_notas(base, a["notas"], "NOTAS DO AVENTUS")}</div></div>')


def final(f, i, total, base):
    av = (TWEET / "avatar.png").as_uri()
    return (f'<div class="s fim">{fundo(["rosa", "baunilha", "abacaxi", "lavanda", "acafrao", "bergamota"], 5, base)}<div class="z">{topo("")}'
            f'<div class="t">{rico(f["titulo"])}</div><div class="ap">{rico(f["apoio"])}</div>'
            f'<img class="print" src="{(base / "grupo.png").as_uri()}">'
            f'<div class="pil"><span>{e(f["pilula"])}</span></div>'
            f'<div class="cartao"><img src="{av}"><div><b>valotaparfum</b><span>Valota Parfum</span></div><span class="seguir">Seguir</span></div>'
            f'</div></div>')


def main():
    jp = Path(sys.argv[1]).resolve()
    so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    base = jp.parent
    d = json.loads(jp.read_text())
    total = 1 + len(d["pares"]) + 1 + 1
    paginas = [capa(d["capa"], base, total)]
    for i, p in enumerate(d["pares"], 1):
        paginas.append(par(p, i, total, base))
    paginas.append(aventus(d["aventus"], len(paginas), total, base))
    paginas.append(final(d["final"], len(paginas), total, base))
    saida = base / "saida"
    (saida / "html").mkdir(parents=True, exist_ok=True)
    for i, corpo in enumerate(paginas, 1):
        if so and f"{i:02d}" not in so:
            continue
        h = saida / "html" / f"{i:02d}.html"
        h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{corpo}</body></html>')
        png = saida / f"{i:02d}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", f"--window-size={W},{H}", "--virtual-time-budget=5000",
                        f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
        print("  ok", png.name)
    if FF.exists() and (not so or "01" in so):
        subprocess.run([str(FF), "-loglevel", "error", "-y", "-i", str(saida / "01.png"),
                        "-vf", "crop=1012:1350:34:0", str(saida / "01-feed34.png")], check=True)
    print(f"Pronto: {len(paginas)} slides em {saida}")


if __name__ == "__main__":
    main()
