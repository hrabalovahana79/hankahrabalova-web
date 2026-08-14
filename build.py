#!/usr/bin/env python3
"""
Generátor statického webu hankahrabalova.cz
Žádné externí závislosti (jen standardní knihovna Pythonu) - schválně,
ať to jde spustit kdekoli bez instalace čehokoli.

Jak přidat nový článek na blog:
1. Přidej novou položku do BLOG_POSTS níže (kategorie 'tvoreni' nebo 'cesta').
2. Spusť: python3 build.py
3. Výsledek se objeví ve složce public/ - tu nahráváš na GitHub.
"""

import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(ROOT, "public")

SITE_NAME = "Hanka Hrabalová"
SITE_URL = "https://hankahrabalova.cz"

NAV_ITEMS = [
    ("domu", "Domů", "/"),
    ("o-mne", "O mně", "#o-mne"),
    ("konzultace", "Konzultace J.I.H.", "#konzultace"),
    ("sikulka-hanka", "Šikulka Hanka", "#sikulka-hanka"),
    ("blog", "Blog", "/blog/"),
    ("kontakt", "Kontakt", "#kontakt"),
]

SOCIAL_LINKS = [
    ("Facebook", "https://www.facebook.com/", "facebook"),
    ("Instagram", "https://www.instagram.com/", "instagram"),
    ("Pinterest", "https://www.pinterest.com/", "pinterest"),
]

BASE_HEAD = """<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {site_name}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,500;1,600&family=Nunito:wght@300;400;600;700&family=Caveat:wght@500;600&family=Quicksand:wght@400;500;600;700&family=Baloo+2:wght@400;500;600;700&family=Playfair+Display:ital,wght@1,500;1,600&family=Parisienne&family=Allura&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
</head>
<body>
"""

BASE_FOOT = """
<script src="{root}script.js" defer></script>
</body>
</html>
"""


def render_nav(active_key, root):
    links = []
    for key, label, href in NAV_ITEMS:
        cls = ' class="active"' if key == active_key else ""
        if href == "/":
            target = root
        elif href.startswith("#"):
            target = root + href
        else:
            target = root.rstrip("/") + href
        links.append(f'<li><a href="{target}"{cls}>{label}</a></li>')
    return "\n".join(links)


def render_header(active_key, root):
    return f"""
<a class="skip-link" href="#obsah">Přeskočit na obsah</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{root}">Hanka Hrabalová</a>
    <nav class="main-nav" aria-label="Hlavní navigace">
      <ul>
        {render_nav(active_key, root)}
      </ul>
    </nav>
  </div>
</header>
"""


def render_footer(root):
    social = "\n".join(
        f'<a href="{url}" aria-label="{name}" target="_blank" rel="noopener">{name}</a>'
        for name, url, _ in SOCIAL_LINKS
    )
    return f"""
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <p class="footer-name">Hanka Hrabalová</p>
      <p>Ratenice 167, okr. Kolín &middot; <a href="mailto:hrabalova.hana@centrum.cz">hrabalova.hana@centrum.cz</a> &middot; 777 907 705</p>
    </div>
    <div class="footer-social">{social}</div>
  </div>
  <div class="wrap footer-bottom">
    <p>&copy; {{year}} Hanka Hrabalová. Všechna práva vyhrazena.</p>
    <a href="{root}gdpr.html">Ochrana osobních údajů</a>
  </div>
</footer>
<div id="cookie-banner" class="cookie-banner" hidden>
  <p>Tento web používá cookies pro základní fungování a měření návštěvnosti. <a href="{root}gdpr.html">Více informací</a></p>
  <button id="cookie-accept" type="button">Souhlasím</button>
</div>
"""


def render_page(*, title, description, active_key, body_html, depth=0, hero=None):
    root = "../" * depth if depth else "./"
    canonical = SITE_URL + ("/" if depth == 0 and active_key == "domu" else "")
    head = BASE_HEAD.format(
        title=title,
        site_name=SITE_NAME,
        description=description,
        canonical=canonical,
        root=root,
    )
    header = render_header(active_key, root)
    hero_html = hero or ""
    footer = render_footer(root).replace("{year}", "2026")
    foot = BASE_FOOT.format(root=root)
    return head + header + hero_html + f'<main id="obsah">{body_html}</main>' + footer + foot


def write(path, html):
    full = os.path.join(PUBLIC, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print("napsáno:", path)


# ---------------------------------------------------------------------------
# OBSAH STRÁNEK
# Uprav texty přímo tady, pak spusť: python3 build.py
# ---------------------------------------------------------------------------

HOME_HERO = """
<section class="hero">
  <div class="wrap hero-inner">
    <p class="eyebrow">Ahoj, jsem</p>
    <h1>Hanka Hrabalová</h1>
    <p class="role-line">tvořivá duše, majitelka e-shopu s přízemi a průvodkyně metodou
    J.I.H.&reg;</p>
    <p class="lead">Věřím, že cesta je stejně důležitá jako samotný cíl &ndash; ať už jde o tvé osobní
    směřování k sobě samé, nebo o jedno obyčejné klubko, ze kterého díky tvoření vzniká něco
    krásného.</p>
    <p class="lead">Pomáhám ženám rozmotat nejen nitky příze, ale i vnitřní uzlíky &ndash; abychom do
    života vrátily lehkost a radost.</p>
  </div>
</section>
"""

HOME_BODY = """
<section class="wrap section">
  <div class="cards">
    <a class="card" href="#konzultace">
      <h2>Konzultace metodou J.I.H.</h2>
      <p>Jednoduchá a účinná metoda práce s vnímáním a cítěním. Pomůžu ti odhalit a odstranit bloky,
      které tě brzdí.</p>
      <span class="card-cta">Zjistit víc &rarr;</span>
    </a>
    <a class="card" href="#sikulka-hanka">
      <h2>Šikulka Hanka</h2>
      <p>Moje tvořivá srdcovka &ndash; příze, háčkování a pletení. Podívej se, co se tvoří v mém
      e-shopu.</p>
      <span class="card-cta">Prozkoumat &rarr;</span>
    </a>
    <a class="card" href="blog/">
      <h2>Blog</h2>
      <p>Zápisky z cest, návody na háčkování a povídání o osobním rozvoji &ndash; podle toho, co tě
      zrovna zajímá.</p>
      <span class="card-cta">Číst články &rarr;</span>
    </a>
  </div>
</section>

<section class="wrap section section-quote">
  <blockquote>Neber svůj život moc vážně, protože je to jen bláznivá komedie.</blockquote>
</section>
"""

O_MNE_BODY = """
<section id="o-mne" class="wrap section prose">
  <h2>O mně</h2>
  <p>Jmenuji se Hanka Hrabalová a po tomto světě chodím už více než 45 let. Cesta to nebyla vždy
  jednoduchá &ndash; někdy blátivá a někdy bouřlivá, jindy zase sluncem prosluněná, ale vždy prošlapaná
  s láskou a důvěrou k životu.</p>
  <p>Jako malá holka jsem si vysnila šťastný život, prince na bílém koni a princátka a princezny.
  Život mi ale ukázal, že to není vždy jednoduché jako v pohádce &ndash; přeci jen, ani v těch pohádkách
  nevíme, co se dělo mezi svatbou a &bdquo;žili šťastně až do smrti&ldquo;.</p>
  <p>Uvědomila jsem si, že jsem život často žila v tom, že AŽ JEDNOU&hellip; Až odejdu ze základní školy
  na střední, kde to bude určitě lepší. Až dodělám vysokou školu. Až se vdám, budu mít děti, budu šťastná
  a spokojená. To AŽ jsem zrušila a začala jsem žít TEĎ &ndash; protože nikdy nevím, co se stane, než to
  AŽ nastane. Je krásné snít a mít plány, ale žít tady a teď je daleko důležitější.</p>
  <p>Mám dva úžasné syny, dnes už velká princátka, kteří si začínají prošlapávat vlastní cesty a dělají mi
  radost. Věřím, že život nám nepřichystá nic, co bychom nezvládli &ndash; a proto je potřeba se ke
  zkouškám postavit čelem a přijmout je.</p>
  <p class="note">Poznámka pro Hanku: sem doplníme novější fotky a případně aktualizujeme poslední
  odstavec, ať sedí na dnešek.</p>
</section>
"""

KONZULTACE_BODY = """
<section id="konzultace" class="wrap section prose">
  <h2>Konzultace metodou J.I.H.</h2>
  <p class="lead">Jasné Informace Hned &ndash; jednoduchá metoda práce s vnímáním a cítěním, která
  pomáhá odhalit a odstranit bloky v životě.</p>
  <p>Metoda J.I.H. je postavená na intuici a emočním naciťování. Během konzultace se nacítím na energii
  klienta a společně najdeme, kde jsou bloky a nepohodlí, které brzdí. Není potřeba znovu prožívat
  nepříjemné situace &ndash; stačí jejich zvědomění. Co je ukázáno, je vyčištěno.</p>
  <p>Zodpovědnost za život a rozhodnutí zůstává vždy v rukách klienta &ndash; jsem průvodkyně a
  prostřednice, ne ta, kdo dění dál řídí. Při konzultacích využívám i automatickou diagnostickou
  kresbu.</p>
  <p>Za metodou J.I.H. stojí dvě ženy &ndash; Jaruška Matušková a Hanička Mokrá. V posledních deseti
  letech předávají své zkušenosti dál a v Česku dnes pracuje kolem 70 specialistů a specialistek metody
  J.I.H. Jsem <strong>senior specialistka metody J.I.H.</strong></p>

  <h3>Jak konzultace probíhají</h3>
  <p>První setkání je vždy lepší osobní, abychom se navzájem poznaly. Další konzultace mohou být osobní,
  telefonické nebo přes Skype.</p>

  <div class="pricing">
    <div class="price-item">
      <p class="price-title">První konzultace</p>
      <p class="price-value">2000 Kč <span>/ 60 min</span></p>
    </div>
    <div class="price-item">
      <p class="price-title">Další konzultace</p>
      <p class="price-value">1000 Kč <span>/ 30 min</span></p>
      <p class="price-note">Délka podle potřeby klienta</p>
    </div>
  </div>

  <p><a class="btn" href="#kontakt">Domluvit konzultaci</a></p>
  <p class="note">Poznámka pro Hanku: doplníme odkaz na video s Jarkou Matuškovou a případně na oficiální
  stránky metody, jakmile potvrdíš aktuální odkazy.</p>
</section>
"""

SIKULKA_BODY = """
<section id="sikulka-hanka" class="wrap section prose">
  <h2>Šikulka Hanka</h2>
  <p class="lead">Můj tvořivý a pracovní projekt od roku 2014 &ndash; barevná klubíčka, háčkování a
  pletení.</p>
  <p>Od dětství jsem měla ráda ruční práce &ndash; vyrůstala jsem v rodině, kde každý něco tvořil. Postupně
  se ze zálibní tvorby stal e-shop s přízemi, později i kamenný obchod v Poděbradech, který dnes slouží
  zároveň jako sklad. Vlastníma rukama vyrábíme i vlastní barevná klubíčka Rosie s jedinečnými barevnými
  přechody &ndash; ideální na háčkované šátky, deky, letní tuniky nebo šaty.</p>
  <p>S každým klubíčkem posíláme do světa kousek barevné radosti &ndash; nejen do tvoření z klubíček, ale
  do tvoření vlastního života.</p>
  <p><a class="btn" href="https://www.prizealize.cz" target="_blank" rel="noopener">Podívat se do
  e-shopu prizealize.cz</a></p>
  <p class="note">Poznámka pro Hanku: sem časem přidáme pár fotek z obchodu / klubíček Rosie a odkazy na
  konkrétní návody z blogu (kategorie Tvoření).</p>
</section>
"""

KONTAKT_BODY = """
<section id="kontakt" class="wrap section prose">
  <h2>Kontakt</h2>
  <p>Hanka Hrabalová<br>
  Ratenice 167, okr. Kolín<br>
  tel.: <a href="tel:+420777907705">777 907 705</a><br>
  e-mail: <a href="mailto:hrabalova.hana@centrum.cz">hrabalova.hana@centrum.cz</a></p>

  <form class="contact-form" name="kontakt" method="POST" data-netlify="false" action="#" novalidate>
    <p class="note">Poznámka pro Hanku: tenhle formulář zatím jen vypadá hotově &ndash; než půjde web
    naostro, potřebuje napojit na skutečnou službu, která zprávy doručí (probereme spolu, žádná akce z
    tvé strany teď není potřeba).</p>
    <label>Vaše jméno<input type="text" name="jmeno" required></label>
    <label>Váš e-mail<input type="email" name="email" required></label>
    <label>Předmět<input type="text" name="predmet"></label>
    <label>Vaše zpráva<textarea name="zprava" rows="5"></textarea></label>
    <label class="checkbox"><input type="checkbox" required> Souhlasím se zpracováním osobních
    údajů.</label>
    <button class="btn" type="submit">Odeslat</button>
  </form>
</section>
"""

GDPR_BODY = """
<section class="wrap section prose">
  <h1>Ochrana osobních údajů</h1>
  <p class="note">Poznámka pro Hanku: tady bude finální text o zpracování osobních údajů a cookies.
  Doporučuju vycházet z textu, který jsi měla na starém webu, případně si necháme obsah zkontrolovat.
  Zatím je tu jen kostra stránky, ať odkazy v patičce fungují.</p>
  <p>Tento web používá cookies pro základní technické fungování a pro měření návštěvnosti. Osobní údaje
  zadané v kontaktním formuláři slouží výhradně ke zpracování vašeho dotazu.</p>
</section>
"""


class BlogPost:
    def __init__(self, slug, category, title, description, date, excerpt, body_html, placeholder=False):
        self.slug = slug
        self.category = category  # 'tvoreni' nebo 'cesta'
        self.title = title
        self.description = description
        self.date = date
        self.excerpt = excerpt
        self.body_html = body_html
        self.placeholder = placeholder

    @property
    def url(self):
        return f"blog/{self.category}/{self.slug}.html"


BLOG_POSTS = [
    BlogPost(
        slug="cesta-podel-hranic-ceske-republiky",
        category="cesta",
        title="Cesta podél hranic České republiky",
        description="Zápisky z cesty starou dodávkou podél hranic ČR.",
        date="2024-06-01",
        excerpt="Vydat se na cestu podél hranic České republiky bylo u nás tématem diskusí 2 nebo 3 roky. "
        "Jet starou dodávkou, zastavit, kde se nám bude chtít, přespat třeba v lese, v kempu a občas "
        "navštívit zajímavá místa, která potkáme.",
        body_html="""
        <p>Vydat se na cestu podél hranic České republiky bylo u nás tématem diskusí 2 nebo 3 roky. Jet
        starou dodávkou, zastavit, kde se nám bude chtít, přespat třeba v lese, v kempu a občas navštívit
        zajímavá místa, která potkáme. Ne všechno se mi osobně zamlouvalo, opravdu jsem nechtěla spát
        někde v lese&hellip;</p>
        <p class="note">Poznámka pro Hanku: tohle je zatím jen úvod z tvého starého webu &ndash; napiš mi
        (nebo pošli), jak příběh pokračoval, a doplním celý článek. Nechci si zbytek cesty vymýšlet za
        tebe.</p>
        """,
        placeholder=True,
    ),
    BlogPost(
        slug="prvni-havkovany-projekt",
        category="tvoreni",
        title="Ukázkový článek: první háčkovaný projekt",
        description="Placeholder článek pro kategorii Tvoření, propojující blog s e-shopem.",
        date="2026-08-14",
        excerpt="Tohle je ukázkový článek, který ukazuje, jak budou vypadat návody a inspirace propojené "
        "s e-shopem prizealize.cz.",
        body_html="""
        <p class="note">Poznámka pro Hanku: tohle je jen ukázkový (placeholder) článek, aby bylo vidět, jak
        bude kategorie Tvoření vypadat &ndash; jednoduchý návod nebo inspirace, s přirozeným odkazem na
        konkrétní klubíčko nebo kategorii v e-shopu. Až budeš mít první reálný návod, pošli mi text a
        fotky a založíme z něj skutečný článek.</p>
        <p><a class="btn" href="https://www.prizealize.cz" target="_blank" rel="noopener">Přízi na tenhle
        typ projektu najdeš v e-shopu &rarr;</a></p>
        """,
        placeholder=True,
    ),
]

CATEGORY_LABELS = {"tvoreni": "Tvoření a háčkování", "cesta": "Cesta a osobní rozvoj"}


def render_blog_card(post, depth):
    root = "../" * depth if depth else "./"
    tag = " (ukázka)" if post.placeholder else ""
    return f"""
    <a class="card blog-card" href="{root}{post.url}">
      <p class="eyebrow">{CATEGORY_LABELS[post.category]}{tag}</p>
      <h2>{post.title}</h2>
      <p>{post.excerpt}</p>
      <span class="card-cta">Číst &rarr;</span>
    </a>
    """


def build_blog_index():
    cards = "\n".join(render_blog_card(p, depth=1) for p in BLOG_POSTS)
    body = f"""
    <section class="wrap section prose">
      <h1>Blog</h1>
      <p class="lead">Dvě různé cesty na jednom místě &ndash; vyber si, co tě zrovna zajímá.</p>
    </section>
    <section class="wrap section">
      <div class="cards">
        {cards}
      </div>
    </section>
    """
    html = render_page(
        title="Blog",
        description="Články o tvoření a háčkování i o cestování a osobním rozvoji.",
        active_key="blog",
        body_html=body,
        depth=1,
    )
    write("blog/index.html", html)


def build_blog_posts():
    for post in BLOG_POSTS:
        note = (
            '<p class="placeholder-flag">Toto je zatím ukázkový / neúplný text &ndash; viz poznámka '
            "níže.</p>"
            if post.placeholder
            else ""
        )
        body = f"""
        <article class="wrap section prose">
          <p class="eyebrow">{CATEGORY_LABELS[post.category]}</p>
          <h1>{post.title}</h1>
          {note}
          {post.body_html}
        </article>
        """
        html = render_page(
            title=post.title,
            description=post.description,
            active_key="blog",
            body_html=body,
            depth=2,
        )
        write(f"blog/{post.category}/{post.slug}.html", html)


def build():
    if os.path.exists(PUBLIC):
        shutil.rmtree(PUBLIC)
    os.makedirs(PUBLIC, exist_ok=True)

    # Jednostránkový web: O mně, Konzultace, Šikulka Hanka a Kontakt jsou sekce na
    # jedné dlouhé úvodní stránce (proklikáváš se/rolujete dolů), ne samostatné stránky.
    # Blog zůstává samostatně (vlastní podstránky).
    home_sections = HOME_BODY + O_MNE_BODY + KONZULTACE_BODY + SIKULKA_BODY + KONTAKT_BODY
    write("index.html", render_page(
        title="Domů",
        description="Osobní web Hanky Hrabalové – konzultace metodou J.I.H., Šikulka Hanka a blog.",
        active_key="domu", body_html=home_sections, depth=0, hero=HOME_HERO,
    ))
    write("gdpr.html", render_page(
        title="Ochrana osobních údajů", description="Zásady ochrany osobních údajů a cookies.",
        active_key="", body_html=GDPR_BODY, depth=0,
    ))
    build_blog_index()
    build_blog_posts()

    # statické soubory
    for fname in ("styles.css", "script.js", "robots.txt"):
        src = os.path.join(ROOT, "static", fname)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(PUBLIC, fname))
    assets_src = os.path.join(ROOT, "static", "assets")
    if os.path.exists(assets_src):
        shutil.copytree(assets_src, os.path.join(PUBLIC, "assets"), dirs_exist_ok=True)

    print("\nHotovo. Statický web je ve složce public/.")


if __name__ == "__main__":
    build()
