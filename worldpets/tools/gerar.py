"""Gera todas as páginas do World Pets, em português (Portugal) e em inglês.

Uso, a partir da pasta worldpets/:

    python3 tools/gerar.py

- Português: na raiz (index.html, guias/, sobre.html, transparencia.html, privacidade.html)
- Inglês: em en/ (en/index.html, en/guides/, en/about.html, ...)

O conteúdo está em tools/conteudo_pt.py e tools/conteudo_en.py. Para criar um guia
novo, acrescente-o às duas listas, na mesma posição, e corra este script.
Os links da Amazon.es usam data-amazon; o tag de afiliado é posto por
assets/js/afiliados.js.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conteudo_en  # noqa: E402
import conteudo_pt  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent

# Páginas institucionais: chave comum -> ficheiro em cada língua
INST = {
    "pt": {"transparencia": "transparencia.html", "sobre": "sobre.html", "privacidade": "privacidade.html"},
    "en": {"transparencia": "en/affiliate-disclosure.html", "sobre": "en/about.html", "privacidade": "en/privacy.html"},
}
INST_SLUG_TO_KEY = {
    "pt": {"transparencia": "transparencia", "sobre": "sobre", "privacidade": "privacidade"},
    "en": {"affiliate-disclosure": "transparencia", "about": "sobre", "privacy": "privacidade"},
}

T = {
    "pt": {
        "lang": "pt-PT", "home": "index.html", "guides_dir": "guias",
        "skip": "Saltar para o conteúdo", "home_label": "World Pets, página inicial", "nav_label": "Principal",
        "nav": ["Guias", "Como escolhemos", "Links de afiliado", "Sobre"],
        "switch": "EN", "switch_label": "English version", "switch_lang": "en",
        "close": "Até ao próximo guia.", "team": "A equipa World Pets, Portugal",
        "footer": ["Guias", "Sobre", "Links de afiliado", "Privacidade"],
        "legal": "Enquanto Afiliado da Amazon, o World Pets obtém rendimentos com as compras elegíveis. En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables.",
        "credits": "Fotografias",
        "for": "Para", "type": "Tipo", "how": "Como fizemos este guia", "updated": "Atualizado",
        "date": "28 de novembro de 2026",
        "disc_label": "Aviso de links de afiliado", "disc_title": "Links de afiliado",
        "disc_text": "Este guia tem links para a Amazon.es. Se comprar através deles, o World Pets pode receber uma comissão, sem custo extra para si. Preços e entrega para Portugal mudam com frequência: confirme sempre na página do produto.",
        "disc_link": "Como funcionam os links de afiliado",
        "toc": "Neste guia", "more": "Outros guias",
        "desc_home": "Guias práticos e comparações para quem vive com cães e gatos em Portugal. Este site usa links de afiliado da Amazon.es.",
        "title_home": "World Pets | Cuidados e escolhas inteligentes para cães e gatos em Portugal",
    },
    "en": {
        "lang": "en", "home": "en/index.html", "guides_dir": "en/guides",
        "skip": "Skip to content", "home_label": "World Pets, home", "nav_label": "Main",
        "nav": ["Guides", "How we choose", "Affiliate links", "About"],
        "switch": "PT", "switch_label": "Versão em português", "switch_lang": "pt-PT",
        "close": "Until the next guide.", "team": "The World Pets team, Portugal",
        "footer": ["Guides", "About", "Affiliate links", "Privacy"],
        "legal": "As an Amazon Associate, World Pets earns from qualifying purchases. En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables.",
        "credits": "Photographs",
        "for": "For", "type": "Type", "how": "How we made this guide", "updated": "Updated",
        "date": "28 November 2026",
        "disc_label": "Affiliate link notice", "disc_title": "Affiliate links",
        "disc_text": "This guide links to Amazon.es. If you buy through these links, World Pets may earn a commission at no extra cost to you. Prices and delivery to Portugal change often: always check on the product page.",
        "disc_link": "How affiliate links work",
        "toc": "In this guide", "more": "More guides",
        "desc_home": "Practical guides and comparisons for people living with dogs and cats in Portugal. This site uses Amazon.es affiliate links.",
        "title_home": "World Pets | Smart care and choices for dogs and cats in Portugal",
    },
}

CREDITOS = [
    ("https://commons.wikimedia.org/wiki/File:Cat_and_Dog_Cuddling.jpg", "SeanT313", "CC BY-SA 4.0"),
    ("https://commons.wikimedia.org/wiki/File:Fawn_and_white_Welsh_Corgi_puppy_standing_on_rear_legs_and_sticking_out_the_tongue.jpg", "Huoadg5888", "CC0"),
    ("https://commons.wikimedia.org/wiki/File:Cat_November_2010-1a.jpg", "Alvesgaspar", "CC BY-SA 3.0"),
    ("https://commons.wikimedia.org/wiki/File:D%C3%BClmen,_Hausd%C3%BClmen,_Golden_Retriever_--_2022_--_5945.jpg", "Dietmar Rabich", "CC BY-SA 4.0"),
]


def rel(origem, destino):
    """Caminho relativo de um ficheiro do site para outro (ambos relativos à raiz)."""
    return os.path.relpath(destino, os.path.dirname(origem) or ".").replace(os.sep, "/")


def guias(lang):
    return conteudo_pt.GUIAS if lang == "pt" else conteudo_en.GUIDES


def caminho_guia(lang, i):
    return f'{T[lang]["guides_dir"]}/{guias(lang)[i]["slug"]}.html'


def nav(lang, pagina, outra, atual=""):
    t = T[lang]
    home = T[lang]["home"]
    hrefs = [rel(pagina, home) + "#guias", rel(pagina, home) + "#como-escolhemos",
             rel(pagina, INST[lang]["transparencia"]), rel(pagina, INST[lang]["sobre"])]
    chaves = ["guias", "como", "transparencia", "sobre"]
    itens = "\n".join(
        f'          <li><a href="{h}"{" aria-current=\"page\"" if c == atual else ""}>{n}</a></li>'
        for h, n, c in zip(hrefs, t["nav"], chaves)
    )
    logo = rel(pagina, "assets/img/logo-corgi-256.jpg")
    return f"""  <a class="skip" href="#conteudo">{t["skip"]}</a>

  <header class="nav">
    <div class="container nav__row">
      <a class="wordmark" href="{rel(pagina, home)}" aria-label="{t["home_label"]}">
        <span class="wordmark__pic"><img src="{logo}" width="256" height="256" alt=""></span>
        <b>World</b><span>Pets</span>
      </a>
      <nav class="nav__right" aria-label="{t["nav_label"]}">
        <ul class="nav__links">
{itens}
        </ul>
        <a class="lang" href="{rel(pagina, outra)}" hreflang="{t["switch_lang"]}" lang="{t["switch_lang"]}" aria-label="{t["switch_label"]}">{t["switch"]}</a>
      </nav>
    </div>
  </header>"""


def rodape(lang, pagina, com_creditos=False):
    t = T[lang]
    hrefs = [rel(pagina, t["home"]) + "#guias", rel(pagina, INST[lang]["sobre"]),
             rel(pagina, INST[lang]["transparencia"]), rel(pagina, INST[lang]["privacidade"])]
    links = "\n".join(f'        <li><a href="{h}">{n}</a></li>' for h, n in zip(hrefs, t["footer"]))
    creditos = ""
    if com_creditos:
        lista = ", ".join(f'<a href="{u}">{a}</a> ({l})' for u, a, l in CREDITOS)
        creditos = f'\n        <p data-credits>{t["credits"]}: {lista}, Wikimedia Commons.</p>'
    return f"""  <footer class="footer">
    <div class="container cols">
      <div class="footer__close">
        <p>{t["close"]}</p>
        <p>{t["team"]}</p>
      </div>
      <ul class="footer__links">
{links}
      </ul>
      <div class="footer__legal">
        <p>{t["legal"]}</p>{creditos}
      </div>
    </div>
  </footer>
  <script src="{rel(pagina, "assets/js/afiliados.js")}" defer></script>"""


def documento(lang, pagina, outra, titulo, descricao, corpo, atual="", tom="tone-info", com_creditos=False, extra=""):
    t = T[lang]
    outra_lang = "en" if lang == "pt" else "pt-PT"
    return f"""<!doctype html>
<html lang="{t["lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titulo}</title>
  <meta name="description" content="{descricao}">
  <meta name="theme-color" content="#f6d34a">
  <link rel="alternate" hreflang="{t["lang"]}" href="{rel(pagina, pagina)}">
  <link rel="alternate" hreflang="{outra_lang}" href="{rel(pagina, outra)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Radio+Canada+Big:wght@400;700&family=Radio+Canada:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{rel(pagina, "assets/css/site.css")}">
  <link rel="icon" href="{rel(pagina, "assets/img/logo-corgi-256.jpg")}" type="image/jpeg">
</head>
<body class="{tom}">
{nav(lang, pagina, outra, atual)}

  <main id="conteudo">
{corpo}
  </main>

{rodape(lang, pagina, com_creditos)}{extra}
</body>
</html>
"""


# ---------------------------------------------------------------- home

HOME = {
    "pt": {
        "h1": "Escolhas inteligentes para cães e gatos",
        "lead": "Guias práticos para quem vive com animais num apartamento em Portugal.",
        "cta": "Ler os guias", "cta2": "Como ganhamos dinheiro",
        "hero_alt": "Um cão preto e um gato de pelo comprido deitados juntos numa cama de animais",
        "hero_slot": "Os vossos cão e gato, juntos, em casa",
        "hello": "Olá, somos o World Pets.",
        "letter": ["Escrevemos para quem vive com cães e gatos em Portugal, muitas vezes num apartamento pequeno.",
                   "Somos afiliados da Amazon.es e dizemos sempre se testámos o produto ou se o guia é pesquisa."],
        "sign": "A equipa World Pets, novembro de 2026",
        "cat_alt": "Gato malhado sentado num muro", "dog_alt": "Cabeça de um golden retriever de perfil",
        "how": "Como escolhemos",
        "how_cards": [("Características antes de marcas", "Medidas, materiais e limpeza decidem se serve na sua casa."),
                      ("Pesquisa ou teste, sempre indicado", "Cada guia diz, logo no topo, se houve teste em casa."),
                      ("Pensado para apartamentos", "Pouco espaço e máquinas de lavar pequenas contam sempre."),
                      ("Euros e entrega em Portugal", "Confirme na Amazon.es o preço do dia e a entrega na sua morada.")],
        "guides": "Os guias", "guides_lead": "Dúvidas de quem vive com animais e o que comparar antes de comprar.",
        "minutes": ["6 min", "6 min", "5 min", "5 min"],
        "next": "Novos guias todas as semanas, sobre higiene, descanso, brincadeira e transporte.",
        "note_title": "Links de afiliado",
        "note": "Se comprar pela Amazon através dos nossos links, recebemos uma comissão, sem custo extra para si.",
        "note_link": "Saber mais",
    },
    "en": {
        "h1": "Smart choices for dogs and cats",
        "lead": "Practical guides for people living with pets in a flat in Portugal.",
        "cta": "Read the guides", "cta2": "How we make money",
        "hero_alt": "A black dog and a long-haired cat lying together on a pet bed",
        "hero_slot": "Your own dog and cat, together, at home",
        "hello": "Hello, we are World Pets.",
        "letter": ["We write for people living with dogs and cats in Portugal, often in a small flat.",
                   "We are Amazon.es affiliates, and we always say whether we tested a product or whether a guide is research."],
        "sign": "The World Pets team, November 2026",
        "cat_alt": "Tabby cat sitting on a wall", "dog_alt": "A golden retriever's head in profile",
        "how": "How we choose",
        "how_cards": [("Features before brands", "Sizes, materials and cleaning decide whether it suits your home."),
                      ("Research or test, always stated", "Every guide says at the top whether we tested at home."),
                      ("Made for flats", "Little space and small washing machines always count."),
                      ("Euros and delivery in Portugal", "Check the price of the day and delivery to your address on Amazon.es.")],
        "guides": "The guides", "guides_lead": "Questions from people living with pets, and what to compare before buying.",
        "minutes": ["6 min", "6 min", "5 min", "5 min"],
        "next": "New guides every week, on hygiene, rest, play and travel.",
        "note_title": "Affiliate links",
        "note": "If you buy on Amazon through our links, we earn a commission at no extra cost to you.",
        "note_link": "Learn more",
    },
}
TONS = ["tile--coral", "tile--mint", "tile--sky", "tile--sun"]
SLOTS = """
  <script>window.hallmarkSlots = (m) => { for (const [k, v] of Object.entries(m)) { const s = document.querySelector(`[data-slot="${k}"]`); if (!s) continue; const im = new Image(); im.src = typeof v === 'string' ? v : v.src; im.alt = (typeof v === 'object' && v.alt) || s.dataset.alt || ''; s.querySelectorAll(':scope > img').forEach((o) => o.remove()); s.prepend(im); } };
document.querySelectorAll('[data-slot] img').forEach((i) => { if (i.complete && !i.naturalWidth) i.remove(); else i.addEventListener('error', () => i.remove(), { once: true }); });</script>"""


def home(lang):
    h, t = HOME[lang], T[lang]
    pagina = t["home"]
    outra = T["en" if lang == "pt" else "pt"]["home"]
    img = lambda f: rel(pagina, f"assets/img/{f}")  # noqa: E731
    cards = "\n".join(
        f'          <li class="tile {tom}">\n            <h3>{a}</h3>\n            <p>{b}</p>\n          </li>'
        for (a, b), tom in zip(h["how_cards"], ["tile--sun", "tile--coral", "tile--mint", "tile--sky"])
    )
    lista = []
    for i, g in enumerate(guias(lang)):
        lista.append(f"""          <li class="guide-card {TONS[i % 4]}">
            <h3><a href="{rel(pagina, caminho_guia(lang, i))}">{g["titulo"]}</a></h3>
            <p class="guide-card__meta"><span class="chip">{g["para"]}</span> {g["tipo"]}, {h["minutes"][i] if i < len(h["minutes"]) else "5 min"}</p>
          </li>""")
    lista = "\n".join(lista)
    letter = "\n".join(f"          <p>{p}</p>" for p in h["letter"])
    corpo = f"""    <section class="hero hero--sun" aria-labelledby="titulo">
      <div class="container cols">
        <div class="hero__text">
          <h1 id="titulo">{h["h1"]}</h1>
          <p class="lead">{h["lead"]}</p>
          <div class="actions">
            <a class="btn" href="#guias">{h["cta"]}</a>
            <a class="link" href="{rel(pagina, INST[lang]["transparencia"])}">{h["cta2"]}</a>
          </div>
        </div>
        <figure class="hero__pic" data-slot="hero" data-alt="{h["hero_slot"]}">
          <img src="{img("caoegato-1280.jpg")}" width="1280" height="960" alt="{h["hero_alt"]}" fetchpriority="high" decoding="async">
        </figure>
      </div>
    </section>

    <section class="section" aria-labelledby="ola">
      <div class="container cols">
        <div class="letter__body">
          <h2 id="ola" class="letter__hello">{h["hello"]}</h2>
{letter}
          <p class="letter__sign">{h["sign"]}</p>
        </div>
        <div class="letter__pics">
          <figure class="pic pic--mint" data-slot="foto-1" data-alt="{h["cat_alt"]}">
            <img src="{img("cat-november-2010-1a-1280.jpg")}" width="1280" height="1709" alt="{h["cat_alt"]}" loading="lazy" decoding="async">
          </figure>
          <figure class="pic pic--coral" data-slot="foto-2" data-alt="{h["dog_alt"]}">
            <img src="{img("golden-1280.jpg")}" width="1280" height="960" alt="{h["dog_alt"]}" loading="lazy" decoding="async">
          </figure>
        </div>
      </div>
    </section>

    <section id="como-escolhemos" class="section field" aria-labelledby="como">
      <div class="container cols">
        <div class="how__head">
          <h2 id="como">{h["how"]}</h2>
        </div>
        <ol class="how__cards">
{cards}
        </ol>
      </div>
    </section>

    <section id="guias" class="section" aria-labelledby="guias-titulo">
      <div class="container cols">
        <div class="guides__head">
          <h2 id="guias-titulo">{h["guides"]}</h2>
          <p class="lead">{h["guides_lead"]}</p>
        </div>
        <ul class="guide-cards">
{lista}
        </ul>
        <p class="index__next">{h["next"]}</p>
        <aside class="aff-note" aria-label="{h["note_title"]}">
          <p><strong>{h["note_title"]}.</strong> {h["note"]} <a class="link" href="{rel(pagina, INST[lang]["transparencia"])}">{h["note_link"]}</a></p>
        </aside>
      </div>
    </section>"""
    return documento(lang, pagina, outra, t["title_home"], t["desc_home"], corpo, "", "tone-home", True, SLOTS)


# ---------------------------------------------------------------- guias

def guia(lang, i):
    t = T[lang]
    g = guias(lang)[i]
    pagina = caminho_guia(lang, i)
    outra = caminho_guia("en" if lang == "pt" else "pt", i)
    toc = "\n".join(f'          <li><a href="#{s[0]}">{s[1]}</a></li>' for s in g["seccoes"])
    prosa = "\n".join(f'        <h2 id="{s[0]}">{s[1]}</h2>\n{s[2]}' for s in g["seccoes"])
    outros = "\n".join(
        f'          <li><a href="{rel(pagina, caminho_guia(lang, j))}">{o["titulo"]}</a></li>'
        for j, o in enumerate(guias(lang)) if j != i
    )
    corpo = f"""    <header class="doc__head">
      <div class="container cols">
        <div class="doc__title">
          <h1>{g["titulo"]}</h1>
          <p class="lead">{g["lead"]}</p>
        </div>
        <dl class="doc__meta">
          <div><dt>{t["for"]}</dt><dd>{g["para"]}</dd></div>
          <div><dt>{t["type"]}</dt><dd>{g["tipo"]}</dd></div>
          <div><dt>{t["how"]}</dt><dd>{g["metodo"]}</dd></div>
          <div><dt>{t["updated"]}</dt><dd><time datetime="2026-11-28">{t["date"]}</time></dd></div>
        </dl>
      </div>
    </header>

    <aside class="disclosure" aria-label="{t["disc_label"]}">
      <div class="container disclosure__row">
        <strong>{t["disc_title"]}</strong>
        <p>{t["disc_text"]} <a class="link" href="{rel(pagina, INST[lang]["transparencia"])}">{t["disc_link"]}</a></p>
      </div>
    </aside>

    <article class="doc__body">
      <div class="container cols">
        <nav class="toc" aria-label="{t["toc"]}">
          <p>{t["toc"]}</p>
          <ol>
{toc}
          </ol>
        </nav>
        <div class="prose">
{g["intro"]}
{prosa}
        </div>
      </div>
    </article>

    <section class="more" aria-labelledby="mais">
      <div class="container cols">
        <h2 id="mais">{t["more"]}</h2>
        <ul>
{outros}
        </ul>
      </div>
    </section>"""
    tom = "tone-caes" if g["para"] in ("Cães", "Dogs") else "tone-gatos"
    return documento(lang, pagina, outra, f'{g["titulo"]} | World Pets', g["descricao"], corpo, "guias", tom)


# ---------------------------------------------------------------- institucionais

def institucional(lang, entrada):
    t = T[lang]
    slug, titulo, descricao, lead, prosa, atual = entrada
    chave = INST_SLUG_TO_KEY[lang][slug]
    pagina = INST[lang][chave]
    outra = INST["en" if lang == "pt" else "pt"][chave]
    if lang == "en":
        prosa = prosa.replace('href="transparencia.html"', 'href="affiliate-disclosure.html"')
    corpo = f"""    <header class="doc__head">
      <div class="container cols">
        <div class="doc__title">
          <h1>{titulo}</h1>
          <p class="lead">{lead}</p>
        </div>
        <dl class="doc__meta">
          <div><dt>{t["updated"]}</dt><dd><time datetime="2026-11-28">{t["date"]}</time></dd></div>
        </dl>
      </div>
    </header>

    <article class="doc__body">
      <div class="container cols">
        <div class="prose">
{prosa}
        </div>
      </div>
    </article>"""
    return documento(lang, pagina, outra, f"{titulo} | World Pets", descricao, corpo, atual, "tone-info")


def escrever(caminho, html):
    destino = RAIZ / caminho
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")


def main():
    assert len(conteudo_pt.GUIAS) == len(conteudo_en.GUIDES), "Cada guia precisa da versão PT e EN, na mesma posição."
    n = 0
    for lang in ("pt", "en"):
        escrever(T[lang]["home"], home(lang)); n += 1
        for i in range(len(guias(lang))):
            escrever(caminho_guia(lang, i), guia(lang, i)); n += 1
        paginas = conteudo_pt.PAGINAS if lang == "pt" else conteudo_en.PAGES
        for entrada in paginas:
            chave = INST_SLUG_TO_KEY[lang][entrada[0]]
            escrever(INST[lang][chave], institucional(lang, entrada)); n += 1
    print("ok:", n, "páginas (PT e EN)")


if __name__ == "__main__":
    main()
