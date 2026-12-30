#!/usr/bin/env python3
"""Maakt films.html en nl/films.html. Nieuwe film toevoegen:
1. webversie in filmpjes/<naam>.mp4 (720x1280, faststart) en poster filmpjes/<naam>.webp
2. regel toevoegen in FILMS, daarna: python3 scripts/maak-films-pagina.py
Menu, footer en scripts komen uit ai-visibility-curacao.html."""
import datetime, html, json, re

B = 'https://www.funkiness.ai'
# naam, duur in seconden, datum op de site, EN titel, EN tekst, NL titel, NL tekst
FILMS = [
 ('santa-marketing-scan', 15, '2026-12-30', 'Santa does a marketing scan', 'Santa scans everything on the street in Curaçao. The goat\'s snack bar has no plan and gets a zero. And then he gets to our Jeep, with the panther on the roof.',
  'De kerstman doet een marketingscan', 'De kerstman scant alles wat er op straat staat op Curaçao. De snackbar van de geit heeft geen plan en krijgt een nul. En dan komt hij bij onze Jeep, met de panter op het dak.'),
 ('sleigh-the-ride-elan', 54, '2026-12-30', 'Sleigh the Ride, for Elan Gym &amp; Wellness', 'Rudolph is out of shape, and Christmas is in a couple of days. So he has to get on the spinning bike.',
  'Sleigh the Ride, voor Elan Gym &amp; Wellness', 'Rudolph heeft geen conditie en het is bijna kerst. Dus moet hij op de spinningfiets.'),
 ('panthers-brand-kitchen', 28, '2026-12-30', 'The panther\'s brand kitchen', 'Today\'s recipe: one boring business. Add chili, lime and a splash of Blue Curaçao, and turn up the heat.',
  'De panter kookt een merk', 'Het recept van vandaag: één saai bedrijf. Doe er peper, limoen en een scheut Blue Curaçao bij en zet het vuur hoog.'),
 ('nobody-falls-in-love-with-a-logo', 27, '2026-12-30', 'Nobody falls in love with a logo', 'So give your business a face. Camera shy? Hire a sidekick, just like Daisy did. This one has no sound.',
  'Niemand wordt verliefd op een logo', 'Dus geef je bedrijf een gezicht. Durf je niet voor de camera? Neem een hulpje, net als Daisy. Deze is zonder geluid.'),
 ('stalking-my-competitor', 23, '2026-12-30', '11 PM, stalking my competitor', 'Go read the questions people ask under their posts. Every question is an idea for a post of your own.',
  '11 uur \'s avonds, even gluren bij de concurrent', 'Lees de vragen die mensen onder hun posts zetten. Elke vraag is een idee voor een eigen post.'),
 ('wheres-the-panther', 31, '2026-12-30', 'Where\'s the panther today?', 'A drive through town in the Jeep. Guess the street, and get five tips to help people find your door.',
  'Waar is de panter vandaag?', 'Een ritje met de Jeep door de stad. Raad de straat en krijg vijf tips waarmee mensen jouw voordeur vinden.'),
 ('in-love-with-a-street', 30, '2026-12-30', 'In love with a street', 'Breedestraat in Otrobanda, every single color of it, all the way to the Handelskade.',
  'Verliefd op een straat', 'De Breedestraat in Otrobanda, met al die kleuren, helemaal tot aan de Handelskade.'),
 ('juliana-bridge', 30, '2026-12-30', 'So steep, you only see sky', 'Over the Queen Juliana Bridge in the Jeep. Seatbelt on, and don\'t look down.',
  'Zo steil dat je alleen lucht ziet', 'Met de Jeep over de Julianabrug. Gordel om en niet naar beneden kijken.'),
]
F = {f[0]: f for f in FILMS}
T = {
 'en': dict(title='Videos & Reels Made on Curaçao | FUNkiness!', desc='Watch the videos and Reels FUNkiness! makes on Curaçao: a panther who cooks, a reindeer on a spinning bike and the Jeep on the Juliana Bridge.',
  kicker='FUNKY FILMS · CURAÇAO', h1='Videos and Reels made on&nbsp;Curaçao', h2=('Grab some', 'popcorn.'),
  tag='These are the films we make. For ourselves and for others, all on Curaçao. With a panther, a goat, a reindeer and one very patient Jeep. Click one and it starts to play.',
  cta1='I want one too', cta2='See all films', gh=('Which one do you', 'watch&nbsp;first?'), gp='They\'re all short, so you can watch more than one.',
  ek='MADE FOR ELAN GYM &amp; WELLNESS', eh=('Rudolph has to', 'get in&nbsp;shape.'),
  ep=['Elan Gym &amp; Wellness on Curaçao had a Christmas spinning class on December 23, 2026. You can put that on a poster. Or you can put a reindeer on a bike.', 'We filmed at the gym and came up with the story, the reindeer and the jokes. Rudolph was made with AI. The instructor, the bikes and the sweat are real.'],
  fh='Questions about video on&nbsp;Curaçao', faq=[
   ('Can FUNkiness! make a video for my business on Curaçao?', 'Yes. We come up with the idea, film at your place on Curaçao and do the editing. On Aruba and Bonaire you film with your phone, and we do the rest online.'),
   ('Do you use AI in your videos?', 'Yes, often. Try filming a panther who cooks or a reindeer on a spinning bike. But if the video is about your business, we film your people and your place for real.'),
   ('Do I have to be on camera?', 'No. We can also film your work, your place or your product. But people like to see who they\'re buying from, so we\'ll probably ask you anyway.'),
   ('What does a video cost?', 'That depends on the idea and how much we have to film. Tell us what you\'d like to spend, and you\'ll get a quote before we start.')],
  ch=('What\'s your', 'film&nbsp;about?'), cp='You don\'t need to have an idea yet. Tell us what you do, and we\'ll come up with one.', q='Get a quote', book='Book your free session', meer='Watch all our films'),
 'nl': dict(title='Video\'s en Reels, gemaakt op Curaçao | FUNkiness!', desc='Bekijk de video\'s en Reels die FUNkiness! op Curaçao maakt: een panter die kookt, een rendier op de spinningfiets en de Jeep op de Julianabrug.',
  kicker='FUNKY FILMS · CURAÇAO', h1='Video\'s en Reels, gemaakt op&nbsp;Curaçao', h2=('Pak er wat', 'popcorn&nbsp;bij.'),
  tag='Dit zijn de films die we maken. Voor onszelf en voor anderen, allemaal op Curaçao. Met een panter, een geit, een rendier en een Jeep met heel veel geduld. Klik erop en hij begint.',
  cta1='Zo\'n film wil ik ook', cta2='Bekijk alle films', gh=('Welke kijk je', 'als&nbsp;eerste?'), gp='Ze zijn allemaal kort, dus je kunt er best een paar kijken. Ze zijn in het Engels.',
  ek='GEMAAKT VOOR ELAN GYM &amp; WELLNESS', eh=('Rudolph moet', 'in&nbsp;vorm.'),
  ep=['Elan Gym &amp; Wellness op Curaçao had op 23 december 2026 een spinningles voor kerst. Dat kun je op een poster zetten. Of je zet een rendier op een fiets.', 'We filmden in de sportschool en bedachten het verhaal, het rendier en de grappen. Rudolph is met AI gemaakt. De instructeur, de fietsen en het zweet zijn echt.'],
  fh='Vragen over video op&nbsp;Curaçao', faq=[
   ('Kan FUNkiness! een video maken voor mijn bedrijf op Curaçao?', 'Ja. We bedenken het idee, filmen bij jou op Curaçao en doen de montage. Op Aruba en Bonaire film je met je telefoon en doen wij de rest online.'),
   ('Gebruiken jullie AI in je video\'s?', 'Ja, vaak. Probeer maar eens een panter te filmen die kookt, of een rendier op een spinningfiets. Maar gaat de video over jouw bedrijf, dan filmen we jouw mensen en jouw zaak in het echt.'),
   ('Moet ik zelf in beeld?', 'Nee. We kunnen ook je werk, je zaak of je product filmen. Maar mensen vinden het leuk om te zien van wie ze iets kopen, dus we gaan het je waarschijnlijk toch vragen.'),
   ('Wat kost een video?', 'Dat hangt af van het idee en van hoeveel we moeten filmen. Vertel wat je wilt uitgeven, dan krijg je een offerte voordat we beginnen.')],
  ch=('Waar gaat jouw', 'film&nbsp;over?'), cp='Je hoeft nog geen idee te hebben. Vertel wat je doet, dan bedenken wij er een.', q='Vraag een offerte aan', book='Plan je gratis sessie', meer='Bekijk al onze films'),
}
kaal = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\xa0', ' ')

def video(n, taal):
    t = kaal(F[n][3 if taal == 'en' else 5])
    return f'<video class="film" controls preload="none" playsinline width="720" height="1280" poster="/filmpjes/{n}.webp" aria-label="{html.escape(t)}"><source src="/filmpjes/{n}.mp4" type="video/mp4"></video>'

def kop(t, tag='h2'):
    return f'<{tag}>{t[0]}<br><span class="script-word">{t[1]}</span></{tag}>'

def golf(d, a, b, x=''):
    k = {'c': '#f7efe7', 'r': '#f21b7a', 'b': '#3a251b'}
    return f'\n  <div class="wave-divider{x}" style="background:{k[a]};margin-bottom:-2px" aria-hidden="true"><svg viewBox="0 0 1440 64" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none"><path d="{d} L1440,64 L0,64 Z" fill="{k[b]}"/></svg></div>\n'

def blok(n, taal, kopje, tekst):
    """Los filmblok voor andere pagina's, tussen de markeringen FILMBLOK."""
    pre = '' if taal == 'en' else '/nl'
    return f'''<!-- FILMBLOK -->
  <section class="film-los blok-creme">
    <div class="film-los-tekst">
      {kop(kopje)}
      <p>{tekst}</p>
      <a href="{pre}/films" class="black-button">{T[taal]['meer']} <span>↗</span></a>
    </div>
    {video(n, taal)}
  </section>
<!-- /FILMBLOK -->'''

def pagina(taal):
    t, pre = T[taal], '' if taal == 'en' else '/nl'
    i = 3 if taal == 'en' else 5
    q = f'{pre}/contact?quote=video#formContent'
    s = golf('M0,28 C220,56 440,62 700,34 C960,6 1220,18 1440,46', 'c', 'b', ' golf-boven')
    s += f'''
  <div class="page-hero page-hero--split page-hero--film blok-bruin">
    <div>
      <span class="kicker" style="display:block;">{t['kicker']}</span>
      <h1>{t['h1']}</h1>
      {kop(t['h2'])}
      <p class="page-tagline">{t['tag']}</p>
      <div style="display:flex;gap:18px;margin-top:40px;flex-wrap:wrap;align-items:center;">
        <a href="{q}" class="black-button">{t['cta1']} <span>↗</span></a>
        <a href="#films" style="display:inline-flex;align-items:center;gap:8px;font-weight:800;font-size:17px;text-decoration:none;color:var(--black);">{t['cta2']} <span style="color:var(--pink);">→</span></a>
      </div>
    </div>
    <figure class="film-kaart">
      {video('santa-marketing-scan', taal)}
      <figcaption><strong>{FILMS[0][i]}</strong>{FILMS[0][i+1]}</figcaption>
    </figure>
  </div>
'''
    s += golf('M0,44 C260,12 480,30 740,50 C1000,70 1240,22 1440,14', 'b', 'c')
    kaarten = ''.join(f'''
      <figure class="film-kaart">
        {video(f[0], taal)}
        <figcaption><strong>{f[i]}</strong>{f[i+1]}</figcaption>
      </figure>''' for f in FILMS[2:])
    s += f'''
  <section class="services-detail blok-creme" id="films">
    <div class="seo-section" style="padding-bottom:0;">
      {kop(t['gh'])}
      <p>{t['gp']}</p>
    </div>
    <div class="film-raster">{kaarten}
    </div>
  </section>
'''
    s += golf('M0,16 C180,48 460,58 720,30 C980,2 1200,40 1440,48', 'c', 'r')
    s += f'''
  <div class="feature-split feature-split--reverse feature-split--film blok-roze">
    <div class="feature-split-content">
      <span class="kicker">{t['ek']}</span>
      {kop(t['eh'], 'h3')}
{chr(10).join(f'      <p>{p}</p>' for p in t['ep'])}
    </div>
    <div class="film-houder">{video('sleigh-the-ride-elan', taal)}</div>
  </div>
'''
    s += golf('M0,52 C200,30 520,2 780,24 C1040,46 1260,62 1440,32', 'r', 'c')
    faq = ''.join(f'''
        <details class="faq-item">
          <summary class="faq-question">
            {v}
            <span class="faq-icon">+</span>
          </summary>
          <div class="faq-answer">
            <p>{a}</p>
          </div>
        </details>
''' for v, a in t['faq'])
    s += f'''
  <section class="faq-section blok-creme">
    <div class="faq-category">
      <h2 style="line-height:1;">{t['fh']}</h2>
      <div class="faq-list">
{faq}
      </div>
    </div>
  </section>
'''
    s += golf('M0,28 C220,56 440,62 700,34 C960,6 1220,18 1440,46', 'c', 'b')
    s += f'''
  <section class="cta-band blok-bruin">
    {kop(t['ch'])}
    <p>{t['cp']}</p>
    <a href="{q}" class="pink-button">{t['q']} ↗</a>
    <a href="https://cal.com/funkiness/marketing-strategy-session" class="book-cta book-cta-lg book-cta-next" data-book>{t['book']} <span>✚</span></a>
  </section>
'''
    s += golf('M0,44 C260,12 480,30 740,50 C1000,70 1240,22 1440,14', 'b', 'c')
    url = f'{B}{pre}/films'
    ld = {'@context': 'https://schema.org', '@graph': [
      {'@type': 'CollectionPage', 'name': t['title'], 'url': url, 'inLanguage': taal, 'description': t['desc'], 'publisher': {'@id': B + '/#organization'}, 'dateModified': datetime.date.today().isoformat(),
       'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'item': {'@type': 'VideoObject', 'name': kaal(f[i]), 'description': kaal(f[i+1]), 'thumbnailUrl': f'{B}/filmpjes/{f[0]}.webp', 'contentUrl': f'{B}/filmpjes/{f[0]}.mp4', 'uploadDate': f[2] + 'T08:00:00-04:00', 'duration': f'PT{f[1]}S', 'inLanguage': 'en', 'creator': {'@id': B + '/#organization'}}} for n, f in enumerate(FILMS)]}},
      {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [{'@type': 'Question', 'name': kaal(v), 'acceptedAnswer': {'@type': 'Answer', 'text': kaal(a)}} for v, a in t['faq']]}]}
    m = 'nl/' if pre else ''
    h = open(m + 'ai-visibility-curacao.html', encoding='utf-8').read()
    ot = re.search(r'<title>(.*?)</title>', h).group(1); od = re.search(r'<meta name="description" content="(.*?)"', h).group(1)
    h = h.replace(ot, html.escape(t['title'], quote=False)).replace(od, t['desc']).replace('ai-visibility-curacao', 'films')
    h = re.sub(r'(<a href="[^"]*/what-we-do") style="color:var\(--pink\);"', r'\1', h).replace(f'<a href="{pre}/films">Films</a>\n      <span>', f'<a href="{pre}/films" style="color:var(--pink);">Films</a>\n      <span>', 1)
    a, e = h.index('  <div class="wave-divider golf-boven"'), h.index('  <footer class="site-footer">')
    h = h[:a] + s.lstrip('\n') + '\n' + h[e:]
    h = re.sub(r'  <script>\s*// Offerteaanvraag.*?</script>\s*', '', h, flags=re.S)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda _: '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n  </script>', h, flags=re.S)
    # Eén film tegelijk: start er een, dan stopt de rest
    h = h.replace('<script src="/effects.js">', "<script>document.addEventListener('play', e => document.querySelectorAll('video.film').forEach(v => { if (v !== e.target) v.pause(); }), true);</script>\n<script src=\"/effects.js\">")
    open(m + 'films.html', 'w', encoding='utf-8').write(h)
    print(taal, len(t['title']), len(t['desc']))

if __name__ == '__main__':
    pagina('en'); pagina('nl')
    LOS = {'index.html': ('panthers-brand-kitchen', 'en', ('Our panther', 'can&nbsp;cook.'), 'One boring business in the pan, and look what comes out. We make films like this on Curaçao, and we\'d love to make one for you.'),
      'nl/index.html': ('panthers-brand-kitchen', 'nl', ('Onze panter', 'kan&nbsp;koken.'), 'Eén saai bedrijf in de pan, en kijk wat eruit komt. Zulke films maken we op Curaçao, en we maken er graag een voor jou.'),
      'content-creation-curacao.html': ('juliana-bridge', 'en', ('Come along', 'for the&nbsp;ride.'), 'One Jeep, one phone and the highest bridge on Curaçao. You don\'t always need more than that for a good Reel.'),
      'nl/content-creation-curacao.html': ('juliana-bridge', 'nl', ('Rijd even', 'met ons&nbsp;mee.'), 'Eén Jeep, één telefoon en de hoogste brug van Curaçao. Meer heb je niet altijd nodig voor een goede Reel.')}
    for p, args in LOS.items():
        h = open(p, encoding='utf-8').read()
        assert h.count('<!-- FILMBLOK -->') == 1, p
        h = re.sub(r'<!-- FILMBLOK -->.*?<!-- /FILMBLOK -->', lambda _: blok(*args), h, flags=re.S)
        open(p, 'w', encoding='utf-8').write(h)
