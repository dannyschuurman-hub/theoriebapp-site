"""Lijstpagina "10 bordvragen met een addertje" (NL), /bordvragen/.

Inhoud staat in _v2/bordvragen.json: antwoord en bron komen uit vragen.json van de live app 1.0.3,
vraag en addertje zijn eigen zinnen. Staat in de sitemap en in llms.txt (voorstel dagploeg 30-11); nog niet gelinkt vanuit de site.
"""
import json, html
from pathlib import Path

PAD = '/bordvragen/'
# Zelfde bestand als content/team/proef-tb-borden-2311/lijst/BORDEN-theorie-b.pdf
PDF = '/assets/bordvragen/10-bordvragen-theorie-b.pdf'
# Campagnelink voor deze pagina (App Store Connect, campagne site-borden)
STORE = 'https://apps.apple.com/nl/app/apple-store/id6834047508?pt=129787946&amp;ct=site-borden&amp;mt=8'
TITEL = '10 bordvragen met een addertje | Theorie B'
META = 'Tien vragen over verkeersborden voor je theorie-examen auto, elk met het antwoord, het addertje en de bron. Kies eerst zelf en kijk dan verder.'


def esc(s): return html.escape(str(s), quote=True)


def kaart(n, totaal, v):
    return f'''<li class="bord-vraag" id="vraag-{n}"><div class="bord-beeld"><img src="/assets/bordvragen/{v['bord']}.png" width="800" height="800" alt="{esc(v['alt'])}"{' loading="lazy"' if n > 2 else ''}></div><div class="bord-tekst"><p class="kicker">Vraag {n} van {totaal}</p><h2>{esc(v['kop'])}</h2><p class="bord-q">{esc(v['vraag'])}</p><div class="bord-antwoord"><p class="bord-ja">{esc(v['antwoord'])}</p><p>{esc(v['addertje'])}</p></div><p class="bord-bron">Bron: {esc(v['bron'])}</p></div></li>'''


def bouw(head, nav, foot, T, base):
    vragen = json.loads(Path('_v2/bordvragen.json').read_text(encoding='utf-8'))['vragen']
    t = dict(T['nl'], store=STORE)
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': '10 bordvragen met een addertje', 'url': base + PAD,
          'inLanguage': 'nl', 'numberOfItems': len(vragen),
          'itemListElement': [{'@type': 'ListItem', 'position': n, 'url': f'{base}{PAD}#vraag-{n}',
                               'item': {'@type': 'Question', 'name': v['vraag'],
                                        'acceptedAnswer': {'@type': 'Answer', 'text': v['antwoord'] + ' ' + v['addertje']}}}
                              for n, v in enumerate(vragen, 1)]}
    ldtag = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>'
    s = head(t, TITEL, META, PAD, None, '<link rel="stylesheet" href="/bordvragen.css">' + ldtag)
    s += '<body class="magazine bordvragen"><a class="skip" href="#main">Naar de inhoud</a>' + nav(t) + '<main id="main">'
    s += ('<section class="bord-kop"><p class="kicker">De lijst</p><h1>10 bordvragen met een addertje</h1>'
          '<p class="bord-kort"><strong>Kort antwoord:</strong> kijk voor wie het bord geldt, wat je wilt doen en welke andere regels op die plek gelden.</p>'
          '<p>Kies eerst zelf. Onder elke vraag staan het antwoord, het addertje en de bron. '
          'Sla de pagina op en neem de vragen vlak voor je examen nog eens door.</p></section>')
    s += '<ol class="bord-lijst">' + ''.join(kaart(n, len(vragen), v) for n, v in enumerate(vragen, 1)) + '</ol>'
    mb = f'{Path("." + PDF).stat().st_size / 1_000_000:.1f}'.replace('.', ',')
    s += ('<section class="bord-pdf"><h2>De 10 bordvragen als pdf</h2><p>Bij elke vraag vind je het antwoord, het addertje en de bron.</p>'
          f'<a href="{PDF}" download>Download de pdf ({mb} MB)</a></section>')
    s += (f'<section class="mag-cta"><div><p class="kicker">Verder oefenen</p><h2>Oefen ze allemaal in de app.</h2>'
          f'<p>225 eigen oefenvragen, elk met uitleg en een bron.</p><p class="cta-small">Theorie B voor iPhone · Onafhankelijk van het CBR</p></div>'
          f'<a href="{STORE}"><img src="/assets/appstore-nl.svg" width="180" height="60" alt="Download in de App Store"></a></section>')
    s += '</main>' + foot(t) + '</body></html>\n'
    p = Path('.' + PAD + 'index.html'); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding='utf-8')
