#!/usr/bin/env python3
"""Writes the inner pages of look 9 as plain HTML.

Source: brief/products.json (read from the owner's live shop) and the texts in this file,
which are the owner's own words from his live site. Output: site/9-flock/magazin/,
site/9-flock/za/<bird>/ and site/9-flock/produkt/<slug>/. Run: python3 tools/build_pages.py
"""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOOK = ROOT / "site" / "9-flock"
LIVE = "https://valnistivalnenia.com"
GOODS = json.loads((ROOT / "brief" / "products.json").read_text(encoding="utf-8"))

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
BAG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 8h12l1 12H5L6 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>'
TRUCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h11v9H3zM14 10h4l3 3v3h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/></svg>'
BACK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5 4 9l4 4"/></svg>'
CARD = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/></svg>'

BIRDS = [
    ("valnist", "Вълнист папагал", "Вълнист", "quiz-valnist.webp", "za/valnist-papagal/"),
    ("korela", "Корела", "Корела", "quiz-korela.webp", None),
    ("pirura", "Пирура молина", "Пирура", "quiz-pirura.webp", None),
    ("nerazdelka", "Неразделка", "Неразделка", "quiz-nerazdelka.webp", None),
]
SHELVES = [("hrani", "Храна"), ("dom", "Клетка и кацалки"), ("igra", "Игра")]
LOCAL_PRODUCTS = {"lafeber-tropical-fruit-nutri-berries-za-koreli-i-malki-papagali"}


def head(title, desc, r, p):
    return f"""<!DOCTYPE html>
<html lang="bg">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="icon" type="image/png" href="{p}gen/favicon.png">
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Nunito:ital,wght@0,600;0,700;0,800;0,900;1,700&family=Playfair+Display:wght@900&display=swap&subset=cyrillic" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">
<link rel="stylesheet" href="{r}pages.css">
</head>
<body>

<a class="skip" href="#main">Към съдържанието</a>
"""


def top(r, p):
    return f"""
  <header class="top">
    <a class="brand" href="{r}index.html" aria-label="Вълнисти Вълнения, начало">
      <img class="brand-logo" src="{p}logo.png" width="631" height="240" alt="">
    </a>
    <nav class="menu" aria-label="Основно меню">
      <a class="menu-shop" href="{r}magazin/" aria-current="page">Магазин</a>
      <a href="{LIVE}/papagali">Развъдник</a>
      <a href="{LIVE}/statii">Статии</a>
      <a href="{LIVE}/za-nas">За нас</a>
      <a href="{r}index.html#contact">Контакти</a>
    </nav>
    <span class="top-end">
      <a class="cart" href="{LIVE}/kolichka">{BAG}Количка</a>
      <a class="ask" href="{r}index.html#contact">Имаш въпрос?</a>
    </span>
  </header>
"""


def foot(r, p):
    return f"""
<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand">
        <a class="brand" href="{r}index.html" aria-label="Вълнисти Вълнения, начало">
          <img class="brand-logo" src="{p}logo.png" width="631" height="240" alt="">
        </a>
        <p>Магазин и развъден център за папагали. С любов към птиците и хората, които ги обичат.</p>
        <div class="foot-social">
          <a href="https://www.facebook.com/Babyparrotsvv">Facebook</a>
          <a href="https://www.instagram.com/baby_parrots_vv">Instagram</a>
        </div>
      </div>
      <nav aria-label="Магазин по птица">
        <h3>Магазин по птица</h3>
        <a href="{r}za/valnist-papagal/">Всичко за вълнистия</a>
        <a href="{r}magazin/?ptica=korela">За корела</a>
        <a href="{r}magazin/?ptica=pirura">За пирура</a>
        <a href="{r}magazin/?ptica=nerazdelka">За неразделка</a>
        <a href="{r}magazin/">Целият магазин</a>
      </nav>
      <nav aria-label="Развъдник">
        <h3>Развъдник</h3>
        <a href="{LIVE}/papagali/valnist-papagal">Вълнист папагал</a>
        <a href="{LIVE}/papagali/valnisti-papagali-selekcia">Вълнист селекция</a>
        <a href="{LIVE}/papagali/korela">Корела</a>
        <a href="{LIVE}/papagali/pirura-molina">Пирура молина</a>
        <a href="{LIVE}/papagali/nerazdelka">Неразделка</a>
      </nav>
      <nav aria-label="Твоите права">
        <h3>Твоите права</h3>
        <a href="{LIVE}/dostavka">Доставка</a>
        <a href="{LIVE}/vazstanovyavane">Връщане и възстановяване на суми</a>
        <a href="{LIVE}/obshti-usloviya">Общи условия</a>
        <a href="{LIVE}/poveritelnost">Поверителност</a>
      </nav>
    </div>
    <div class="foot-low">
      <p>© Вълнисти Вълнения</p>
      <span>
        <a href="{LIVE}/statii">Статии</a>
        <a href="{LIVE}/za-nas">За нас</a>
        <a href="{r}index.html#contact">Контакти</a>
      </span>
    </div>
  </div>
</footer>
"""


REVEAL = """
<script>
(function () {
  var root = document.documentElement;
  root.classList.add('js');
  try {
    var seen = [].slice.call(document.querySelectorAll('.rv, .step'));
    if (!('IntersectionObserver' in window)) { seen.forEach(function (el) { el.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { threshold: 0.06 });
    var vh = window.innerHeight;
    seen.forEach(function (el) {
      var b = el.getBoundingClientRect();
      if (b.top < vh * 0.94 && b.bottom > 0) el.classList.add('in'); else io.observe(el);
    });
  } catch (err) { root.classList.remove('js'); }
})();
</script>"""


def good(g, r, p, tag="li"):
    href = f"{r}produkt/{g['slug']}/" if g["slug"] in LOCAL_PRODUCTS else f"{LIVE}/produkt/{g['slug']}"
    brand = f'<span class="good-brand">{e(g["brand"])}</span>' if g["brand"] else ""
    return (
        f'<{tag} class="good" data-shelf="{g["shelf"]}" data-birds="{" ".join(g["birds"])}">'
        f'<span class="good-pic"><img src="{p}shop/{g["slug"]}.webp" loading="lazy" width="600" height="600" alt=""></span>'
        f'<div class="good-body">{brand}<h3><a href="{href}">{e(g["short"])}</a></h3>'
        f'<span class="good-meta">{e(g["meta"])}</span>'
        f'<div class="good-foot"><span class="price">{g["price"]} € <small>с ДДС</small></span>'
        f'<span class="add" aria-hidden="true">{PLUS}</span></div></div></{tag}>'
    )


def keep():
    return f"""
      <ul class="keep">
        <li><a href="{LIVE}/dostavka">{TRUCK}<span><b>Безплатна доставка над 60 €</b>За клетки и обемни пратки: над 100 €.</span></a></li>
        <li><a href="{LIVE}/vazstanovyavane">{BACK}<span><b>14 дни право на връщане</b>Как става и кога връщаме сумата.</span></a></li>
        <li><a href="{LIVE}/obshti-usloviya">{CARD}<span><b>Плащаш както ти е удобно</b>Наложен платеж, банков превод или карта.</span></a></li>
      </ul>"""


def pick_links(r, p, current):
    out = ['<ul class="pick" aria-label="Избери птица">']
    for key, name, short, img, hub in BIRDS:
        href = f"{r}{hub}" if hub else f"{r}magazin/?ptica={key}"
        cur = ' aria-current="page"' if key == current else ""
        out.append(
            f'<li><a href="{href}"{cur}><span class="pick-face"><img src="{p}gen/{img}" width="1024" height="1024" alt=""></span>{short}</a></li>'
        )
    out.append("</ul>")
    return "\n        ".join(out)


# ---------------------------------------------------------------- all for the budgie
def hub_valnist():
    r, p = "../../", "../../../shared/photos/"
    mine = [g for g in GOODS if "valnist" in g["birds"]]
    shelves = [
        ("hrani", "01 · Храна", "Какво да има <mark>в купичката.</mark>",
         "Хранене само със семена често води до недостиг на определени витамини и минерали и до прекомерен прием на мазнини.",
         "Пълният каталог с храни се подрежда в момента."),
        ("dom", "02 · Дом", "Клетка, кацалки <mark>и купички.</mark>",
         "При избора на клетка е добре да се предпочита по-голяма хоризонтална дължина, а не само височина. Кацалките да са естествени, с различен диаметър.",
         ""),
        ("igra", "03 · Игра", "За да има <mark>какво да прави.</mark>",
         "Играчките трябва да насърчават движение, търсене на храна, изследване и безопасно дъвчене. Не бива клетката да се претрупва.",
         ""),
    ]
    blocks = []
    for key, n, title, tip, note in shelves:
        items = [g for g in mine if g["shelf"] == key]
        shown = items[:4]
        more = (
            f'<p class="shelf-more rv"><a class="more" href="{r}magazin/?ptica=valnist&amp;raft={key}">Виж всичките {len(items)} за вълнистия {ARROW}</a></p>'
            if len(items) > len(shown) else ""
        )
        note_html = f'<p class="shelf-note rv">{note}</p>' if note else ""
        blocks.append(f"""
      <section class="shelf" aria-labelledby="shelf-{key}">
        <div class="shelf-head">
          <div class="rv">
            <span class="shelf-n">{n}</span>
            <h2 id="shelf-{key}">{title}</h2>
          </div>
          <p class="tip rv"><b>От нашето ръководство</b>{tip}</p>
        </div>
        <ul class="goods rv">
          {"".join(good(g, r, p) for g in shown)}
        </ul>
        {more}{note_html}
      </section>""")

    html = head("Всичко за вълнистия папагал · Вълнисти Вълнения",
                "Храна, клетка, кацалки и играчки, подбрани само за вълнист папагал. Със съветите на хора, които отглеждат вълнисти всеки ден.", r, p)
    html += f"""
<main id="main">
  <section class="pg step">
    <div class="pg-card">{top(r, p)}
      <div class="hub-top">
        <div>
          <p class="crumbs"><a href="{r}index.html">Начало</a><i aria-hidden="true">›</i><a href="{r}magazin/">Магазин</a><i aria-hidden="true">›</i><span>Вълнист папагал</span></p>
          <p class="kick">Всичко за</p>
          <h1>Вълнистия <mark>папагал.</mark></h1>
          <p class="pg-lead">Малък по размер, но с голям характер. Тук е само това, което е за него: храната, домът и играта му.</p>
          <ul class="facts">
            <li><b>17–20 см</b><span>дължина на тялото</span></li>
            <li><b>30–40 г</b><span>тегло</span></li>
            <li><b>7–15 години</b><span>при подходящи грижи</span></li>
          </ul>
          {pick_links(r, p, "valnist")}
        </div>
        <div class="hub-pic">
          <div class="leaf" aria-hidden="true"></div>
          <img src="{p}valnist-papagal-fifi.webp" width="1135" height="1400" alt="Зелено-жълт вълнист папагал, кацнал на люлка с цветни дървени мъниста">
        </div>
      </div>
    </div>
  </section>

  <div class="shelves">
    <div class="wrap">{"".join(blocks)}
      {keep()}
    </div>
  </div>

  <section class="learn">
    <div class="wrap">
      <div class="learn-grid">
        <div>
          <p class="kick rv">Прочети, преди да избереш</p>
          <h2 class="rv">Знанието е <mark>първата грижа.</mark></h2>
          <ul class="reads">
            <li class="rv"><a href="{LIVE}/statii/valnisto-papagalche-u-doma">
              <img src="{p}statia-2.jpg" loading="lazy" alt="" width="300" height="300">
              <span><small>Нов папагал</small>Вълнисто папагалче у дома: какво трябва да знаем, преди да го вземем</span>{ARROW}</a></li>
            <li class="rv"><a href="{LIVE}/statii/valnisti-papagali-otglezhdane-grizhi">
              <img src="{p}statia-1.jpg" loading="lazy" alt="" width="300" height="300">
              <span><small>Отглеждане</small>Вълнисти папагали: пълно ръководство за отглеждане и грижи</span>{ARROW}</a></li>
            <li class="rv"><a href="{LIVE}/statii/rachno-hranen-papagal">
              <img src="{p}statia-3.jpg" loading="lazy" alt="" width="300" height="300">
              <span><small>Ръчно хранене</small>Ръчно хранен папагал: какво означава и какви са предимствата?</span>{ARROW}</a></li>
          </ul>
        </div>
        <div>
          <p class="kick rv">Питат ни най-често</p>
          <div class="faq rv">
            <details><summary>Какво трябва да яде вълнистият папагал?</summary>
              <p>Подходящата диета включва балансирана основна храна, безопасни пресни зеленчуци, контролирани количества семена и малки порции плодове. Постоянният достъп до чиста вода е задължителен.</p></details>
            <details><summary>По-добре ли е да отглеждам един или два?</summary>
              <p>Тъй като видът е силно социален, отглеждането на съвместима двойка обикновено е по-добрият избор за задоволяване на естествените социални потребности.</p></details>
            <details><summary>Трябва ли да има огледало в клетката?</summary>
              <p>Огледалата не са заместител на общуването с друга птица. При някои папагали могат да предизвикат нежелано фиксиране или поведение, свързано с размножаването, затова не са необходим елемент от оборудването.</p></details>
            <details><summary>Може ли да се отглежда в апартамент?</summary>
              <p>Да, ако има достатъчно пространство, подходящо оборудване, възможност за летене и редовни социални контакти.</p></details>
          </div>
          <p class="shelf-more rv"><a class="more" href="{LIVE}/papagali/valnist-papagal">Цялото ръководство за вълнистия {ARROW}</a></p>
        </div>
      </div>

      <figure class="learn-say rv">
        <blockquote class="quote">
          <p>„Имам няколко ръчно хранени папагалчета от тях, както вълнисти, така и корели. Всички те са в отлично здраве, изключително социални и продължават да търсят човека, независимо, че са част от едно по-голямо ято. Не веднъж съм получавала и ценни съвети за отглеждането им, което всъщност е много важно.“</p>
          <footer><b>Nikolina Radivoeva</b><span>отзив във Facebook</span></footer>
        </blockquote>
      </figure>
    </div>
  </section>

  <section class="last">
    <div class="wrap">
      <div class="land rv">
        <div class="land-text">
          <p class="land-kicker">А ако още нямаш вълнист?</p>
          <p class="land-line">В момента няма свободни птици от този вид. Пиши ни и ще ти кажем кога очакваме следващите, както и какво да подготвиш дотогава.</p>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}index.html#contact">Попитай кога ще има {ARROW}</a>
            <a class="pill" href="{LIVE}/papagali/valnist-papagal">Как ги отглеждаме</a>
          </div>
          <p class="land-love">при нас птицата не е просто продукт</p>
        </div>
        <img class="last-bird" src="{p}cut-valnist-papagal-niki.webp" loading="lazy" width="691" height="754" alt="">
      </div>
    </div>
  </section>
</main>
{foot(r, p)}{REVEAL}
</body>
</html>
"""
    out = LOOK / "za" / "valnist-papagal"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- shop
def shop():
    r, p = "../", "../../shared/photos/"
    picks = ['<ul class="pick" aria-label="За коя птица">']
    picks.append('<li class="pick-all"><button type="button" data-bird="" aria-pressed="true"><span class="pick-face">Всички</span>Всички птици</button></li>')
    for key, name, short, img, hub in BIRDS:
        picks.append(
            f'<li><button type="button" data-bird="{key}" data-name="{e(name.lower())}" aria-pressed="false"><span class="pick-face"><img src="{p}gen/{img}" width="1024" height="1024" alt=""></span>{short}</button></li>'
        )
    picks.append("</ul>")
    chips = '<button class="fchip" type="button" data-shelf="" aria-pressed="true">Всичко</button>' + "".join(
        f'<button class="fchip" type="button" data-shelf="{k}" aria-pressed="false">{n}</button>' for k, n in SHELVES
    )
    html = head("Магазин за папагали · Вълнисти Вълнения",
                "Избери птицата си и виж само храните, клетките, кацалките и играчките, които са за нея.", r, p)
    html += f"""
<main id="main">
  <section class="pg step">
    <div class="pg-card">{top(r, p)}
      <p class="crumbs"><a href="{r}index.html">Начало</a><i aria-hidden="true">›</i><span>Магазин</span></p>
      <p class="kick">Магазин за папагали</p>
      <h1>За коя птица <mark>пазаруваш?</mark></h1>
      <p class="pg-lead">Избери я и ще видиш само това, което е за нея. Без да се чудиш дали размерът, храната или играчката са подходящи.</p>
      {"".join(picks)}
    </div>
  </section>

  <section class="shop" aria-label="Продукти">
    <div class="wrap">
      <a class="to-hub" id="to-hub" href="{r}za/valnist-papagal/" hidden>
        <img src="{p}valnist-papagal-fifi.webp" alt="" width="1135" height="1400">
        <span><b>Всичко за вълнистия папагал</b>Рафтовете му, статиите и съветите на едно място.</span>{ARROW}
      </a>
      <div class="shop-bar">
        <p class="shop-now" id="shop-now" aria-live="polite">Всичко в магазина<small><span id="shop-count">{len(GOODS)}</span> продукта</small></p>
        <div class="fchips" role="group" aria-label="Рафт">{chips}</div>
      </div>
      <ul class="goods" id="goods">
        {"".join(good(g, r, p) for g in GOODS)}
      </ul>
      <p class="shop-empty" id="shop-empty" hidden>На този рафт още няма продукти за тази птица. Пиши ни и ще ти кажем какво ползваме ние.</p>
      <p class="shelf-note">Пълният каталог се подрежда в момента.</p>
      {keep()}
    </div>
  </section>
</main>
{foot(r, p)}{REVEAL}
<script>
(function () {{
  var goods = [].slice.call(document.querySelectorAll('#goods .good'));
  var birdBtns = [].slice.call(document.querySelectorAll('.pick button'));
  var shelfBtns = [].slice.call(document.querySelectorAll('.fchip'));
  var now = document.getElementById('shop-now'), empty = document.getElementById('shop-empty'), hub = document.getElementById('to-hub');
  var q = new URLSearchParams(location.search);
  var bird = q.get('ptica') || '', shelf = q.get('raft') || '';
  function show() {{
    var n = 0, name = '';
    goods.forEach(function (g) {{
      var ok = (!bird || (' ' + g.dataset.birds + ' ').indexOf(' ' + bird + ' ') > -1) && (!shelf || g.dataset.shelf === shelf);
      g.hidden = !ok; if (ok) n++;
    }});
    birdBtns.forEach(function (b) {{ var on = b.dataset.bird === bird; b.setAttribute('aria-pressed', on); if (on) name = b.dataset.name || ''; }});
    shelfBtns.forEach(function (b) {{ b.setAttribute('aria-pressed', b.dataset.shelf === shelf); }});
    now.firstChild.nodeValue = name ? 'За ' + name : 'Всичко в магазина';
    now.querySelector('small').textContent = n + (n === 1 ? ' продукт' : ' продукта');
    empty.hidden = n > 0;
    hub.hidden = bird !== 'valnist';
  }}
  birdBtns.forEach(function (b) {{ b.addEventListener('click', function () {{ bird = b.dataset.bird; show(); }}); }});
  shelfBtns.forEach(function (b) {{ b.addEventListener('click', function () {{ shelf = b.dataset.shelf; show(); }}); }});
  show();
}})();
</script>
</body>
</html>
"""
    out = LOOK / "magazin"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- one product, as the model
def product_lafeber():
    r, p = "../../", "../../../shared/photos/"
    slug = "lafeber-tropical-fruit-nutri-berries-za-koreli-i-malki-papagali"
    g = next(x for x in GOODS if x["slug"] == slug)
    names = dict((k, (n, img, hub)) for k, n, s, img, hub in BIRDS)
    fors = []
    for b in g["birds"]:
        n, img, hub = names[b]
        href = f"{r}{hub}" if hub else f"{r}magazin/?ptica={b}"
        fors.append(f'<li><a href="{href}"><img src="{p}gen/{img}" alt="" width="1024" height="1024">{n}</a></li>')
    fors.append("<li><span>Други конури</span></li>")
    others = [x for x in GOODS if x["shelf"] == "hrani" and x["slug"] != slug]
    toys = [x for x in GOODS if x["slug"].startswith("back-zoo-nature-kokosova-kula") or x["slug"].startswith("back-zoo-nature-borova")]
    html = head("Lafeber Tropical Fruit Nutri-Berries · Вълнисти Вълнения",
                "Пълноценна храна с истински парченца папая, ананас и манго за корели, вълнисти папагали, неразделки и пирури.", r, p)
    html += f"""
<main id="main">
  <section class="pg step">
    <div class="pg-card">{top(r, p)}
      <p class="crumbs"><a href="{r}index.html">Начало</a><i aria-hidden="true">›</i><a href="{r}magazin/">Магазин</a><i aria-hidden="true">›</i><a href="{r}magazin/?raft=hrani">Храна</a><i aria-hidden="true">›</i><span>Tropical Fruit Nutri-Berries</span></p>
      <div class="pd">
        <div class="pd-pic"><img src="{p}shop/{slug}.webp" width="600" height="600" alt="Опаковка Lafeber Tropical Fruit Nutri-Berries, 284 грама"></div>
        <div>
          <p class="kick">Lafeber · 284 гр</p>
          <h1>Tropical Fruit Nutri-Berries</h1>
          <p class="pd-sub">Пълноценна храна с тропически плодове за корели и малки папагали</p>
          <ul class="pd-points">
            <li>Пълноценна храна с истински парченца папая, ананас и манго</li>
            <li>Обогатена с витамини, минерали и есенциални мастни киселини</li>
            <li>Форма на топчета, насърчаваща естественото поведение при хранене</li>
          </ul>
          <div class="pd-buy">
            <span class="price">14,26 € <small>с ДДС</small></span>
            <a class="btn btn-ink" href="{LIVE}/produkt/{slug}">В количката {ARROW}</a>
          </div>
          <div class="pd-for">
            <h2>За кои птици е</h2>
            <ul>{"".join(fors)}</ul>
          </div>
        </div>
      </div>
      {keep()}
    </div>
  </section>

  <section class="pd-more">
    <div class="wrap pd-cols">
      <div>
        <div class="pd-sec rv">
          <h2>Тропическо разнообразие <mark>във всяка хапка</mark></h2>
          <p>Балансирана храна, която съчетава подбрани зърнени култури, семена и истински парченца тропически плодове. Специалната форма на малки топчета предлага разнообразие от вкусове и текстури, като превръща ежедневното хранене в интересно занимание.</p>
          <h3>Истински тропически плодове</h3>
          <p>Рецептата съдържа папая (5,7%), ананас (3,5%) и манго (3,5%), които придават естествен плодов вкус и разнообразяват ежедневното меню.</p>
          <h3>Насърчава естественото поведение</h3>
          <p>Специалната форма на Nutri-Berries позволява на папагалите да захващат, изследват и разчупват храната си, стимулирайки естественото им поведение при хранене.</p>
          <h3>Внимателно подбрани съставки</h3>
          <p>Храната се произвежда на малки партиди с проверени за чистота и свежест семена и зърнени култури. Формулата е без ГМО, с естествени аромати и консерванти.</p>
        </div>
        <div class="pd-sec rv">
          <h2>Как да я предложиш</h2>
          <p>Може да се предлага като основна пълноценна храна, като допълнение към ежедневното меню или като награда.</p>
          <h3>Постепенно въвеждане</h3>
          <p>При преминаване от друга храна предлагай Nutri-Berries заедно с познатата храна, докато птицата свикне с новия вкус и текстура.</p>
          <h3>Обогатяване на средата</h3>
          <p>Поставяй топчетата в подходящи играчки и аксесоари за търсене на храна.</p>
          <h3>Хигиена</h3>
          <p>Почиствай ежедневно хранилките и осигурявай постоянен достъп до прясна питейна вода.</p>
        </div>
        <div class="pd-sec rv">
          <h2>Питат ни най-често</h2>
          <div class="faq">
            <details><summary>Основна храна ли са, или лакомство?</summary>
              <p>Продуктът е разработен като пълноценна храна, но може да се предлага и като лакомство или награда.</p></details>
            <details><summary>Птицата ми е свикнала със семена. Как да започна?</summary>
              <p>При необходимост натроши едно топче върху познатата храна. Постепенно увеличавай количеството, след като птицата започне да го консумира.</p></details>
            <details><summary>Трябват ли допълнителни витамини?</summary>
              <p>При използване на Nutri-Berries като основна пълноценна храна обикновено не са необходими допълнителни витаминно-минерални добавки, освен при конкретна препоръка от ветеринарен лекар.</p></details>
          </div>
        </div>
      </div>
      <aside class="pd-sec rv" aria-label="Състав и съхранение">
        <h2>Състав</h2>
        <dl class="pd-facts">
          <div><dt>Състав</dt><dd>Зърнени култури, плодове (папая 5,7%, ананас 3,5%, манго 3,5%), масла и мазнини, минерали.</dd></div>
          <div><dt>Суров протеин</dt><dd>12,3%</dd></div>
          <div><dt>Сурови мазнини</dt><dd>9%</dd></div>
          <div><dt>Сурови влакнини</dt><dd>6,5%</dd></div>
          <div><dt>Сурова пепел</dt><dd>5,5%</dd></div>
          <div><dt>Добавки на кг</dt><dd>Витамин A 6 200 IU, витамин D3 1 100 IU, манган 60 mg, цинк 35 mg, мед 4 mg.</dd></div>
          <div><dt>Съхранение</dt><dd>На хладно и сухо място, в добре затворената оригинална опаковка.</dd></div>
        </dl>
      </aside>
    </div>
  </section>

  <section class="pd-with">
    <div class="wrap">
      <h2 class="rv">Върви добре <mark>с него</mark></h2>
      <ul class="goods rv">
        {"".join(good(x, r, p) for x in others + toys)}
      </ul>
    </div>
  </section>
</main>
{foot(r, p)}{REVEAL}
</body>
</html>
"""
    out = LOOK / "produkt" / slug
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    hub_valnist()
    shop()
    product_lafeber()
    print("ok")
