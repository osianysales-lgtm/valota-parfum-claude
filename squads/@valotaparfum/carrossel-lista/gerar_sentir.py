#!/usr/bin/env python3
"""Molde SINAL · "sentir antes × comprar sem medo" · Valota Parfum · 02/12/2026.

Ref.: reel DgV6QOPvkvj (lista vermelha "melhor sentir antes" × verde "compre sem medo").
Conceito: sinal de trânsito na paleta. MENTA = pode ir sem medo · ÂMBAR = atenção, melhor sentir antes.
Fundo petróleo com as NOTAS REAIS de cada perfume espalhadas (11 posições, op. ~0,55, blur leve; nota escura leva brilho creme).
Capa = gancho da Lara + duas colunas de silhuetas (sem entregar quais são). 02 = explicação. 03… = 1 perfume por lâmina. Fim = salva + segue.

Uso: python3 gerar_sentir.py carrosseis/<nome>/carrossel.json [02,05]
Saída: saida/01.png (capa A), capa-B.png, capa-C.png, 02…NN.png, 01-feed34.png, capas-lado-a-lado.jpg
"""
import html, json, re, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TWEET = AQUI.parent / "carrossel-tweet"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FF = Path.home() / ".local/bin/ffmpeg"

PET, NOITE, LUZ, CREME = "#0F2E33", "#0A1F23", "#1A4A52", "#F2E8D8"
AMBAR, AMAR, MENTA = "#D49A4E", "#FFC93C", "#7DBFB3"
W, H = 1080, 1350
ESCURAS = {"tabaco", "cafe", "pimenta_preta", "groselha", "cominho", "patchouli", "chocolate", "tonka", "musgo"}
COR = {"sem": MENTA, "sentir": AMBAR}
SELO = {"sem": "PODE IR SEM MEDO", "sentir": "MELHOR SENTIR ANTES"}


def e(t):
    return html.escape(t or "").replace("\n", "<br>")


def rico(t):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(t))


CSS = f"""
@font-face {{ font-family: 'Montserrat'; src: url('{(TWEET / 'fonts/Montserrat-VariableFont_wght.ttf').as_uri()}'); font-weight: 100 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: {W}px; height: {H}px; overflow: hidden; font-family: 'Montserrat'; background: {NOITE}; }}
.s {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; color: {CREME};
      background: radial-gradient(70% 55% at 50% 42%, {LUZ} 0%, {PET} 55%, {NOITE} 100%); }}
.nt {{ position: absolute; object-fit: contain; opacity: .55; filter: blur(1.2px) saturate(1.1); z-index: 0; }}
.nt.esc {{ filter: blur(1.2px) drop-shadow(0 0 16px rgba(242,232,216,.55)); opacity: .62; }}
.vinheta {{ position: absolute; inset: 0; z-index: 1; background: radial-gradient(60% 45% at 50% 40%, rgba(10,31,35,.0) 0%, rgba(10,31,35,.35) 100%); }}
.topo {{ position: absolute; left: 34px; right: 34px; top: 28px; display: flex; justify-content: space-between; z-index: 6;
        font-size: 28px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; }}
.topo span {{ background: rgba(10,31,35,.92); padding: 10px 18px 9px; border-radius: 12px; }}
.topo b {{ font-weight: 900; }}

/* selo do sinal */
.selo {{ position: absolute; left: 50%; transform: translateX(-50%); top: 108px; z-index: 5; display: flex; align-items: center; gap: 18px;
        padding: 16px 34px 16px 20px; border-radius: 60px; color: {NOITE}; font-size: 44px; font-weight: 900; letter-spacing: 1px; white-space: nowrap;
        box-shadow: 0 12px 34px rgba(0,0,0,.45); }}
.luzes {{ display: flex; gap: 8px; background: {NOITE}; padding: 9px 11px; border-radius: 40px; }}
.luzes i {{ width: 30px; height: 30px; border-radius: 50%; background: #2a3a3d; }}
.luzes i.on.a {{ background: {AMBAR}; box-shadow: 0 0 14px {AMBAR}; }}
.luzes i.on.m {{ background: {MENTA}; box-shadow: 0 0 14px {MENTA}; }}

/* perfume */
.brilho {{ position: absolute; left: 190px; top: 230px; width: 700px; height: 560px; border-radius: 50%; z-index: 2; filter: blur(60px); opacity: .32; }}
.frasco {{ position: absolute; left: 0; right: 0; top: 214px; height: 540px; display: flex; justify-content: center; align-items: flex-end; z-index: 3; }}
.frasco img {{ max-height: 540px; max-width: 520px; object-fit: contain;
              filter: drop-shadow(0 6px 8px rgba(0,0,0,.4)) drop-shadow(0 30px 40px rgba(0,0,0,.55)); }}
.nome {{ position: absolute; left: 40px; right: 40px; top: 776px; text-align: center; z-index: 4; }}
.nome b {{ display: block; font-size: 68px; font-weight: 900; line-height: 1.02; letter-spacing: -1px; text-wrap: balance;
          text-shadow: 0 4px 18px rgba(0,0,0,.6); }}
.nome span {{ display: inline-block; margin-top: 10px; font-size: 28px; font-weight: 800; letter-spacing: 6px; text-transform: uppercase;
             background: rgba(10,31,35,.9); padding: 6px 16px 5px; border-radius: 10px; }}
.baixo {{ position: absolute; left: 46px; right: 46px; bottom: 44px; z-index: 5; display: flex; flex-direction: column; gap: 16px; }}
.lembra {{ align-self: center; display: flex; align-items: baseline; gap: 14px; background: rgba(10,31,35,.94); border-radius: 16px;
          padding: 12px 24px 11px; border: 2px solid rgba(242,232,216,.22); }}
.lembra small {{ font-size: 31px; font-weight: 900; letter-spacing: 2px; color: {AMAR}; }}
.lembra b {{ font-size: 36px; font-weight: 900; }}
.lembra span {{ font-size: 30px; font-weight: 500; opacity: .85; }}
.chips {{ display: flex; justify-content: center; flex-wrap: wrap; gap: 10px; }}
.chip {{ display: flex; align-items: center; gap: 10px; background: rgba(10,31,35,.92); border-radius: 40px; padding: 6px 18px 6px 6px;
        font-size: 28px; font-weight: 700; border: 2px solid rgba(242,232,216,.16); }}
.chip img {{ width: 46px; height: 46px; object-fit: cover; border-radius: 50%; background: {CREME}; }}
.porque {{ background: rgba(10,31,35,.95); border-radius: 22px; padding: 22px 30px 24px 34px; box-shadow: 0 14px 34px rgba(0,0,0,.4); }}
.porque small {{ display: block; font-size: 32px; font-weight: 900; letter-spacing: 2px; margin-bottom: 8px; }}
.porque p {{ font-size: 34px; font-weight: 600; line-height: 1.3; }}
.porque em {{ font-style: normal; font-weight: 900; }}

/* capa */
.capa .pre {{ position: absolute; left: 0; right: 0; top: 112px; text-align: center; z-index: 5; }}
.capa .pre span {{ display: inline-block; background: {AMAR}; color: {NOITE}; font-size: 42px; font-weight: 900; letter-spacing: 3px;
                  text-transform: uppercase; padding: 10px 30px 8px; border-radius: 14px; box-shadow: 0 10px 26px rgba(0,0,0,.45); }}
.capa .veu {{ position: absolute; left: 0; right: 0; top: 80px; height: 640px; z-index: 4;
             background: radial-gradient(80% 62% at 50% 46%, rgba(10,31,35,.88) 0%, rgba(10,31,35,.6) 62%, rgba(10,31,35,0) 100%); }}
.capa .tit {{ position: absolute; left: 50px; right: 50px; top: 200px; text-align: center; z-index: 5; font-weight: 900; line-height: .98;
             letter-spacing: -2px; text-shadow: 0 6px 24px rgba(0,0,0,.55); }}
.capa .tit .l {{ display: block; font-size: 84px; white-space: nowrap; }}
.capa .tit .d {{ display: block; font-size: 116px; color: {AMAR}; white-space: nowrap; margin-top: 6px; }}
.capa .apoio {{ position: absolute; left: 110px; right: 110px; top: 536px; text-align: center; font-size: 40px; font-weight: 700; line-height: 1.28;
               z-index: 5; text-wrap: balance; }}
.capa .apoio em {{ font-style: normal; font-weight: 900; color: {AMAR}; }}
.cols {{ position: absolute; left: 60px; right: 60px; top: 700px; bottom: 120px; display: flex; gap: 26px; z-index: 4; }}
.col {{ flex: 1; border-radius: 30px; padding: 22px 16px 0; display: flex; flex-direction: column; align-items: center;
       background: rgba(10,31,35,.72); border: 3px solid; }}
.col h3 {{ font-size: 34px; font-weight: 900; letter-spacing: 1px; color: {NOITE}; padding: 10px 22px 8px; border-radius: 40px; white-space: nowrap; }}
.sil {{ flex: 1; display: flex; flex-wrap: wrap; justify-content: center; align-content: center; gap: 6px 10px; padding: 10px 0 20px; }}
.sil img {{ height: 150px; max-width: 128px; object-fit: contain; filter: brightness(0) drop-shadow(0 0 2px rgba(242,232,216,.9)) drop-shadow(0 0 14px var(--c)); opacity: .95; }}
.q {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-size: 150px; font-weight: 900; opacity: .9; }}
.arrasta {{ position: absolute; left: 0; right: 0; bottom: 44px; text-align: center; font-size: 30px; font-weight: 800; letter-spacing: 6px; z-index: 5; }}

/* explicação */
.exp {{ padding: 0 60px; }}
.exp .tit {{ position: absolute; left: 60px; right: 60px; top: 118px; font-size: 82px; font-weight: 900; letter-spacing: -2px; z-index: 5; }}
.card {{ position: absolute; left: 60px; right: 60px; z-index: 5; background: rgba(10,31,35,.94); border-radius: 28px; padding: 30px 36px 34px;
        border-left: 14px solid; box-shadow: 0 16px 40px rgba(0,0,0,.4); }}
.card .selo2 {{ display: inline-flex; align-items: center; gap: 14px; font-size: 38px; font-weight: 900; color: {NOITE}; padding: 10px 24px 9px 12px; border-radius: 50px; }}
.card p {{ margin-top: 18px; font-size: 36px; font-weight: 600; line-height: 1.32; }}
.card em {{ font-style: normal; font-weight: 900; }}
.dica {{ position: absolute; left: 60px; right: 60px; bottom: 60px; z-index: 5; font-size: 34px; font-weight: 600; line-height: 1.32;
        background: {CREME}; color: {NOITE}; border-radius: 24px; padding: 26px 32px; }}
.dica b {{ font-weight: 900; }}
.dica em {{ font-style: normal; font-weight: 900; color: #9C452A; }}

/* final */
.fim {{ padding: 0 84px; display: flex; flex-direction: column; }}
.fim .rot, .fim .tf, .fim .ap, .fim .cartao {{ position: relative; z-index: 5; }}
.fim .rot {{ margin-top: 240px; align-self: flex-start; background: {AMAR}; color: {NOITE}; font-size: 38px; font-weight: 900; letter-spacing: 3px;
            text-transform: uppercase; padding: 10px 26px 8px; border-radius: 14px; }}
.fim .tf {{ font-size: 88px; font-weight: 900; line-height: 1.02; margin-top: 24px; letter-spacing: -2px; }}
.fim .tf em {{ font-style: normal; color: {AMBAR}; }}
.fim .ap {{ font-size: 40px; line-height: 1.32; margin-top: 34px; font-weight: 500; }}
.cartao {{ margin: auto 0 70px; background: rgba(10,31,35,.9); border: 1px solid rgba(251,246,238,.16); border-radius: 28px; padding: 30px; }}
.perfil {{ display: flex; align-items: center; gap: 24px; }}
.perfil img {{ width: 104px; height: 104px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 5px {NOITE}, 0 0 0 9px {AMBAR}; }}
.perfil div {{ flex: 1; }}
.perfil b {{ display: block; font-size: 36px; font-weight: 800; }}
.perfil span {{ font-size: 28px; opacity: .85; }}
.seguir {{ background: {AMBAR}; color: {NOITE}; font-weight: 800; font-size: 30px; padding: 18px 40px; border-radius: 14px; }}
.minis {{ display: flex; gap: 12px; margin-top: 26px; }}
.minis img {{ flex: 1; width: 0; height: 300px; object-fit: cover; object-position: top; border-radius: 12px; }}
"""

FIT = """<script>
document.querySelectorAll('.nome b').forEach(t=>{let f=68;while(t.offsetHeight>150&&f>44){f-=2;t.style.fontSize=f+'px'}});
document.fonts.ready.then(()=>document.querySelectorAll('.capa .l, .capa .d').forEach(t=>{t.style.display='inline-block';let f=parseFloat(getComputedStyle(t).fontSize);while(t.getBoundingClientRect().width>930&&f>40){f-=2;t.style.fontSize=f+'px'}t.style.display='block'}));
document.querySelectorAll('.porque p').forEach(t=>{let f=34;while(t.offsetHeight>180&&f>29){f-=1;t.style.fontSize=f+'px'}});
</script>"""

# 11 posições do fundo: (x, y, tamanho, giro)
POS = [(-50, 150, 300, -12), (800, 170, 300, 10), (40, 470, 230, 8), (850, 500, 250, -8), (-70, 760, 290, 6),
       (840, 790, 290, -14), (330, -40, 220, 5), (160, 1030, 250, -6), (690, 1050, 270, 12), (420, 1190, 230, 0), (900, 1180, 230, -6)]


def luzes(tipo):
    a = "on a" if tipo == "sentir" else ""
    m = "on m" if tipo == "sem" else ""
    return f'<span class="luzes"><i class="{a}"></i><i class="{m}"></i></span>'


def fundo(base, notas):
    out = []
    for k, (x, y, s, r) in enumerate(POS):
        n = notas[k % len(notas)]
        cls = "nt esc" if n in ESCURAS else "nt"
        out.append(f'<img class="{cls}" src="{(base / "notas" / (n + ".png")).as_uri()}" '
                   f'style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({r}deg)">')
    return "".join(out) + '<div class="vinheta"></div>'


def topo(dir_):
    return f'<div class="topo"><span><b>Valota Parfum</b> · sentir antes?</span><span>{e(dir_)}</span></div>'


def capa(c, perf, base):
    todas = sorted({n[0] for p in perf for n in p["notas"]})
    cols = ""
    for tipo, titulo in (("sentir", "SENTE ANTES"), ("sem", "SEM MEDO")):
        cor = COR[tipo]
        sil = "".join(f'<img src="{(base / "frascos" / p["frasco"]).as_uri()}">' for p in perf if p["tipo"] == tipo)
        qtd = sum(1 for p in perf if p["tipo"] == tipo)
        cols += (f'<div class="col" style="border-color:{cor};--c:{cor}"><h3 style="background:{cor}">{qtd} · {titulo}</h3>'
                 f'<div class="sil">{sil}</div></div>')
    return (f'<div class="s capa">{fundo(base, ["abacaxi", "manga", "lavanda", "cominho", "tabaco", "limao", "groselha", "acafrao", "pimenta_preta", "alecrim", "baunilha"])}{topo("arrasta →")}'
            f'<div class="veu"></div><div class="pre"><span>{e(c["pre"])}</span></div>'
            f'<div class="tit"><span class="l">{e(c["l1"])}</span><span class="l">{e(c["l2"])}</span><span class="d">{e(c["dest"])}</span></div>'
            f'<div class="apoio">{rico(c["apoio"])}</div><div class="cols">{cols}</div></div>')


def explica(x, base, total):
    return (f'<div class="s exp">{fundo(base, ["limao", "tabaco", "manga", "cominho", "lavanda", "pimenta_preta"])}{topo(f"02/{total:02d}")}'
            f'<div class="tit">{e(x["titulo"])}</div>'
            f'<div class="card" style="top:250px;border-color:{MENTA}"><span class="selo2" style="background:{MENTA}">{luzes("sem")}PODE IR SEM MEDO</span>'
            f'<p>{rico(x["sem_medo"])}</p></div>'
            f'<div class="card" style="top:610px;border-color:{AMBAR}"><span class="selo2" style="background:{AMBAR}">{luzes("sentir")}MELHOR SENTIR ANTES</span>'
            f'<p>{rico(x["sentir"])}</p></div>'
            f'<div class="dica">{rico(x["dica"])}</div></div>')


def perfume(p, i, total, base):
    cor = COR[p["tipo"]]
    chips = "".join(f'<span class="chip"><img src="{(base / "notas" / (k + ".png")).as_uri()}">{e(rot)}</span>' for k, rot in p["notas"])
    return (f'<div class="s">{fundo(base, [n[0] for n in p["notas"]])}{topo(f"{i:02d}/{total:02d}")}'
            f'<div class="selo" style="background:{cor}">{luzes(p["tipo"])}{SELO[p["tipo"]]}</div>'
            f'<div class="brilho" style="background:{cor}"></div>'
            f'<div class="frasco"><img src="{(base / "frascos" / p["frasco"]).as_uri()}"></div>'
            f'<div class="nome"><b>{e(p["nome"])}</b><span style="color:{cor}">{e(p["marca"])}</span></div>'
            f'<div class="baixo"><div class="lembra"><small>LEMBRA O</small><b>{e(p["lembra"])}</b><span>{e(p["grife"])}</span></div>'
            f'<div class="chips">{chips}</div>'
            f'<div class="porque" style="border-left:12px solid {cor}"><small style="color:{cor}">POR QUÊ?</small><p>{rico(p["porque"])}</p></div></div></div>')


def final(f, base, total):
    av = (TWEET / "avatar.png").as_uri()
    minis = "".join(f'<img src="{(TWEET / "feed-atual" / f"{k}.png").as_uri()}">' for k in (1, 2, 3))
    return (f'<div class="s fim">{fundo(base, ["manga", "lavanda", "abacaxi", "baunilha"])}{topo("fim")}'
            f'<div class="rot">{e(f["rot"])}</div><div class="tf">{rico(f["titulo"])}</div>'
            f'<div class="ap">{rico(f["apoio"])}</div>'
            f'<div class="cartao"><div class="perfil"><img src="{av}"><div><b>valotaparfum</b><span>Valota Parfum</span></div>'
            f'<span class="seguir">Seguir</span></div><div class="minis">{minis}</div></div></div>')


def render(corpo, nome, saida):
    h = saida / "html" / f"{nome}.html"
    h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{corpo}{FIT}</body></html>')
    png = saida / f"{nome}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--allow-file-access-from-files", f"--user-data-dir={saida / '.chrome'}", f"--window-size={W},{H}", "--virtual-time-budget=4000",
                    f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
    print("  ok", png.name)


def main():
    jp = Path(sys.argv[1]).resolve()
    so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    base = jp.parent
    d = json.loads(jp.read_text())
    perf = d["perfumes"]
    total = len(perf) + 3
    paginas = {"01": capa(d["capas"]["A"], perf, base), "capa-B": capa(d["capas"]["B"], perf, base),
               "capa-C": capa(d["capas"]["C"], perf, base), "02": explica(d["explica"], base, total)}
    for i, p in enumerate(perf, 3):
        paginas[f"{i:02d}"] = perfume(p, i, total, base)
    paginas[f"{total:02d}"] = final(d["final"], base, total)
    saida = base / "saida"
    (saida / "html").mkdir(parents=True, exist_ok=True)
    for nome, corpo in paginas.items():
        if so and nome not in so:
            continue
        render(corpo, nome, saida)
    if FF.exists() and (not so or "01" in so):
        subprocess.run([str(FF), "-loglevel", "error", "-y", "-i", str(saida / "01.png"),
                        "-vf", "crop=1012:1350:34:0", str(saida / "01-feed34.png")], check=True)
        subprocess.run([str(FF), "-loglevel", "error", "-y", "-i", str(saida / "01.png"), "-i", str(saida / "capa-B.png"),
                        "-i", str(saida / "capa-C.png"), "-filter_complex", "hstack=3,scale=1620:-1",
                        str(saida / "capas-lado-a-lado.jpg")], check=True)
    print(f"Pronto: {total} lâminas em {saida}")


if __name__ == "__main__":
    main()
