#!/usr/bin/env python3
"""Maakt de pagina's Aruba, Bonaire, hospitality en vakantieverhuur (EN en NL).
Menu, footer en scripts komen uit ai-visibility-curacao.html, teksten staan hieronder.
Tekst wijzigen: hier aanpassen en opnieuw draaien, dan blijven zichtbare FAQ en JSON-LD gelijk.
Gebruik: python3 scripts/maak-eiland-branche-paginas.py"""
import datetime, html, itertools, json, re

B = 'https://www.funkiness.ai'
CAL = 'https://cal.com/funkiness/marketing-strategy-session'
WA = 'https://wa.me/59996751737'
KLEUR = {'creme': '#f7efe7', 'roze': '#f21b7a', 'bruin': '#3a251b', 'zand': '#fbdfb4'}

ATA = 'https://www.gobierno.aw/en/aruba-tourism-authority-ata-shares-results-for-july-2026'
CBS_EN = 'https://www.cbs.nl/en-gb/news/2026/50/80-percent-of-people-living-on-bonaire-speak-more-than-one-language'
CBS_NL = 'https://www.cbs.nl/nl-nl/nieuws/2026/50/80-procent-van-de-inwoners-van-bonaire-spreekt-meer-dan-een-taal'
CRUISE = 'https://www.cbs.nl/en-gb/figures/detail/85007ENG'
CTB = 'https://www.curacaotouristboard.com/2026/12/15/curacao-welcomes-71850-stayover-visitors-in-november-2026/'
AIRBNB = 'https://www.airbnb.com/help/article/1857'
GOOGLE = 'https://support.google.com/business/answer/7091'

P = {}

# ---------------------------------------------------------------- ARUBA
P['marketing-aruba'] = dict(vorm='aru', quote='aruba', boeken=False, areas=['Aruba'],
 hero_img=('ai-marketing-curacao-lifestyle.webp', 1040, 693), golven=[
 'M0,22 C180,60 420,52 660,26 C920,-2 1200,44 1440,34', 'M0,46 C260,10 520,20 760,44 C1000,66 1240,40 1440,12',
 'M0,30 C120,8 360,54 620,50 C880,46 1120,6 1440,38', 'M0,16 C320,46 560,62 820,34 C1080,8 1280,24 1440,50',
 'M0,42 C200,58 480,14 720,22 C980,30 1220,62 1440,26'],
 en=dict(title='Marketing for Businesses on Aruba | FUNkiness!',
  desc='Marketing, social media and AI for businesses on Aruba, all online. You film with your phone, we come up with the ideas, edit and post. Ask for a quote.',
  dienst='Marketing for businesses on Aruba', kicker='MARKETING · SOCIAL MEDIA · AI · ARUBA',
  h1='Marketing for businesses on&nbsp;Aruba', h2=('We\'re one island over.', 'Close&nbsp;enough.'),
  tag='You run a business on Aruba and marketing keeps moving to next week. Give it to us. We do your social media, videos, campaigns and AI, all online from Curaçao. You don\'t even have to pick us up from the airport.',
  alt='Pink desk with a laptop, a phone and a leopard print notebook by the water', see='See what we do',
  sh=('What can we do for you', 'on&nbsp;Aruba?'), sp='Everything we can do online, we do for Aruba. We talk on WhatsApp, you film with your phone, and we take care of the rest.',
  cards=[('📱', 'SOCIAL MEDIA', 'Posts that go&nbsp;out', 'We come up with your posts, write them and put them online. Also in the weeks when you\'re too busy to even think about Instagram.'),
   ('🎬', 'VIDEO', 'You film, we&nbsp;edit', 'We send you a short list: film this, from here, for ten seconds. You send us the clips, and we turn them into videos people watch to the end.'),
   ('🔎', 'AI VISIBILITY', 'Found in&nbsp;ChatGPT', 'Someone asks ChatGPT for a good place on Aruba. Do you come up? We check, and then we fix what we can: your website, your details and your answers.'),
   ('📣', 'CAMPAIGNS', 'One idea, everywhere', 'Got something to launch or a quiet month coming up? We come up with one good idea and use it on your socials, in your mail and in your ads.'),
   ('🎓', 'AI TRAINING', 'Your team learns&nbsp;AI', 'Online, with your own emails, quotes and posts on the screen. So your team can use it the same afternoon.')],
  quote=('Big plans or a small&nbsp;budget?', 'Both are fine. Tell us what you need and what you want to spend, and we\'ll send you a quote.'),
  f=[dict(kleur='roze', kicker='WHO COMES TO ARUBA?', h=('Seven in ten visitors come from', 'North&nbsp;America.'),
   p=['In July 2026, 160,858 visitors stayed the night on Aruba. 72.1% of them came from North America and 21.6% from South America. The Netherlands? 3,626 people.',
      'So do you have a restaurant, a tour or a place to stay? Then start in English, and Spanish comes right after. Do your customers live on Aruba? Then it\'s a different story: you want to sound like someone from the island. That\'s why we go through the Papiamento with you before it goes online.'],
   bron=[('Aruba Tourism Authority, July 2026', ATA)], img=('jeep-handelskade-curacao.webp', 0, 0, 'The FUNkiness! Jeep in leopard print with the Handelskade in Willemstad, Curaçao, in the background'))],
  faqh='Questions from&nbsp;Aruba', faq=[
   ('Is FUNkiness! based on Aruba?', 'No, we\'re on Curaçao. For businesses on Aruba we do everything online: we call, we WhatsApp and you see everything before it goes live.'),
   ('How do you make videos for my business if you\'re not on Aruba?', 'You film with your phone, and we tell you exactly what to film. Then we do the editing, the texts and the posting. You\'ll be surprised how little you need to film.'),
   ('Which language should I use for marketing on Aruba?', 'That depends on who you want to reach. For visitors, start with English and then Spanish: in July 2026, 72.1% of the visitors who stayed the night came from North America and 21.6% from South America. For people who live on Aruba, Papiamento is a good choice.'),
   ('Can you get my business on Aruba into ChatGPT?', 'Nobody can promise that, because ChatGPT decides. What we can do is make sure it finds clear and correct information about you. We check what it says now, fix what we can, and check again later.'),
   ('What does marketing for a business on Aruba cost?', 'We don\'t have fixed packages. Tell us what you need and what you want to spend, and you\'ll get a quote. You know the price before we start.')],
  lees=[('/ai-visibility-curacao', 'AI visibility: does ChatGPT know your business?'), ('/social-media-marketing-curacao', 'How we do social media'), ('/vacation-rental-marketing-curacao', 'Do you rent out a vacation home? This one\'s for you'), ('/marketing-bonaire', 'On Bonaire? Over here')],
  cta=('Tell us about your', 'business on&nbsp;Aruba.'), ctap='Send us a message with your business name and what you\'d like help with. We\'ll send you a quote, or start with the free scan. That one works for Aruba too.'),
 nl=dict(title='Marketing voor bedrijven op Aruba | FUNkiness!',
  desc='Marketing, social media en AI voor bedrijven op Aruba, helemaal online. Jij filmt met je telefoon, wij bedenken, monteren en plaatsen. Vraag een offerte aan.',
  dienst='Marketing voor bedrijven op Aruba', kicker='MARKETING · SOCIAL MEDIA · AI · ARUBA',
  h1='Marketing voor bedrijven op&nbsp;Aruba', h2=('We zitten één eiland&nbsp;verderop.', 'Dichtbij&nbsp;genoeg.'),
  tag='Je hebt een bedrijf op Aruba en marketing schuift steeds door naar volgende week. Geef het maar aan ons. Wij doen je social media, video\'s, campagnes en AI, helemaal online vanaf Curaçao. Je hoeft ons niet eens van het vliegveld te halen.',
  alt='Roze bureau met een laptop, een telefoon en een notitieboek met panterprint aan het water', see='Bekijk wat we doen',
  sh=('Wat kunnen we voor je doen', 'op&nbsp;Aruba?'), sp='Alles wat online kan, doen we ook voor Aruba. We appen met elkaar, jij filmt met je telefoon en wij doen de rest.',
  cards=[('📱', 'SOCIAL MEDIA', 'Posts die er echt&nbsp;komen', 'We bedenken je posts, schrijven ze en zetten ze online. Ook in de weken dat jij het te druk hebt om aan Instagram te denken.'),
   ('🎬', 'VIDEO', 'Jij filmt, wij&nbsp;monteren', 'Je krijgt van ons een kort lijstje: film dit, vanaf hier, tien seconden lang. Jij stuurt de filmpjes op en wij maken er video\'s van die mensen afkijken.'),
   ('🔎', 'AI-ZICHTBAARHEID', 'Gevonden in&nbsp;ChatGPT', 'Iemand vraagt ChatGPT naar een leuk adres op Aruba. Word jij genoemd? We zoeken het uit en pakken aan wat we kunnen: je website, je gegevens en je antwoorden.'),
   ('📣', 'CAMPAGNES', 'Eén idee, overal', 'Heb je iets nieuws, of komt er een rustige maand aan? We bedenken één goed idee en gebruiken dat op je socials, in je mail en in je advertenties.'),
   ('🎓', 'AI-TRAINING', 'Je team leert&nbsp;AI', 'Online, met jullie eigen mails, offertes en posts op het scherm. Zo kan je team er dezelfde middag nog mee aan de slag.')],
  quote=('Grote plannen of een klein&nbsp;budget?', 'Kan allebei. Vertel wat je nodig hebt en wat je wilt uitgeven, dan sturen we je een offerte.'),
  f=[dict(kleur='roze', kicker='WIE KOMT ER NAAR ARUBA?', h=('Zeven van de tien bezoekers komen uit', 'Noord-Amerika.'),
   p=['In juli 2026 bleven 160.858 bezoekers op Aruba slapen. 72,1% kwam uit Noord-Amerika en 21,6% uit Zuid-Amerika. En uit Nederland? 3.626 mensen.',
      'Heb je dus een restaurant, tours of een plek om te slapen? Begin dan met Engels, en daarna Spaans. Wonen je klanten op Aruba zelf? Dan is het een ander verhaal: dan wil je klinken als iemand van het eiland. Daarom lopen we het Papiaments samen met jou door voordat het online gaat.'],
   bron=[('Aruba Tourism Authority, juli 2026', ATA)], img=('jeep-handelskade-curacao.webp', 0, 0, 'De Jeep in panterprint van FUNkiness! met de Handelskade in Willemstad, Curaçao, op de achtergrond'))],
  faqh='Vragen vanaf&nbsp;Aruba', faq=[
   ('Zit FUNkiness! op Aruba?', 'Nee, wij zitten op Curaçao. Voor bedrijven op Aruba doen we alles online: we bellen, we appen en je ziet alles voordat het live gaat.'),
   ('Hoe maken jullie video\'s voor mijn bedrijf als jullie niet op Aruba zijn?', 'Jij filmt met je telefoon en wij vertellen precies wat je moet filmen. Daarna doen wij de montage, de teksten en het plaatsen. Je hoeft er echt minder voor te filmen dan je denkt.'),
   ('In welke taal doe je marketing op Aruba?', 'Dat hangt af van wie je wilt bereiken. Voor bezoekers begin je met Engels en daarna Spaans: in juli 2026 kwam 72,1% van de bezoekers die bleven slapen uit Noord-Amerika en 21,6% uit Zuid-Amerika. Voor mensen die op Aruba wonen, is Papiaments een goede keuze.'),
   ('Kunnen jullie mijn bedrijf op Aruba in ChatGPT krijgen?', 'Dat kan niemand beloven, want ChatGPT bepaalt dat zelf. Wat we wel kunnen: zorgen dat het duidelijke informatie over je vindt die klopt. We kijken wat het nu zegt, pakken aan wat we kunnen en kijken later nog een keer.'),
   ('Wat kost marketing voor een bedrijf op Aruba?', 'We hebben geen vaste pakketten. Vertel wat je nodig hebt en wat je wilt uitgeven, dan krijg je een offerte. Je weet de prijs voordat we beginnen.')],
  lees=[('/nl/ai-visibility-curacao', 'AI-zichtbaarheid: kent ChatGPT jouw bedrijf?'), ('/nl/social-media-marketing-curacao', 'Zo doen wij social media'), ('/nl/vacation-rental-marketing-curacao', 'Verhuur je een vakantiewoning? Dan moet je hier zijn'), ('/nl/marketing-bonaire', 'Zit je op Bonaire? Deze kant op')],
  cta=('Vertel eens over je', 'bedrijf op&nbsp;Aruba.'), ctap='Stuur ons je bedrijfsnaam en waar je hulp bij wilt, dan sturen we je een offerte. Of begin met de gratis scan, die is er ook voor Aruba.'))

# ---------------------------------------------------------------- BONAIRE
P['marketing-bonaire'] = dict(vorm='bon', quote='bonaire', boeken=False, areas=['Bonaire'],
 hero_img=('content-creation-curacao-lifestyle.webp', 1040, 693), golven=[
 'M0,52 C240,34 380,6 700,18 C1000,30 1180,64 1440,42', 'M0,18 C140,44 440,66 720,40 C960,18 1260,4 1440,30',
 'M0,38 C300,2 540,38 800,54 C1080,70 1260,26 1440,22', 'M0,28 C220,10 460,46 700,36 C940,26 1160,58 1440,46',
 'M0,12 C260,30 500,66 780,48 C1040,30 1200,6 1440,20'],
 en=dict(title='Marketing for Businesses on Bonaire | FUNkiness!',
  desc='Marketing, social media and AI for businesses on Bonaire: tours, stays, restaurants, shops and services. All online from Curaçao. Ask for a quote.',
  dienst='Marketing for businesses on Bonaire', kicker='MARKETING · SOCIAL MEDIA · AI · BONAIRE',
  h1='Marketing for businesses on&nbsp;Bonaire', h2=('On Bonaire they know you.', 'Now the rest of&nbsp;them.'),
  tag='Your regulars know where to find you. The people who are still packing their bags don\'t. We help businesses on Bonaire get found, with social media, videos, AI and campaigns. We work online from Curaçao, so you can just carry on with your day.',
  alt='Camera on a tripod filming a table by the sea', see='See what we do',
  sh=('What do you do', 'on&nbsp;Bonaire?'), sp='A dive school needs different marketing than a plumber. So pick yours, and see where we\'d start.',
  cards=[('🤿', 'DIVING &amp; TOURS', 'Show the trip, not the&nbsp;boat', 'What does somebody see in the first minute underwater? That\'s your video. And we put the answers next to it: what it costs, how long it takes and if beginners can come.'),
   ('🏡', 'PLACES TO STAY', 'A listing with a&nbsp;face', 'Hotel, apartment or vacation home: we write your texts, choose your photos and help you get guests who book with you directly.'),
   ('🍽️', 'RESTAURANTS &amp; BARS', 'Tonight\'s table', 'It\'s five o\'clock and somebody\'s getting hungry. Out comes the phone. So your hours, your menu and your photos on Google have to be right, and there has to be something good on Instagram.'),
   ('🛍️', 'SHOPS', 'People know what you&nbsp;have', 'New stock in? Take your phone, film it for ten seconds and send it to us. We turn it into a post, and you can go back to your customers.'),
   ('🔧', 'SERVICES', 'The first name they&nbsp;think of', 'Pool, garden, repairs or bookkeeping. We show the work you do and make sure people find your number on Google and in ChatGPT.')],
  quote=('Something else?', 'Even better. Tell us what you do and what you want to spend, and we\'ll send you a quote.'),
  f=[dict(kleur='roze', kicker='WHAT DOES BONAIRE SPEAK?', h=('One island,', 'four&nbsp;languages.'),
   p=['For 58% of the people on Bonaire, Papiamentu is the language they use most. For 20% that\'s Spanish, for 15% Dutch and for 5% English. And 80% speak more than one language.',
      'So which language should your post be in? Look at who you want in your shop on Friday. We write in Dutch and English, and we go through the Papiamentu with you before it goes online. You know how people really say it.',
      'And then there are the cruise guests: 398,600 of them in 2025. They\'re only here for the day. They want to know if they can walk to you and if they\'ll be back on the ship in time. So put that in your first sentence.'],
   bron=[('Statistics Netherlands (CBS), languages, December 2026', CBS_EN), ('CBS, cruise passengers, 2025 figure is provisional', CRUISE)], img=('jeep-funkiness-logo-curacao.webp', 0, 0, 'Side of the FUNkiness! Jeep with leopard print, flowers and logo'))],
  faqh='Questions from&nbsp;Bonaire', faq=[
   ('Does FUNkiness! work with businesses on Bonaire?', 'Yes. We\'re on Curaçao and do everything online for Bonaire: social media, videos you film yourself, campaigns, AI visibility and AI training.'),
   ('Should I post in Papiamentu, Dutch or English on Bonaire?', 'Choose the language of the customer you want. According to Statistics Netherlands (CBS), Papiamentu is the main language for 58% of the people on Bonaire, Spanish for 20%, Dutch for 15% and English for 5%. For visitors, Dutch and English are a good place to start.'),
   ('I have a small business on Bonaire. Is this for me?', 'Yes. You don\'t need a big team or a big budget. We look at what helps you most right now and start with that.'),
   ('How much time does it take me?', 'We need a bit of your time for photos and short videos, and you say yes or no to what we make. We do the thinking, the writing and the posting.'),
   ('What does marketing for a business on Bonaire cost?', 'That depends on what you need. Ask for a quote and tell us your budget. You know the price before we start.')],
  lees=[('/content-creation-curacao', 'How we make videos and photos'), ('/ai-training-curacao', 'AI training for your team, online for Bonaire'), ('/hospitality-marketing-curacao', 'Do you have a hotel, restaurant or tours? Read this too'), ('/marketing-aruba', 'On Aruba? Over here')],
  cta=('Who should know about', 'you on&nbsp;Bonaire?'), ctap='Tell us, and we\'ll send you a quote. Want to look around first? The free scan takes about 5 minutes and works for Bonaire too.'),
 nl=dict(title='Marketing voor bedrijven op Bonaire | FUNkiness!',
  desc='Marketing, social media en AI voor bedrijven op Bonaire: tours, verblijven, restaurants, winkels en diensten. Online vanaf Curaçao. Vraag een offerte aan.',
  dienst='Marketing voor bedrijven op Bonaire', kicker='MARKETING · SOCIAL MEDIA · AI · BONAIRE',
  h1='Marketing voor bedrijven op&nbsp;Bonaire', h2=('Op Bonaire kennen ze je.', 'Nu de rest&nbsp;nog.'),
  tag='Je vaste klanten weten je wel te vinden. Mensen die hun koffer nog aan het inpakken zijn niet. Wij zorgen dat je bedrijf op Bonaire beter gevonden wordt, met social media, video\'s, AI en campagnes. We werken online vanaf Curaçao, dus jij kunt gewoon door met je dag.',
  alt='Camera op een statief die een tafel aan zee filmt', see='Bekijk wat we doen',
  sh=('Wat doe jij', 'op&nbsp;Bonaire?'), sp='Een duikschool heeft andere marketing nodig dan een loodgieter. Dus zoek jezelf op en kijk waar wij zouden beginnen.',
  cards=[('🤿', 'DUIKEN EN TOURS', 'Laat de tocht zien, niet de&nbsp;boot', 'Wat zie je in je eerste minuut onder water? Dat is je video. En de antwoorden zetten we erbij: wat het kost, hoe lang het duurt en of je ook mee kunt als je het nog nooit gedaan hebt.'),
   ('🏡', 'VERBLIJVEN', 'Een advertentie met een&nbsp;gezicht', 'Hotel, appartement of vakantiewoning: we schrijven je teksten, kiezen je foto\'s en helpen je aan gasten die rechtstreeks bij je boeken.'),
   ('🍽️', 'RESTAURANTS EN BARS', 'Een tafel voor&nbsp;vanavond', 'Het is vijf uur en iemand krijgt trek. Hup, telefoon erbij. Dan moeten je openingstijden, je menukaart en je foto\'s op Google kloppen, en moet er iets lekkers op je Instagram staan.'),
   ('🛍️', 'WINKELS', 'Mensen weten wat je&nbsp;hebt', 'Nieuwe spullen binnen? Pak je telefoon, film het tien seconden en stuur het naar ons. Wij maken er een post van en jij kunt weer naar je klanten.'),
   ('🔧', 'DIENSTEN', 'De eerste naam die ze te binnen&nbsp;schiet', 'Zwembad, tuin, reparaties of boekhouding. We laten zien wat je doet en zorgen dat mensen je nummer vinden, op Google en in ChatGPT.')],
  quote=('Doe je iets heel&nbsp;anders?', 'Nog leuker. Vertel wat je doet en wat je wilt uitgeven, dan sturen we je een offerte.'),
  f=[dict(kleur='roze', kicker='WAT SPREEKT BONAIRE?', h=('Eén eiland,', 'vier&nbsp;talen.'),
   p=['58% van de mensen op Bonaire spreekt het meest Papiaments. Bij 20% is dat Spaans, bij 15% Nederlands en bij 5% Engels. En 80% spreekt meer dan één taal.',
      'In welke taal schrijf je dan je post? Kijk wie je vrijdag in je zaak wilt hebben. Wij schrijven in het Nederlands en Engels, en het Papiaments lopen we samen met jou door voordat het online gaat. Jij weet hoe mensen het echt zeggen.',
      'En dan heb je nog de cruisegasten: 398.600 in 2025. Die zijn er maar een dag. Ze willen weten of ze naar je toe kunnen lopen en of ze op tijd weer op het schip zijn. Dus zet dat in je eerste zin.'],
   bron=[('CBS, talen, december 2026', CBS_NL), ('CBS, cruisepassagiers, cijfer 2025 is voorlopig', CRUISE)], img=('jeep-funkiness-logo-curacao.webp', 0, 0, 'Zijkant van de Jeep van FUNkiness! met panterprint, bloemen en logo'))],
  faqh='Vragen vanaf&nbsp;Bonaire', faq=[
   ('Werkt FUNkiness! ook voor bedrijven op Bonaire?', 'Ja. We zitten op Curaçao en doen voor Bonaire alles online: social media, video\'s die je zelf filmt, campagnes, AI-zichtbaarheid en AI-training.'),
   ('Moet ik op Bonaire posten in het Papiaments, Nederlands of Engels?', 'Kies de taal van de klant die je wilt hebben. Volgens het CBS is Papiaments voor 58% van de mensen op Bonaire de taal die ze het meest spreken, Spaans voor 20%, Nederlands voor 15% en Engels voor 5%. Voor bezoekers kun je goed beginnen met Nederlands en Engels.'),
   ('Ik heb een klein bedrijf op Bonaire. Is dit wel iets voor mij?', 'Ja hoor. Je hebt geen groot team of groot budget nodig. We kijken waar je nu het meest aan hebt en daar beginnen we mee.'),
   ('Hoeveel tijd kost het mij?', 'We hebben af en toe foto\'s en korte filmpjes van je nodig, en jij zegt ja of nee tegen wat we maken. Het bedenken, schrijven en plaatsen doen wij.'),
   ('Wat kost marketing voor een bedrijf op Bonaire?', 'Dat hangt af van wat je nodig hebt. Vraag een offerte aan en vertel wat je budget is. Je weet de prijs voordat we beginnen.')],
  lees=[('/nl/content-creation-curacao', 'Zo maken wij video\'s en foto\'s'), ('/nl/ai-training-curacao', 'AI-training voor je team, online voor Bonaire'), ('/nl/hospitality-marketing-curacao', 'Heb je een hotel, restaurant of tours? Lees deze ook'), ('/nl/marketing-aruba', 'Zit je op Aruba? Deze kant op')],
  cta=('Wie moet jou leren kennen', 'op&nbsp;Bonaire?'), ctap='Vertel het ons, dan sturen we je een offerte. Eerst even rondkijken? De gratis scan duurt ongeveer 5 minuten en is er ook voor Bonaire.'))

# ---------------------------------------------------------------- HOSPITALITY
P['hospitality-marketing-curacao'] = dict(vorm='hos', quote='hospitality', boeken=True, areas=['Curaçao', 'Aruba', 'Bonaire'],
 hero_img=('social-media-marketing-curacao-lifestyle.webp', 1024, 1536), golven=[
 'M0,34 C160,62 340,60 560,32 C800,2 1100,14 1440,48', 'M0,14 C220,22 420,64 700,56 C980,48 1160,12 1440,24',
 'M0,48 C180,16 460,4 740,28 C1020,52 1240,60 1440,34', 'M0,26 C240,58 520,36 780,16 C1040,-2 1280,38 1440,54',
 'M0,40 C280,20 480,52 760,58 C1040,64 1220,22 1440,10', 'M0,20 C200,4 400,40 680,50 C960,60 1200,30 1440,40',
 'M0,54 C260,44 540,12 820,20 C1100,28 1260,58 1440,30'],
 en=dict(title='Hotel & Restaurant Marketing Curaçao | FUNkiness!',
  desc='Hospitality marketing on Curaçao for hotels, restaurants, beach clubs and tours: Reels, social media, Google Maps and AI. Also online for Aruba and Bonaire.',
  dienst='Hospitality marketing', kicker='HOTELS · RESTAURANTS · BEACH CLUBS · TOURS',
  h1='Hospitality marketing on Curaçao for hotels, restaurants and&nbsp;tours', h2=('You look after your guests.', 'We\'ll go get&nbsp;them.'),
  tag='You\'re on your feet all day, and at eleven at night you still have to come up with a post. Stop doing that. We film at your place on Curaçao, run your social media and make sure people find you on Google and in ChatGPT.',
  alt='Phone with a social media feed at a beach bar on Curaçao', see='See what we do',
  sh=('What do we do for your hotel', 'or&nbsp;restaurant?'), sp='You can give us everything or just the part you never get around to.',
  cards=[('🎬', 'REELS &amp; PHOTOS', 'We film at your&nbsp;place', 'On Curaçao we come to you with a camera and a list of ideas. We film the plate, the view and the people who make it happen. On Aruba and Bonaire you film, and we edit.'),
   ('📱', 'SOCIAL MEDIA', 'Your week is already&nbsp;full', 'So we write and plan your posts. You see them first, you say yes, and they go out. Also when the terrace is packed.'),
   ('📍', 'GOOGLE MAPS', 'Is your kitchen still&nbsp;open?', 'That\'s what people look up when they\'re hungry. We make sure your hours, menu, photos and booking link are right, and we help you answer your reviews.'),
   ('🔎', 'AI VISIBILITY', 'What does ChatGPT&nbsp;recommend?', 'We ask it what your guests ask: "Where can we eat with kids in Jan Thiel?" Then we work on your website, so it has something to say about you.'),
   ('💬', 'GUEST QUESTIONS', 'The same question, forty&nbsp;times', 'Is there parking? Do you have vegan food? Can we come with ten people? We put the answers on your website and set up AI to help you answer your messages.')],
  quote=('A resort or a snack&nbsp;truck?', 'We like both. Tell us what you have and what you want to spend, and we\'ll send you a quote.'),
  f=[dict(kleur='zand', kicker='WHO\'S AT YOUR TABLE?', h=('Dutch guests stay almost twice as', 'long as&nbsp;Americans.'),
   p=['In November 2026, Dutch visitors stayed on Curaçao for an average of 11.7 nights. Visitors from the United States stayed for 5.9.',
      'You can do something with that. Someone who\'s here for twelve days can come back to you. So give them a reason on the first visit: "Come back on Thursday, that\'s when we have live music." Someone who\'s here for six days wants to know where to go tonight. So they need to see your menu, your hours and a booking button right away.'],
   bron=[('Curaçao Tourist Board, November 2026', CTB)], img=('leopard-pumps-curacao.webp', 480, 600, 'Leopard print shoes on a sunny terrace on Curaçao')),
   dict(kleur='roze', kicker='HOW DO WE START?', h=('First we\'d like to', 'be your&nbsp;guest.'),
   p=['On Curaçao we come by. We look at your place the way a guest does. Can we find you on Google Maps? Do we get what kind of place it is? What do we want to film right away?',
      'Then you tell us what you\'d like more of: more bookings on Tuesdays, more locals, more direct reservations. We make the plan, and every month you get one clear next step.',
      'On Aruba or Bonaire? Then we do the same thing online, and you walk us around on video.'],
   bron=[], img=('mobile-office-jeep-tafel-curacao.webp', 0, 0, 'The FUNkiness! mobile office: a pink table next to the leopard print Jeep, with a view over the water on Curaçao'))],
  demo=dict(kicker='MADE UP, BUT YOU GET THE IDEA', h=('What would a week', 'look&nbsp;like?'),
   p='We made up a beach restaurant. It\'s called The Loud Flamingo, it doesn\'t exist, and the chef is called Rudy. This is what we\'d post for him in a week.',
   cards=[('🔥', 'TUESDAY', 'Rudy and the&nbsp;lobster', 'A ten-second Reel. Rudy puts a lobster on the grill and says one thing: "You\'ve got until nine." Below it: the price, the opening hours and how to book.'),
    ('👶', 'THURSDAY', 'Can we bring the&nbsp;stroller?', 'A question that came in by WhatsApp. We film the walk from the parking lot to the table, stroller and all. It goes on Instagram, and the answer goes on the website, where Google and ChatGPT can read it.'),
    ('🌅', 'SUNDAY', 'The table in the&nbsp;corner', 'One photo of the best table at sunset. "This one\'s free on Tuesday. Who are you bringing?" Because Tuesday is Rudy\'s quiet night.')]),
  faqh='Questions about hospitality marketing', faq=[
   ('What does a hospitality marketing agency on Curaçao do?', 'FUNkiness! makes Reels and photos at your hotel, restaurant or tour on Curaçao, runs your social media, keeps your Google Business Profile up to date and helps you show up in ChatGPT and other AI tools. You choose what you need.'),
   ('How do I get more guests on quiet nights?', 'Pick one night and give people one reason to come on that night: a dish, live music or a special table. Then talk about it every week, on your socials and at the tables you already have. We come up with it and make the posts.'),
   ('How does my restaurant get higher on Google Maps?', 'Google looks at how well you match the search, how close you are and how well known you are. Google also says that more reviews and positive ratings can help. So make sure your information is right, ask happy guests for a review and answer them.'),
   ('Can you film at our hotel or restaurant?', 'Yes, on Curaçao we come to you. On Aruba and Bonaire you film with your phone, and we give you the ideas and do the editing.'),
   ('What does marketing for a hotel or restaurant cost?', 'We don\'t have fixed packages, because a resort needs something else than a beach bar. Tell us your budget and you\'ll get a quote. You know the price before we start.')],
  faqbron=('Google Business Profile Help', GOOGLE),
  lees=[('/blog-hospitality-marketing-curacao', 'Your next guest chooses before the plane lands'), ('/content-creation-curacao', 'How we make Reels and photos on Curaçao'), ('/marketing-aruba', 'Marketing for businesses on Aruba'), ('/marketing-bonaire', 'Marketing for businesses on Bonaire')],
  cta=('Got a table', 'for&nbsp;us?'), ctap='Book a free session, and we\'ll come to you on Curaçao. On Aruba or Bonaire? Ask for a quote, and we\'ll do it online.'),
 nl=dict(title='Marketing voor hotels en restaurants Curaçao | FUNkiness!',
  desc='Horecamarketing op Curaçao voor hotels, restaurants, beachclubs en tours: Reels, social media, Google Maps en AI. Ook online voor Aruba en Bonaire.',
  dienst='Marketing voor hotels en horeca', kicker='HOTELS · RESTAURANTS · BEACHCLUBS · TOURS',
  h1='Marketing voor hotels, restaurants en tours op&nbsp;Curaçao', h2=('Jij zorgt voor je gasten.', 'Wij halen ze&nbsp;binnen.'),
  tag='Je staat de hele dag op je benen en om elf uur \'s avonds moet je ook nog een post bedenken. Hou daar lekker mee op. Wij filmen bij je op Curaçao, doen je social media en zorgen dat mensen je vinden op Google en in ChatGPT.',
  alt='Telefoon met social media bij een strandtent op Curaçao', see='Bekijk wat we doen',
  sh=('Wat doen we voor je hotel', 'of&nbsp;restaurant?'), sp='Je kunt ons alles geven, of alleen dat ene waar je nooit aan toekomt.',
  cards=[('🎬', 'REELS EN FOTO\'S', 'We filmen bij jou in de&nbsp;zaak', 'Op Curaçao komen we langs met een camera en een lijst ideeën. We filmen het bord, het uitzicht en de mensen die er werken. Op Aruba en Bonaire film je zelf en doen wij de montage.'),
   ('📱', 'SOCIAL MEDIA', 'Jouw week zit al&nbsp;vol', 'Dus schrijven en plannen wij je posts. Jij ziet ze eerst, jij zegt ja, en dan gaan ze eruit. Ook als het terras vol zit.'),
   ('📍', 'GOOGLE MAPS', 'Is de keuken nog&nbsp;open?', 'Dat zoeken mensen op als ze trek hebben. Wij zorgen dat je openingstijden, menukaart, foto\'s en reserveerlink kloppen, en we helpen je met het beantwoorden van je reviews.'),
   ('🔎', 'AI-ZICHTBAARHEID', 'Wat raadt ChatGPT&nbsp;aan?', 'We vragen wat jouw gasten ook vragen: "Waar kunnen we met kinderen eten in Jan Thiel?" Daarna gaan we met je website aan de slag, zodat ChatGPT ook iets over jou te vertellen heeft.'),
   ('💬', 'VRAGEN VAN GASTEN', 'Veertig keer dezelfde&nbsp;vraag', 'Kun je er parkeren? Is er iets veganistisch? Kunnen we met tien man komen? We zetten de antwoorden op je website en regelen AI die je helpt met je berichten.')],
  quote=('Een resort of een&nbsp;truk\'i pan?', 'Wij vinden het allebei leuk. Vertel wat je hebt en wat je wilt uitgeven, dan sturen we je een offerte.'),
  f=[dict(kleur='zand', kicker='WIE ZIT ER BIJ JOU AAN TAFEL?', h=('Nederlanders blijven bijna twee keer zo lang', 'als&nbsp;Amerikanen.'),
   p=['In november 2026 bleven Nederlandse bezoekers gemiddeld 11,7 nachten op Curaçao. Bezoekers uit de Verenigde Staten bleven er 5,9.',
      'Daar kun je wat mee. Iemand die er twaalf dagen is, kan nog een keer bij je komen eten. Geef diegene daar bij het eerste bezoek al een reden voor: "Kom donderdag terug, dan is er livemuziek." Iemand die er zes dagen is, wil weten waar het vanavond leuk is. Die moet meteen je menukaart, je openingstijden en een reserveerknop zien.'],
   bron=[('Curaçao Tourist Board, november 2026', CTB)], img=('leopard-pumps-curacao.webp', 480, 600, 'Schoenen met panterprint op een zonnig terras op Curaçao')),
   dict(kleur='roze', kicker='HOE BEGINNEN WE?', h=('Eerst komen we', 'zelf als&nbsp;gast.'),
   p=['Op Curaçao komen we bij je langs en kijken we zoals een gast kijkt. Kunnen we je vinden op Google Maps? Snappen we wat voor zaak het is? Wat willen we meteen filmen?',
      'Daarna vertel jij waar je meer van wilt: meer reserveringen op dinsdag, meer mensen van het eiland, meer boekingen rechtstreeks bij jou. Wij maken het plan en jij krijgt elke maand één duidelijke volgende stap.',
      'Zit je op Aruba of Bonaire? Dan doen we hetzelfde online en geef jij ons een rondleiding met je telefoon.'],
   bron=[], img=('mobile-office-jeep-tafel-curacao.webp', 0, 0, 'Het mobiele kantoor van FUNkiness!: een roze tafel naast de Jeep met panterprint, met uitzicht over het water op Curaçao'))],
  demo=dict(kicker='VERZONNEN, MAAR JE SNAPT HET IDEE', h=('Hoe ziet zo\'n week', 'er dan&nbsp;uit?'),
   p='We hebben een strandrestaurant verzonnen. Het heet The Loud Flamingo, het bestaat niet, en de kok heet Rudy. Dit zouden we in een week voor hem posten.',
   cards=[('🔥', 'DINSDAG', 'Rudy en de&nbsp;kreeft', 'Een Reel van tien seconden. Rudy legt een kreeft op de grill en zegt maar één ding: "Je hebt tot negen uur." Eronder staan de prijs, de openingstijden en hoe je reserveert.'),
    ('👶', 'DONDERDAG', 'Kan de kinderwagen&nbsp;mee?', 'Een vraag die binnenkwam via WhatsApp. We filmen het stukje van de parkeerplaats naar de tafel, met kinderwagen en al. Dat gaat op Instagram, en het antwoord komt op de website, waar Google en ChatGPT het kunnen lezen.'),
    ('🌅', 'ZONDAG', 'Het tafeltje in de&nbsp;hoek', 'Eén foto van de beste tafel bij zonsondergang. "Dinsdag is deze nog vrij. Wie neem je mee?" Want dinsdag is het rustig bij Rudy.')]),
  faqh='Vragen over marketing voor de&nbsp;horeca', faq=[
   ('Wat doet een marketingbureau voor hotels en restaurants op Curaçao?', 'FUNkiness! maakt Reels en foto\'s in je hotel, restaurant of tijdens je tour op Curaçao, doet je social media, houdt je Google-bedrijfsprofiel bij en helpt je om gevonden te worden in ChatGPT en andere AI-tools. Jij kiest wat je nodig hebt.'),
   ('Hoe krijg ik meer gasten op rustige avonden?', 'Kies één avond en geef mensen één reden om juist dan te komen: een gerecht, livemuziek of een bijzondere tafel. Vertel dat elke week, op je socials en aan de gasten die er al zitten. Wij bedenken het en maken de posts.'),
   ('Hoe komt mijn restaurant hoger in Google Maps?', 'Google kijkt hoe goed je past bij wat iemand zoekt, hoe dichtbij je zit en hoe bekend je bent. Google zegt ook dat meer reviews en goede beoordelingen kunnen helpen. Dus zorg dat je gegevens kloppen, vraag blije gasten om een review en geef er antwoord op.'),
   ('Kunnen jullie bij ons in het hotel of restaurant filmen?', 'Ja, op Curaçao komen we naar je toe. Op Aruba en Bonaire film je met je telefoon. Wij geven je de ideeën en doen de montage.'),
   ('Wat kost marketing voor een hotel of restaurant?', 'We hebben geen vaste pakketten, want een resort heeft iets anders nodig dan een strandtent. Vertel wat je budget is en je krijgt een offerte. Je weet de prijs voordat we beginnen.')],
  faqbron=('Google Bedrijfsprofiel Help', GOOGLE),
  lees=[('/nl/blog-hospitality-marketing-curacao', 'Blog: marketing voor hotels en restaurants op Curaçao'), ('/nl/content-creation-curacao', 'Zo maken wij Reels en foto\'s op Curaçao'), ('/nl/marketing-aruba', 'Marketing voor bedrijven op Aruba'), ('/nl/marketing-bonaire', 'Marketing voor bedrijven op Bonaire')],
  cta=('Heb je nog een tafeltje', 'voor&nbsp;ons?'), ctap='Plan een gratis sessie, dan komen we op Curaçao naar je toe. Zit je op Aruba of Bonaire? Vraag een offerte aan, dan doen we het online.'))

# ---------------------------------------------------------------- VAKANTIEVERHUUR
P['vacation-rental-marketing-curacao'] = dict(vorm='ren', quote='vacation-rental', boeken=True, areas=['Curaçao', 'Aruba', 'Bonaire'],
 hero_img=('ai-marketing-curacao-alt.webp', 1000, 837), golven=[
 'M0,18 C300,54 500,58 740,36 C980,14 1220,10 1440,44', 'M0,50 C160,42 400,10 640,16 C880,22 1140,66 1440,40',
 'M0,24 C200,-2 480,34 720,52 C960,70 1240,34 1440,16', 'M0,44 C280,64 460,28 740,14 C1020,0 1220,46 1440,28',
 'M0,10 C180,36 420,48 700,24 C980,0 1180,52 1440,56', 'M0,36 C240,16 440,16 700,44 C960,72 1280,48 1440,18',
 'M0,56 C220,28 520,50 800,38 C1080,26 1300,2 1440,36'],
 en=dict(title='Vacation Rental Marketing Curaçao | FUNkiness!',
  desc='Marketing for vacation rental owners and managers on Curaçao, Aruba and Bonaire: better listings, quiet weeks, your own booking page and direct bookings.',
  dienst='Vacation rental marketing', kicker='VILLAS · APARTMENTS · PROPERTY MANAGERS',
  h1='Vacation rental marketing on Curaçao for owners and&nbsp;managers', h2=('A guest just canceled.', 'Now&nbsp;what?'),
  tag='There\'s a gap in your calendar, and somewhere there\'s someone who\'d love to stay in your home that week. We help you find each other. With a better listing, your own social media and a page where guests can book with you directly.',
  alt='Phone, tablet and printed posts with content for a vacation home', see='See what we do',
  sh=('What do we do for your', 'vacation&nbsp;rental?'), sp='One apartment or a whole portfolio, on Curaçao, Aruba or Bonaire. This is where we can help.',
  cards=[('✍️', 'LISTINGS', 'A text for every&nbsp;platform', 'We rewrite your listing for Airbnb, VRBO and Micazu. Booking.com writes its own description, based on what you fill in. So there we go through your information.'),
   ('📷', 'PHOTOS &amp; VIDEO', 'Which photo comes&nbsp;first?', 'Guests see that one before they read a word. On Curaçao we can come and film. On Aruba and Bonaire we tell you what to shoot, and we choose and edit.'),
   ('📅', 'QUIET WEEKS', 'Free next&nbsp;week?', 'Then we get to work right away: a message to your old guests, a post and a small campaign for exactly those dates.'),
   ('🏠', 'DIRECT BOOKINGS', 'Your own front&nbsp;door', 'A page of your own where guests can see your home and book it. And a reason to come back to you next time.'),
   ('💬', 'GUEST MESSAGES', 'What was the Wi-Fi password&nbsp;again?', 'We set up AI to help you write your answers, in your guest\'s language. You read it, press send and go back to the beach.')],
  quote=('One home or&nbsp;thirty?', 'Tell us what you rent out, on which island and what you want to spend. We\'ll send you a quote.'),
  f=[dict(kleur='zand', kicker='DO THE MATH', h=('What does a booking', 'cost&nbsp;you?'),
   p=['Most hosts on Airbnb pay a 15.5% service fee. If a guest books a week for $1,500, that\'s $232.50.',
      'Should you quit Airbnb? No. It brings you people who\'ve never heard of you, and that\'s worth something. But the guest who already slept in your home and loved it doesn\'t have to find you there again. If they book their next stay with you directly, you don\'t pay that fee.',
      'For that you need three things: a page of your own, an easy way to book and a nice message after they leave, in a way the platform allows. We set that up for you.'],
   bron=[('Airbnb Help Center, service fees, checked on December 30, 2026', AIRBNB)], img=('ai-marketing-scan-lifestyle.webp', 900, 600, 'Phone with the results of the free FUNkiness! marketing scan')),
   dict(kleur='roze', kicker='DO IT YOURSELF OR NOT?', h=('You can write it yourself.', 'Or&nbsp;not.'),
   p=['Do you have one to three homes and do you like doing it yourself? Then get the <a href="/island-host-ai-prompt-kit">Island Host AI Prompt Kit</a>. It has 12 prompts for your listing, your photos and your reviews, and it costs $27.',
      'Would you rather not think about it at all? Then we do it for you: the texts, the posts, the campaigns and your booking page. You hand over the keys to your marketing. Keep the ones to the house.'],
   bron=[], img=('jeep3-900.webp', 0, 0, 'The FUNkiness! Jeep in leopard print'))],
  demo=dict(kicker='MADE UP, GOATS INCLUDED', h=('What does a better', 'listing sound&nbsp;like?'),
   p='We made up a vacation home. It\'s called Casa Kabritu, it doesn\'t exist, and it has a pool, a fence and a lot of goats next door. This is what we\'d do with it.',
   cards=[('✍️', 'THE FIRST SENTENCE', 'From "beautiful villa" to&nbsp;this', '"For families with kids who are up at six: there\'s a fence around the pool, the coffee maker is outside, and the neighbors are goats." Now you know right away if this is your house.'),
    ('📷', 'THE FIRST PHOTO', 'Not the empty&nbsp;pool', 'But the breakfast table outside at half past seven, with the pool and the fence behind it. A parent sees that and thinks: yes, there.'),
    ('📅', 'THE EMPTY WEEK', 'A message to old&nbsp;guests', '"Casa Kabritu is suddenly free from the 12th to the 19th. The goats are asking about you. Want to come? Send me a message, and I\'ll hold it for you until Friday."')]),
  faqh='Questions about vacation rental&nbsp;marketing', faq=[
   ('How do I get more bookings for my vacation rental on Curaçao?', 'Say in the first sentence who your home is perfect for, put your best photo first and answer the questions guests always ask. Then reach out to people who\'ve stayed with you before. We can do all of it for you.'),
   ('How do I fill a week after a cancellation?', 'Be quick and be specific. Send your old guests a message with the exact dates, post it on your socials and run a small ad for that week. Someone who already knows your home decides faster.'),
   ('How do I get direct bookings without Airbnb or Booking.com?', 'You need your own page, an easy way to book and a reason for guests to come back. Keep the platforms too, because that\'s where new guests find you. We help you use both.'),
   ('Do you also work for property managers?', 'Yes. We work for owners with one home and for managers with a lot of them. Every home gets its own story, because a studio in Pietermaai isn\'t a family villa in Jan Thiel.'),
   ('Do you do this on Aruba and Bonaire too?', 'Yes, online. You take the photos and videos with your phone, we tell you what we need and do the rest.'),
   ('What does vacation rental marketing cost?', 'That depends on how many homes you have and what you want us to do. Ask for a quote and you know the price before we start.')],
  lees=[('/blog-vacation-rental-marketing-curacao', 'Every vacation rental on Curaçao looks the same online. Here\'s how you don\'t'), ('/social-media-marketing-curacao', 'How we do social media'), ('/marketing-aruba', 'Marketing for businesses on Aruba'), ('/marketing-bonaire', 'Marketing for businesses on Bonaire')],
  cta=('Which week is', 'still&nbsp;free?'), ctap='Send us the link to your listing and we\'ll send you a quote. On Curaçao you can also book a free session, and we\'ll come and have a look at your place.'),
 nl=dict(title='Marketing voor vakantieverhuur Curaçao | FUNkiness!',
  desc='Marketing voor verhuurders en beheerders op Curaçao, Aruba en Bonaire: betere advertenties, rustige weken vullen, een eigen boekingspagina en directe boekingen.',
  dienst='Marketing voor vakantieverhuur', kicker='VILLA\'S · APPARTEMENTEN · BEHEERDERS',
  h1='Marketing voor vakantieverhuur op Curaçao, voor eigenaren en&nbsp;beheerders', h2=('Je gast heeft net geannuleerd.', 'En&nbsp;nu?'),
  tag='Er zit een gat in je kalender, en ergens zit iemand die precies die week graag in jouw huis zou slapen. Wij helpen jullie elkaar te vinden. Met een betere advertentie, je eigen social media en een pagina waar gasten rechtstreeks bij je boeken.',
  alt='Telefoon, tablet en geprinte posts met content voor een vakantiewoning', see='Bekijk wat we doen',
  sh=('Wat doen we voor je', 'vakantiewoning?'), sp='Eén appartement of een hele lijst woningen, op Curaçao, Aruba of Bonaire. Hier kunnen we je mee helpen.',
  cards=[('✍️', 'ADVERTENTIES', 'Een tekst per&nbsp;platform', 'We herschrijven je advertentie voor Airbnb, VRBO en Micazu. Booking.com schrijft zelf een beschrijving, op basis van wat jij invult. Daar lopen we dus je gegevens na.'),
   ('📷', 'FOTO EN VIDEO', 'Welke foto staat&nbsp;vooraan?', 'Die zien gasten voordat ze één woord lezen. Op Curaçao kunnen we komen filmen. Op Aruba en Bonaire vertellen we wat je moet maken, en dan kiezen en bewerken wij.'),
   ('📅', 'RUSTIGE WEKEN', 'Volgende week&nbsp;vrij?', 'Dan gaan we meteen aan de slag: een berichtje naar je oude gasten, een post en een kleine campagne voor precies die data.'),
   ('🏠', 'DIRECTE BOEKINGEN', 'Je eigen&nbsp;voordeur', 'Een eigen pagina waar gasten je huis zien en het kunnen boeken. En een reden om de volgende keer weer bij jou te komen.'),
   ('💬', 'BERICHTEN VAN GASTEN', 'Wat was het wifi-wachtwoord ook&nbsp;alweer?', 'We regelen AI die je helpt met je antwoorden, in de taal van je gast. Jij leest het na, drukt op verzenden en gaat weer naar het strand.')],
  quote=('Eén woning of&nbsp;dertig?', 'Vertel wat je verhuurt, op welk eiland en wat je wilt uitgeven. Dan sturen we je een offerte.'),
  f=[dict(kleur='zand', kicker='EVEN REKENEN', h=('Wat kost een boeking', 'jou&nbsp;eigenlijk?'),
   p=['De meeste verhuurders op Airbnb betalen 15,5% servicekosten. Boekt een gast een week voor $1.500, dan is dat $232,50.',
      'Moet je dan stoppen met Airbnb? Nee. Je krijgt er mensen die nog nooit van je gehoord hebben, en dat is ook wat waard. Maar een gast die al bij je geslapen heeft en het heerlijk vond, hoeft je daar niet opnieuw te zoeken. Boekt die het volgende verblijf rechtstreeks bij jou, dan betaal je die kosten niet.',
      'Daar heb je drie dingen voor nodig: een eigen pagina, een makkelijke manier om te boeken en een leuk berichtje na afloop, op een manier die van het platform mag. Dat regelen wij voor je.'],
   bron=[('Airbnb Helpcentrum, servicekosten, bekeken op 30 december 2026', AIRBNB)], img=('ai-marketing-scan-lifestyle.webp', 900, 600, 'Telefoon met de resultaten van de gratis marketingscan van FUNkiness!')),
   dict(kleur='roze', kicker='ZELF DOEN OF NIET?', h=('Je kunt het zelf schrijven.', 'Of&nbsp;niet.'),
   p=['Heb je één tot drie woningen en vind je het leuk om het zelf te doen? Dan is er de <a href="/island-host-ai-prompt-kit">Island Host AI Prompt Kit</a>. Daar zitten 12 prompts in voor je advertentie, je foto\'s en je reviews, in het Engels uitgelegd, voor $27.',
      'Wil je er liever helemaal niet over nadenken? Dan doen wij het: de teksten, de posts, de campagnes en je boekingspagina. Je geeft ons de sleutels van je marketing. Die van je huis mag je houden.'],
   bron=[], img=('jeep3-900.webp', 0, 0, 'De Jeep van FUNkiness! in panterprint'))],
  demo=dict(kicker='VERZONNEN, INCLUSIEF GEITEN', h=('Hoe klinkt een', 'betere&nbsp;advertentie?'),
   p='We hebben een vakantiehuis verzonnen. Het heet Casa Kabritu, het bestaat niet, en het heeft een zwembad, een hek en een heleboel geiten als buren. Dit zouden we ermee doen.',
   cards=[('✍️', 'DE EERSTE ZIN', 'Van "prachtige villa" naar&nbsp;dit', '"Voor gezinnen met kinderen die om zes uur wakker zijn: er staat een hek om het zwembad, het koffieapparaat staat buiten en de buren zijn geiten." Dan weet je meteen of dit jouw huis is.'),
    ('📷', 'DE EERSTE FOTO', 'Niet het lege&nbsp;zwembad', 'Wel de ontbijttafel buiten om half acht, met daarachter het zwembad en het hek. Een ouder ziet dat en denkt: ja, daarheen.'),
    ('📅', 'DE LEGE WEEK', 'Een berichtje naar oude&nbsp;gasten', '"Casa Kabritu is ineens vrij van 12 tot 19. De geiten vragen naar jullie. Zin om te komen? Stuur me een berichtje, dan hou ik het tot vrijdag voor je vast."')]),
  faqh='Vragen over marketing voor vakantieverhuur', faq=[
   ('Hoe krijg ik meer boekingen voor mijn vakantiewoning op Curaçao?', 'Zeg in de eerste zin voor wie je huis perfect is, zet je beste foto vooraan en geef antwoord op wat gasten altijd vragen. Stuur daarna een berichtje naar mensen die al eens bij je waren. Wij kunnen het allemaal voor je doen.'),
   ('Hoe vul ik een week na een annulering?', 'Wees snel en noem de precieze data. Stuur je oude gasten een berichtje, zet het op je socials en maak een kleine advertentie voor die week. Iemand die je huis al kent, beslist sneller.'),
   ('Hoe krijg ik directe boekingen zonder Airbnb of Booking.com?', 'Je hebt een eigen pagina nodig, een makkelijke manier om te boeken en een reden voor gasten om terug te komen. Hou de platforms er wel bij, want daar vinden nieuwe gasten je. Wij helpen je met allebei.'),
   ('Werken jullie ook voor beheerders?', 'Ja. We werken voor eigenaren met één woning en voor beheerders met een heleboel. Elke woning krijgt een eigen verhaal, want een studio in Pietermaai is geen gezinsvilla in Jan Thiel.'),
   ('Kan dit ook op Aruba en Bonaire?', 'Ja, online. Jij maakt de foto\'s en filmpjes met je telefoon, wij vertellen wat we nodig hebben en doen de rest.'),
   ('Wat kost marketing voor vakantieverhuur?', 'Dat hangt af van hoeveel woningen je hebt en wat wij voor je doen. Vraag een offerte aan, dan weet je de prijs voordat we beginnen.')],
  lees=[('/nl/blog-vacation-rental-marketing-curacao', 'Blog: zo val je op met je vakantiewoning op Curaçao'), ('/nl/social-media-marketing-curacao', 'Zo doen wij social media'), ('/nl/marketing-aruba', 'Marketing voor bedrijven op Aruba'), ('/nl/marketing-bonaire', 'Marketing voor bedrijven op Bonaire')],
  cta=('Welke week is er', 'nog&nbsp;vrij?'), ctap='Stuur ons de link van je advertentie, dan sturen we je een offerte. Op Curaçao kun je ook een gratis sessie plannen, dan komen we bij je kijken.'))

UI = {'en': dict(offerte='Get a quote', label='QUOTE', sessie='Book your free session', wa='Send us a WhatsApp', scan='Do the free scan', lees='Keep reading', bron='Source', bronnen='Sources', pre='', pad=''),
      'nl': dict(offerte='Vraag een offerte aan', label='OFFERTE', sessie='Plan je gratis sessie', wa='Stuur een WhatsApp', scan='Doe de gratis scan', lees='Lees verder', bron='Bron', bronnen='Bronnen', pre='/nl', pad='../')}

def afmeting(f, w, h):
    if w: return w, h
    from PIL import Image
    return Image.open(f).size

def kop(t, tag='h2'):
    return f'<{tag}>{t[0]}<br><span class="script-word">{t[1]}</span></{tag}>'

def kaart(c):
    return f'''
      <div class="service-detail-card">
        <div class="icon-circle">{c[0]}</div>
        <div class="service-label">{c[1]}</div>
        <h3>{c[2]}</h3>
        <p>{c[3]}</p>
      </div>
'''

def pagina(slug, d, taal):
    t, u = d[taal], UI[taal]
    golven = itertools.cycle(d['golven'])
    def golf(van, naar, extra=''):
        # onderkant van de golf loopt door tot de rand
        return f'''
  <div class="wave-divider{extra}" style="background:{KLEUR[van]};margin-bottom:-2px" aria-hidden="true"><svg viewBox="0 0 1440 64" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none"><path d="{next(golven)} L1440,64 L0,64 Z" fill="{KLEUR[naar]}"/></svg></div>
'''
    offerte = f"{u['pre']}/contact?quote={d['quote']}#formContent"
    held = 'roze' if 'demo' in t else 'zand'
    def img(i, cls, alt, extra):
        w, h = afmeting(*i[:3])
        return f'''<div class="{cls} {cls}--{d['vorm']}">
      <img width="{w}" height="{h}" src="{u['pad']}{i[0]}" alt="{html.escape(alt)}" {extra}>
    </div>'''
    def feature(f):
        bron = ''
        if f['bron']:
            links = ', '.join(f'<a href="{l}" target="_blank" rel="noopener">{n}</a>' for n, l in f['bron'])
            bron = f"\n      <p class=\"feature-bron\">{u['bron'] if len(f['bron']) == 1 else u['bronnen']}: {links}</p>"
        ps = '\n'.join(f'      <p>{p}</p>' for p in f['p'])
        return f'''
  <div class="feature-split feature-split--reverse blok-{f['kleur']}">
    <div class="feature-split-content">
      <span class="kicker">{f['kicker']}</span>
      {kop(f['h'], 'h3')}
{ps}{bron}
    </div>
    {img(f['img'], 'feature-split-visual', f['img'][3], 'loading="lazy"')}
  </div>
'''
    uit = golf('creme', held, ' golf-boven')
    uit += f'''
  <div class="page-hero page-hero--split blok-{held}">
    <div>
      <span class="kicker" style="display:block;">{t['kicker']}</span>
      <h1>{t['h1']}</h1>
      {kop(t['h2'])}
      <p class="page-tagline">{t['tag']}</p>
      <div style="display:flex;gap:18px;margin-top:40px;flex-wrap:wrap;align-items:center;">
        <a href="{offerte}" class="black-button">{u['offerte']} <span>↗</span></a>
        <a href="#services" style="display:inline-flex;align-items:center;gap:8px;font-weight:800;font-size:17px;text-decoration:none;color:var(--black);">{t['see']} <span style="color:{'inherit' if held == 'roze' else 'var(--pink)'};">→</span></a>
      </div>
    </div>
    {img(d['hero_img'], 'page-hero-visual', t['alt'], 'loading="eager" fetchpriority="high"')}
  </div>
'''
    uit += golf(held, 'creme')
    uit += f'''
  <section class="services-detail blok-creme" id="services">
    <div class="seo-section" style="padding-bottom:0;">
      {kop(t['sh'])}
      <p>{t['sp']}</p>
    </div>
    <div class="services-detail-grid">
{''.join(kaart(c) for c in t['cards'])}
      <a href="{offerte}" class="service-detail-card">
        <div class="icon-circle">🐆</div>
        <div class="service-label">{u['label']}</div>
        <h3>{t['quote'][0]}</h3>
        <p>{t['quote'][1]}</p>
        <span class="card-cta">{u['offerte']} <span>→</span></span>
      </a>

    </div>
  </section>
'''
    for i, f in enumerate(t['f']):
        uit += golf('creme', f['kleur']) + feature(f) + golf(f['kleur'], 'creme')
        if i == 0 and 'demo' in t:
            m = t['demo']
            uit += f'''
  <section class="services-detail blok-creme" id="example">
    <div class="seo-section" style="padding-bottom:0;">
      <div class="service-label" style="margin-bottom:20px;">{m['kicker']}</div>
      {kop(m['h'])}
      <p>{m['p']}</p>
    </div>
    <div class="services-detail-grid services-detail-grid--drie">
{''.join(kaart(c) for c in m['cards'])}
    </div>
  </section>
'''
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
    lees = '\n'.join(f'          <li><a href="{l}">{n}</a></li>' for l, n in t['lees'])
    fb = f'''
      <p class="feature-bron">{u['bron']}: <a href="{t['faqbron'][1]}" target="_blank" rel="noopener">{t['faqbron'][0]}</a></p>''' if 'faqbron' in t else ''
    uit += f'''
  <section class="faq-section blok-creme">
    <div class="faq-category">
      <h2 style="line-height:1;">{t['faqh']}</h2>
      <div class="faq-list">
{faq}
      </div>
      <div class="read-next read-next--faq">
        <h3>{u['lees']}</h3>
        <ul>
{lees}
        </ul>{fb}
      </div>
    </div>
  </section>
'''
    tweede = (f'<a href="{CAL}" class="book-cta book-cta-lg book-cta-next" data-book>{u["sessie"]} <span>✚</span></a>' if d['boeken']
              else f'<a href="{WA}" class="black-button" style="margin:10px 0;">{u["wa"]} <span>↗</span></a>')
    uit += golf('creme', 'bruin')
    uit += f'''
  <section class="cta-band blok-bruin">
    {kop(t['cta'])}
    <p>{t['ctap']}</p>
    <a href="{offerte}" class="pink-button">{u['offerte']} ↗</a>
    {tweede}
    <p style="margin-top:28px;"><a href="{u['pre']}/scan">{u['scan']} →</a></p>
  </section>
'''
    uit += golf('bruin', 'creme')
    # ---- JSON-LD
    url = f"{B}{u['pre']}/{slug}"
    kaal = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\xa0', ' ')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', 'name': t['title'], 'url': url, 'inLanguage': taal, 'description': t['desc'],
         'publisher': {'@id': B + '/#organization'}, 'dateModified': datetime.date.today().isoformat(),
         'mainEntity': {'@type': 'Service', 'name': t['dienst'], 'serviceType': d['en']['dienst'],
            'provider': {'@type': 'LocalBusiness', '@id': B + '/#organization', 'name': 'FUNkiness!', 'url': B + '/'},
            'areaServed': [{'@type': 'Place', 'name': a, 'sameAs': 'https://en.wikipedia.org/wiki/' + a} for a in d['areas']],
            'description': kaal(t['tag']), 'url': url}},
        {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': kaal(v), 'acceptedAnswer': {'@type': 'Answer', 'text': kaal(a)}} for v, a in t['faq']]}]}
    # ---- schil uit de bestaande pagina
    bron = ('nl/' if taal == 'nl' else '') + 'ai-visibility-curacao.html'
    h = open(bron, encoding='utf-8').read()
    oud_t = re.search(r'<title>(.*?)</title>', h).group(1)
    oud_d = re.search(r'<meta name="description" content="(.*?)"', h).group(1)
    h = h.replace(oud_t, html.escape(t['title'], quote=False)).replace(oud_d, t['desc']).replace('ai-visibility-curacao', slug)
    begin = h.index('  <div class="wave-divider golf-boven"'); eind = h.index('  <footer class="site-footer">')
    h = h[:begin] + uit.lstrip('\n') + '\n' + h[eind:]
    if not d['boeken']:  # Aruba en Bonaire: alleen online, dus geen boekknop voor een bezoek
        h = h.replace('<body>', '<body class="geen-bezoek">')
    h = re.sub(r'  <script>\s*// Offerteaanvraag.*?</script>\s*', '', h, flags=re.S)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n  </script>', h, flags=re.S)
    open(('nl/' if taal == 'nl' else '') + slug + '.html', 'w', encoding='utf-8').write(h)
    print(taal, slug, 'titel', len(t['title']), 'omschrijving', len(t['desc']))

for slug, d in P.items():
    for taal in ('en', 'nl'):
        pagina(slug, d, taal)
