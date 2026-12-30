// Maakt nl/scan.html uit scan.html. Draai dit na elke wijziging aan scan.html:
//   node scripts/maak-nl-scan.mjs
// Antwoordwaarden (data-value) blijven Engels, want de server rekent daarmee.
// Een tekst zonder vertaling geeft een foutmelding, zodat er nooit stil Engels op de pagina blijft staan.
import { readFileSync, writeFileSync } from 'fs';
import { ANTWOORD_NL } from '../api/_scan-nl.js';

const TEKST = {
  ...ANTWOORD_NL,
  // Menu en footer
  'What We Do': 'Wat we doen', 'Free Scan': 'Gratis scan', 'Blog': 'Blog', 'FAQ': 'FAQ', 'About Daisy': 'Over Daisy', 'Contact': 'Contact', 'Home': 'Home',
  'Book free session': 'Plan gratis sessie', 'Free session': 'Gratis sessie', 'Book your free session': 'Plan je gratis sessie',
  'AI, social media & marketing. Based on Curaçao.': 'AI, social media & marketing. Gevestigd op Curaçao.',
  'Navigation': 'Navigatie', 'Privacy Policy': 'Privacybeleid', 'Cookie Policy': 'Cookiebeleid',
  'Registered on Curaçao, doing business across the ABC Islands (Aruba, Bonaire and Curaçao) · Chamber of Commerce no. 176072': 'Ingeschreven op Curaçao, actief op de ABC-eilanden (Aruba, Bonaire en Curaçao) · Kamer van Koophandel nr. 176072',
  // Intro
  'Your details': 'Jouw gegevens',
  'Free AI & Marketing Scan for businesses on': 'Gratis AI & Marketing Scan voor bedrijven op', 'Curaçao, Aruba and Bonaire.': 'Curaçao, Aruba en Bonaire.', 'Your island': 'Jouw eiland', 'Curaçao': 'Curaçao', 'Aruba': 'Aruba', 'Bonaire': 'Bonaire',
  'Two free scans for businesses on Curaçao, Aruba and Bonaire. Pick the one you need and get your personalized report in minutes.': 'Twee gratis scans voor bedrijven op Curaçao, Aruba en Bonaire. Kies welke je nodig hebt, vul hem in en je persoonlijke rapport staat meteen voor je klaar.',
  'Takes 5 minutes': 'Kost je 5 minuten', 'Personal AI report': 'Persoonlijk AI-rapport', 'Free, no pitch': 'Gratis, zonder verkooppraatje',
  'Pick your scan': 'Kies je scan',
  'Social Media': 'Social Media', 'Social Media Scan': 'Social Media Scan', 'Marketing Strategy': 'Marketingstrategie', 'Marketing Strategy Scan': 'Marketing Strategy Scan',
  'Find out how your social presence holds up. Instagram, TikTok, Facebook, WhatsApp strategy.': 'Ontdek hoe sterk je op social staat. Instagram, TikTok, Facebook en hoe je WhatsApp inzet.',
  'See how your overall marketing measures up. Brand, audience, channels and execution.': 'Zie hoe je marketing er als geheel voor staat. Merk, doelgroep, kanalen en uitvoering.',
  'Start this scan': 'Start deze scan',
  // Stap 1
  'Tell us about': 'Vertel ons over', 'your business.': 'jouw bedrijf.',
  'Business name': 'Bedrijfsnaam', 'Your website': 'Je website', "(if you have one, we'll take a look)": '(heb je er een, dan kijken we even mee)',
  'Your Instagram or Facebook': 'Je Instagram of Facebook', '(fill in this, your website, or both)': '(vul deze in, je website, of allebei)',
  'Your sector': 'Je branche',
  'Hotel / Resort': 'Hotel / Resort', 'Restaurant / Café': 'Restaurant / Café', 'Real Estate': 'Makelaardij', 'Vacation Rental': 'Vakantieverhuur', 'Retail / Shop': 'Winkel / Retail',
  'Finance / Banking': 'Bank / Financieel', 'Marketing / Agency': 'Marketing / Bureau', 'Tours & Activities': 'Tours & Activiteiten', 'Beauty & Wellness': 'Beauty & Wellness',
  'Home & Property Services': 'Huis & Onderhoud', 'Professional Services': 'Zakelijke dienstverlening', 'Other': 'Anders',
  'Your main goal for the next 6 months': 'Je belangrijkste doel voor de komende 6 maanden', 'Who are your customers?': 'Wie zijn je klanten?',
  'Who does your marketing now?': 'Wie doet nu je marketing?', 'Where does your business stand?': 'Waar staat je bedrijf nu?',
  'Your name': 'Je naam', 'Your job title': 'Je functie', 'Your email': 'Je e-mailadres', '(your report summary lands here)': '(hier komt je rapport binnen)',
  'Your phone number': 'Je telefoonnummer', '(WhatsApp works best)': '(WhatsApp werkt het fijnst)',
  "Let's go": 'Kom maar op', 'Next': 'Volgende', 'Step 1': 'Stap 1', 'Step 3': 'Stap 3', 'Step 4': 'Stap 4', 'Step 5': 'Stap 5', 'Loading...': 'Laden...',
  // Vragen social
  'What is your main social media platform?': 'Wat is je belangrijkste social media-platform?', 'Where else are you active?': 'Waar ben je nog meer actief?', '(pick all that apply)': '(kies alles wat klopt)',
  'How often do you post on your main platform?': 'Hoe vaak post je op je belangrijkste platform?', 'Is your audience growing?': 'Groeit je aantal volgers?',
  'Your Instagram or TikTok handle': 'Je accountnaam op Instagram of TikTok', '(optional but recommended)': '(niet verplicht, wel slim)',
  'Paste your current bio here': 'Plak hier je huidige bio', '(Instagram, TikTok or Facebook)': '(Instagram, TikTok of Facebook)',
  'Do you post short videos? (Reels, TikTok, Shorts)': "Post je korte video's? (Reels, TikTok, Shorts)", 'How often do you post Stories?': 'Hoe vaak plaats je Stories?',
  'Where does your profile send people?': 'Waar stuurt je profiel mensen naartoe?',
  'What is your average engagement rate? (likes + comments / followers)': 'Wat is je gemiddelde engagement rate? (likes + reacties / volgers)',
  'How fast do you reply to comments and DMs?': "Hoe snel reageer je op reacties en DM's?", 'Do you know how many customers or leads social media brings you?': 'Weet je hoeveel klanten of aanvragen social media je oplevert?',
  'What type of content do you mainly post?': 'Wat voor content post je vooral?', 'Do you work with a content plan?': 'Werk je met een contentplan?', 'Do customers post about you or tag you?': 'Posten klanten over je of taggen ze je?',
  // Vragen marketing
  'Do you have a clear description of what makes your business different?': 'Kun je helder omschrijven wat jouw bedrijf anders maakt?',
  'How consistent is your visual identity (logo, colors, fonts) across all your channels?': 'Hoe herkenbaar is je huisstijl (logo, kleuren, lettertypes) op al je kanalen?',
  "When someone finds your business, how quickly do they know what you do and who you're for?": 'Als iemand je bedrijf vindt, hoe snel is dan duidelijk wat je doet en voor wie?',
  'How well can you describe your ideal customer?': 'Hoe goed kun je je ideale klant omschrijven?', 'Do you ask customers for online reviews? (Google, TripAdvisor, Booking)': 'Vraag je klanten om online reviews? (Google, TripAdvisor, Booking)',
  'Do you know where your customers come from?': 'Weet je waar je klanten vandaan komen?', 'Do you have a mobile-friendly, up-to-date website?': 'Heb je een actuele website die ook op mobiel goed werkt?',
  'Is your Google Business Profile active?': 'Is je Google-bedrijfsprofiel actief?', 'If someone asks ChatGPT for a business like yours in your area, do you show up?': 'Als iemand ChatGPT vraagt naar een bedrijf zoals dat van jou bij jou in de buurt, kom je dan naar voren?',
  'How active is your business on social media?': 'Hoe actief is je bedrijf op social media?',
  'How many of your bookings come in directly, instead of via platforms like Booking.com, Airbnb or Expedia?': 'Hoeveel van je boekingen komen direct binnen, in plaats van via platforms als Booking.com, Airbnb of Expedia?',
  'Do you use AI to help answer customer questions?': 'Gebruik je AI om vragen van klanten te beantwoorden?', '(WhatsApp, website chat or email)': '(WhatsApp, chat op je website of e-mail)',
  'How often do you message existing customers via WhatsApp or email?': 'Hoe vaak stuur je bestaande klanten een bericht via WhatsApp of e-mail?', 'Do you run paid advertising?': 'Adverteer je?',
  'Do you have a real marketing strategy?': 'Heb je een echte marketingstrategie?', '(clear goals, who you target, which channels, and everything you do follows from it)': '(duidelijke doelen, voor wie, welke kanalen, en alles wat je doet volgt daaruit)',
  'Do you have a dedicated marketing budget?': 'Heb je een vast marketingbudget?', 'Do you actively track your marketing results?': 'Houd je je marketingresultaten bij?',
  'How often do you actively work on your marketing?': 'Hoe vaak ben je echt met je marketing bezig?', 'How do you use AI in your marketing?': 'Hoe gebruik je AI in je marketing?', '(like ChatGPT, Claude or Canva AI)': '(zoals ChatGPT, Claude of Canva AI)',
  // Afronden
  'Your report is round one.': 'Je rapport is ronde één.', 'Yes, keep the tips coming with the FUNky Letter': 'Ja, stuur me ook de FUNky Letter vol tips',
  'The marketing and AI news that matters for businesses on Curaçao, Aruba and Bonaire, with one tip you can use the same day. No boring allowed. You can unsubscribe anytime.': 'Het marketing- en AI-nieuws dat telt voor bedrijven op Curaçao, Aruba en Bonaire, met één tip die je dezelfde dag gebruikt. En het is nog leuk ook. Afmelden kan altijd.',
  'Get my scan report': 'Geef mij mijn rapport',
  "Your report is ready in about 20 seconds. No strings attached, it's yours either way. Questions first?": 'Je rapport verschijnt meteen hierna op je scherm. Je zit nergens aan vast, het is hoe dan ook van jou. Eerst een vraag?',
  'WhatsApp us ↗': 'App ons ↗',
  'Scanning': 'We scannen', 'your socials': 'je socials', '...': '...', "Buckle up. We're pulling zero punches.": 'Riemen vast. We draaien nergens omheen.',
  'Every line gets fact-checked, so give it about 20 seconds.': 'Elke zin wordt gecheckt en daarna vertaald, dus geef het heel even.',
  // Rapport
  'Your Scan': 'Jouw scan', 'Your socials.': 'Jouw socials.', 'Exposed.': 'Open en bloot.', 'Your eye-opener': 'Jouw eye-opener', 'Get a head start on 2027.': 'Begin 2027 met een voorsprong.',
  'Book online, at a time that suits you. We come to you, anywhere on Curaçao, free.': 'Kies online een moment dat jou uitkomt. We komen naar je toe, waar je ook zit op Curaçao, gratis.',
  'Overall Score': 'Totaalscore', 'Already killing it here': 'Hier knal je al', 'Your bio': 'Je bio', 'Your #1 quick win': 'Jouw snelste winst', 'Your challenge': 'Jouw uitdaging', '3 post ideas for you': '3 postideeën voor jou',
  'Made for your answers. We walk you through them at your place, free.': 'Gemaakt op basis van jouw antwoorden. We lopen ze met je door bij jou op de zaak, gratis.',
  'We saw more': 'We zagen meer', 'We come to you and walk you through all of it, free, at your business.': 'We komen naar je toe en lopen alles met je door, gratis, bij jou op de zaak.',
  'or email': 'of mail', 'Plan your free visit': 'Plan je gratis bezoek', 'Download your report': 'Download je rapport', 'Or just WhatsApp us': 'Of stuur ons een WhatsApp',
  'Rather talk than type? Send us a voice note.': 'Liever praten dan typen? Stuur ons een spraakbericht.',
  // Attributen
  'FUNkiness! Marketing Curaçao': 'FUNkiness! Marketingbureau Curaçao', 'Open menu': 'Menu openen', 'The FUNkiness! AI & Marketing Scan on a phone': 'De AI & Marketing Scan van FUNkiness! op een telefoon',
  'e.g. Blue Bay Resort': 'bijv. Blue Bay Resort', 'yourbusiness.com': 'jouwbedrijf.com', '@yourbusiness or facebook.com/yourbusiness': '@jouwbedrijf of facebook.com/jouwbedrijf', 'e.g. Sarah': 'bijv. Sarah', 'e.g. Marketing Manager': 'bijv. Marketingmanager',
  'you@yourbusiness.com': 'jij@jouwbedrijf.com', 'Country code': 'Landcode', 'Phone number': 'Telefoonnummer', '@yourbusiness': '@jouwbedrijf', 'Copy your bio here exactly as it appears on your profile...': 'Kopieer je bio precies zoals die op je profiel staat...',
  'FUNkiness! on Instagram': 'FUNkiness! op Instagram', 'FUNkiness! on Facebook': 'FUNkiness! op Facebook', 'FUNkiness! on TikTok': 'FUNkiness! op TikTok',
  'English': 'English', 'Nederlands': 'Nederlands'
};
// Zelfde in beide talen
const GELIJK = /^(FUNkiness!|Films|FUNky Films|FUNky Letter|Feel Good Funk 🎵|sayhello@funkiness\.ai\.?|WhatsApp|(WhatsApp )?\+599 9 675 1737|© 2026 FUNkiness! Curaçao ·|Boring was never the plan\.|🇨🇼 🇧🇶 \+599|🇦🇼 \+297|🇳🇱 \+31|9 123 4567|🇬🇧|🇳🇱|[^\p{L}]*)$/u;

const KOP = {
  title: 'Gratis Marketing Scan Curaçao | FUNkiness!',
  description: 'Gratis Social Media Scan of Marketing Strategy Scan voor bedrijven op Curaçao, Aruba en Bonaire. In 5 minuten ingevuld, daarna meteen je persoonlijke AI-rapport.',
  keywords: 'gratis marketing scan Curaçao, social media scan Curaçao, marketingstrategie scan Curaçao, AI marketing rapport, FUNkiness, marketingadvies Curaçao',
  social: 'Social Media Scan of Marketing Strategy Scan. 5 minuten invullen, meteen je persoonlijke AI-rapport. Gratis voor bedrijven op Curaçao, Aruba en Bonaire.'
};
// Pagina's met een Nederlandse tegenhanger
const NL_PAD = ['what-we-do', 'scan', 'blog', 'films', 'faq', 'about', 'contact', 'playlist', 'privacy-policy', 'cookie-policy'];

const ontcijfer = s => s.replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const codeer = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const mist = new Set();
const vertaal = ruw => {
  const s = ontcijfer(ruw);
  if (!s || GELIJK.test(s)) return null;
  if (Object.hasOwn(TEKST, s)) return codeer(TEKST[s]);
  mist.add(s);
  return null;
};

const bron = readFileSync('scan.html', 'utf8');
const knip = bron.indexOf('<body>');
let kop = bron.slice(0, knip), body = bron.slice(knip);

kop = kop.replace('<html lang="en">', '<html lang="nl">')
  .replace(/<title>.*?<\/title>/, `<title>${KOP.title}</title>`)
  .replace(/((?:og|twitter):title" content=")[^"]*/g, `$1${KOP.title}`)
  .replace(/(name="description" content=")[^"]*/, `$1${KOP.description}`)
  .replace(/(name="keywords" content=")[^"]*/, `$1${KOP.keywords}`)
  .replace(/((?:og|twitter):description" content=")[^"]*/g, `$1${KOP.social}`)
  .replace(/(rel="canonical" href="|og:url" content=")https:\/\/www\.funkiness\.ai\/scan"/g, '$1https://www.funkiness.ai/nl/scan"')
  .replace('og:locale" content="en_US"', 'og:locale" content="nl_NL"');

body = body.replace(/<!--[\s\S]*?-->/g, '')
  // losse tekst tussen tags; svg en script overslaan
  .replace(/(<svg[\s\S]*?<\/svg>|<script[\s\S]*?<\/script>)|>([^<]+)</g, (m, overslaan, t) => {
    if (overslaan) return m;
    const nl = vertaal(t);
    return nl === null ? m : `>${t.match(/^\s*/)[0]}${nl}${t.match(/\s*$/)[0] || (/&nbsp;$/.test(t) ? '&nbsp;' : '')}<`;
  })
  .replace(/ (placeholder|alt|aria-label)="([^"]*)"/g, (m, a, t) => { const nl = vertaal(t); return nl === null ? m : ` ${a}="${nl}"`; })
  .replace(new RegExp(`href="/(${NL_PAD.join('|')})"(?! aria-label="English")`, 'g'), 'href="/nl/$1"')
  .replace(/href="\/"/g, 'href="/nl/"').replace('href="/#newsletter"', 'href="/nl/#newsletter"')
  // taalschakelaar: Nederlands is hier de actieve taal
  .replaceAll('<a href="/nl/scan" class="lang-active" aria-label="English" hreflang="en">', '<a href="/scan" aria-label="English" hreflang="en">')
  .replaceAll('<a href="/nl/scan" aria-label="Nederlands" hreflang="nl">', '<a href="/nl/scan" class="lang-active" aria-label="Nederlands" hreflang="nl">');

if (mist.size) {
  console.error('Nog geen vertaling voor:\n' + [...mist].map(s => '  ' + JSON.stringify(s)).join('\n'));
  process.exit(1);
}
// Bestanden staan een map hoger
const uit = (kop + body).replace(/(src|href)="(?!https?:|\/|#|mailto:|tel:|\.\.)([^"]+)"/g, '$1="../$2"');

const waarden = h => [...h.matchAll(/data-(?:value|key|category|field|sectors|scan-type)="([^"]*)"/g)].map(m => m[1]).join('|');
if (waarden(bron) !== waarden(uit)) { console.error('Antwoordwaarden wijken af van scan.html'); process.exit(1); }
writeFileSync('nl/scan.html', uit);
console.log('nl/scan.html gemaakt');
