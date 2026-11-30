"""Biblioteca de CTAs e gatilhos de série (Parte 1 → Parte 2) da Valota Parfum.

Fonte única: usada pelo gerar_plano.py, pelo atualizar_ctas.py e copiada para
copy-viral-perfumes/conhecimento/ctas.md (a squad usa nos roteiros).

Marcadores preenchidos automaticamente com o conteúdo do post:
  {nicho}   perfume caro/original do comparativo
  {arabe}   perfume árabe do comparativo
  {ocasiao} ocasião com a preposição, tirada do título ("pra academia", "pro primeiro date"...)
  {quando}  dia e hora da Parte 2 ("amanhã às 11h")
Regra: o benefício precisa ser real (testar na pele, mostrar alternativa mais barata, ensinar).
Nunca prometer número que não foi medido.
"""
import re

# ------------------------------------------------------------------ CTA padrão (Osiany, 13/11/2026)
# Fala = "segue a Valota Parfum"; legenda = "siga @valotaparfum". Os dois levam "pra/para mais dicas e achados de perfumaria".
FECHO_FALA = "Segue a Valota Parfum pra mais dicas e achados de perfumaria."
FECHO_LEGENDA = "Siga @valotaparfum para mais dicas e achados de perfumaria."
CTA_FALA = {
    "indicou perfume": "Salva esse vídeo pra não esquecer. Quer ficar cheiroso sem pagar preço de grife? " + FECHO_FALA,
    "copy engraçada": "Compartilha com alguém que você quer ver cheiroso e segue a Valota Parfum pra mais dicas e achados de perfumaria.",
    "dica / curiosidade / tutorial": "Salva esse vídeo pra não esquecer e segue a Valota Parfum pra mais dicas e achados de perfumaria.",
    "qualquer outro": FECHO_FALA,
}
CTA_LEGENDA = {
    "indicou perfume": "Salva pra não esquecer e siga @valotaparfum para mais dicas e achados de perfumaria.",
    "copy engraçada": "Compartilha com alguém que você quer ver cheiroso e siga @valotaparfum para mais dicas e achados de perfumaria.",
    "dica / curiosidade / tutorial": "Salva pra não esquecer e siga @valotaparfum para mais dicas e achados de perfumaria.",
    "qualquer outro": FECHO_LEGENDA,
}
CTA_PADRAO_MD = "\n".join([
    "## CTA PADRÃO (Osiany, 13/11/2026): vale para TODO vídeo, legenda e carrossel novo", "",
    "**Fala** (narração, avatar, criativo): a última frase termina SEMPRE em **\"" + FECHO_FALA + "\"** "
    "(na fala é \"segue a Valota Parfum\", sem \"arroba\").", "",
    "| O conteúdo... | Última fala do vídeo |", "|---|---|",
    *[f"| {k} | \"{v}\" |" for k, v in CTA_FALA.items()], "",
    "**Indicou perfume** = falou de perfume que a pessoa precisa lembrar: vale o frasco, comparativo de preço com um bom, ranking, top, "
    "indicação por ocasião. O \"Quer ficar cheiroso sem pagar preço de grife?\" continua, e o fechamento ganha o \"pra mais dicas e achados de perfumaria\".", "",
    "**Legenda**: a última linha antes das hashtags é SEMPRE o CTA abaixo (substitui o antigo \"Siga: @valotaparfum\").", "",
    "| O conteúdo... | Última linha da legenda |", "|---|---|",
    *[f"| {k} | \"{v}\" |" for k, v in CTA_LEGENDA.items()], "",
    "- **Compartilhar** só quando a copy linka pra algo engraçado (comédia, piada, tipos).",
    "- **Comentar** é o que MENOS se usa (perfil ainda pequeno). Só se a Osiany pedir.",
    "- Só para conteúdo novo. Não refazer carrossel, avatar ou vídeo que já existe.", "",
    "### Como escrever a LEGENDA (treinamento da Osiany, 13/11/2026)",
    "1. **1ª linha = gancho de leitura.** As primeiras palavras precisam parar o dedo e dar vontade de tocar em \"mais\": "
    "curiosidade, contradição, segredo, número real, cena (\"Ninguém te conta isso na loja:\", \"O erro que faz seu perfume sumir antes do almoço\"). "
    "Nunca começar com o nome do perfume solto, com \"Nesse vídeo...\" ou repetindo o gancho falado/escrito.",
    "2. **O corpo COMPLEMENTA, não repete.** Traga algo A MAIS que não foi dito no vídeo: uma dica de uso, em que ocasião/clima brilha, "
    "pra quem é e pra quem não é, o que observar na hora de comprar, uma curiosidade da nota em linguagem leiga, uma combinação. "
    "Teste: quem assistiu o vídeo inteiro aprende algo novo lendo a legenda? Se não, reescreva.",
    "3. **Sem spoiler** do final do vídeo (não entregar o nº 1, o veredito ou o preço revelado no fim).",
    "4. **Fecha com o CTA da tabela acima**, depois 3–5 hashtags.",
    "5. Regras de sempre: nada inventado (número, preço, fixação), linguagem leiga, doce = \"sobremesa\", nome Valota Parfum.", "",
    "---", "",
])


# tipo: salvar · compartilhar · seguir  (comentar quase nunca: perfil ainda pequeno)
# Desde 13/11/2026 o CTA de cada pilar é FIXO (padrão da Osiany), não mais rodízio de frases.
_SALVA_INDIC = ("salvar", CTA_FALA["indicou perfume"])
_SALVA_DICA = ("salvar", CTA_FALA["dica / curiosidade / tutorial"])
CTAS = {
    "COMP": [_SALVA_INDIC],
    "INDIC": [_SALVA_INDIC],
    "RANK": [_SALVA_INDIC],
    "CURIO": [_SALVA_DICA],
    "COM": [("compartilhar", CTA_FALA["copy engraçada"])],
    "NEWS": [("seguir", FECHO_FALA)],
    "TREND": [("seguir", FECHO_FALA)],
}

# texto curto do último slide do carrossel (vai escrito na arte, então usa a forma da legenda: "siga @valotaparfum")
_SLIDE_SALVA = "Salva 📌 pra não esquecer e siga @valotaparfum para mais dicas e achados de perfumaria"
SLIDE_FINAL = {
    "COMP": [_SLIDE_SALVA],
    "INDIC": [_SLIDE_SALVA],
    "RANK": [_SLIDE_SALVA],
    "CURIO": [_SLIDE_SALVA],
    "COM": ["Compartilha com alguém que você quer ver cheiroso e siga @valotaparfum para mais dicas e achados de perfumaria"],
    "NEWS": [FECHO_LEGENDA],
    "TREND": [FECHO_LEGENDA],
}

# gatilhos de série: Parte 1 termina em aberto, Parte 2 retoma (sempre fechando com o padrão)
SERIE_P1 = [
    "O resultado eu te conto no próximo vídeo, {quando}. " + FECHO_FALA,
    "Na parte 2 eu revelo tudo, {quando}. " + FECHO_FALA,
    "Não vou falar o veredito agora: ele sai {quando}. " + FECHO_FALA,
    "O que aconteceu depois ninguém esperava. Te conto {quando}. " + FECHO_FALA,
]
SERIE_P1_SLIDE = [
    "Continua no próximo post → {quando} · " + FECHO_LEGENDA,
    "Parte 2 {quando} 👀 " + FECHO_LEGENDA,
]
SERIE_P2_ABERTURA = [
    "Prometi e voltei: essa é a parte 2. A parte 1 tá no perfil.",
    "Se você não viu a parte 1, ela tá no perfil. Mas resumindo...",
    "Parte 2, como prometido. Quem viu a 1 sabe do que eu tô falando.",
]

LEGENDA_P1 = "Parte 2 {quando} 👀 " + FECHO_LEGENDA
LEGENDA_P2 = "Parte 1 no perfil 👆 " + FECHO_LEGENDA


def _legenda_nova(txt):
    """Troca o fechamento antigo "Siga: @valotaparfum" pelo padrão de 13/11/2026."""
    return txt.replace("Siga: @valotaparfum", FECHO_LEGENDA) if "dicas e achados" not in txt else txt


def ocasiao(titulo):
    m = re.search(r"\b(pra|pro|para|pros|pras)\s+([^():?!.]+)", titulo or "", re.I)
    if not m:
        return "em cada ocasião"
    prep = {"para": "pra"}.get(m.group(1).lower(), m.group(1).lower())
    oc = re.split(r"\s+(?:até|que|sem|de manhã|doce|x)\b", m.group(2).strip())[0].strip()
    return f"{prep} {oc}" if oc else "em cada ocasião"


def preencher(texto, post, quando=""):
    perf = post.get("perfumes") or []
    nicho = perf[0] if len(perf) > 0 else "perfume caro"
    arabe = perf[1] if len(perf) > 1 else "árabe certo"
    return (texto.replace("{nicho}", nicho).replace("{arabe}", arabe)
            .replace("{ocasiao}", ocasiao(post.get("titulo", ""))).replace("{quando}", quando))


class Rodizio:
    """Distribui os CTAs sem repetir em sequência e alternando os tipos."""

    def __init__(self, lib=None):
        self.i = {}
        if lib:
            self.ctas = {p: [(x["tipo"], x["texto"]) for x in l] for p, l in lib["ctas"].items()}
            self.slides = lib["slide_final"]
        else:
            self.ctas, self.slides = CTAS, SLIDE_FINAL

    def cta(self, post):
        lista = self.ctas.get(post["pilar"]) or self.ctas.get("COM") or [("seguir", FECHO_FALA)]
        if "{nicho}" in "".join(t for _, t in lista) and not post.get("perfumes"):
            lista = [x for x in lista if "{nicho}" not in x[1] and "{arabe}" not in x[1]] or lista
        k = self.i.get(post["pilar"], 0)
        self.i[post["pilar"]] = k + 1
        tipo, txt = lista[k % len(lista)]
        if post.get("formato") == "CAR":
            txt = txt.replace("esse vídeo", "esse post")
        return tipo, preencher(txt, post)

    def slide(self, post):
        lista = self.slides.get(post["pilar"]) or self.slides.get("COM") or ["Segue @valotaparfum"]
        k = self.i.get("slide" + post["pilar"], 0)
        self.i["slide" + post["pilar"]] = k + 1
        return lista[k % len(lista)]


def biblioteca():
    """Formato que vai para o config do sistema (o app usa para o botão de trocar CTA)."""
    return {
        "ctas": {p: [{"tipo": t, "texto": x} for t, x in l] for p, l in CTAS.items()},
        "slide_final": SLIDE_FINAL,
        "serie_p1": SERIE_P1,
        "serie_p1_slide": SERIE_P1_SLIDE,
        "serie_p2_abertura": SERIE_P2_ABERTURA,
        "legenda_p1": LEGENDA_P1,
        "legenda_p2": LEGENDA_P2,
    }


def markdown(lib=None):
    """Guia em markdown para a squad. lib = biblioteca editada no controle (senão, a padrão deste arquivo)."""
    lib = lib or biblioteca()
    nomes = {"COMP": "Nicho x Árabe", "INDIC": "Indicação por ocasião", "CURIO": "Curiosidades",
             "RANK": "Ranking", "COM": "Comédia", "NEWS": "Notícias", "TREND": "Trend"}
    out = ["# CTAs da Valota Parfum", "",
           "> Gerado pelo Controle de Conteúdo (aba CTAs e séries). Para mudar, edite por lá.", "",
           CTA_PADRAO_MD,
           "Regra: o CTA fala do conteúdo do post e promete um benefício real (testar na pele, mostrar uma alternativa mais barata, ensinar). "
           "O nome é sempre Valota Parfum.", "",
           "**Os 2 melhores CTAs da Valota Parfum são SEGUIR e SALVAR** (\"Salva esse vídeo pra não esquecer\"). Todo post fecha com seguir; todo post útil pede salvar também. "
           "Compartilhar só quando a copy é engraçada (ver acima). Comentar quase nunca: o perfil ainda tem poucos seguidores.", "",
           "As seções abaixo mostram o CTA fixo de cada pilar (é o que o Controle de Conteúdo coloca em cada post do plano). Em carrossel, \"esse vídeo\" vira \"esse post\".", "",
           "Marcadores: `{nicho}` perfume caro · `{arabe}` perfume árabe · `{ocasiao}` ocasião do título com preposição (\"pro primeiro date\") · `{quando}` dia e hora da Parte 2.", ""]
    for p, l in lib["ctas"].items():
        out += [f"## {nomes.get(p, p)}", ""] + [f"- **{x['tipo']}:** {x['texto']}" for x in l]
        out += ["", "Último slide do carrossel:"] + [f"- {x}" for x in lib["slide_final"].get(p, [])] + [""]
    out += ["## Séries: Parte 1 → Parte 2", "",
            "Leva gente ao perfil: quem viu a Parte 1 vai procurar a 2. **A Parte 2 sai no máximo 24h depois e já fica agendada no controle.** Nunca prometer parte 2 sem ela estar no calendário.", "",
            "**Final da Parte 1 (fala):**"] + [f"- {x}" for x in lib["serie_p1"]]
    out += ["", "**Último slide da Parte 1 (carrossel):**"] + [f"- {x}" for x in lib["serie_p1_slide"]]
    out += ["", "**Abertura da Parte 2:**"] + [f"- {x}" for x in lib["serie_p2_abertura"]]
    out += ["", f"**Legenda da Parte 1:** {_legenda_nova(lib['legenda_p1'])}", f"**Legenda da Parte 2:** {_legenda_nova(lib['legenda_p2'])}", "",
            "Dica: no TikTok, crie uma playlist \"Testes Valota Parfum\" com as séries. No Instagram, fixe a Parte 1 da série mais forte do mês.", ""]
    return "\n".join(out)


# ------------------------------------------------------------------ aplicar no plano
from datetime import date, timedelta  # noqa: E402

DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
FIXAS = {"black-friday", "especial", "roteiro-pronto", "reaproveitar-tiktok", "refazer-paleta",
         "melhores-do-mes", "melhores-do-ano"}

# regras de série: (como achar a Parte 1, sufixo da Parte 1, título da Parte 2, ângulo da Parte 2)
# {base} = título da Parte 1 sem a pergunta final
SERIES = [
    (lambda p: p["titulo"].startswith("Teste cego:"), " (Parte 1)",
     "Parte 2: o resultado do teste cego {arabe} x {nicho}", "Revela qual é qual, o preço real e o veredito"),
    (lambda p: p["titulo"].startswith("Paguei R$"), " (Parte 1)",
     "Parte 2: o {arabe} depois de 8h na pele (e quem percebeu)", "Fixação medida de verdade + elogio real, se teve"),
    (lambda p: p["titulo"].startswith("Quantas borrifadas tem um frasco"), " · Parte 1: comecei a contar",
     "Parte 2: terminei de contar as borrifadas do frasco", "Número real que você contou + quanto dura um frasco usando X por dia"),
    (lambda p: p["pilar"] == "RANK" and (p["titulo"].startswith("Top 5") or p["titulo"].startswith("Os 5")),
     " · Parte 1: do 5º ao 3º", "{base} · Parte 2: o 2º e o 1º", "Abre lembrando o 3º lugar e revela o pódio"),
    (lambda p: p["titulo"].startswith("Ranking de fixação"), " · Parte 1: os que menos duram",
     "Ranking de fixação · Parte 2: os que mais duram", "Só número que você mediu"),
    (lambda p: p["titulo"].startswith("Hidratante aumenta a fixação"), " · Parte 1: o teste começou",
     "Parte 2: o hidratante aumentou a fixação? O resultado", "Braço com x sem hidratante, horas reais medidas"),
    (lambda p: p["titulo"].startswith("Layering"), " · Parte 1: misturei",
     "Layering · Parte 2: o resultado da mistura depois de 6h", "Vale ou não vale misturar, na pele"),
    (lambda p: p["titulo"].startswith("Teste cego com os amigos"), " · Parte 1",
     "Teste cego com os amigos · Parte 2: a reação do último", "Comédia: a reação que ninguém esperava"),
]
INTERVALO_SERIES = 3   # dias mínimos entre uma Parte 1 e a próxima
MAX_SERIES_MES = 10


def _quando(d1, d2, hora):
    a, b = date.fromisoformat(d1), date.fromisoformat(d2)
    h = hora[:2].lstrip("0") + "h"
    if (b - a).days == 0:
        return f"hoje às {h}"
    if (b - a).days == 1:
        return f"amanhã às {h}"
    return f"{DIAS[b.weekday()]} às {h}"


def aplicar_ctas(posts, desde=None, lib=None):
    """Dá a cada post planejado (ainda não postado) um CTA ligado ao conteúdo. desde = só a partir dessa data."""
    r = Rodizio(lib)
    for p in sorted(posts, key=lambda x: (x.get("data") or "9999", x.get("hora") or "")):
        if not p.get("data") or (desde and p["data"] < desde) or "historico" in (p.get("tags") or []) or p.get("status") == "postado":
            continue
        if (p.get("serie") or {}).get("parte") == 1:
            continue
        tipo, txt = r.cta(p)
        p["cta"], p["cta_tipo"] = txt, tipo
        p["cta_slide"] = r.slide(p) if p.get("formato") == "CAR" else ""


def criar_series(posts, proximo_id, desde=None, lib=None):
    """Transforma posts do plano em séries Parte 1 → Parte 2 (a Parte 2 vai 1 dia depois, mesmo horário).
    O post que estava no lugar da Parte 2 vai para o Banco de ideias. Devolve os itens criados no banco."""
    plano = sorted([p for p in posts if p.get("data") and "historico" not in (p.get("tags") or [])
                    and (not desde or p["data"] >= desde)],
                   key=lambda x: (x["data"], x["hora"]))
    por_slot = {(p["data"], p["slot"]): p for p in plano}
    lib = lib or biblioteca()
    p1s, p1slides, p2ab = lib["serie_p1"], lib["serie_p1_slide"], lib["serie_p2_abertura"]
    leg1, leg2 = lib["legenda_p1"], lib["legenda_p2"]
    banco, n_serie, ultimo = [], 0, None
    usos = [0] * len(SERIES)

    def elegivel(p):
        return not (p.get("serie") or p["status"] == "postado" or p["slot"] == 6
                    or (set(p.get("tags") or []) & FIXAS))

    while n_serie < MAX_SERIES_MES:
        minimo = ultimo + timedelta(days=INTERVALO_SERIES) if ultimo else None
        cands = []  # (usos, data, índice da regra, post): primeiro o tipo menos usado, depois o mais cedo
        for ri, regra in enumerate(SERIES):
            p = next((x for x in plano if elegivel(x) and (not minimo or date.fromisoformat(x["data"]) >= minimo)
                      and regra[0](x)), None)
            if p:
                cands.append((p["data"], ri, p))
        if not cands:
            break
        cedo = min(date.fromisoformat(c[0]) for c in cands)
        janela = [c for c in cands if (date.fromisoformat(c[0]) - cedo).days <= 4]
        _, ri, p1 = min(janela, key=lambda c: (usos[c[1]], c[0]))
        _, suf1, tit2, ang2 = SERIES[ri]
        p2 = None
        for salto in (1, 2):
            d2 = (date.fromisoformat(p1["data"]) + timedelta(days=salto)).isoformat()
            alvo = por_slot.get((d2, p1["slot"]))
            if alvo and not alvo.get("serie") and alvo["status"] != "postado" and not (set(alvo.get("tags") or []) & FIXAS):
                p2 = alvo
                break
        if not p2:
            p1.setdefault("tags", []).append("sem-vaga-serie")
            FIXAS.add("sem-vaga-serie")
            continue
        usos[ri] += 1
        n_serie += 1
        ultimo = date.fromisoformat(p1["data"])
        base = re.split(r"[:?]", p1["titulo"])[0].strip()
        guardado = {k: v for k, v in p2.items() if k not in ("id", "serie")}
        guardado.update(id=proximo_id, data=None, hora="", slot=0, tags=list(guardado.get("tags") or []) + ["saiu-do-plano-pra-serie"])
        proximo_id += 1
        banco.append(guardado)

        quando = _quando(p1["data"], p2["data"], p2["hora"])
        nome = f"Série {n_serie}"
        p1["titulo"] = p1["titulo"] + suf1
        p1["cta"] = p1s[(n_serie - 1) % len(p1s)].replace("{quando}", quando)
        p1["cta_tipo"] = "serie"
        p1["cta_slide"] = p1slides[(n_serie - 1) % len(p1slides)].replace("{quando}", quando) if p1["formato"] == "CAR" else ""
        p1["serie"] = {"nome": nome, "parte": 1, "par": p2["id"], "legenda": leg1.replace("{quando}", quando),
                       "gancho": ""}
        p1["tags"] = list(dict.fromkeys((p1.get("tags") or []) + ["serie"]))

        p2.update(pilar=p1["pilar"], formato=p2["formato"] if p2["formato"] != "HUM" else p1["formato"],
                  titulo=preencher(tit2.replace("{base}", base), p1), angulo=ang2, perfumes=list(p1.get("perfumes") or []),
                  status="ideia", roteiro="", tags=["serie"], notas="")
        p2["serie"] = {"nome": nome, "parte": 2, "par": p1["id"], "legenda": leg2,
                       "gancho": p2ab[(n_serie - 1) % len(p2ab)]}
        p1["serie"]["par_quando"] = quando
    return banco
