# RECORTE FINO de frasco (28/11/2026) — borda nítida e sem halo, em fundo branco OU cinza com sombra.
# Por quê: o recortar-objeto.swift (Vision) acerta a REGIÃO do frasco, mas a máscara dele vem em baixa
# resolução e a borda sai ondulada/borrada; o recortar-fundo-branco.swift deixa franja branca no vidro/cromado.
# Como: 1) máscara do Vision só define dentro/fora; 2) o fundo é estimado pixel a pixel (inclusive a sombra)
# a partir do que está fora do frasco (push-pull); 3) numa faixa fina em volta da borda, o alfa vem da
# diferença de cor entre a foto e o fundo (resolução cheia, antisserrilhado); 4) a cor da borda é
# "descontaminada" (tira o branco/cinza do fundo que vaza no contorno).
# Uso: .venv-whisper/bin/python tools/recorte_fino.py foto.png mascara_vision.png saida.png [faixa_px=6] [t0=6] [t1=42] [E=2] [simetrico]
#   mascara_vision.png = saída do recortar-objeto.swift SEM aparar (mesmo tamanho da foto).
# Depois: swift aparar-recorte.swift saida.png final.png
import sys, subprocess, json, numpy as np
FF = '/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg'
def ler(p):
    pr = subprocess.run([FF.replace('ffmpeg', 'ffmpeg'), '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    info = subprocess.run([FF, '-i', p], capture_output=True, text=True).stderr
    import re; w, h = map(int, re.search(r', (\d{2,5})x(\d{2,5})', info).groups())
    return np.frombuffer(pr, np.uint8).reshape(h, w, 4).astype(np.float32)
def gravar(a, p):
    h, w = a.shape[:2]
    subprocess.run([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-i', '-', p], input=np.clip(a, 0, 255).astype(np.uint8).tobytes(), check=True)
def caixa(m, r):  # soma em janela (2r+1)^2 via soma acumulada
    c = np.pad(m, ((r + 1, r), (r + 1, r))).cumsum(0).cumsum(1)
    return c[2 * r + 1:, 2 * r + 1:] - c[:-2 * r - 1, 2 * r + 1:] - c[2 * r + 1:, :-2 * r - 1] + c[:-2 * r - 1, :-2 * r - 1]
def push_pull(cor, peso):  # preenche o fundo onde ele está escondido pelo frasco
    if min(peso.shape) <= 2:
        s = peso.sum(); return np.broadcast_to((cor * peso[..., None]).sum((0, 1)) / max(s, 1e-6), cor.shape).copy()
    h, w = peso.shape; H, W = (h + 1) // 2 * 2, (w + 1) // 2 * 2
    cp = np.zeros((H, W, 3), np.float32); pp = np.zeros((H, W), np.float32)
    cp[:h, :w] = cor * peso[..., None]; pp[:h, :w] = peso
    cs = cp.reshape(H // 2, 2, W // 2, 2, 3).sum((1, 3)); ps = pp.reshape(H // 2, 2, W // 2, 2).sum((1, 3))
    grosso = push_pull(cs / np.maximum(ps, 1e-6)[..., None], np.minimum(ps, 1))
    up = grosso.repeat(2, 0).repeat(2, 1)[:h, :w]
    p = np.clip(peso, 0, 1)[..., None]
    return cor * p + up * (1 - p)
img = ler(sys.argv[1]); vis = ler(sys.argv[2]); OUT = sys.argv[3]
FX = int(sys.argv[4]) if len(sys.argv) > 4 else 6; T0 = float(sys.argv[5]) if len(sys.argv) > 5 else 6; T1 = float(sys.argv[6]) if len(sys.argv) > 6 else 42
rgb = img[..., :3]; dentro = (vis[..., 3] > 127).astype(np.float32)
# contorno do Vision suavizado (frasco tem borda lisa: tira dente/amassado da máscara de baixa resolução)
R = max(3, round(0.006 * max(dentro.shape)))
B = (caixa(dentro, R) / (2 * R + 1) ** 2 > 0.5).astype(np.float32)
if len(sys.argv) > 8 and sys.argv[8] == 'simetrico':   # frasco simétrico: o lado bom corrige o lado amassado
    cols = np.where(B.any(0))[0]; c2 = cols[0] + cols[-1]
    esp = np.zeros_like(B); xs = np.arange(B.shape[1]); xm = c2 - xs; ok = (xm >= 0) & (xm < B.shape[1])
    esp[:, xs[ok]] = B[:, xm[ok]]; B = np.maximum(B, esp)
E = int(sys.argv[7]) if len(sys.argv) > 7 else 2      # a cor decide a borda só nesta faixa (±E px do contorno liso)
dil = caixa(B, E) > 0; ero = caixa(B, E) >= (2 * E + 1) ** 2
longe = caixa(dentro, FX * 4) == 0                    # fundo garantido (longe do frasco)
fundo = push_pull(rgb, longe.astype(np.float32))
d = np.abs(rgb - fundo).max(-1)
t = np.clip((d - T0) / (T1 - T0), 0, 1); a_borda = t * t * (3 - 2 * t)
liso = caixa(B, 1) / 9.0                              # contorno liso antisserrilhado
alfa = np.where(ero, 1.0, np.where(dil, np.maximum(a_borda * (liso > 0), np.clip(liso * 2 - 1, 0, 1)), 0.0)).astype(np.float32)
# descontamina a cor na faixa: C = (I - (1-a)·B) / a
a3 = np.maximum(alfa, 1e-3)[..., None]
cor = np.where((alfa > 0)[..., None] & ~ero[..., None], (rgb - (1 - a3) * fundo) / a3, rgb)
out = np.dstack([np.clip(cor, 0, 255), alfa * 255])
gravar(out, OUT)
print(json.dumps({'tamanho': list(img.shape[:2]), 'faixa': FX, 't0': T0, 't1': T1, 'borda_px': int((dil & ~ero).sum())}))
