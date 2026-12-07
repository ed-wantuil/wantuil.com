#!/usr/bin/env python3
"""Gera o site estático da Wantuil (wantuil.com). Sem dependências: só Python 3.

    python3 tools/build.py        # escreve os .html, sitemap.xml e robots.txt na raiz do repositório

O conteúdo fica em tools/conteudo.py; o visual, em assets/site.css. Os HTMLs gerados são
versionados, porque o deploy serve a raiz do repositório sem etapa de build.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conteudo import *  # noqa: F401,F403

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://wantuil.com"
GERADOS = []                       # (url, prioridade) para o sitemap
e = html.escape

# ------------------------------------------------------------------ peças de SVG
W_PONTOS_AZUL  = "10.5,44 27.5,78 44.5,44"
W_PONTOS_CORAL = "44.5,44 61.5,78 89.5,22"
def simbolo(cls="", azul="var(--marinho)", coral="var(--coral)", titulo=None):
    t = f"<title>{e(titulo)}</title>" if titulo else ""
    a = "" if titulo else ' aria-hidden="true"'
    return (f'<svg class="w {cls}" viewBox="0 0 100 100"{a}>{t}'
            f'<polyline class="w-coral" pathLength="1" points="{W_PONTOS_CORAL}" fill="none" stroke="{coral}" stroke-width="13.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polyline class="w-azul" pathLength="1" points="{W_PONTOS_AZUL}" fill="none" stroke="{azul}" stroke-width="13.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
VISTO = '<svg class="visto" viewBox="0 0 100 100" aria-hidden="true"><polyline pathLength="1" points="22,52 42,76 80,22" fill="none" stroke="currentColor" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SETA = '<svg class="seta" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def marca(negativa=False):
    """Logo: símbolo + nome em texto (o nome é texto de verdade, para leitores de tela e robôs)."""
    az = "#fff" if negativa else "var(--marinho)"
    co = "var(--coral-claro)" if negativa else "var(--coral)"
    return f'{simbolo("w-marca", az, co)}<span class="marca-nome">Wantuil</span>'

# ------------------------------------------------------------------ casca das páginas
def json_ld(lang):
    org = {
        "@context": "https://schema.org", "@type": "Organization", "@id": BASE + "/#organizacao",
        "name": "Wantuil", "legalName": EMPRESA["razao"], "url": BASE + "/",
        "logo": BASE + "/assets/img/icone-512.png", "taxID": EMPRESA["cnpj"],
        "email": EMPRESA["email"], "telephone": EMPRESA["fone_e164"],
        "description": T[lang]["meta_desc"],
        "address": {"@type": "PostalAddress", "addressLocality": "Uberaba", "addressRegion": "MG", "addressCountry": "BR"},
        "founder": {"@type": "Person", "name": EMPRESA["fundador"], "alternateName": "Ed Wantuil", "sameAs": [EMPRESA["github"], EMPRESA["linkedin"], EMPRESA["youtube"], EMPRESA["devto"]]},
        "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": EMPRESA["email"],
                         "telephone": EMPRESA["fone_e164"], "availableLanguage": ["pt-BR", "en", "es"]},
    }
    return '<script type="application/ld+json">' + json.dumps(org, ensure_ascii=False) + "</script>"

def cabecalho(lang, atual):
    t = T[lang]; h = HOME[lang]
    itens = "".join(
        f'<li><a href="{url}"{" aria-current=\"page\"" if chave == atual else ""}>{e(rot)}</a></li>'
        for chave, rot, url in t["nav"])
    langs = "".join(
        f'<li><a href="{HOME[l]}" lang="{T[l]["html_lang"]}" hreflang="{T[l]["html_lang"]}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a></li>'
        for l in ("pt", "en", "es"))
    return f'''<a class="pular" href="#conteudo">{e(t["pular"])}</a>
<header class="topo">
  <a class="marca" href="{h}" aria-label="Wantuil — {e(t["inicio"])}">{marca()}</a>
  <nav class="nav" aria-label="{e(t["nav_label"])}"><ul>{itens}</ul></nav>
  <ul class="langs" aria-label="{e(t["idioma"])}">{langs}</ul>
  <a class="btn btn-coral topo-cta" href="{t["url_contato"]}">{e(t["cta_curto"])}</a>
  <details class="menu"><summary aria-label="{e(t["menu"])}"><span></span><span></span></summary>
    <nav aria-label="{e(t["nav_label"])}"><ul>{itens}</ul><ul class="langs">{langs}</ul></nav></details>
</header>'''

def rodape(lang):
    t = T[lang]; E = EMPRESA
    links = "".join(f'<li><a href="{url}">{e(rot)}</a></li>' for _, rot, url in t["nav"])
    prods = "".join(f'<li><a href="{t["url_produto"].format(slug=p["slug"])}">{e(p["nome"])}</a></li>' for p in PRODUTOS)
    return f'''<footer class="rodape">
  <div class="rodape-topo">
    <div class="rodape-marca"><a class="marca" href="{HOME[lang]}">{marca(True)}</a>
      <p class="slogan">{e(t["slogan"])}</p></div>
    <nav aria-label="{e(t["rodape_site"])}"><h2>{e(t["rodape_site"])}</h2><ul>{links}<li><a href="{t["url_blog"]}">Blog</a></li></ul></nav>
    <nav aria-label="{e(t["rodape_produtos"])}"><h2>{e(t["rodape_produtos"])}</h2><ul>{prods}</ul></nav>
    <div><h2>{e(t["rodape_contato"])}</h2><ul>
      <li><a href="mailto:{E["email"]}">{E["email"]}</a></li>
      <li><a href="tel:{E["fone_e164"]}">{E["fone"]}</a></li>
      <li><a href="{E["whatsapp"]}" rel="noopener">WhatsApp</a></li>
      <li><a href="{E["github"]}" rel="noopener">GitHub</a> · <a href="{E["linkedin"]}" rel="noopener">LinkedIn</a> · <a href="{E["youtube"]}" rel="noopener">YouTube</a></li></ul></div>
  </div>
  <address class="legal">
    <p><strong>{E["razao"]}</strong> · CNPJ {E["cnpj"]}</p>
    <p>{e(t["sede"])}: Uberaba, MG, {e(t["brasil"])} · {e(t["responsavel"])}: {E["fundador"]}</p>
    <p>{e(t["contato"])}: <a href="mailto:{E["email"]}">{E["email"]}</a> · <a href="tel:{E["fone_e164"]}">{E["fone"]}</a></p>
  </address>
  <p class="direitos">© 2026 {E["razao"]}. {e(t["direitos"])} · <a href="{t["url_privacidade"]}">{e(t["privacidade"])}</a></p>
</footer>'''

def pagina(arquivo, lang, titulo, desc, corpo, atual="", url=None, alternates=None, classe="", prio="0.7", indexar=True, og_tipo="website"):
    """Escreve uma página completa. `url` é o caminho canônico (ex.: /produtos/guida/)."""
    t = T[lang]
    url = url or "/" + arquivo.replace("index.html", "")
    canon = BASE + url
    alts = "".join(f'<link rel="alternate" hreflang="{hl}" href="{BASE}{u}">' for hl, u in (alternates or []))
    robots = "" if indexar else '<meta name="robots" content="noindex">'
    doc = f'''<!doctype html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{canon}">{alts}
<meta property="og:site_name" content="Wantuil">
<meta property="og:type" content="{og_tipo}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/assets/img/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{t["og_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1F3347">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
{json_ld(lang)}
<script src="/assets/site.js" defer></script>
</head>
<body class="{classe}">
{cabecalho(lang, atual)}
<main id="conteudo">
{corpo}
</main>
{rodape(lang)}
<div class="progresso" aria-hidden="true">{simbolo("", "var(--marinho)", "var(--coral)")}</div>
</body>
</html>
'''
    destino = os.path.join(RAIZ, arquivo)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, "w", encoding="utf-8").write(doc)
    if indexar and canon not in [g[0] for g in GERADOS]:
        GERADOS.append((canon, prio))

# ------------------------------------------------------------------ blocos reutilizados
def selo(prod, lang):
    est = ESTAGIOS[prod["estagio"]]
    return f'<span class="selo selo-{prod["estagio"]}"><i></i>{e(est[lang])}</span>'

def lista_vistos(itens, cls=""):
    return f'<ul class="vistos {cls}">' + "".join(f"<li>{VISTO}<span>{i}</span></li>" for i in itens) + "</ul>"

def bloco_legal(lang, h="h2"):
    t = T[lang]; E = EMPRESA
    linhas = [(t["l_razao"], E["razao"]), (t["l_marca"], "Wantuil"), ("CNPJ", E["cnpj"]),
              (t["sede"], f'Uberaba, MG, {t["brasil"]}'), (t["responsavel"], f'{E["fundador"]} (Ed Wantuil)'),
              ("E-mail", f'<a href="mailto:{E["email"]}">{E["email"]}</a>'),
              (t["l_fone"], f'<a href="tel:{E["fone_e164"]}">{E["fone"]}</a>'),
              (t["l_atividade"], t["atividade"])]
    return '<dl class="ficha">' + "".join(f"<div><dt>{e(k)}</dt><dd>{v}</dd></div>" for k, v in linhas) + "</dl>"

def cta_final(lang):
    t = T[lang]; E = EMPRESA
    return f'''<section class="fecho" id="{t["id_contato"]}" aria-labelledby="fecho-t">
  {simbolo("fecho-w", "#fff", "var(--coral-claro)")}
  <p class="olho">{e(t["contato"])}</p>
  <h2 id="fecho-t">{t["fecho_titulo"]}</h2>
  <p class="fecho-sub">{e(t["fecho_sub"])}</p>
  <div class="acoes">
    <a class="btn btn-coral btn-g" href="mailto:{E["email"]}">{E["email"]} {SETA}</a>
    <a class="btn btn-vazado btn-g" href="{E["whatsapp"]}" rel="noopener">WhatsApp {E["fone"]}</a>
  </div>
</section>'''

# ------------------------------------------------------------------ página inicial (pt, en, es)
def home(lang):
    t = T[lang]; E = EMPRESA
    tarefas = "".join(
        f'<li style="--i:{i}"><span class="caixa">{VISTO}</span><span class="tarefa">{e(txt)}</span><a class="quem" href="#{slug}">{e(nome)}</a></li>'
        for i, (txt, nome, slug) in enumerate(t["tarefas"]))
    hero = f'''<section class="hero" aria-labelledby="hero-t">
  <div class="hero-fundo" aria-hidden="true">{simbolo("hero-w", "rgba(255,255,255,.07)", "var(--coral)")}</div>
  <div class="hero-texto">
    <p class="olho">{e(t["hero_olho"])}</p>
    <h1 id="hero-t">{t["hero_titulo"]}</h1>
    <p class="hero-sub">{e(t["hero_sub"])}</p>
    <div class="acoes">
      <a class="btn btn-coral btn-g" href="#{t["id_produtos"]}">{e(t["cta_produtos"])} {SETA}</a>
      <a class="btn btn-vazado btn-g" href="{t["url_contato"]}">{e(t["cta_contato"])}</a>
    </div>
  </div>
  <div class="hero-lista" aria-label="{e(t["lista_label"])}">
    <p class="lista-topo"><span>{e(t["lista_titulo"])}</span><span class="lista-cont" aria-hidden="true">4/4</span></p>
    <ol class="tarefas">{tarefas}</ol>
    <p class="lista-fim">{VISTO}<strong>{e(t["slogan"])}</strong></p>
  </div>
  <p class="hero-legal"><strong>{E["razao"]}</strong><span>CNPJ {E["cnpj"]}</span><span>Uberaba, MG, {e(t["brasil"])}</span><span>{e(t["hero_oficial"])}</span></p>
</section>'''

    faixa_itens = "".join(f"<span>{e(x)}</span>{VISTO}" for x in t["faixa"])
    faixa = f'<div class="faixa" aria-hidden="true"><div class="faixa-trilho">{faixa_itens}{faixa_itens}</div></div>'

    cartoes = ""
    for i, p in enumerate(PRODUTOS):
        link = t["url_produto"].format(slug=p["slug"])
        externo = f'<a class="btn btn-vazado" href="{p["site"]}" rel="noopener">{e(p["site"].replace("https://", ""))} {SETA}</a>' if p.get("site") else ""
        cartoes += f'''<article class="produto produto-{p["slug"]}" style="--n:{i}" id="{p["slug"]}">
  <div class="produto-texto">
    <p class="produto-n" aria-hidden="true">0{i+1}</p>
    {selo(p, lang)}
    <h3 style="view-transition-name:titulo-{p["slug"]}">{e(p["nome"])}</h3>
    <p class="produto-linha">{e(p["linha"][lang])}</p>
    <p>{e(p["resumo"][lang])}</p>
    {lista_vistos([e(b) for b in p["pontos"][lang]])}
    <div class="acoes"><a class="btn btn-coral" href="{link}">{e(t["saber_mais"])} {SETA}</a>{externo}</div>
  </div>
  <figure class="produto-tela">{p["mock"]}<figcaption>{e(t["ilustracao"])}</figcaption></figure>
</article>'''
    produtos = f'''<section class="secao produtos" id="{t["id_produtos"]}" aria-labelledby="prod-t">
  <header class="secao-topo"><p class="olho">{e(t["prod_olho"])}</p><h2 id="prod-t">{t["prod_titulo"]}</h2><p>{e(t["prod_sub"])}</p></header>
  <div class="pilha">{cartoes}</div>
</section>'''

    servicos = "".join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t["servicos"])
    passos = "".join(f'<li><span class="passo-n">{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(t["passos"]))
    consultoria = f'''<section class="secao consultoria" id="{t["id_consultoria"]}" aria-labelledby="cons-t">
  <header class="secao-topo"><p class="olho">{e(t["cons_olho"])}</p><h2 id="cons-t">{t["cons_titulo"]}</h2><p>{e(t["cons_sub"])}</p></header>
  <ul class="servicos">{servicos}</ul>
  <ol class="passos">{passos}</ol>
  <p class="mais"><a class="btn btn-marinho" href="{t["url_consultoria"]}">{e(t["cons_cta"])} {SETA}</a></p>
</section>'''

    repos = "".join(f'<li><a href="{EMPRESA["github"]}/{r["nome"]}" rel="noopener"><code>{r["nome"]}</code><span>{e(r["desc"][lang])}</span></a></li>' for r in REPOS)
    artigos = "".join(f'<li><a href="{a["url"]}" rel="noopener"><time datetime="{a["data"]}">{a["data"][:4]}</time><span>{e(a["titulo"])}</span></a></li>' for a in ARTIGOS[:4])
    aberto = f'''<section class="secao aberto" id="{t["id_aberto"]}" aria-labelledby="ab-t">
  <header class="secao-topo"><p class="olho">{e(t["ab_olho"])}</p><h2 id="ab-t">{t["ab_titulo"]}</h2><p>{e(t["ab_sub"])}</p></header>
  <div class="duas">
    <div><h3>{e(t["ab_repos"])}</h3><ul class="repos">{repos}</ul></div>
    <div><h3>{e(t["ab_artigos"])}</h3><ul class="artigos">{artigos}</ul></div>
  </div>
  <p class="mais"><a class="btn btn-marinho" href="{t["url_aberto"]}">{e(t["ab_cta"])} {SETA}</a></p>
</section>'''

    sobre = f'''<section class="secao sobre" id="{t["id_sobre"]}" aria-labelledby="sob-t">
  <header class="secao-topo"><p class="olho">{e(t["sob_olho"])}</p><h2 id="sob-t">{t["sob_titulo"]}</h2></header>
  <div class="duas">
    <div class="sobre-texto">{"".join(f"<p>{x}</p>" for x in t["sob_texto"])}
      <figure class="fundador"><img src="/profile.jpeg" width="96" height="96" alt="{e(t["foto_alt"])}" loading="lazy" decoding="async">
        <figcaption><strong>{E["fundador"]}</strong><span>{e(t["fundador_papel"])}</span></figcaption></figure>
      <p class="mais"><a class="btn btn-marinho" href="{t["url_sobre"]}">{e(t["sob_cta"])} {SETA}</a></p></div>
    <div>{bloco_legal(lang)}</div>
  </div>
</section>'''

    corpo = hero + faixa + produtos + consultoria + aberto + sobre + cta_final(lang)
    alternates = [("pt-BR", "/"), ("en", "/en/"), ("es", "/es/"), ("x-default", "/")]
    arq = {"pt": "index.html", "en": "en/index.html", "es": "es/index.html"}[lang]
    pagina(arq, lang, t["meta_titulo"], t["meta_desc"], corpo, atual="inicio", alternates=alternates, classe="p-home", prio="1.0")
    if lang != "pt":   # endereços antigos (index-en.html / index-es.html) continuam valendo, com a mesma página
        pagina(f"index-{lang}.html", lang, t["meta_titulo"], t["meta_desc"], corpo, atual="inicio", url=f"/{lang}/", alternates=alternates, classe="p-home")

# ------------------------------------------------------------------ páginas internas (pt)
def capa(olho, titulo, sub, extra="", cls=""):
    return f'''<section class="capa {cls}"><div class="capa-fundo" aria-hidden="true">{simbolo("capa-w", "rgba(255,255,255,.07)", "var(--coral)")}</div>
  <p class="olho">{olho}</p><h1>{titulo}</h1><p class="capa-sub">{sub}</p>{extra}</section>'''

def pagina_produtos():
    t = T["pt"]; cartoes = ""
    for i, p in enumerate(PRODUTOS):
        cartoes += f'''<li class="cartao cartao-{p["slug"]}"><a href="/produtos/{p["slug"]}/">
  <p class="produto-n" aria-hidden="true">0{i+1}</p>{selo(p, "pt")}
  <h2 style="view-transition-name:titulo-{p["slug"]}">{e(p["nome"])}</h2><p class="produto-linha">{e(p["linha"]["pt"])}</p><p>{e(p["resumo"]["pt"])}</p>
  <span class="btn btn-coral">Conhecer {e(p["nome"])} {SETA}</span></a></li>'''
    legenda = "".join(f'<li><span class="selo selo-{k}"><i></i>{e(v["pt"])}</span> {e(v["explica"])}</li>' for k, v in ESTAGIOS.items())
    corpo = capa("Produtos", "Quatro produtos, cada um com uma tarefa para tirar da sua frente.",
                 "Todos são desenvolvidos e mantidos pela Wantuil. O estágio de cada um está indicado de forma honesta: só o SalusLabs está em produção hoje.") + f'''
<section class="secao"><ul class="cartoes">{cartoes}</ul>
  <div class="nota"><h2>O que significa cada estágio</h2><ul class="legenda">{legenda}</ul></div></section>''' + cta_final("pt")
    pagina("produtos/index.html", "pt", "Produtos da Wantuil: Guida, Zelvo, SalusLabs e Refaz Aí",
           "Conheça os produtos de software da Wantuil para saúde e serviços: Guida, Zelvo, SalusLabs e Refaz Aí, com o estágio real de cada um.",
           corpo, atual="produtos", prio="0.9")

def pagina_produto(p):
    d = p["detalhe"]
    site = f'<a class="btn btn-vazado btn-g" href="{p["site"]}" rel="noopener">Acessar {e(p["site"].replace("https://", ""))} {SETA}</a>' if p.get("site") else ""
    extra = f'<div class="acoes">{selo(p, "pt")}</div><div class="acoes"><a class="btn btn-coral btn-g" href="/contato/">Falar sobre {e("o " if p["genero"] == "m" else "a ")}{e(p["nome"])} {SETA}</a>{site}</div>'
    faz = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in d["faz"])
    passos = "".join(f'<li><span class="passo-n">{i+1}</span><p>{e(x)}</p></li>' for i, x in enumerate(d["como"]))
    regras = f'<section class="secao regras"><header class="secao-topo"><p class="olho">{e(d["regras_olho"])}</p><h2>{e(d["regras_titulo"])}</h2></header>{lista_vistos([x for x in d["regras"]], "vistos-g")}</section>' if d.get("regras") else ""
    outros = "".join(f'<li><a href="/produtos/{o["slug"]}/"><strong>{e(o["nome"])}</strong><span>{e(o["linha"]["pt"])}</span></a></li>' for o in PRODUTOS if o is not p)
    corpo = f'''<section class="capa capa-produto capa-{p["slug"]}"><div class="capa-fundo" aria-hidden="true">{simbolo("capa-w", "rgba(255,255,255,.07)", "var(--coral)")}</div>
  <p class="olho"><a href="/produtos/">Produtos</a> / {e(p["nome"])}</p>
  <h1 style="view-transition-name:titulo-{p["slug"]}">{e(p["nome"])}</h1><p class="capa-sub">{e(p["linha"]["pt"])}</p>{extra}</section>
<section class="secao problema"><div class="duas">
  <div><p class="olho">O problema</p><h2>{e(d["problema_titulo"])}</h2>{"".join(f"<p>{x}</p>" for x in d["problema"])}</div>
  <figure class="produto-tela produto-{p["slug"]}" aria-hidden="true">{p["mock"]}<figcaption>Ilustração da interface, com dados fictícios</figcaption></figure></div></section>
<section class="secao"><header class="secao-topo"><p class="olho">O que faz</p><h2>{e(d["faz_titulo"])}</h2></header><ul class="servicos">{faz}</ul></section>
<section class="secao como"><header class="secao-topo"><p class="olho">Como funciona</p><h2>{e(d["como_titulo"])}</h2></header><ol class="passos passos-linha">{passos}</ol></section>
{regras}
<section class="secao estagio"><div class="nota nota-{p["estagio"]}"><h2 class="olho">Estágio atual</h2><p>{selo(p, "pt")}</p>{"".join(f"<p>{x}</p>" for x in d["estagio"])}
  <p class="pequeno">Produto desenvolvido e mantido por {EMPRESA["razao"]}, CNPJ {EMPRESA["cnpj"]}.</p></div></section>
<section class="secao"><header class="secao-topo"><p class="olho">Outros produtos</p><h2>Veja também</h2></header><ul class="outros">{outros}</ul></section>''' + cta_final("pt")
    pagina(f'produtos/{p["slug"]}/index.html', "pt", f'{p["nome"]}: {p["linha"]["pt"].rstrip(".")} | Wantuil', p["resumo"]["pt"], corpo, atual="produtos", prio="0.8")

def pagina_consultoria():
    c = CONSULTORIA
    serv = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in c["servicos"])
    casos = "".join(f'<li><p class="caso-setor">{e(s)}</p><h3>{e(a)}</h3><p>{e(b)}</p></li>' for s, a, b in c["casos"])
    passos = "".join(f'<li><span class="passo-n">{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(T["pt"]["passos"]))
    corpo = capa("Consultoria", "Tecnologia sob medida para quem tem um negócio para tocar.",
                 "Além dos produtos próprios, a Wantuil desenvolve sistemas, automações e integrações para pequenas e médias empresas, principalmente de saúde e serviços.",
                 f'<div class="acoes"><a class="btn btn-coral btn-g" href="/contato/">Conversar sobre um projeto {SETA}</a></div>') + f'''
<section class="secao"><header class="secao-topo"><p class="olho">O que fazemos</p><h2>Do diagnóstico ao sistema funcionando.</h2></header><ul class="servicos servicos-3">{serv}</ul></section>
<section class="secao"><header class="secao-topo"><p class="olho">Como trabalhamos</p><h2>Quatro passos, combinados antes de começar.</h2></header><ol class="passos">{passos}</ol></section>
<section class="secao casos-s"><header class="secao-topo"><p class="olho">Exemplos de trabalho</p><h2>O tipo de problema que a gente resolve.</h2>
  <p>Os clientes não são identificados: boa parte dos projetos envolve dados de saúde e contratos de confidencialidade.</p></header><ul class="casos">{casos}</ul></section>
<section class="secao"><div class="nota"><p class="olho">Para quem é</p><h2>Pequenas e médias empresas, com foco em saúde e serviços.</h2>
  {lista_vistos(c["para_quem"], "vistos-g")}</div></section>''' + cta_final("pt")
    pagina("consultoria/index.html", "pt", "Consultoria em tecnologia: sistemas, automações e integrações | Wantuil",
           "A Wantuil desenvolve sistemas web, apps, automações e integrações sob medida para pequenas e médias empresas, com foco em saúde e serviços.",
           corpo, atual="consultoria", prio="0.8")

def pagina_aberto():
    repos = "".join(f'<li><a href="{EMPRESA["github"]}/{r["nome"]}" rel="noopener"><code>{r["nome"]}</code><span>{e(r["desc"]["pt"])}</span><em>{e(r["ling"])}</em></a></li>' for r in REPOS)
    artigos = "".join(f'<li><a href="{a["url"]}" rel="noopener"><time datetime="{a["data"]}">{a["data_pt"]}</time><span>{e(a["titulo"])}</span></a></li>' for a in ARTIGOS)
    corpo = capa("Código aberto e conteúdo", "O que a gente aprende, a gente publica.",
                 "Exemplos de código, artigos e vídeos sobre desenvolvimento de software, testes, performance e operação, publicados pelo fundador da Wantuil.") + f'''
<section class="secao"><header class="secao-topo"><p class="olho">Código aberto</p><h2>Repositórios públicos</h2>
  <p>Publicados em <a href="{EMPRESA["github"]}" rel="noopener">github.com/ed-wantuil</a>.</p></header><ul class="repos repos-g">{repos}</ul></section>
<section class="secao"><header class="secao-topo"><p class="olho">Artigos</p><h2>Textos publicados</h2>
  <p>Publicados em <a href="{EMPRESA["devto"]}" rel="noopener">dev.to/ed-wantuil</a>. Os textos do blog deste site estão em <a href="/blog/">wantuil.com/blog</a>.</p></header><ul class="artigos artigos-g">{artigos}</ul></section>
<section class="secao"><div class="nota"><p class="olho">Vídeos</p><h2>Canal no YouTube</h2><p>Conteúdo em vídeo sobre tecnologia e carreira.</p>
  <p class="mais"><a class="btn btn-marinho" href="{EMPRESA["youtube"]}" rel="noopener">youtube.com/@ed-wantuil {SETA}</a></p></div></section>''' + cta_final("pt")
    pagina("codigo-aberto/index.html", "pt", "Código aberto e conteúdo | Wantuil",
           "Repositórios públicos, artigos e vídeos da Wantuil sobre desenvolvimento de software, testes, performance e operação.",
           corpo, atual="aberto", prio="0.6")

def pagina_sobre():
    t = T["pt"]; E = EMPRESA
    corpo = capa("Sobre", "Uma empresa de software de Uberaba, Minas Gerais.",
                 "A Wantuil desenvolve soluções de tecnologia para pequenas e médias empresas, com foco em saúde e serviços, e presta consultoria em tecnologia.") + f'''
<section class="secao"><div class="duas">
  <div class="sobre-texto"><p class="olho">A empresa</p><h2>O que a Wantuil faz</h2>{"".join(f"<p>{x}</p>" for x in SOBRE["empresa"])}</div>
  <div><p class="olho">Identificação</p><h2>Dados da empresa</h2>{bloco_legal("pt")}</div></div></section>
<section class="secao fundador-s"><div class="duas">
  <figure class="fundador fundador-g"><img src="/profile.jpeg" width="280" height="280" alt="{e(t["foto_alt"])}" loading="lazy" decoding="async"></figure>
  <div class="sobre-texto"><p class="olho">Fundador e responsável</p><h2>{E["fundador"]}</h2>{"".join(f"<p>{x}</p>" for x in SOBRE["fundador"])}
    <ul class="links"><li><a href="{E["linkedin"]}" rel="noopener">LinkedIn</a></li><li><a href="{E["github"]}" rel="noopener">GitHub</a></li><li><a href="{E["devto"]}" rel="noopener">dev.to</a></li><li><a href="{E["youtube"]}" rel="noopener">YouTube</a></li></ul></div></div></section>
<section class="secao"><header class="secao-topo"><p class="olho">Como a gente trabalha</p><h2>Compromissos</h2></header>{lista_vistos(SOBRE["compromissos"], "vistos-g")}</section>''' + cta_final("pt")
    pagina("sobre/index.html", "pt", "Sobre a Wantuil: empresa de software em Uberaba, MG",
           f'{E["razao"]}, CNPJ {E["cnpj"]}: empresa de software de Uberaba, MG, fundada por Ed Wantuil. Sistemas, apps, automações e consultoria.',
           corpo, atual="sobre", prio="0.8")

def pagina_contato():
    E = EMPRESA
    corpo = capa("Contato", "Fale com a Wantuil.", "Para conhecer um produto, pedir uma proposta ou tirar uma dúvida, use um dos canais abaixo. A resposta vem de uma pessoa.") + f'''
<section class="secao"><ul class="canais">
  <li><p class="olho">E-mail</p><a class="canal" href="mailto:{E["email"]}">{E["email"]}</a><p>Canal principal para propostas, suporte e assuntos comerciais.</p></li>
  <li><p class="olho">Telefone e WhatsApp</p><a class="canal" href="{E["whatsapp"]}" rel="noopener">{E["fone"]}</a><p>Atendimento em dias úteis, em horário comercial (horário de Brasília).</p></li>
  <li><p class="olho">Onde estamos</p><p class="canal">Uberaba, MG, Brasil</p><p>Atendemos clientes em todo o Brasil, de forma remota.</p></li></ul></section>
<section class="secao"><div class="duas"><div><p class="olho">Identificação</p><h2>Dados da empresa</h2><p>Este é o site oficial da {E["razao"]}.</p></div><div>{bloco_legal("pt")}</div></div></section>'''
    pagina("contato/index.html", "pt", "Contato | Wantuil", f'Fale com a Wantuil: {E["email"]} e {E["fone"]}. {E["razao"]}, CNPJ {E["cnpj"]}, Uberaba, MG.',
           corpo, atual="contato", prio="0.8")

def pagina_privacidade():
    E = EMPRESA
    secoes = "".join((lambda L: f"<h2{L}>{e(a)}</h2>" + "".join(f"<p{L}>{x}</p>" for x in b))(' lang="en"' if a == "English summary" else "") for a, b in PRIVACIDADE)
    corpo = capa("Privacidade", "Política de privacidade", "Válida para o site wantuil.com. Última atualização: dezembro de 2026.") + f'''
<section class="secao"><div class="prosa">{secoes}
  <h2>Quem responde</h2><p>{E["razao"]}, CNPJ {E["cnpj"]}, Uberaba, MG, Brasil. Contato: <a href="mailto:{E["email"]}">{E["email"]}</a>.</p></div></section>'''
    pagina("privacidade/index.html", "pt", "Política de privacidade | Wantuil", "Como o site wantuil.com trata dados pessoais: não usa cookies de rastreamento nem formulários, e além dos registros técnicos da hospedagem, só trata os dados que você envia por e-mail ou WhatsApp.",
           corpo, prio="0.3")

# ------------------------------------------------------------------ blog (mantém os endereços que já existiam)
def md_para_html(md):
    """Conversor mínimo de Markdown: títulos, listas, negrito, itálico, links, código e parágrafos."""
    def inline(s):
        s = e(s, quote=False)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
        return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    out, par, lista, titulo = [], [], None, None
    def fecha():
        nonlocal par, lista
        if par: out.append("<p>" + "<br>".join(par) + "</p>"); par = []
        if lista: out.append(f"</{lista}>"); lista = None
    for linha in md.splitlines():
        l = linha.rstrip()
        m = re.match(r"^(#{1,4})\s+(.*)", l)
        if m:
            fecha(); n = len(m.group(1))
            if n == 1 and titulo is None: titulo = m.group(2); continue
            out.append(f"<h{max(n,2)}>{inline(m.group(2))}</h{max(n,2)}>"); continue
        m = re.match(r"^\s*([*\-]|\d+\.)\s+(.*)", l)
        if m:
            tipo = "ol" if m.group(1)[0].isdigit() else "ul"
            if par: out.append("<p>" + "<br>".join(par) + "</p>"); par = []
            if lista != tipo:
                if lista: out.append(f"</{lista}>")
                out.append(f"<{tipo}>"); lista = tipo
            out.append(f"<li>{inline(m.group(2))}</li>"); continue
        if not l.strip(): fecha(); continue
        if lista: out.append(f"</{lista}>"); lista = None
        par.append(inline(l.strip()))
    fecha()
    return titulo, "\n".join(out)

def blog():
    posts = []
    pasta = os.path.join(RAIZ, "blog", "posts")
    for nome in sorted(os.listdir(pasta)):
        if not nome.endswith(".md"): continue
        slug = nome[:-3]; lang = slug.rsplit("-", 1)[-1]; lang = lang if lang in T else "pt"
        titulo, corpo_md = md_para_html(open(os.path.join(pasta, nome), encoding="utf-8").read())
        base = slug.rsplit("-", 1)[0]
        irmaos = "".join(f'<li><a href="/blog/posts/{base}-{l}.html" hreflang="{T[l]["html_lang"]}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a></li>'
                         for l in ("pt", "en", "es") if os.path.exists(os.path.join(pasta, f"{base}-{l}.md")))
        t = T[lang]
        corpo = f'''<article class="post"><p class="olho"><a href="{t["url_blog"]}">Blog</a></p><h1>{e(titulo or slug)}</h1>
  <ul class="langs post-langs" aria-label="{e(t["idioma"])}">{irmaos}</ul><div class="prosa">{corpo_md}</div>
  <p class="mais"><a class="btn btn-marinho" href="{t["url_blog"]}">{e(t["voltar_blog"])}</a></p></article>'''
        pagina(f"blog/posts/{slug}.html", lang, f"{titulo or slug} | Blog Wantuil", f"{titulo or slug}. Texto do blog da Wantuil.", corpo, classe="p-post", og_tipo="article", prio="0.5")
        posts.append((slug, lang, titulo or slug))
    itens = "".join(f'<li><a href="/blog/posts/{s}.html" lang="{T[l]["html_lang"]}"><time>{l.upper()}</time><span>{e(tt)}</span></a></li>' for s, l, tt in posts)
    externos = "".join(f'<li><a href="{a["url"]}" rel="noopener"><time datetime="{a["data"]}">{a["data_pt"]}</time><span>{e(a["titulo"])}</span></a></li>' for a in ARTIGOS)
    corpo = capa("Blog", "Textos sobre tecnologia e carreira.", "Publicações do Ed Wantuil, fundador da Wantuil, em português, inglês e espanhol.") + f'''
<section class="secao"><header class="secao-topo"><p class="olho">Neste site</p><h2>Posts</h2></header><ul class="artigos artigos-g">{itens}</ul></section>
<section class="secao"><header class="secao-topo"><p class="olho">Em outros lugares</p><h2>Artigos no dev.to</h2></header><ul class="artigos artigos-g">{externos}</ul></section>'''
    pagina("blog/index.html", "pt", "Blog | Wantuil", "Blog da Wantuil: textos do Ed Wantuil sobre tecnologia, desenvolvimento de software e carreira.", corpo, prio="0.6")
    # post.html?slug=... era o leitor antigo (dependia de JavaScript): agora só leva para a página estática do post
    lista = "".join(f'<li><a href="/blog/posts/{s}.html">{e(tt)} ({l.upper()})</a></li>' for s, l, tt in posts)
    corpo = capa("Blog", "Abrindo o post…", "Os posts agora têm endereço próprio. Se você não for redirecionado, escolha abaixo.") + f'''
<section class="secao"><ul class="artigos artigos-g">{lista}</ul>
<script>(function(){{var q=new URLSearchParams(location.search),s=q.get("slug"),l=q.get("lang");if(s&&/^[a-z0-9-]+$/.test(s)){{if(!/-(pt|en|es)$/.test(s))s+="-"+(/^(en|es)$/.test(l)?l:"pt");location.replace("/blog/posts/"+s+".html");}}}})();</script></section>'''
    pagina("post.html", "pt", "Blog | Wantuil", "Leitor de posts do blog da Wantuil.", corpo, url="/blog/", indexar=False)

def extras():
    corpo = capa("Erro 404", "Essa página não existe.", "O endereço pode ter mudado. Estes caminhos funcionam:",
                 '<div class="acoes"><a class="btn btn-coral btn-g" href="/">Página inicial</a><a class="btn btn-vazado btn-g" href="/produtos/">Produtos</a><a class="btn btn-vazado btn-g" href="/contato/">Contato</a></div>')
    pagina("404.html", "pt", "Página não encontrada | Wantuil", "Página não encontrada no site da Wantuil.", corpo, url="/404", indexar=False)
    urls = "".join(f"<url><loc>{u}</loc><priority>{p}</priority></url>\n" for u, p in GERADOS)
    open(os.path.join(RAIZ, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    open(os.path.join(RAIZ, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {BASE}/sitemap.xml\n")
    manifest = {"name": "Wantuil", "short_name": "Wantuil", "start_url": "/", "display": "browser", "background_color": "#F6F2EC", "theme_color": "#1F3347",
                "icons": [{"src": "/assets/img/icone-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/icone-512.png", "sizes": "512x512", "type": "image/png"}]}
    open(os.path.join(RAIZ, "site.webmanifest"), "w").write(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")
    open(os.path.join(RAIZ, "_headers"), "w").write("/assets/*\n  Cache-Control: public, max-age=604800\n\n/tools/*\n  X-Robots-Tag: noindex\n\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")

if __name__ == "__main__":
    for lang in ("pt", "en", "es"): home(lang)
    pagina_produtos()
    for p in PRODUTOS: pagina_produto(p)
    pagina_consultoria(); pagina_aberto(); pagina_sobre(); pagina_contato(); pagina_privacidade(); blog(); extras()
    print(f"{len(GERADOS)} páginas no sitemap. Site gerado em {RAIZ}")
