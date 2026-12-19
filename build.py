#!/usr/bin/env python3
"""Builds the static site in ./site from the data in ./data.

Usage: python3 build.py
Pages: Ukrainian at the root, English under /en/. Each language has
home, report and reviews pages. No dependencies beyond the standard library.
"""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, 'site')
DOMAIN = 'https://transfercrypto.tech'
OKX = 'https://www.okx.com/ua/p2p/ads-merchant?publicUserId=b2c4f71cb1'
TG = {'uk': 'https://t.me/transfercryptoua', 'en': 'https://t.me/transfercryptoeng'}
IG = {'uk': 'https://www.instagram.com/transfercryptoua/', 'en': 'https://www.instagram.com/transfercryptoeng/'}
GH = 'https://github.com/tiweenn'
LI = 'https://www.linkedin.com/in/viktor-horopakha'
UPDATED = {'en': '7 Dec 2026', 'uk': '07.12.2026'}

REVIEWS = json.load(open(os.path.join(ROOT, 'data/reviews.json'), encoding='utf-8'))
REPORT = json.load(open(os.path.join(ROOT, 'data/report.json'), encoding='utf-8'))
BEST = [11, 0, 10, 33, 86, 19]  # reviews shown on the home pages

# page id -> (lang, folder)
PAGES = {
    ('uk', 'home'): '', ('uk', 'report'): 'report/', ('uk', 'reviews'): 'reviews/',
    ('en', 'home'): 'en/', ('en', 'report'): 'en/report/', ('en', 'reviews'): 'en/reviews/',
}

def e(s):
    return html.escape(str(s), quote=True)

def rel(frm, to):
    """Relative link from folder `frm` to folder `to` (both like 'en/report/')."""
    up = '../' * frm.count('/')
    return (up + to) or './'

def ext(url):
    return f'href="{url}" target="_blank" rel="noopener"'

def num(v, lang, d=2):
    s = f'{v:,.{d}f}'
    return s.replace(',', ' ').replace('.', ',') if lang == 'uk' else s

def uk_plural(k, forms=('угода', 'угоди', 'угод')):
    if k % 10 == 1 and k % 100 != 11: return forms[0]
    if 2 <= k % 10 <= 4 and not 12 <= k % 100 <= 14: return forms[1]
    return forms[2]

T = {
 'en': dict(
   nav_home='Home', nav_why='Why', nav_reviews='Reviews', nav_report='Report', nav_contact='Contact',
   cta='Contact me', foot_l='© 2026 TransferCrypto · Independent merchant, not affiliated with OKX.',
   foot_r=f'Viktor · <a {ext(GH)}>GitHub</a> · <a {ext(LI)}>LinkedIn</a>',
   home_title='TransferCrypto – USDT P2P merchant on OKX',
   home_desc='A verified one-person P2P merchant on OKX: 2,940 orders, 99.32% completion rate and 1,082 positive reviews from Ukrainian customers.',
   report_title='3 years of P2P sales – TransferCrypto',
   report_desc='Three years of selling USDT for hryvnia on OKX P2P: monthly orders, selling rate, order sizes and returning customers.',
   reviews_title='Customer reviews – TransferCrypto',
   reviews_desc=f'{len(REVIEWS)} customer reviews with comments from OKX P2P, translated from Ukrainian and Russian.',
 ),
 'uk': dict(
   nav_home='Головна', nav_why='Переваги', nav_reviews='Відгуки', nav_report='Звіт', nav_contact='Контакти',
   cta='Купити на OKX', foot_l='© 2026 TransferCrypto', foot_r='Незалежний мерчант, не пов’язаний з OKX.',
   home_title='TransferCrypto – купити USDT на OKX P2P',
   home_desc='Перевірений супермерчант на OKX P2P: 2 940 угод, 99,32% виконання, 1 082 позитивні відгуки. Ескроу на кожній угоді.',
   report_title='3 роки продажів на P2P – TransferCrypto',
   report_desc='Три роки продажу USDT за гривні на OKX P2P: угоди за місяць, курс, розмір угод і постійні клієнти.',
   reviews_title='Відгуки клієнтів – TransferCrypto',
   reviews_desc=f'{len(REVIEWS)} відгуків клієнтів з коментарями з OKX P2P.',
 ),
}

ICONS = {
 'shield': 'M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z',
 'bolt': 'M13 2 3 14h9l-1 8 10-12h-9l1-8z',
 'lock': 'M5 11h14v10H5zM8 11V7a4 4 0 0 1 8 0v4',
 'chat': 'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z',
}

def icon(name):
    return (f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#000" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[name]}"/></svg>')

def head(lang, page, title, desc):
    here = PAGES[(lang, page)]
    other = PAGES[('en' if lang == 'uk' else 'uk', page)]
    a = rel(here, 'assets/')
    og = f'{DOMAIN}/assets/img/og-{"en" if lang == "en" else "uk"}.png'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMAIN}/{here}">
<link rel="alternate" hreflang="{lang}" href="{DOMAIN}/{here}">
<link rel="alternate" hreflang="{'en' if lang == 'uk' else 'uk'}" href="{DOMAIN}/{other}">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}/{PAGES[('uk', page)]}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TransferCrypto">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{DOMAIN}/{here}">
<meta property="og:image" content="{og}">
<meta property="og:locale" content="{'en_US' if lang == 'en' else 'uk_UA'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{a}img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{a}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&amp;family=Geist+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a}css/style.css">
</head>
<body>
'''

def nav(lang, page):
    t = T[lang]; here = PAGES[(lang, page)]
    other = PAGES[('en' if lang == 'uk' else 'uk', page)]
    home = rel(here, PAGES[(lang, 'home')])
    def link(target, label, anchor=''):
        if target == page and not anchor:
            return f'<a href="{rel(here, here)}" aria-current="page">{label}</a>'
        return f'<a href="{rel(here, PAGES[(lang, target)])}{anchor}">{label}</a>'
    items = [link('home', t['nav_why'], '#why') if page == 'home' else link('home', t['nav_home']),
             link('reviews', t['nav_reviews']), link('report', t['nav_report']), link('home', t['nav_contact'], '#contact')]
    if lang == 'uk':
        sw = f'<span>UA</span><a href="{rel(here, other)}" lang="en" hreflang="en">EN</a>'
        cta = f'<a class="btn btn-dark" {ext(OKX)}>{t["cta"]}</a>'
    else:
        sw = f'<a href="{rel(here, other)}" lang="uk" hreflang="uk">UA</a><span>EN</span>'
        cta = f'<a class="btn btn-dark" href="{home}#contact">{t["cta"]}</a>'
    return f'''<a class="skip" href="#main">{'Skip to content' if lang == 'en' else 'До змісту'}</a>
<header class="topnav"><div class="wrap">
<a class="brand" href="{home}">TransferCrypto</a>
<nav class="navlinks" aria-label="{'Main' if lang == 'en' else 'Головне меню'}">
{chr(10).join(items)}
<span class="lang" aria-label="{'Language' if lang == 'en' else 'Мова'}">{sw}</span>
{cta}
</nav>
</div></header>
'''

def footer(lang, scripts=''):
    t = T[lang]
    return f'''<footer class="foot"><div class="wrap"><span>{t["foot_l"]}</span><span>{t["foot_r"]}</span></div></footer>
{scripts}</body>
</html>
'''

def mask(n, lang):
    if n == 'ANON': return 'Anonymous' if lang == 'en' else 'Анонім'
    if '@' in n: return n.split('@')[0]
    if '*' in n: return n
    return n[:3] + '***'

def review_html(r, lang):
    l = r['lang']
    if lang == 'en':
        q = r['en']; orig = r['original'] if l in ('uk', 'ru') else ''
        label = {'uk': 'Original (UA)', 'ru': 'Original (RU)'}.get(l, '')
        cap = f"{mask(r['nick'], 'en')} · {r['orders']} {'order' if r['orders'] == 1 else 'orders'}"
    else:
        if l == 'uk' or (l == 'x' and not r['uk']):
            q, orig, label = r['original'], '', ''
        else:
            q, orig = r['uk'], r['original']
            label = {'ru': 'Оригінал (рос.)', 'en': 'Оригінал (англ.)', 'x': 'Оригінал'}[l]
        cap = f"{mask(r['nick'], 'uk')} · {r['orders']} {uk_plural(r['orders'])}"
    if r['date']: cap += f" · {r['date']}"
    o = f'<p class="orig"><span>{label}:</span> {e(orig)}</p>' if orig else ''
    olang = {'uk': 'uk', 'ru': 'ru', 'en': 'en'}.get(l, '')
    if orig and olang:
        o = o.replace('<p class="orig">', f'<p class="orig" lang="{olang}">')
    return f'<figure class="review"><div><blockquote>{e(q)}</blockquote>{o}</div><figcaption>{e(cap)}</figcaption></figure>'

# ---------------------------------------------------------------- home pages
def home(lang):
    t = T[lang]; here = PAGES[(lang, 'home')]
    rv, rp = rel(here, PAGES[(lang, 'reviews')]), rel(here, PAGES[(lang, 'report')])
    a = rel(here, 'assets/')
    best = '\n'.join(review_html(REVIEWS[i], lang) for i in BEST)
    if lang == 'en':
        stats = [('2,940', 'Completed orders'), ('99.32%', 'Completion rate'), ('1,082', 'Positive reviews'), ('2m 58s', 'Avg. payment time')]
        feats = [('shield', 'Verified merchant', 'ID, phone and email verified since 2023. 200 USDT deposit held by OKX.'),
                 ('bolt', 'Fast release', 'USDT released within minutes of payment.'),
                 ('lock', 'Escrow protected', 'OKX holds the crypto until the deal is done.'),
                 ('chat', 'Real support', 'I reply myself, 8:00–22:00 Kyiv time.')]
        body = f'''<div class="avail"><div class="wrap"><p>
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/></svg>
<span><strong>Availability:</strong> TransferCrypto serves customers in Ukraine only. P2P trading is not offered to customers in the EU.</span></p></div></div>
<main id="main">
<section class="hero"><div class="wrap">
<p class="kicker"><span class="dot" aria-hidden="true"></span>Super Merchant · OKX P2P · Ukraine</p>
<h1 class="display">Buy USDT.<br><span class="muted">Simple and safe.</span></h1>
<p class="lead">A one-person P2P merchant business on OKX: verified, escrow-protected, and trusted by over a thousand Ukrainian customers.</p>
<div class="actions"><a class="btn btn-dark btn-lg" href="#proof">See the OKX profile ↓</a><a class="btn btn-outline btn-lg" href="{rv}">Read reviews</a></div>
</div></section>
<section class="wrap" aria-label="Key figures">
<div class="stats">{''.join(f'<div class="stat"><p class="v">{v}</p><p class="l">{l}</p></div>' for v, l in stats)}</div>
<p class="source">Source: OKX P2P profile, {UPDATED['en']} · <a href="#proof">See screenshot ↓</a></p>
<div class="center"><a class="btn btn-outline" href="{rp}">See the 3-year sales report →</a></div>
</section>
<section id="proof" class="section"><div class="wrap proof">
<div>
<h2 class="h2">The profile behind the numbers</h2>
<p class="sub">OKX P2P is not available in the EU, so links to okx.com send EU visitors to OKX EU, where this profile can’t be opened. Here is a screenshot instead.</p>
<p class="note">Account balances removed for privacy. Live profile: <a {ext(OKX)}>open on OKX ↗</a>. It opens in Ukrainian, and OKX may suggest switching to its EU site, where P2P profiles aren’t listed.</p>
</div>
<figure><img src="{a}img/okx-profile-2026-12-07.png" width="1255" height="551" loading="lazy" alt="Screenshot of the TransferCrypto OKX P2P merchant profile: 2,940 completed orders, 99.32% completion rate, average payment time 2m58s"><figcaption>OKX P2P merchant profile · captured {UPDATED['en']}</figcaption></figure>
</div></section>
<section id="why" class="section"><div class="wrap">
<h2 class="h2">Why customers trade with me</h2>
<div class="features">{''.join(f'<div class="feature"><div class="icon">{icon(i)}</div><h3>{h}</h3><p>{d}</p></div>' for i, h, d in feats)}</div>
</div></section>
<section id="reviews" class="section"><div class="wrap">
<div class="head-row"><div><h2 class="h2">What customers say</h2><p class="sub">1,082 positive reviews on OKX P2P. A few of the best, translated from Ukrainian.</p></div>
<a class="btn btn-outline" href="{rv}">See all {len(REVIEWS)} reviews →</a></div>
<div class="reviews">{best}</div>
<p class="note"><a {ext(OKX)}>Live profile on OKX (in Ukrainian) ↗</a></p>
</div></section>
<section id="contact" class="section"><div class="wrap"><div class="contact">
<h2>Get in touch.</h2>
<p>Questions about the project, or an opportunity to talk about? Write to me. Customer trades happen only on OKX P2P.</p>
<div class="actions" style="margin-top:32px"><a class="btn btn-dark" {ext(LI)}>LinkedIn ↗</a><a class="btn btn-light" {ext(TG['en'])}>Telegram ↗</a><a class="btn btn-light" {ext(IG['en'])}>Instagram ↗</a></div>
</div></div></section>
</main>
'''
    else:
        stats = [('2 940', 'Виконаних угод'), ('99,32%', 'Рівень виконання'), ('1 082', 'Позитивні відгуки'), ('2 хв 58 с', 'Середній час оплати')]
        feats = [('shield', 'Перевірений мерчант', 'ID, телефон і пошта підтверджені з 2023 року. Депозит 200 USDT на OKX.'),
                 ('bolt', 'Швидкий реліз', 'USDT надходить за кілька хвилин після оплати.'),
                 ('lock', 'Захист ескроу', 'OKX тримає крипту, доки угоду не завершено.'),
                 ('chat', 'Жива підтримка', 'Відповідаю особисто, з 8:00 до 22:00 за Києвом.')]
        steps = [('01', 'Відкрийте мій профіль', 'Знайдіть TransferCrypto на OKX P2P за кнопкою на цій сторінці.'),
                 ('02', 'Створіть ордер', 'Оберіть оголошення, суму та спосіб оплати.'),
                 ('03', 'Оплатіть і отримайте', 'Підтвердіть оплату, і USDT надійде з ескроу.')]
        body = f'''<main id="main">
<section class="hero"><div class="wrap">
<p class="kicker"><span class="dot" aria-hidden="true"></span>Супермерчант · OKX P2P</p>
<h1 class="display">Купуйте USDT.<br><span class="muted">Просто й безпечно.</span></h1>
<p class="lead">Перевірений мерчант. Ескроу на кожній угоді. USDT за лічені хвилини.</p>
<div class="actions"><a class="btn btn-dark btn-lg" {ext(OKX)}>Купити USDT на OKX ↗</a><a class="btn btn-outline btn-lg" href="#contact">Написати мені</a></div>
</div></section>
<section class="wrap" aria-label="Ключові показники">
<div class="stats">{''.join(f'<div class="stat"><p class="v">{v}</p><p class="l">{l}</p></div>' for v, l in stats)}</div>
<p class="source">Джерело: профіль OKX P2P, {UPDATED['uk']} · <a {ext(OKX)}>Перевірити ↗</a></p>
<div class="center"><a class="btn btn-outline" href="{rp}">Звіт за 3 роки продажів →</a></div>
</section>
<section id="why" class="section"><div class="wrap">
<h2 class="h2">Чому зі мною</h2>
<div class="features">{''.join(f'<div class="feature"><div class="icon">{icon(i)}</div><h3>{h}</h3><p>{d}</p></div>' for i, h, d in feats)}</div>
</div></section>
<section class="section"><div class="wrap split">
<div><h2 class="h3">Способи оплати</h2>
<div class="row top" style="margin-top:24px"><span style="font-weight:500">Картка українського банку</span><span class="mono" style="font-size:13px;color:#555">UAH</span></div>
<p class="note">Доступні банки вказані в моєму оголошенні на OKX.</p></div>
<div><h2 class="h3">Як це працює</h2>
<ol class="steps">{''.join(f'<li><span class="n">{n}</span><div><b>{h}</b><span class="d">{d}</span></div></li>' for n, h, d in steps)}</ol></div>
</div></section>
<section id="reviews" class="section"><div class="wrap">
<div class="head-row"><div><h2 class="h2">Відгуки клієнтів</h2><p class="sub">1 082 позитивні відгуки на OKX P2P. Ось кілька найкращих.</p></div>
<a class="btn btn-outline" href="{rv}">Усі {len(REVIEWS)} відгуків →</a></div>
<div class="reviews">{best}</div>
<p class="note"><a {ext(OKX)}>Профіль на OKX ↗</a></p>
</div></section>
<section id="contact" class="section"><div class="wrap"><div class="contact">
<h2>Є питання? Пишіть.</h2>
<p>Усі угоди проходять лише на OKX P2P. Я ніколи не прошу оплатити поза платформою.</p>
<div class="actions" style="margin-top:32px"><a class="btn btn-dark" {ext(OKX)}>Купити на OKX ↗</a><a class="btn btn-light" {ext(TG['uk'])}>Telegram ↗</a><a class="btn btn-light" {ext(IG['uk'])}>Instagram ↗</a></div>
</div></div></section>
</main>
'''
    return head(lang, 'home', t['home_title'], t['home_desc']) + nav(lang, 'home') + body + footer(lang)

# ---------------------------------------------------------------- reviews pages
def reviews(lang):
    t = T[lang]; here = PAGES[(lang, 'reviews')]
    cards = '\n'.join(review_html(r, lang) for r in REVIEWS)
    if lang == 'en':
        kick, h1 = 'Reviews · OKX P2P', 'What customers say'
        sub = (f'{len(REVIEWS)} reviews with a written comment, selected from 1,082 positive reviews on OKX P2P. '
               'Reviews in Ukrainian and Russian are translated, with the original underneath. Emojis removed.')
        live = 'Live profile on OKX (in Ukrainian) ↗'
    else:
        kick, h1 = 'Відгуки · OKX P2P', 'Відгуки клієнтів'
        sub = (f'{len(REVIEWS)} відгуків з коментарями з 1 082 позитивних відгуків на OKX P2P. '
               'Відгуки російською та англійською перекладено, оригінал — під перекладом. Емодзі прибрано.')
        live = 'Профіль на OKX ↗'
    body = f'''<main id="main" class="wrap">
<section class="page-head">
<p class="kicker">{kick}</p>
<h1 class="display">{h1}</h1>
<div class="row2"><p>{sub}</p><a {ext(OKX)}>{live}</a></div>
</section>
<section class="masonry" aria-label="{h1}">
{cards}
</section>
</main>
'''
    return head(lang, 'reviews', t['reviews_title'], t['reviews_desc']) + nav(lang, 'reviews') + body + footer(lang)

# ---------------------------------------------------------------- report pages
MON = {'en': ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
       'uk': ['січ','лют','бер','квіт','трав','черв','лип','серп','вер','жовт','лист','груд']}

def report(lang):
    t = T[lang]; here = PAGES[(lang, 'report')]
    a = rel(here, 'assets/')
    M, O, RT = REPORT['months'], REPORT['orders'], REPORT['rate']
    n = len(M)
    labels = [f"{MON[lang][int(m[5:]) - 1]} {m[:4]}" for m in M]
    # line chart geometry
    x0, x1, ymin, ymax = 48, 990, 38, 50
    X = lambda i: round(x0 + i * (x1 - x0) / (n - 1), 1)
    Y = lambda r: round(280 - (r - ymin) / (ymax - ymin) * 264, 1)
    pts = [dict(x=X(i), y=Y(RT[i]), label=labels[i], value=num(RT[i], lang)) for i in range(n)]
    path = ' '.join(('M' if i == 0 else 'L') + f"{p['x']} {p['y']}" for i, p in enumerate(pts))
    grid = ''.join(f'<line x1="48" x2="990" y1="{Y(v)}" y2="{Y(v)}" stroke="#EFEFEF"/><text x="40" y="{Y(v) + 4}" text-anchor="end" font-size="12" fill="#6B6B6B" font-family="Geist Mono, monospace">{v}</text>' for v in (40, 42, 44, 46, 48))
    marks = ''
    for i in (0, 14, 22, n - 1):
        p = pts[i]; ty = p['y'] + (20 if i in (0, 22) else -12)
        tx, anchor = (p['x'] + 8, 'start') if i == 0 else (p['x'], 'middle')
        marks += f'<circle cx="{p["x"]}" cy="{p["y"]}" r="4" fill="#111" stroke="#fff" stroke-width="2"/><text x="{tx}" y="{ty}" text-anchor="{anchor}" font-size="12" fill="#111" font-family="Geist Mono, monospace">{p["value"]}</text>'
    cw = (x1 - x0) / (n - 1)
    hits = ''.join(f'<rect class="hit" data-i="{i}" x="{round(p["x"] - cw / 2, 1)}" y="0" width="{round(cw, 1)}" height="300" fill="transparent"/>' for i, p in enumerate(pts))
    last = pts[-1]
    years = ''.join(f'<span style="left:{(i + 0.5) / n * 100:.2f}%">{y}</span>' for i, y in ((2, 2024), (14, 2025), (26, 2026)))
    years_line = ''.join(f'<span style="left:{(X(i) / 1000) * 100:.2f}%">{y}</span>' for i, y in ((2, 2024), (14, 2025), (26, 2026)))
    bars = ''.join(
        f'<div class="col{" partial" if i == n - 1 else ""}" tabindex="0" data-label="{labels[i]}" data-value="{O[i]}" aria-label="{labels[i]}: {O[i]}"><i style="height:{O[i] / 200 * 100:.1f}%"></i></div>'
        for i in range(n))
    W = REPORT['weekday_orders']; wmax = max(W)
    days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'] if lang == 'en' else ['Пн','Вт','Ср','Чт','Пт','Сб','Нд']
    week = ''.join(f'<div>{num(w, lang, 0)}<i style="height:{w / wmax * 170:.0f}px"></i></div>' for w in W)
    total = sum(O)
    szl = ['Up to 2,000', '2,001–5,000', '5,001–10,000', 'Over 10,000'] if lang == 'en' else ['До 2 000', '2 001–5 000', '5 001–10 000', 'Понад 10 000']
    sizes = ''
    for lab, s in zip(szl, REPORT['order_sizes']):
        so = s['orders'] / total * 100; sv = s['share_of_value_pct']
        sizes += (f'<div class="size"><p>{lab} UAH</p>'
                  f'<div class="b"><i style="width:{so / 50 * 85:.1f}%;background:#A3A3A3"></i>{num(so, lang, 1)}%</div>'
                  f'<div class="b"><i style="width:{sv / 50 * 85:.1f}%;background:#111"></i>{num(sv, lang, 1)}%</div></div>')
    rows = ''.join(f'<tr><td>{labels[i]}</td><td class="r">{O[i]}</td><td class="r">{num(RT[i], lang)}</td></tr>' for i in range(n))
    if lang == 'en':
        S = dict(kick='Report · 11 Nov 2023 – 6 Dec 2026', h1='3 years of P2P sales,<br><span class="muted">in numbers.</span>',
          lead='What three years of selling USDT for hryvnia on OKX P2P look like: how often customers buy, when, in what sizes, and how often they come back.',
          pdf='TransferCrypto-report-EN.pdf', pdfb='Download PDF',
          stats=[('2,889', 'completed sell orders'), ('+23.5%', 'selling rate, Nov 2023 → Dec 2026'), ('31%', 'of orders from returning customers'), ('4 min', 'median order time')],
          rateH='Selling rate', rateS='Monthly average, UAH per USDT. Hover to see each month.', rateU='UAH per USDT',
          ordH='Orders per month', ordS='Completed sell orders. Hover or tab through the bars to see each month.', ordU='orders', partial='Dec 2026: partial month',
          weekH='Orders by day of week', weekS=f'All {total:,} orders, grouped by weekday.',
          sizeH='Order sizes', sizeS='Orders over 10,000 UAH are 9% of orders but 41% of the value.', so='Share of orders', sv='Share of value',
          tkH='Takeaways', take=['About a third of orders (31%) come from returning customers. Reliability is what brings people back.',
            'The selling rate rose from 39.00 to 48.16 UAH per USDT (+23.5%), largely tracking the market and the hryvnia.',
            'Orders over 10,000 UAH are 9% of orders but 41% of the value, while small orders make up the bulk of the count.',
            'Demand is uneven: busy stretches in mid-2024 and autumn 2026, quieter months in between. Friday is the busiest day.'],
          table='View monthly data as a table', th=('Month', 'Orders', 'Avg rate (UAH)'),
          note='Data: my OKX P2P order exports, 11 Nov 2023 – 6 Dec 2026. Completed USDT sales for UAH only. Average rate = UAH received ÷ USDT sold. December 2026 is a partial month.')
    else:
        S = dict(kick='Звіт · 11.11.2023 – 06.12.2026', h1='3 роки продажів на P2P<br><span class="muted">у цифрах.</span>',
          lead='Як виглядають три роки продажу USDT за гривні на OKX P2P: як часто клієнти купують, коли, на які суми і як часто повертаються.',
          pdf='TransferCrypto-report-UA.pdf', pdfb='Завантажити PDF',
          stats=[('2 889', 'виконаних угод'), ('+23,5%', 'зміна курсу, листопад 2023 → грудень 2026'), ('31%', 'угод від постійних клієнтів'), ('4 хв', 'медіанний час угоди')],
          rateH='Курс продажу', rateS='Середній за місяць, UAH за USDT. Наведіть, щоб побачити кожен місяць.', rateU='UAH за USDT',
          ordH='Угоди за місяць', ordS='Виконані угоди. Наведіть або перейдіть клавішею Tab, щоб побачити кожен місяць.', ordU='угод', partial='Грудень 2026: неповний місяць',
          weekH='Угоди за днями тижня', weekS=f'Усі {num(total, lang, 0)} угод за днями тижня.',
          sizeH='Розмір угод', sizeS='Угоди понад 10 000 UAH — це 9% угод, але 41% суми.', so='Частка угод', sv='Частка суми',
          tkH='Коротко про головне', take=['Майже третина угод (31%) — від клієнтів, які повертаються.',
            '2 889 виконаних угод з листопада 2023 року.', 'Медіанний час угоди — 4 хвилини.',
            'Найбільше угод у п’ятницю, найменше — у неділю.'],
          table='Показати дані таблицею', th=('Місяць', 'Угоди', 'Сер. курс (UAH)'),
          note='Дані: експорт угод OKX P2P, 11.11.2023 – 06.12.2026. Лише виконані продажі USDT за UAH. Середній курс = отримані UAH ÷ продані USDT. Грудень 2026 — неповний місяць.')
    body = f'''<main id="main" class="wrap">
<section class="page-head">
<p class="kicker">{S['kick']}</p>
<h1 class="display">{S['h1']}</h1>
<div class="row2"><p>{S['lead']}</p>
<a class="btn btn-outline" href="{a}pdf/{S['pdf']}" download><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>{S['pdfb']}</a></div>
</section>
<div class="stats">{''.join(f'<div class="stat"><p class="v">{v}</p><p class="l">{l}</p></div>' for v, l in S['stats'])}</div>

<section class="chart">
<h2 class="h3">{S['rateH']}</h2><p class="sub">{S['rateS']}</p>
<p class="readout" id="rate-out" aria-live="polite"><strong>{last['label']}</strong> · {last['value']} {S['rateU']}</p>
<svg class="linechart" viewBox="0 0 1000 300" role="img" aria-label="{S['rateH']}: {pts[0]['value']} → {last['value']} {S['rateU']}" data-line="rate-out" data-unit="{S['rateU']}" data-points='{json.dumps(pts, ensure_ascii=False)}'>
{grid}
<path d="{path}" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
{marks}
<line class="cross" x1="{last['x']}" x2="{last['x']}" y1="16" y2="280" stroke="#BDBDBD" stroke-dasharray="3 3"/>
<circle class="hover-dot" cx="{last['x']}" cy="{last['y']}" r="5" fill="#111" stroke="#fff" stroke-width="2"/>
{hits}
</svg>
<div class="years" aria-hidden="true">{years_line}</div>
</section>

<section class="chart">
<h2 class="h3">{S['ordH']}</h2><p class="sub">{S['ordS']}</p>
<p class="readout" id="ord-out" aria-live="polite"><strong>{labels[-1]}</strong> · {O[-1]} {S['ordU']}</p>
<div class="bars" data-bars="ord-out" data-unit="{S['ordU']}">{bars}</div>
<div class="years" aria-hidden="true">{years}</div>
<p class="legend"><span><i class="sw" style="background:#A3A3A3"></i>{S['partial']}</span></p>
</section>

<section class="chart split">
<div><h2 class="h3">{S['weekH']}</h2><p class="sub" style="margin-bottom:28px">{S['weekS']}</p>
<div class="week">{week}</div>
<div class="weekdays">{''.join(f'<span>{d}</span>' for d in days)}</div></div>
<div><h2 class="h3">{S['sizeH']}</h2><p class="sub">{S['sizeS']}</p>
<p class="legend" style="margin-bottom:16px"><span><i class="sw" style="background:#A3A3A3"></i>{S['so']}</span><span><i class="sw" style="background:#111"></i>{S['sv']}</span></p>
{sizes}</div>
</section>

<section class="takeaways">
<h2 class="h3">{S['tkH']}</h2>
<ol>{''.join(f'<li>{x}</li>' for x in S['take'])}</ol>
</section>

<details><summary>{S['table']}</summary>
<div class="table-wrap"><table>
<thead><tr><th>{S['th'][0]}</th><th class="r">{S['th'][1]}</th><th class="r">{S['th'][2]}</th></tr></thead>
<tbody>{rows}</tbody></table></div>
</details>
<p class="fineprint">{S['note']}</p>
<div style="height:56px"></div>
</main>
'''
    return (head(lang, 'report', t['report_title'], t['report_desc']) + nav(lang, 'report') + body
            + footer(lang, f'<script src="{a}js/charts.js" defer></script>\n'))

# ---------------------------------------------------------------- write
def write(path, text):
    full = os.path.join(SITE, path, 'index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)

for lang in ('uk', 'en'):
    write(PAGES[(lang, 'home')], home(lang))
    write(PAGES[(lang, 'reviews')], reviews(lang))
    write(PAGES[(lang, 'report')], report(lang))

with open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in PAGES.values():
        f.write(f'  <url><loc>{DOMAIN}/{p}</loc></url>\n')
    f.write('</urlset>\n')
with open(os.path.join(SITE, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
with open(os.path.join(SITE, '404.html'), 'w', encoding='utf-8') as f:
    f.write(head('uk', 'home', 'Сторінку не знайдено – TransferCrypto', 'Сторінку не знайдено.').replace('href="assets/', 'href="/assets/')
            + '<main id="main" class="wrap" style="padding:120px 24px;text-align:center"><p class="kicker">404</p>'
              '<h1 class="display" style="font-size:56px">Сторінку не знайдено</h1><p class="lead" lang="en">Page not found.</p>'
              '<div class="actions"><a class="btn btn-dark" href="/">На головну</a><a class="btn btn-outline" href="/en/" lang="en">English</a></div></main></body></html>\n')
print('Built', len(PAGES), 'pages into', SITE)
