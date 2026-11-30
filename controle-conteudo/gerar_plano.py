#!/usr/bin/env python3
"""Gera o plano de 30 dias (6 posts/dia) da Valota Parfum em dados/plano.json.

Uso:
  python3 gerar_plano.py                 # cria o plano de 10/11/2026 a 09/12/2026
  python3 gerar_plano.py --inicio 2026-12-10 --dias 30 --anexar   # gera o mês seguinte sem apagar o atual
  python3 gerar_plano.py --forcar        # recria do zero (o arquivo antigo vai para dados/backups/)

Regras do plano:
- 6 horários fixos para agendar: 08h, 11h, 13h, 17h, 19h, 21h.
- Formatos: 2 carrosséis + 2 vídeos de narração + 2 vídeos de avatar por dia;
  3 vezes por semana (qua, sex, dom) o avatar das 21h vira vídeo humanizado (você gravando).
- Pilares: Nicho x Árabe 33% (principal) · Indicação por ocasião 22% · Curiosidades 17% ·
  Ranking 11% · Comédia 11% · Notícias 6%.
- Capa: a família (Dark/Light/Foto/Âmbar) vem do proxima-capa.py (cadência Petróleo & Âmbar);
  o template é escolhido dentro da família conforme o pilar. É sugestão: confira no dia.
- Números (preço, fixação, borrifadas) nunca vêm prontos: ficam como [PREENCHER] para medir/conferir.
"""
import argparse
import json
import shutil
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import ctas

BASE = Path(__file__).resolve().parent
DADOS = BASE / "dados" / "plano.json"
SQUADS = Path("/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum")  # pasta das squads da Valota Parfum
SCRIPT_CAPA = SQUADS / "direcao-de-arte" / "proxima-capa.py"

HORAS = ["08:00", "11:00", "13:00", "17:00", "19:00", "21:00"]
FORMATO_SLOT = ["CAR", "NAR", "AVA", "CAR", "NAR", "AVA"]
# ciclo de 3 dias por horário → pilar
PILAR_SLOT = [
    ["CURIO", "CURIO", "INDIC"],   # 08h carrossel
    ["COMP", "COMP", "COMP"],      # 11h narração
    ["COM", "NEWS", "COM"],        # 13h avatar
    ["COMP", "RANK", "COMP"],      # 17h carrossel
    ["INDIC", "RANK", "INDIC"],    # 19h narração (pico: ocasião é o que mais deu view no TikTok)
    ["CURIO", "COMP", "INDIC"],    # 21h avatar / humanizado
]
DIAS_HUMANIZADO = {2, 4, 6}  # qua, sex, dom: posta no dia seguinte à gravação (ter, qui, sáb)

CTA = {
    "COMP": "Compartilhar: \"manda pro amigo que paga caro em perfume\"",
    "INDIC": "Salvar: \"salva pra lembrar na hora de comprar\"",
    "CURIO": "Salvar: \"salva, você vai precisar disso\"",
    "RANK": "Comentar: \"qual faltou nessa lista?\"",
    "COM": "Compartilhar/marcar: \"marca quem é assim\"",
    "NEWS": "Seguir: \"segue pra não perder o radar da semana\"",
    "TREND": "Compartilhar",
}

PREF_CAPA = {
    "COMP": {"D": ["D6", "D5"], "L": ["L2", "L1"], "F": ["F2", "F1"], "A": ["A1"]},
    "INDIC": {"D": ["D1", "D2"], "L": ["L4", "L1"], "F": ["F1", "F3"], "A": ["A2"]},
    "CURIO": {"D": ["D2", "D3"], "L": ["L1", "L2"], "F": ["F3", "F2"], "A": ["A2"]},
    "RANK": {"D": ["D3", "D2"], "L": ["L2", "L1"], "F": ["F3", "F1"], "A": ["A1"]},
    "COM": {"D": ["D4", "D7"], "L": ["L3", "L1"], "F": ["F2", "F1"], "A": ["A1"]},
    "NEWS": {"D": ["D4", "D2"], "L": ["L4", "L1"], "F": ["F1", "F3"], "A": ["A1"]},
}

# ---------------------------------------------------------------- pautas
# Pares de comparação. DNA e preço SEMPRE conferidos (Caio/Fragrantica) antes de roteirizar.
PARES = [
    ("Creed Aventus", "Armaf Club de Nuit Intense Man"),
    ("Kilian Angels' Share", "Lattafa Khamrah"),
    ("MFK Baccarat Rouge 540", "Armaf Club de Nuit Untold"),
    ("Xerjoff Erba Pura", "Al Haramain Amber Oud Gold Edition"),
    ("Parfums de Marly Althaïr", "French Avenue Liquid Brun"),
    ("Initio Oud for Greatness", "Lattafa Bade'e Al Oud Oud for Glory"),
    ("Creed Silver Mountain Water", "Armaf Club de Nuit Sillage"),
    ("Parfums de Marly Delina", "Maison Alhambra Delilah"),
    ("Tom Ford Tuscan Leather", "Rasasi La Yuqawam"),
    ("Louis Vuitton Ombre Nomade", "Maison Alhambra Jean Lowe Ombre"),
    ("Dior Sauvage Elixir", "Lattafa Asad"),
    ("Creed Aventus", "Al Haramain L'Aventure"),
    ("MFK Baccarat Rouge 540", "Al Haramain Amber Oud Rouge"),
    ("Louis Vuitton L'Immensité", "Maison Alhambra Jean Lowe Immortal"),
    ("Jean Paul Gaultier Ultra Male", "Afnan 9PM"),
    ("Creed Aventus", "Afnan Supremacy Not Only Intense"),
    ("Creed Wild Vetiver", "Armaf Club de Nuit Élite"),
]
ANGULO_COMP = {
    "NAR": [
        ("Teste cego: {a} x {n}. Qual é o de R$[PREENCHER]?", "Narração em off, frascos com rótulo escondido; revela o preço no final"),
        ("Paguei R$[PREENCHER] a menos e ninguém percebeu: {a}", "Off com cena do dia a dia; ponto alto = elogio recebido (real)"),
    ],
    "CAR": [
        ("{n} x {a}: a ficha lado a lado", "Slides: preço · notas · fixação · projeção · veredito com Selo"),
        ("Cheiro de {n} pagando preço de árabe", "Slides: 'lembra o quê' · onde é igual · onde fica atrás · pra quem"),
    ],
    "AVA": [
        ("Vale pagar R$[PREENCHER] a mais no {n}?", "Avatar responde direto: 3 diferenças reais e o veredito"),
    ],
    "HUM": [
        ("Testei {a} e {n} na mesma pele: 8h depois", "Você gravando: borrifada às 8h, check às 12h e às 16h"),
    ],
}
INDIC = [
    "Perfume ideal pra academia (que não enjoa no suor)",
    "Perfume ideal pro primeiro date",
    "Perfume pra noite/balada que rende elogio",
    "Perfume pro dia a dia no calor",
    "Perfume pro trabalho/escritório (sem incomodar ninguém)",
    "Perfume pra entrevista de emprego",
    "Perfume pra casamento (de convidado)",
    "Perfume pra igreja/culto",
    "Perfume pra dia de chuva e frio",
    "Perfume pra faculdade (até R$[PREENCHER])",
    "Perfume pra praia e verão",
    "Perfume pra viagem (o que levar na mala)",
    "Perfume pro date em casa (filme e pizza)",
    "Perfume 'cheiro de rico' pro dia a dia",
    "Perfume 'cheiro de banho tomado'",
    "Seu primeiro perfume árabe: qual comprar",
    "Perfume pra homem que nunca usou perfume",
    "Perfume pra usar no domingo em família",
    "Perfume pra happy hour depois do trabalho",
    "Perfume pra show/festival",
    "Perfume pra ir de moto/uber o dia todo (fixação)",
    "Perfume pra dormir (sim, existe)",
    "Perfume pra date à noite: doce ou amadeirado?",
    "Perfume pra academia de manhã x à noite",
    "Perfume que mulher mais elogia em homem",
    "Perfume pra festa de fim de ano da empresa",
    "Perfume pra quem trabalha em pé o dia todo",
    "Perfume pro dia 1 de calor de 35°C",
    "Perfume pra encontro com a família dela",
    "Perfume pro Réveillon",
]
INDIC_NATAL = [
    "Presente de Natal pra ele até R$150",
    "Presente de Natal pra ela até R$150",
    "Amigo secreto: perfume que agrada todo mundo",
    "Presente pro pai que 'não usa perfume'",
    "Presente pro namorado que já tem muitos perfumes",
    "Kit decant: o presente mais esperto do Natal",
    "Perfume pra ceia de Natal",
    "Presente de última hora (que parece caro)",
    "Presente pra sogra/sogro sem erro",
    "Perfume pra tirar foto de Natal (cheiro de festa)",
]
CURIO = [
    "Onde borrifar: os pontos que fazem o perfume durar",
    "Quantas borrifadas usar em cada ocasião",
    "Esfregar o pulso estraga o perfume?",
    "Por que você para de sentir o seu próprio perfume",
    "Quantas borrifadas tem um frasco de 100 ml? (eu contei)",
    "EDT, EDP, Parfum e Extrait: a diferença de verdade",
    "Maceração: por que o árabe melhora depois de dias",
    "Perfume vence? Como saber se estragou",
    "Onde NÃO guardar perfume (o banheiro é o pior lugar)",
    "Por que o mesmo perfume cheira diferente em cada pele",
    "Lote/batch: por que o Aventus muda de cheiro",
    "O que é oud de verdade",
    "Âmbar não é pedra: o que é esse acorde",
    "Por que o perfume árabe é tão mais barato",
    "Decant: o que é e por que vale a pena",
    "Pirâmide olfativa em 30 segundos: topo, coração e fundo",
    "Perfume na roupa e no cabelo: pode?",
    "Hidratante aumenta a fixação? (teste)",
    "Fixação x projeção x rastro: não é tudo a mesma coisa",
    "As notas que dão 'cheiro de rico'",
    "Por que perfume de nicho custa tão caro",
    "Como testar perfume na loja sem errar",
    "Layering: dá pra misturar dois perfumes?",
    "O que é DNA de perfume e o que é contratipo",
    "Por que quase todo perfume tem almíscar",
    "O calor do Brasil muda o perfume? (muda)",
    "Quanto ml sai em cada borrifada (medi)",
    "Marcas árabes: Lattafa, Armaf, Afnan, Al Haramain e Maison Alhambra",
    "Perfume masculino e feminino: quem decide isso?",
    "Por que borrifador de árabe às vezes é ruim (e como resolver)",
]
RANK = [
    "Top 5 árabes que têm cheiro de nicho",
    "Top 5 árabes até R$150",
    "Os 5 mais criticados da Fragrantica (e se é justo)",
    "Os 5 mais polêmicos: ou ama ou odeia",
    "Top 5 mais elogiados na rua",
    "Os 5 mais superestimados (na pele, não no hype)",
    "Os 5 mais subestimados que ninguém fala",
    "Tier list: marcas árabes",
    "Tier list: clones do Aventus",
    "Top 5 baunilhas pra quem ama doce",
    "Top 5 pra calor de 35°C",
    "Os 5 frascos mais bonitos (e vale o cheiro?)",
    "Top 5 mais vendidos de perfume árabe no Brasil [conferir fonte]",
    "Piores compras às cegas que já fiz",
    "Top 5 'cheiro de rico' baratos",
    "Top 5 femininos árabes que eles também usam",
    "Top 5 lançamentos árabes de 2026",
    "Ranking de fixação: do que menos dura ao que mais dura (meus testes)",
    "Top 5 mais comentados do mês no TikTok",
    "Top 5 pra usar o ano inteiro",
]
COM = [
    "Tipos de pessoa na loja de perfume",
    "'É só um perfume', disse ele, com 47 frascos",
    "Explicando pra mãe por que paguei R$[PREENCHER] num perfume",
    "O cara das 12 borrifadas no elevador",
    "Borrifados Anônimos: reunião de viciados em perfume",
    "POV: você comprou às cegas",
    "Documentário da natureza: o perfumista selvagem",
    "Quando o elogio vem de um desconhecido",
    "Perfume x desodorante: a briga",
    "Nomes de perfume que ninguém sabe falar",
    "Quando você sente o SEU perfume em outra pessoa",
    "O tio do perfume de 10 anos atrás",
    "Tribunal do perfume: culpado ou inocente?",
    "Teste cego com os amigos (deu ruim)",
    "Quando o frasco custa mais que o boleto",
    "Coleção crescendo x guarda-roupa diminuindo",
    "Eu tentando borrifar 'só uma vez'",
    "O namorado que rouba o perfume dela",
    "Reação de quem sente árabe pela 1ª vez",
    "Plantão urgente: caso do perfume sumido",
]
NEWS = [
    "Radar da semana: lançamentos árabes que chegaram [pesquisar]",
    "O Brasil é o 2º maior mercado de fragrâncias do mundo (Euromonitor/ABIHPEC)",
    "Radar: o que está em alta no PerfumeTok essa semana [pesquisar]",
    "Lançamento de grife do mês e o árabe que já existe [pesquisar]",
    "Radar da semana: promoções reais de perfume [conferir preço no dia]",
    "Radar: perfume que viralizou e por quê [pesquisar]",
    "Radar Black Friday: o que baixou de verdade [conferir preço]",
    "Radar: marca árabe nova chegando no Brasil [pesquisar]",
    "Radar de dezembro: lançamentos de Natal [pesquisar]",
    "Radar: perfume mais buscado do mês [pesquisar]",
]

# Conteúdos já prontos / reaproveitados e datas especiais: (data, slot 1-6, campos)
FIXOS = [
    ("2026-11-10", 2, dict(pilar="COMP", formato="NAR", titulo="Vanilla P*rn: testei a versão da Bidaya (9h de fixação)", angulo="Vídeo já existe no TikTok (78 views): subir no Instagram com capa nova", status="produzido", plataforma="IG", tags=["reaproveitar-tiktok"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-09-bidaya-em-alta-comedia.md")),
    ("2026-11-10", 3, dict(pilar="COM", formato="AVA", titulo="Amigo secreto: 3 perfumes baratos que salvam", angulo="Avatar · roteiro pronto (v13, versão A editada)", status="roteiro", tags=["roteiro-pronto"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-09-amigo-secreto-distribuicao.md")),
    ("2026-11-10", 5, dict(pilar="INDIC", formato="NAR", titulo="Os 4 melhores perfumes pra academia", angulo="Seu post Nº1 do TikTok (1.877 views): subir no Instagram com capa nova", status="produzido", plataforma="IG", tags=["reaproveitar-tiktok"])),
    ("2026-11-11", 3, dict(pilar="NEWS", formato="AVA", titulo="Por que o perfume está em alta entre os homens", angulo="Comédia + dado real · roteiro pronto (3 versões)", status="roteiro", tags=["roteiro-pronto"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-08-por-que-homens-perfume-comedia.md")),
    ("2026-11-11", 4, dict(pilar="COMP", formato="CAR", titulo="YSL Y EDP x árabe: R$631 a menos", angulo="Carrossel do TikTok (757 views): refazer na paleta e subir no Instagram", status="roteiro", plataforma="IG", tags=["reaproveitar-tiktok"])),
    ("2026-11-11", 5, dict(pilar="RANK", formato="NAR", titulo="3 árabes desconhecidos que valem mais que muito famoso", angulo="Educacional · roteiro pronto", status="roteiro", tags=["roteiro-pronto"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-08-3-arabes-desconhecidos-educacional.md")),
    ("2026-11-12", 4, dict(pilar="COMP", formato="CAR", titulo="O inspirado que supera o nicho: Hawas Black x Nishane", angulo="Carrossel do TikTok (624 views): refazer na paleta e subir no Instagram", status="roteiro", plataforma="IG", tags=["reaproveitar-tiktok"])),
    ("2026-11-12", 5, dict(pilar="INDIC", formato="CAR", titulo="Perfume pro primeiro date", angulo="Carrossel do TikTok (1.241 views): refazer na paleta e subir no Instagram", status="roteiro", plataforma="IG", tags=["reaproveitar-tiktok"])),
    ("2026-11-13", 3, dict(pilar="TREND", formato="CAR", titulo="Trend 'completei a coleção' (Sospiro)", angulo="Seu 2º maior post do TikTok (1.782 views): refazer pro Instagram", status="roteiro", plataforma="IG", tags=["reaproveitar-tiktok"])),
    # refazer na paleta os 3 posts antigos do Instagram (para depois arquivar os originais)
    ("2026-11-19", 5, dict(pilar="INDIC", formato="NAR", titulo="Sem papo, mas cheiroso: top 3 árabes pra noite (versão nova)", angulo="Refazer na paleta Petróleo & Âmbar; depois arquivar o post antigo", status="ideia", tags=["refazer-paleta"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-08-top3-arabes-perna-bamba-comedia.md")),
    ("2026-11-20", 5, dict(pilar="RANK", formato="NAR", titulo="5 árabes que rendem elogio (versão nova)", angulo="Refazer na paleta; depois arquivar o post antigo", status="ideia", tags=["refazer-paleta"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-08-top5-arabes-elogio.md")),
    ("2026-11-21", 3, dict(pilar="COM", formato="AVA", titulo="Plantão urgente: ela roubou o perfume dele, Fada Gold (versão nova)", angulo="Refazer na paleta; depois arquivar o post antigo", status="ideia", tags=["refazer-paleta"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-09-fada-gold-plantao-legendas.md")),
    # Black Friday (27/11)
    ("2026-11-23", 4, dict(pilar="RANK", formato="CAR", titulo="Black Friday: 5 árabes que valem a pena (e 3 pra passar longe)", angulo="Selo VALE O FRASCO / PASSA LONGE · preço conferido no dia", tags=["black-friday"])),
    ("2026-11-25", 3, dict(pilar="COM", formato="AVA", titulo="Black Friday: o carrinho x a conta bancária", angulo="Comédia", tags=["black-friday"])),
    ("2026-11-26", 2, dict(pilar="COMP", formato="NAR", titulo="Na Black Friday: nicho com desconto ou árabe pelo preço cheio?", angulo="Conta real dos dois preços no dia", tags=["black-friday"])),
    ("2026-11-27", 3, dict(pilar="COM", formato="AVA", titulo="ESTREIA do Plantão Valota Parfum: Black Friday", angulo="Capa especial A1 (Veredito Amarelo)", capa="A1", tags=["black-friday", "especial"])),
    ("2026-11-27", 4, dict(pilar="RANK", formato="CAR", titulo="Black Friday ao vivo: os preços que baixaram de verdade", angulo="Só preço conferido no dia, com print", tags=["black-friday"])),
    ("2026-11-28", 5, dict(pilar="RANK", formato="NAR", titulo="O que eu comprei na Black Friday (e o que me arrependi)", angulo="Só o que você comprou de verdade", tags=["black-friday"])),
    # fechamentos
    ("2026-11-30", 4, dict(pilar="RANK", formato="CAR", titulo="Os melhores de novembro", angulo="Ranking do mês: o que mais usei/testei", tags=["melhores-do-mes"])),
    ("2026-12-01", 5, dict(pilar="RANK", formato="NAR", titulo="Os mais comprados de novembro [conferir fonte]", angulo="Fonte real (Mercado Livre/Amazon mais vendidos) com print", tags=["melhores-do-mes"])),
    ("2026-12-05", 4, dict(pilar="RANK", formato="CAR", titulo="Top 10 de 2026 até agora", angulo="Melhores do ano", tags=["melhores-do-ano"])),
    ("2026-12-08", 4, dict(pilar="RANK", formato="CAR", titulo="Os 5 mais polêmicos de 2026", angulo="Ama ou odeia: pede voto nos comentários", tags=["melhores-do-ano"])),
]

BANCO_EXTRA = [
    dict(pilar="INDIC", formato="NAR", titulo="1 Million Black (Rabanne): o que esperar", angulo="Roteiro pronto · review", status="roteiro", tags=["roteiro-pronto"], roteiro="/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum/copy-viral-perfumes/output/videos/2026-11-07-1-million-black.md"),
    dict(pilar="TREND", formato="NAR", titulo="Nunca foi só sobre perfume: os momentos que um cheiro traz de volta", angulo="Trend emocional do TikTok (561 views): refazer pro Instagram", status="ideia", plataforma="IG", tags=["reaproveitar-tiktok"]),
    dict(pilar="INDIC", formato="CAR", titulo="Perfume pra date: Ultra Male e o árabe barato", angulo="Carrossel do TikTok (410 views): refazer na paleta", status="ideia", plataforma="IG", tags=["reaproveitar-tiktok"]),
    dict(pilar="COM", formato="HUM", titulo="Confissões dos Borrifados: lendo o comentário de um seguidor", angulo="Capa L3 Citação", status="ideia"),
]

HISTORICO_TIKTOK = [
    ("2026-10-16", "16:40", "TREND", "NAR", "Nunca foi só sobre perfumes, mas sobre os momentos", 561, "https://www.tiktok.com/@valotaparfum/video/7697352874543582484"),
    ("2026-10-17", "15:35", "COMP", "CAR", "YSL Y EDP x árabe: R$631 a menos", 757, "https://www.tiktok.com/@valotaparfum/photo/7697707342804028693"),
    ("2026-10-27", "16:13", "TREND", "CAR", "Trend 'completei' a coleção (Sospiro)", 1782, "https://www.tiktok.com/@valotaparfum/photo/7701427930982829333"),
    ("2026-10-28", "11:38", "INDIC", "NAR", "Os 4 melhores perfumes pra academia", 1877, "https://www.tiktok.com/@valotaparfum/video/7701728121191550228"),
    ("2026-10-30", "11:20", "INDIC", "CAR", "Perfume pro primeiro date", 1241, "https://www.tiktok.com/@valotaparfum/photo/7702465508414737665"),
    ("2026-11-03", "13:58", "INDIC", "CAR", "Perfume pra date barato (Ultra Male)", 410, "https://www.tiktok.com/@valotaparfum/photo/7703990694418976021"),
    ("2026-11-06", "09:02", "COMP", "CAR", "O inspirado que supera o nicho: Hawas Black x Nishane", 624, "https://www.tiktok.com/@valotaparfum/photo/7705027581166292244"),
    ("2026-11-09", "09:36", "COM", "NAR", "Árabe pra noite: sem carro, sem papo, mas cheiroso", 171, "https://www.tiktok.com/@valotaparfum/video/7706149769059568916"),
    ("2026-11-09", "12:07", "COMP", "NAR", "Vanilla P*rn: a versão da Bidaya", 78, "https://www.tiktok.com/@valotaparfum/video/7706188586244214022"),
    ("2026-11-09", "15:01", "COM", "NAR", "Caso Fada Gold: a suspeita é culpada", 109, "https://www.tiktok.com/@valotaparfum/video/7706233382908349702"),
]

CONFIG = {
    "meta_dia": 6,
    "horarios": HORAS,
    "horas_producao": {"CAR": 0.5, "NAR": 0.7, "AVA": 0.4, "HUM": 1.0},
    "pilares": {
        "COMP": {"nome": "Nicho x Árabe", "cor": "#D49A4E", "meta": 33},
        "INDIC": {"nome": "Indicação por ocasião", "cor": "#7DBFB3", "meta": 22},
        "CURIO": {"nome": "Curiosidades", "cor": "#B8BC5C", "meta": 17},
        "RANK": {"nome": "Ranking", "cor": "#E6AEB9", "meta": 11},
        "COM": {"nome": "Comédia", "cor": "#FFC93C", "meta": 11},
        "NEWS": {"nome": "Notícias", "cor": "#DCD6E2", "meta": 6},
        "TREND": {"nome": "Trend", "cor": "#C98A6B", "meta": 0},
    },
    "formatos": {
        "CAR": "Carrossel", "NAR": "Vídeo narração", "AVA": "Vídeo avatar", "HUM": "Vídeo humanizado",
    },
    "status": ["ideia", "roteiro", "produzido", "agendado", "postado"],
    "rotina_semana": [
        {"dia": "Segunda", "tarefa": "Planejar + roteiros da semana seguinte (rodar a squad copy-viral-perfumes no modo pacote)"},
        {"dia": "Terça", "tarefa": "Gravar narrações em lote (14 da semana) + 1 humanizado"},
        {"dia": "Quarta", "tarefa": "Avatares HeyGen em lote (11–12 da semana)"},
        {"dia": "Quinta", "tarefa": "Carrosséis em lote (14 da semana) + 1 humanizado"},
        {"dia": "Sexta", "tarefa": "Editar o que falta e AGENDAR a semana seguinte inteira (Meta Business Suite + TikTok)"},
        {"dia": "Sábado", "tarefa": "Ver na aba Resultados qual tema e formato deram mais view na semana, e fazer mais disso + 1 humanizado"},
        {"dia": "Domingo", "tarefa": "Folga (ou tapar buraco da fila)"},
    ],
    "rotina_dia": [
        "Conferir se os 6 posts de hoje estão agendados (2 min)",
        "Avançar 1 etapa em 6 posts da fila (produção do dia)",
        "15 min comentando de verdade em posts de perfis maiores de perfume (é assim que gente nova chega até você)",
        "Ver 10 min do que está viralizando no PerfumeTok e salvar 1 ideia no Banco de ideias",
        "Repostar o post do dia nos stories, com enquete (\"qual eu testo amanhã?\")",
        "Anotar as views dos posts de ontem (2 min, mesmo que seja pouco)"
    ],
    "rotina_feita": {},
}


def simular_capas(n):
    if not SCRIPT_CAPA.exists():
        return ["D2"] * n
    r = subprocess.run([sys.executable, str(SCRIPT_CAPA), "--simular", str(n), "--sem-html"],
                       capture_output=True, text=True, cwd=SCRIPT_CAPA.parent)
    for linha in r.stdout.splitlines():
        if linha.startswith("Plano:"):
            cods = [c.strip() for c in linha[6:].split("→")]
            return (cods + ["D2"] * n)[:n]
    return ["D2"] * n


def escolher_capa(pilar, sugerida, anterior):
    fam = sugerida[0]
    prefs = PREF_CAPA.get(pilar, {}).get(fam)
    if not prefs or sugerida in prefs:
        return sugerida
    for p in prefs:
        if p != anterior:
            return p
    return prefs[0]


def gerar(inicio, dias, id_inicial):
    filas = {
        "COMP": [], "INDIC": list(INDIC), "INDIC_NATAL": list(INDIC_NATAL), "CURIO": list(CURIO),
        "RANK": list(RANK), "COM": list(COM), "NEWS": list(NEWS),
    }
    cont_par = {"i": 0}
    fixos = {(d, s): c for d, s, c in FIXOS}
    usados = {c["titulo"] for c in fixos.values()}

    def pauta(pilar, formato, dia):
        if pilar == "COMP":
            opcoes = ANGULO_COMP[formato]
            for _ in range(len(PARES) * 4):
                n, a = PARES[cont_par["i"] % len(PARES)]
                vez = cont_par["i"] // len(PARES)
                cont_par["i"] += 1
                for k in range(len(opcoes)):
                    t, ang = opcoes[(vez + k) % len(opcoes)]
                    titulo = t.format(n=n, a=a)
                    if titulo not in usados:
                        usados.add(titulo)
                        return titulo, ang + " · conferir DNA e preço na Fragrantica", [n, a]
            return f"[novo comparativo]", "Puxar par novo do Banco de ideias", []
        if pilar == "INDIC" and dia >= date(2026, 12, 1) and filas["INDIC_NATAL"]:
            return filas["INDIC_NATAL"].pop(0), "Natal", []
        fila = filas[pilar]
        while fila and fila[0] in usados:
            fila.pop(0)
        if fila:
            return fila.pop(0), "", []
        return f"[nova pauta de {CONFIG['pilares'][pilar]['nome']}]", "Banco esgotado: puxar do Banco de ideias", []

    posts = []
    pid = id_inicial
    for d in range(dias):
        dia = inicio + timedelta(days=d)
        ds = dia.isoformat()
        ciclo = (dia - date(2026, 11, 10)).days % 3
        for s in range(6):
            formato = FORMATO_SLOT[s]
            if s == 5 and dia.weekday() in DIAS_HUMANIZADO:
                formato = "HUM"
            pilar = PILAR_SLOT[s][ciclo]
            base = dict(id=pid, data=ds, hora=HORAS[s], slot=s + 1, formato=formato, pilar=pilar,
                        status="ideia", plataforma="IG+TT", tags=[], metricas={}, notas="", roteiro="",
                        link_tiktok="", link_ig="", perfumes=[], capa="", feedlog=False)
            if (ds, s + 1) in fixos:
                base.update(fixos[(ds, s + 1)])
                base.setdefault("angulo", "")
            else:
                titulo, angulo, perf = pauta(pilar, formato, dia)
                base.update(titulo=titulo, angulo=angulo, perfumes=perf)
                if "[" in titulo:
                    base["tags"] = ["medir-ou-conferir"]
            base["cta"] = CTA.get(base["pilar"], "")
            posts.append(base)
            pid += 1

    capas = simular_capas(len(posts))
    anterior = None
    for p, c in zip(posts, capas):
        if not p.get("capa"):
            p["capa"] = escolher_capa(p["pilar"], c, anterior)
        anterior = p["capa"]
    return posts, pid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inicio", default="2026-11-10")
    ap.add_argument("--dias", type=int, default=30)
    ap.add_argument("--forcar", action="store_true")
    ap.add_argument("--anexar", action="store_true")
    a = ap.parse_args()
    inicio = date.fromisoformat(a.inicio)
    DADOS.parent.mkdir(parents=True, exist_ok=True)

    if DADOS.exists() and not (a.forcar or a.anexar):
        print("dados/plano.json já existe. Use --anexar (gerar mais dias) ou --forcar (recriar).")
        sys.exit(1)

    if a.anexar and DADOS.exists():
        estado = json.loads(DADOS.read_text(encoding="utf-8"))
        prox = max((p["id"] for p in estado["posts"]), default=0) + 1
        novos, _ = gerar(inicio, a.dias, prox)
        estado["posts"].extend(novos)
    else:
        if DADOS.exists():
            (DADOS.parent / "backups").mkdir(exist_ok=True)
            shutil.copy2(DADOS, DADOS.parent / "backups" / f"plano-antes-de-recriar-{datetime.now():%Y%m%d-%H%M%S}.json")
        posts, prox = gerar(inicio, a.dias, 1)
        for i, (d, h, pil, fmt, t, v, link) in enumerate(HISTORICO_TIKTOK):
            posts.append(dict(id=prox + i, data=d, hora=h, slot=0, formato=fmt, pilar=pil, titulo=t,
                              angulo="Histórico do TikTok (antes do plano)", status="postado",
                              plataforma="TT", tags=["historico"], metricas={"tt_views": v},
                              link_tiktok=link, link_ig="", notas="views lidas em 10/11/2026",
                              roteiro="", perfumes=[], capa="", cta="", feedlog=True))
        prox += len(HISTORICO_TIKTOK)
        for i, b in enumerate(BANCO_EXTRA):
            item = dict(id=prox + i, data=None, hora="", slot=0, status="ideia", plataforma="IG+TT",
                        tags=[], metricas={}, notas="", roteiro="", link_tiktok="", link_ig="",
                        perfumes=[], capa="", feedlog=False, angulo="")
            item.update(b)
            item["cta"] = CTA.get(item["pilar"], "")
            posts.append(item)
        estado = {"config": CONFIG, "posts": posts}

    lib = estado["config"].setdefault("cta_lib", ctas.biblioteca())  # mantém o que a Osiany editou na tela
    prox = max(p["id"] for p in estado["posts"]) + 1
    estado["posts"].extend(ctas.criar_series(estado["posts"], prox, desde=inicio.isoformat(), lib=lib))
    ctas.aplicar_ctas(estado["posts"], desde=inicio.isoformat(), lib=lib)
    DADOS.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")
    planejados = [p for p in estado["posts"] if p.get("data") and "historico" not in p["tags"]]
    print(f"OK: {len(planejados)} posts planejados em {DADOS}")


if __name__ == "__main__":
    main()
