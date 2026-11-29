# About page: builds home/about/index.html from the saved original (about-src.html) plus new sections.
# Order: our story (particle ambulance) - why Arogyati - vision & mission - team - advanced modalities - history - testimonials - contact - next page.
import io, re, os, json
R = os.path.dirname(os.path.abspath(__file__)) + '/../../home/'
src = io.open(os.path.dirname(os.path.abspath(__file__)) + '/about-src.html', encoding='utf8').read()
home = io.open(R + '../tools/new-concept/home-src.html', encoding='utf8').read()
hfinal = io.open(R + 'home-final/index.html', encoding='utf8').read()
sec = lambda h, cls: re.search(r'<section class="' + cls + r'"[^>]*>.*?</section>', h, re.S).group(0)

ARROW = '<svg class="az-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
PHONE = '<svg class="az-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'

# ---- our story: four stops of the ambulance
STORY = ('<section class="abs" id="top" aria-label="Our story"><div class="abs__pin">'
  '<canvas class="abs__gl" aria-hidden="true"></canvas><div class="abs__veil" aria-hidden="true"></div>'
  '<div class="az-wrap abs__ui">'
  '<nav class="ph__crumb abs__crumb" aria-label="Breadcrumb"><a href="/home/">Home</a><i></i><span>About</span></nav>'
  '<div class="abs__beats">'
  '<article class="abs__beat is-on" aria-hidden="false">'
  '<h1 class="abs__h" data-ph-h1>First big private clinic in <em>Kolhapur.</em></h1>'
  '<p class="abs__p">A well equipped physiotherapy centre with ultra modern German technologies, working for a holistic approach.</p>'
  '<ul class="abs__stats"><li><b>2007</b><span>To present</span></li><li><b>18 yrs</b><span>Own private set up</span></li><li><b>12+8</b><span>Physios + assistants</span></li></ul>'
  '</article>'
  '<article class="abs__beat" aria-hidden="true">'
  '<h2 class="abs__h">Physiotherapy <em>at home.</em></h2>'
  '<p class="abs__p">Physiotherapy services for hospitalised and bedridden patients, at home.</p>'
  '</article>'
  '<article class="abs__beat" aria-hidden="true">'
  '<h2 class="abs__h">Hospital <em>visits.</em></h2>'
  '<p class="abs__p">Staff has experience not only working under a private set up but also in multi-specialty hospital and home visit.</p>'
  '</article>'
  '<article class="abs__beat" aria-hidden="true">'
  '<h2 class="abs__h">On call, <em>at your door.</em></h2>'
  '<p class="abs__p">When a patient cannot come to the clinic, our van brings the physiotherapist home. Call us, and we come to you.</p>'
  '<ul class="abs__tags"><li>Home visits</li><li>Hospital visits</li><li>Bedridden patients</li></ul>'
  f'<a class="hx-pill hx-pill--dark abs__cta" href="tel:+919420294219" data-az-magnetic>Request a home visit<span class="hx-pill__ic">{PHONE}</span></a>'
  '</article>'
  '</div>'
  '<ol class="abs__prog" aria-hidden="true"><li class="is-on is-now"><i></i>The clinic</li><li><i></i>On the road</li><li><i></i>Hospital</li><li><i></i>At home</li></ol>'
  '<p class="abs__hint" aria-hidden="true">Scroll</p>'
  '</div></div></section>')

# ---- vision & mission (copy from the Team and About pages)
VM = ('<section class="avm" id="vision" aria-label="Vision and mission"><div class="avm__pin"><div class="az-wrap avm__grid">'
  '<div class="avm__copy"><div class="avm__items">'
  '<article class="avm__item is-on" aria-hidden="false"><h2 class="avm__h">Our <em>vision.</em></h2>'
  '<p class="avm__big">Arogyati aims to achieve big, vision of Arogyati is to serve society.</p>'
  '<p class="avm__p">Believe in quality than quantity.</p></article>'
  '<article class="avm__item" aria-hidden="true"><h2 class="avm__h">Our <em>mission.</em></h2>'
  '<p class="avm__big">Working for wellness and making societal wellness accessible to all.</p>'
  '<p class="avm__p">Spread physio awareness, and provide advanced treatments.</p>'
  '<ul class="avm__list"><li>Our charges to patients are affordable.</li><li>We are focused to get you results.</li><li>We take the work seriously.</li></ul></article>'
  '</div><div class="avm__ticks" aria-hidden="true"><i class="is-on"></i><i></i></div></div>'
  '<div class="avm__stage"><canvas class="avm__cv" aria-hidden="true"></canvas></div>'
  '</div></div></section>')

# ---- team: the two doctors as cards, everyone else as the homepage list
TXH = sec(home, 'tx')
head = re.search(r'<div class="tx__head">.*?</div>\s*</div>\s*</div>', TXH, re.S).group(0)
rows = re.findall(r'<li class="tx-row".*?</li>', TXH, re.S)
FDR = [
  dict(chip='28 years in practice', role='Physiotherapist, osteopathy &amp; manual therapy', tl=[
    ('1997', 'Graduated in physiotherapy', 'Government Medical College, Nagpur'),
    ('11 years', 'Physiotherapist with the Rotary Club', ''),
    ('Own clinic', 'Opened the Institute of Physiotherapy and Rehabilitation', 'Shahupuri, Kolhapur, going strong till now'),
    ('2022', 'Fellowship in Osteopathy and Manipulative Therapy (FOMT)', 'and a Diploma in Osteopathy, Ontario University, Canada'),
  ]),
  dict(chip='MPT, Neurological Science', role='Neuro physiotherapist', tl=[
    ('2021', 'Bachelor of Physiotherapy', 'Acharya Institute of Physiotherapy, Rajiv Gandhi University, Bangalore'),
    ('2023', 'Master of Physiotherapy, Neurological Science', 'Goutam College of Physiotherapy, Rajiv Gandhi University, Bangalore'),
    ('Workshops', 'FIMT (Federation of Indian Manual Therapy) and Matrix Rhythm Therapy', ''),
    ('1.5 years', 'Clinical experience', ''),
  ]),
]
def card(r, k):
    name = re.search(r'tx-row__n"><span>([^<]*)', r).group(1)
    img = re.search(r'data-img="([^"]*)"', r).group(1)
    f = FDR[k]
    tl = ''.join(f'<li><b>{y}</b><span>{t}' + (f'<small>{s}</small>' if s else '') + '</span></li>' for y, t, s in f['tl'])
    return (f'<article class="fdr-card"><figure class="fdr-card__ph"><img src="{img}" alt="{name}" width="600" height="750" loading="lazy" decoding="async">'
            f'<span class="fdr-card__chip"><i aria-hidden="true"></i>{f["chip"]}</span>'
            f'<figcaption class="fdr-card__cap"><h3 class="fdr-card__n">{name}</h3><p class="fdr-card__r">{f["role"]}</p></figcaption></figure>'
            f'<ol class="fdr-card__tl">{tl}</ol></article>')
TEAM = ('<section class="tx abt" id="team"><div class="az-wrap">' + head +
        '<div class="fdr">' + card(rows[0], 0) + card(rows[1], 1) + '</div>'
        '<ol class="tx__list">' + ''.join(rows[2:]) + '</ol></div></section>')

MDX = sec(hfinal, 'mdx')
WY, HX2, ST, CX, PN = sec(src, 'wy'), sec(src, 'hx2'), sec(src, 'st'), sec(src, 'cx'), sec(src, 'pn')
PIN_SVG = '<svg class="az-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
def unit(n, main=False):
    if main:
        body = ('<h3>Main centre</h3><p class="abu__area">Shahupuri, Kolhapur</p>'
                '<p class="abu__addr">766 E Mahalaxmi Arcade, Shahupuri Main Road. Monday to Saturday, 10 am – 2 pm &amp; 4 pm – 7 pm.</p>'
                '<div class="abu__links"><a href="https://www.google.com/maps/search/?api=1&amp;query=Arogyati+Mahalaxmi+Arcade+Shahupuri+Kolhapur" target="_blank" rel="noopener">' + PIN_SVG + 'Directions</a>'
                '<a href="tel:+919420294219">' + PHONE + 'Call</a></div>')
    else:
        body = ('<h3>Unit ' + n + '</h3><p class="abu__area">Kolhapur</p><span class="abu__soon">Details coming soon</span>'
                '<div class="abu__links"><a href="tel:+919420294219">' + PHONE + 'Call to know more</a></div>')
    return ('<li class="abu__item' + (' abu__item--main' if main else '') + '"><i class="abu__pin" aria-hidden="true"></i>'
            '<article class="abu__card"><span class="abu__n" aria-hidden="true">' + n + '</span>' + body + '</article></li>')
UNITS = ('<section class="abu" aria-label="Our units in Kolhapur"><div class="az-wrap">'
  '<div class="abu__head"><h2 class="abu__h2">Five units, <em>across Kolhapur.</em></h2>'
  '<p class="abu__sub">One team and one standard of care, from our main centre at Shahupuri to the units closer to where you live.</p></div>'
  '<div class="abu__track"><svg class="abu__route" aria-hidden="true" preserveAspectRatio="none"><path class="abu__base"/><path class="abu__prog"/>'
  '<g class="abu__van" style="opacity:0"><circle r="11"/><path d="M-1.6-6h3.2v4.4H6v3.2H1.6V6h-3.2V1.6H-6v-3.2h4.4z"/></g></svg>'
  '<ol class="abu__list">' + unit('01', True) + ''.join(unit(f'0{i}') for i in range(2, 6)) + '</ol></div></div></section>')
MAIN = '\n'.join([STORY, UNITS, WY, VM, TEAM, MDX, HX2, ST, CX, PN])

h = src
a = h.index('<main id="main" class="pg pg--about">'); a = h.index('>', a) + 1; b = h.index('</main>', a)
h = h[:a] + '\n' + MAIN + '\n' + h[b:]
h = re.sub(r'<link rel="stylesheet" href="/home/css/pages\.css\?v=\d+">', lambda m: m.group(0) + '\n<link rel="stylesheet" href="/home/css/hf.css?v=36">\n<link rel="stylesheet" href="/home/css/about.css?v=9">\n<link rel="stylesheet" href="/home/css/fdr.css?v=1">', h, count=1)
h = re.sub(r'/home/js/home\.js\?v=\d+', '/home/js/home.js?v=84', h)
h = re.sub(r'/home/css/home\.css\?v=\d+', '/home/css/home.css?v=143', h)
h = re.sub(r'(<script src="/home/js/pages\.js\?v=\d+" defer></script>)', r'\1\n<script src="/home/js/mdx.js?v=2" defer></script>\n<script src="/home/js/ab-vm.js?v=3" defer></script>\n<script src="/home/js/ab-units.js?v=1" defer></script>\n<script src="/home/js/fdr.js?v=1" defer></script>\n<script type="module" src="/home/js/ab-story.js?v=5"></script>', h, count=1)
assert 'ab-story.js' in h and 'about.css' in h and 'class="abs"' in h and 'class="mdx"' in h and 'az-foot' in h
io.open(R + 'about/index.html', 'w', encoding='utf8').write(h)
print('ok', len(h), 'team rows', len(rows))
