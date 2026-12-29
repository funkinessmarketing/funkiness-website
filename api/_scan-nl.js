// Nederlandse laag voor de scans. De scan zelf (punten, AI-rapport, alle controles, leadmail en sheet)
// draait altijd in het Engels; pas het goedgekeurde klantrapport wordt hier vertaald.
// De code controleert de vertaling op getallen, bronnummers en stappen. Klopt er iets niet,
// dan krijgt de klant het Engelse rapport met een korte uitleg, nooit een half rapport.

// Antwoorden zoals de klant ze ziet (label) en zoals de server ze kent (data-value).
// scripts/maak-nl-scan.mjs gebruikt dezelfde lijst voor nl/scan.html.
import { laagsteAntwoorden, whatsappNaar } from './_scan-vragen.js';

export const ANTWOORD_NL = {
  // Context
  'More customers or bookings': 'Meer klanten of boekingen', 'Better customers or higher prices': 'Betere klanten of hogere prijzen',
  'Fill quiet periods': 'Rustige periodes vullen', 'More brand awareness': 'Meer naamsbekendheid', 'Grow in a new market': 'Groeien in een nieuwe markt',
  'Mostly locals': 'Vooral locals', 'Mostly tourists and visitors': 'Vooral toeristen en bezoekers', 'Locals and tourists': 'Locals en toeristen',
  'Other businesses (B2B)': 'Andere bedrijven (B2B)', 'Both businesses and private customers': 'Zowel bedrijven als particulieren',
  'I do it myself': 'Dat doe ik zelf', 'Someone on my team': 'Iemand uit mijn team', 'An agency or freelancer': 'Een bureau of freelancer', 'Nobody really': 'Eigenlijk niemand',
  'Just starting, no customers yet': 'Net begonnen, nog geen klanten', 'First customers, under 1 year': 'Eerste klanten, korter dan 1 jaar bezig',
  'Up and running, 1 to 5 years': 'Lekker op gang, 1 tot 5 jaar', 'Established, 5+ years': 'Gevestigd, 5 jaar of langer',
  // Social
  'Instagram': 'Instagram', 'Facebook': 'Facebook', 'TikTok': 'TikTok', 'LinkedIn': 'LinkedIn', 'YouTube': 'YouTube', 'WhatsApp Business': 'WhatsApp Business',
  'Not really active': 'Niet echt actief', 'None': 'Nergens anders', 'Nowhere else': 'Nergens anders',
  'Rarely or never': 'Zelden of nooit', '1-2x per week': '1-2x per week', '3-4x per week': '3-4x per week', 'Daily': 'Dagelijks', 'Daily or more': 'Dagelijks of vaker',
  'Not tracked': 'Dat houd ik niet bij', "I don't track it": 'Dat houd ik niet bij', 'Shrinking': 'Het wordt minder', "It's shrinking": 'Het wordt minder',
  'About the same': 'Ongeveer gelijk', 'Growing slowly': 'Groeit langzaam', 'Growing fast': 'Groeit hard',
  'Never': 'Nooit', 'Sometimes': 'Soms', 'Regularly': 'Ja, regelmatig', 'Yes, regularly': 'Ja, regelmatig',
  'It is our main format': 'Dat is waar we vol op inzetten', "It's our main format": 'Dat is waar we vol op inzetten',
  'Weekly': 'Wekelijks', 'A few times a week': 'Een paar keer per week',
  'Nowhere': 'Nergens heen, er staat geen link of knop', "Nowhere, there's no link or button": 'Nergens heen, er staat geen link of knop',
  'Website': 'Naar onze website', 'To our website': 'Naar onze website',
  'WhatsApp or booking': 'Naar WhatsApp of een boekingspagina', 'To WhatsApp or a booking page': 'Naar WhatsApp of een boekingspagina',
  'Clear CTA plus WhatsApp or booking': 'Een duidelijke oproep plus een WhatsApp- of boekingslink', 'A clear call-to-action plus a WhatsApp or booking link': 'Een duidelijke oproep plus een WhatsApp- of boekingslink',
  'I have no idea': 'Geen idee', 'Under 1%': 'Minder dan 1%', '1-3%': '1 tot 3%', '1 to 3%': '1 tot 3%', '3-6%': '3 tot 6%', '3 to 6%': '3 tot 6%', 'Above 6%': 'Meer dan 6%',
  "I don't really reply": 'Ik reageer eigenlijk niet', 'Eventually': 'Uiteindelijk wel', 'Within 24 hours': 'Binnen 24 uur', 'Within 1 hour': 'Binnen 1 uur',
  'No idea': 'Geen idee', 'A rough sense': 'Zo ongeveer', 'We track it roughly': 'We houden het globaal bij', 'We track it exactly': 'We houden het precies bij',
  'Stock photos or reposts': "Stockfoto's of reposts", 'Own photos only': "Alleen onze eigen foto's", 'Our own photos only': "Alleen onze eigen foto's",
  'Mix of photos and video': "Mix van foto's en video", 'Professional video-first': 'Professioneel, vooral video', 'Professional, video-first': 'Professioneel, vooral video',
  'No plan': 'Helemaal geen plan', 'No plan at all': 'Helemaal geen plan', 'Post when inspired': 'Ik post als ik zin heb', 'I post when I feel like it': 'Ik post als ik zin heb',
  'Loose schedule': 'Losse planning', 'Loosely planned': 'Losse planning', 'Full content calendar': 'Volledige contentkalender',
  'Rarely': 'Zelden', 'Often and we share it': 'Vaak, en we delen het', 'Often, and we share it': 'Vaak, en we delen het',
  // Marketing
  'Not sure': 'Weet ik niet', 'Not at all': 'Helemaal niet', 'In my head, not written down': 'In mijn hoofd, niet op papier',
  'Yes, a positioning statement': 'Ja, het staat op papier', 'Yes, used consistently everywhere': 'Ja, en we gebruiken het overal', 'Yes, and used consistently everywhere': 'Ja, en we gebruiken het overal',
  'Very inconsistent': 'Overal anders', 'Somewhat consistent': 'Een beetje hetzelfde', 'Mostly consistent': 'Grotendeels hetzelfde', 'Fully consistent everywhere': 'Overal precies hetzelfde',
  'Not clear at all': 'Helemaal niet duidelijk', 'Somewhat clear': 'Een beetje duidelijk', 'Pretty clear': 'Best duidelijk', 'Crystal clear, immediately': 'Meteen glashelder',
  'I serve anyone who needs me': 'Iedereen die me nodig heeft is welkom', 'I have a rough idea': 'Ik heb een globaal idee',
  'I have a clear customer description': 'Ik heb een duidelijke klantomschrijving', 'Detailed profiles backed by data': 'Uitgewerkte profielen op basis van data',
  'No reviews yet': 'We hebben nog geen reviews', "We don't have reviews yet": 'We hebben nog geen reviews',
  'Have reviews but never ask': 'We hebben reviews, maar vragen er nooit om', 'We have reviews, but we never ask for them': 'We hebben reviews, maar vragen er nooit om',
  'Ask now and then': 'We vragen er af en toe om', 'We ask now and then': 'We vragen er af en toe om',
  'Ask after every sale or service': 'We vragen het na elke verkoop of dienst', 'We ask after every sale or service': 'We vragen het na elke verkoop of dienst',
  'I track most sources': 'Van de meeste weet ik het', 'Track all sources and use the data': 'Ik meet alles en gebruik die data', 'I track all sources and use the data': 'Ik meet alles en gebruik die data',
  'No website': 'Geen website', 'Outdated or not mobile-friendly': 'Ja, maar verouderd of niet mobielvriendelijk', 'Yes but outdated or not mobile-friendly': 'Ja, maar verouderd of niet mobielvriendelijk',
  'Basic, reasonably current': 'Eenvoudige website, redelijk actueel', 'Basic website, reasonably current': 'Eenvoudige website, redelijk actueel',
  'Optimized and regularly updated': 'Ja, geoptimaliseerd en regelmatig bijgewerkt', 'Yes, optimized and regularly updated': 'Ja, geoptimaliseerd en regelmatig bijgewerkt',
  'I do not have one': 'Die heb ik niet', "I don't have one": 'Die heb ik niet', 'Set up but not managed': 'Wel aangemaakt, niet bijgehouden', 'Set up but not actively managed': 'Wel aangemaakt, niet bijgehouden',
  'Completely filled in': "Helemaal ingevuld (diensten, foto's, openingstijden)", 'Completely filled in (services, photos, hours)': "Helemaal ingevuld (diensten, foto's, openingstijden)",
  'Updated every week': 'Ingevuld en elke week bijgewerkt', 'Filled in and updated every week': 'Ingevuld en elke week bijgewerkt',
  'Never checked': 'Nooit gecheckt', 'No': 'Nee', 'Yes, every time': 'Ja, elke keer',
  'Not active': 'Niet actief', 'Occasionally': 'Af en toe', 'Several times a week': 'Meerdere keren per week',
  'I do not know': 'Weet ik niet', "I don't know": 'Weet ik niet', 'Almost all via platforms': 'Bijna alles via platforms', 'Mostly via platforms': 'Vooral via platforms',
  'About half direct': 'Ongeveer de helft direct', 'Mostly direct': 'Vooral direct',
  'Thinking about it': 'We denken erover na', 'For some questions': 'Voor sommige vragen', 'Yes set up and checked regularly': 'Ja, ingericht en regelmatig gecheckt', 'Yes, set up and checked regularly': 'Ja, ingericht en regelmatig gecheckt',
  'Only when they contact us': 'Alleen als zij contact opnemen', 'Now and then': 'Zo nu en dan', 'At least once a month': 'Minstens één keer per maand',
  'Tried without a plan': 'Geprobeerd, zonder duidelijk plan', 'Tried it without a clear plan': 'Geprobeerd, zonder duidelijk plan',
  'Yes with some targeting': 'Ja, redelijk gericht', 'Yes, with some targeting': 'Ja, redelijk gericht',
  'Yes with tracking and optimization': 'Ja, we meten en sturen bij', 'Yes, with tracking and optimization': 'Ja, we meten en sturen bij',
  'No we do what feels right': 'Nee, we doen wat goed voelt', 'No, we do what feels right': 'Nee, we doen wat goed voelt',
  'Some ideas nothing clear yet': 'Wat ideeën, nog niets concreets', 'Some ideas, nothing clear yet': 'Wat ideeën, nog niets concreets',
  'Yes but we rarely follow it': 'Ja, maar we volgen hem zelden', 'Yes, but we rarely follow it': 'Ja, maar we volgen hem zelden',
  'Yes and all our marketing follows from it': 'Ja, en al onze marketing volgt eruit', 'Yes, and all our marketing follows from it': 'Ja, en al onze marketing volgt eruit',
  'No budget': 'Geen budget', 'Flexible depends on the month': 'Flexibel, verschilt per maand', 'Flexible, depends on the month': 'Flexibel, verschilt per maand',
  'Yes a rough budget': 'Ja, een globaal budget', 'Yes, a rough budget': 'Ja, een globaal budget',
  'Clear budget with channel allocation': 'Duidelijk budget, verdeeld per kanaal', 'Clear budget with allocation per channel': 'Duidelijk budget, verdeeld per kanaal',
  'Occasionally check social numbers': 'Af en toe kijk ik naar de social-cijfers', 'Track some KPIs regularly': "Een paar KPI's, regelmatig",
  'Track all metrics and optimize': 'Alles, en we sturen bij op data', 'Track all metrics and optimize based on data': 'Alles, en we sturen bij op data',
  'When I have time': 'Als ik tijd heb', 'Planned at least weekly': 'Ingepland, minstens wekelijks', 'Planned, at least weekly': 'Ingepland, minstens wekelijks',
  'Daily its structured': 'Dagelijks, met structuur', "Daily, it's structured": 'Dagelijks, met structuur',
  'Tried it a few times': 'Een paar keer geprobeerd', 'Regularly for some tasks': 'Regelmatig, voor sommige taken', 'Regularly, for some tasks': 'Regelmatig, voor sommige taken',
  'Built into how we work every week': 'Vast onderdeel van ons werk, elke week', 'Built into how we work, every week': 'Vast onderdeel van ons werk, elke week'
};

export const ONDERDEEL_NL = {
  'Platforms & Reach': 'Platforms & Bereik', 'Video & Profile': 'Video & Profiel', 'Engagement': 'Interactie', 'Content': 'Content',
  'Brand & Positioning': 'Merk & Positionering', 'Audience & Market': 'Doelgroep & Markt', 'Channels & Reach': 'Kanalen & Bereik', 'Strategy & Execution': 'Strategie & Uitvoering'
};

// Vaste vertaling van FEITEN in _scan-vragen.js, per id. Wijzigt een feit daar, wijzig het hier mee
// (de getallencontrole hieronder merkt het als dat vergeten is).
export const FEIT_NL = {
  F1: 'Curaçao ontving in 2025 een recordaantal van 788.427 verblijfsbezoekers, 13% meer dan in 2024. In december 2025 waren Nederland (26.243 bezoekers) en de Verenigde Staten (20.423 bezoekers) de grootste herkomstmarkten.',
  F2: 'Curaçao telt 126.000 internetgebruikers (68,1% van de bevolking), 108.000 social-media-identiteiten (58,1%) en 177.000 mobiele verbindingen (95,6%), eind 2025.',
  F3: 'Advertentiebereik op Curaçao eind 2025: Facebook 108.000 (58,1% van de bevolking), TikTok 102.000 volwassenen (66,7% van de volwassenen), LinkedIn 93.000 leden (50,1% van de bevolking), Instagram 68.000 (36,7% van de bevolking). Dit zijn cijfers over advertentiebereik, geen unieke gebruikers.',
  F11: 'Aruba ontving in 2025 1.515.102 verblijfsbezoekers (voorlopig cijfer), tegenover 1.421.686 in 2024.',
  F12: 'Aruba telt 105.000 internetgebruikers (97,2% van de bevolking), 88.000 social-media-identiteiten (81,4%) en 149.000 mobiele verbindingen (138%), eind 2025.',
  F13: 'Advertentiebereik op Aruba eind 2025: Facebook 85.100 (78,7% van de bevolking), LinkedIn 73.000 leden (67,5%), Instagram 66.000 (61,0%). Dit zijn cijfers over advertentiebereik, geen unieke gebruikers.',
  F21: 'Bonaire ontving in december 2025 19.540 verblijfsbezoekers (voorlopig cijfer), 1,9% meer dan in december 2024. Nederland (43,9%) en de Verenigde Staten (31,9%) waren die maand de grootste markten.',
  F22: 'Bonaire, Sint Eustatius en Saba tellen samen 22.100 internetgebruikers (70,1% van de bevolking), 21.700 social-media-identiteiten (68,7%) en 48.900 mobiele verbindingen (155%), eind 2025. Deze cijfers gelden voor de drie eilanden samen.',
  F4: 'Instagram zegt dat likes, saves en shares de belangrijkste acties zijn die het in Explore voorspelt, en dat Explore kijkt naar hoeveel mensen, en hoe snel, een post liken, erop reageren, hem delen en opslaan.',
  F5: 'Bij Reels voorspelt Instagram hoe waarschijnlijk het is dat iemand een reel doorstuurt, helemaal uitkijkt, liket en naar de audiopagina gaat.',
  F6: 'Bij Stories kijkt Instagram naar hoe vaak iemand de Stories van een account bekijkt en hoe vaak diegene erop reageert, bijvoorbeeld met een like of een DM.',
  F7: 'Instagram Stories verdwijnen na 24 uur uit de feed, het profiel en Direct, tenzij je ze aan een Highlight toevoegt.',
  F8: 'Google rangschikt lokale resultaten vooral op relevantie, afstand en bekendheid. Google schrijft (vertaald): "Meer reviews en positieve beoordelingen kunnen de lokale positie van je bedrijf verbeteren."',
  F9: 'Google schrijft (vertaald): "Als je op reviews van klanten reageert, laat je zien dat je hun feedback waardeert."',
  F10: 'OpenAI gebruikt de crawler OAI-SearchBot om websites in ChatGPT search te tonen. Sites die OAI-SearchBot blokkeren, verschijnen niet in de antwoorden van ChatGPT search.'
};

// Getallen als kale cijferreeks (788,427 en 788.427 zijn gelijk). Kleine getallen mogen als woord geschreven zijn.
const getallen = t => (String(t).replace(/\[\d+\]/g, '').match(/\d+(?:[.,]\d+)*/g) || []).map(n => n.replace(/[.,]/g, '')).filter(n => Number(n) > 10).sort().join(' ');
const bronnummers = t => (String(t).match(/\[\d+\]/g) || []).sort().join('');
const stappen = t => (String(t).match(/^\s*\d\. /gm) || []).length;

// Geeft een foutomschrijving, of '' als de vertaling dezelfde feiten draagt
export function vertaalFout(en, nl) {
  if (typeof nl !== 'string' || !nl.trim()) return 'leeg';
  if (getallen(en) !== getallen(nl)) return 'getallen wijken af';
  if (bronnummers(en) !== bronnummers(nl)) return 'bronnummers wijken af';
  if (stappen(en) !== stappen(nl)) return 'stappen wijken af';
  return '';
}

const netjes = t => t.replace(/\*+/g, '').replace(/\s*\u2014\s*/g, ', ').replace(/ [-\u2013] /g, ', ').replace(/[ \t]+/g, ' ').trim();

const OFFERTE_NL = { bezoek: false, kort: 'a quote', zin: 'Voor Aruba en Bonaire doen we alles online. Vertel wat je nodig hebt, dan sturen we je een offerte.', knop: 'Vraag een offerte aan', wens: 'Ik wil graag een offerte.', ideeen: 'Kies je favoriet en we maken hem samen, online.', sub: 'Begin 2027 met een voorsprong. Vertel wat je nodig hebt, met een groot of klein budget.' };
const AFSPRAAK_NL = { bezoek: true, ideeen: 'We lopen ze met je door bij jou op de zaak, gratis.', sub: 'Begin 2027 met een voorsprong. Kies online een moment dat jou uitkomt. We komen naar je toe, gratis.', kort: 'a free visit', zin: 'We komen naar je toe en lopen alles met je door, gratis, bij jou op de zaak.', knop: 'Plan je gratis bezoek', wens: 'Ik wil graag een bezoek plannen.' };

// Zelfde regels als teasers() in _scan-vragen.js, in het Nederlands
function teasersNl({ instagramFeit, websitePunten, aantalVragen }) {
  const lijst = [];
  if (websitePunten?.length) {
    const n = websitePunten.length, rest = n - Math.min(3, n);
    lijst.push(rest > 0
      ? `Onze websitecheck vond ${n} punten op je homepage die aandacht verdienen. In dit rapport staan er 3; de andere ${rest} nemen we met je door.`
      : `Onze websitecheck vond ${n} ${n === 1 ? 'punt' : 'punten'} op je homepage ${n === 1 ? 'dat aandacht verdient' : 'die aandacht verdienen'}, en we laten je precies zien hoe je dat oplost.`);
  }
  if (instagramFeit?.extra?.length) {
    const heeft = b => instagramFeit.extra.some(e => e.startsWith(b));
    const wat = [heeft('Best performing format') && 'welk soort post', heeft('Best day') && 'welke dag', heeft('Best time') && 'welk moment van de dag'].filter(Boolean);
    lijst.push(`We doken dieper in je laatste Instagram-posts${wat.length ? `: ${wat.join(', ')} bij jou de meeste reacties oplevert` : ''}, welke post het best scoorde, en je langste stilte tussen twee posts.`);
  }
  lijst.push(`Je score voor elk van de ${aantalVragen} vragen, naast elkaar, zodat je precies ziet waar je het snelst winst pakt.`);
  return lijst;
}

const VERTAALREGELS = `You translate an approved English marketing report into Dutch for a business owner on Curaçao, Aruba or Bonaire. The English text has been fact-checked. Your translation may not add, remove or change any claim.
- Write natural, spoken Dutch: direct, bold, warm, a little cheeky. Address the reader with "je" and "jij". Rewrite idea by idea, never word by word.
- Keep every number, percentage and date. Write thousands with a dot and decimals with a comma (788.427 and 68,1%). Leave dates like 2026-12-20 exactly as they are.
- Keep source markers like [1] at the same sentence, and keep numbered steps ("1. ...") each on their own line.
- Text between quotation marks that appears in the GLOSSARY is an answer the client clicked: use the glossary translation, exactly, between quotation marks. Quotes from their own website or bio stay in the original language.
- Quotes from Google, Instagram or OpenAI: translate them into Dutch, keep the quotation marks and write "Google schrijft (vertaald):" or the same for the other source.
- Technical terms in plain Dutch a shop owner understands, never the raw check notation ("tag: yes"): mobile viewport tag = "je site past zich aan op mobiel", structured data = "bedrijfsgegevens in de code voor zoekmachines", meta description = "omschrijving voor Google", H1 = "hoofdkop", page title = "paginatitel", phone link = "klikbaar telefoonnummer", robots.txt allows OAI-SearchBot = "de zoekrobot van ChatGPT mag je site lezen". Same meaning, no extra claim.
- Fields idee_1, idee_2 and idee_3 are names of ideas: give each a short, catchy Dutch name with the same idea, no colon.
- Avoid starting sentence after sentence with "Op de vraag" or "Je antwoord". Vary, as you would when talking.
- Keep names of businesses, products and platforms, and links. Common marketing words may stay English (content, Reels, Stories, engagement).
- Plain text only. No markdown, no em dash, no " - " as a separator. Never use "premium", "luxe" or "momentum".`;

// Vertaalt het goedgekeurde rapport. Geeft { ...rapport, taal: 'nl' } of, als het niet lukt, { ...rapport, taal: 'en', vertaling_mislukt: true }.
export async function vertaalRapport({ client, type, rapport, feiten, antwoorden, context, bedrijf, laagsteLabel, instagramFeit, websitePunten, aantalVragen, ideeNamen, maxMs = 45000 }) {
  const einde = Date.now() + maxMs;
  const cats = type === 'social' ? ['platforms', 'instagram', 'engagement', 'content'] : ['brand', 'audience', 'channels', 'strategy'];
  const ideeVeld = type === 'social' ? 'post_ideas' : 'campaign_ideas';
  const bronTekst = {};
  for (const k of ['intro', 'eye_opener', 'whats_working', 'bio_feedback', 'top_quickwin', 'teaser_wins', 'challenge_answer']) if (rapport[k]?.trim()) bronTekst[k] = rapport[k];
  for (const c of cats) bronTekst[`${c}_feedback`] = rapport[c].feedback;
  ideeNamen(rapport[ideeVeld]).forEach((n, i) => { bronTekst[`idee_${i + 1}`] = n; });
  // Vaste feiten hebben een vaste vertaling; gemeten feiten (F90, F91) gaan mee in de vertaling
  const feitNl = rapport.feiten.map((w, i) => {
    const f = feiten.find(x => x.tekst === w.tekst);
    if (f && FEIT_NL[f.id] && !vertaalFout(w.tekst, FEIT_NL[f.id])) return FEIT_NL[f.id];
    bronTekst[`feit_${i + 1}`] = w.tekst;
    return null;
  });

  const gegeven = [...new Set([...Object.values(antwoorden), ...Object.values(context)].filter(v => typeof v === 'string').flatMap(v => [v, ...v.split(', ')]))];
  const woordenlijst = [...gegeven.filter(v => ANTWOORD_NL[v]).map(v => [v, ANTWOORD_NL[v]]), ...Object.entries(ONDERDEEL_NL)];

  const vertaalGroep = async keys => {
    let reden = '';
    for (let poging = 1; poging <= 2; poging++) {
      const over = einde - Date.now();
      if (over < 4000) break;
      try {
        const message = await client.messages.create({
          model: 'claude-sonnet-5-5',
          max_tokens: 5000,
          output_config: { effort: 'low' },
          tools: [{
            name: 'submit_translation', description: 'Submit the Dutch translation of every field.',
            input_schema: { type: 'object', properties: Object.fromEntries(keys.map(k => [k, { type: 'string' }])), required: keys }
          }],
          tool_choice: { type: 'auto' },
          messages: [{ role: 'user', content: `${VERTAALREGELS}\n\nGLOSSARY:\n${woordenlijst.map(([en, nl]) => `"${en}" = "${nl}"`).join('\n')}\n\nBUSINESS NAME (never translate): ${bedrijf}\n\nREPORT FIELDS (JSON):\n${JSON.stringify(Object.fromEntries(keys.map(k => [k, bronTekst[k]])), null, 2)}\n${reden ? `\nYour previous translation was rejected: ${reden}. Fix that.\n` : ''}\nCall submit_translation once with every field.` }]
        }, { timeout: poging === 1 ? Math.min(over, 28000) : over, maxRetries: 0 });
        const uit = message.content.find(b => b.type === 'tool_use')?.input || {};
        const fout = keys.map(k => [k, vertaalFout(bronTekst[k], uit[k])]).filter(([, f]) => f);
        if (!fout.length) return Object.fromEntries(keys.map(k => [k, netjes(uit[k])]));
        reden = fout.map(([k, f]) => `${k}: ${f}`).join('; ');
        console.warn(`Vertaling poging ${poging} afgekeurd:`, reden);
      } catch (err) {
        console.error(`Vertaling poging ${poging} mislukt:`, err.message);
      }
    }
    throw new Error(reden || 'geen tijd of geen antwoord');
  };

  try {
    // Twee helften tegelijk: scheelt de helft van de wachttijd
    const keys = Object.keys(bronTekst);
    const nl = Object.assign({}, ...await Promise.all([0, 1].map(g => keys.filter((_, i) => i % 2 === g)).filter(g => g.length).map(vertaalGroep)));
    const uit = { ...rapport, taal: 'nl' };
    const opCuracao = rapport.afspraak.bezoek;
    for (const k of ['intro', 'eye_opener', 'whats_working', 'bio_feedback', 'top_quickwin', 'teaser_wins', 'challenge_answer']) if (nl[k]) uit[k] = nl[k];
    for (const c of cats) uit[c] = { ...rapport[c], feedback: nl[`${c}_feedback`] };
    uit[ideeVeld] = [1, 2, 3].filter(i => nl[`idee_${i}`]).map(i => `${i}. ${nl[`idee_${i}`].replace(/:/g, '')}:`).join('\n');
    uit.feiten = rapport.feiten.map((w, i) => ({ ...w, tekst: feitNl[i] || nl[`feit_${i + 1}`] }));
    uit.fomo = uit.feiten.map(w => `${w.tekst} [${w.nr}]`).join(' ');
    uit.cta_dynamic = `${bedrijf}, laten we samen je ${ONDERDEEL_NL[laagsteLabel]} doornemen, zodat je met een voorsprong aan 2027 begint. ${opCuracao ? 'Kies online een moment dat jou uitkomt. We komen bij je langs, gratis.' : 'Vertel wat je nodig hebt, dan sturen we je een offerte.'}`;
    uit.afspraak = opCuracao ? AFSPRAAK_NL : OFFERTE_NL;
    uit.meer = teasersNl({ instagramFeit, websitePunten, aantalVragen });
    return uit;
  } catch (err) {
    console.error('Rapport blijft Engels:', err.message);
    return { ...rapport, taal: 'en', vertaling_mislukt: true };
  }
}

// Vaste teksten van de klantmail. Elke regel moet precies zo in de Engelse mail staan (scripts/test-nl-scan.mjs controleert dat).
export const MAIL_NL = [
  ['>Hey ', '>Hoi '],
  ['>Your eye-opener<', '>Jouw eye-opener<'],
  ['>Book your free session →<', '>Plan je gratis sessie →<'],
  ['>Get a head start on 2027. Book online, at a time that suits you. We come to you, free.<', '>Begin 2027 met een voorsprong. Kies online een moment dat jou uitkomt. We komen naar je toe, gratis.<'],
  ['>Get a head start on 2027. Tell us what you need, big budget or small.<', `>${OFFERTE_NL.sub}<`],
  ['https://www.funkiness.ai/contact?quote=scan', 'https://www.funkiness.ai/nl/contact?quote=scan'],
  ['>Get a quote →<', '>Vraag een offerte aan →<'],
  ['>Overall Score / 100<', '>Totaalscore / 100<'],
  [">What's working<", '>Wat al lekker loopt<'],
  ['>Your scores, by category<', '>Je scores per onderdeel<'],
  ['>Platforms &amp; Reach, ', '>Platforms &amp; Bereik, '], ['>Video &amp; Profile, ', '>Video &amp; Profiel, '], ['>Engagement, ', '>Interactie, '],
  ['>Brand &amp; Positioning, ', '>Merk &amp; Positionering, '], ['>Audience &amp; Market, ', '>Doelgroep &amp; Markt, '],
  ['>Channels &amp; Reach, ', '>Kanalen &amp; Bereik, '], ['>Strategy &amp; Execution, ', '>Strategie &amp; Uitvoering, '],
  ['>Your bio<', '>Je bio<'],
  ['>Your #1 Quick Win<', '>Jouw snelste winst<'],
  ['>Your challenge<', '>Jouw uitdaging<'],
  ['>3 post ideas for ', '>3 postideeën voor '], ['>3 campaign ideas for ', '>3 campagne-ideeën voor '],
  ['>Made for your answers. We walk you through them at your place, free.<', '>Gemaakt op basis van jouw antwoorden. We lopen ze met je door bij jou op de zaak, gratis.<'],
  [">Made for your answers. Pick your favorite and we'll make it together, online.<", `>Gemaakt op basis van jouw antwoorden. ${OFFERTE_NL.ideeen}<`],
  ['>2 more wins we spotted<', '>Nog 2 kansen die we zagen<'],
  ['>Worth knowing<', '>Goed om te weten<'],
  ['>We saw more<', '>We zagen meer<'],
  ['>We come to you and walk you through all of it, free, at your business. Plan it via WhatsApp <', `>${AFSPRAAK_NL.zin} Plan het via WhatsApp <`],
  [">For Aruba and Bonaire we do everything online. Tell us what you need and we'll send you a quote. Send us a WhatsApp <", `>${OFFERTE_NL.zin} Stuur ons een WhatsApp <`],
  ['</a> or reply to this email.<', '</a> of beantwoord deze mail.<'],
  ['>Sources<', '>Bronnen<'],
  ['>Rather chat first? <', '>Liever eerst even appen? <'], ['>WhatsApp us<', '>Stuur ons een WhatsApp<'],
  ['<br>Questions? Reply to this email or WhatsApp: ', '<br>Vragen? Beantwoord deze mail of app: '],
  [encodeURIComponent('Hi FUNkiness! I did the scan for '), encodeURIComponent('Hoi FUNkiness! Ik heb de scan gedaan voor ')],
  [encodeURIComponent("I'd like to plan a visit. Days and times that suit me: "), encodeURIComponent(`${AFSPRAAK_NL.wens} Dagen en tijden die mij uitkomen: `)],
  [encodeURIComponent("I'd like a quote. This is what I need: "), encodeURIComponent(`${OFFERTE_NL.wens} Dit heb ik nodig: `)]
];

export const mailInTaal = (html, taal) => taal === 'nl' ? MAIL_NL.reduce((h, [en, nl]) => h.replaceAll(en, nl), html) : html;

// Vragen zoals ze op nl/scan.html staan (scripts/test-nl-scan.mjs controleert dat ze gelijk blijven)
export const VRAAG_NL = {
  main_platform: 'Wat is je belangrijkste social media-platform?', posting_freq: 'Hoe vaak post je op je belangrijkste platform?', growth: 'Groeit je aantal volgers?',
  short_video: "Post je korte video's? (Reels, TikTok, Shorts)", stories: 'Hoe vaak plaats je Stories?', profile_cta: 'Waar stuurt je profiel mensen naartoe?',
  engagement_rate: 'Wat is je gemiddelde engagement rate? (likes + reacties / volgers)', reply_speed: "Hoe snel reageer je op reacties en DM's?",
  social_results: 'Weet je hoeveel klanten of aanvragen social media je oplevert?', content_type: 'Wat voor content post je vooral?', content_plan: 'Werk je met een contentplan?',
  customer_content: 'Posten klanten over je of taggen ze je?',
  positioning: 'Kun je helder omschrijven wat jouw bedrijf anders maakt?', visual_consistency: 'Hoe herkenbaar is je huisstijl (logo, kleuren, lettertypes) op al je kanalen?',
  clarity: 'Als iemand je bedrijf vindt, hoe snel is dan duidelijk wat je doet en voor wie?', ideal_customer: 'Hoe goed kun je je ideale klant omschrijven?',
  reviews: 'Vraag je klanten om online reviews? (Google, TripAdvisor, Booking)', customer_source: 'Weet je waar je klanten vandaan komen?',
  website: 'Heb je een actuele website die ook op mobiel goed werkt?', google_profile: 'Is je Google-bedrijfsprofiel actief?',
  ai_visibility: 'Als iemand ChatGPT vraagt naar een bedrijf zoals dat van jou bij jou in de buurt, kom je dan naar voren?', social_presence: 'Hoe actief is je bedrijf op social media?',
  direct_bookings: 'Hoeveel van je boekingen komen direct binnen, in plaats van via platforms als Booking.com, Airbnb of Expedia?',
  whatsapp_email: 'Hoe vaak stuur je bestaande klanten een bericht via WhatsApp of e-mail?', paid_ads: 'Adverteer je?', marketing_strategy: 'Heb je een echte marketingstrategie?',
  budget: 'Heb je een vast marketingbudget?', tracking: 'Houd je je marketingresultaten bij?', marketing_time: 'Hoe vaak ben je echt met je marketing bezig?',
  ai_use: 'Hoe gebruik je AI in je marketing?', ai_customers: 'Gebruik je AI om vragen van klanten te beantwoorden?'
};

// Meetpunten uit analyseerWebsite() en leesInstagram(). Staat een zin er niet tussen, dan komt hij niet in het bericht.
const DAG_NL = { Monday: 'maandag', Tuesday: 'dinsdag', Wednesday: 'woensdag', Thursday: 'donderdag', Friday: 'vrijdag', Saturday: 'zaterdag', Sunday: 'zondag' };
const VORM_NL = { Reels: 'Reels', carousels: 'carrousels', photos: "foto's", videos: "video's" };
const DEEL_NL = { night: "'s nachts", morning: "'s ochtends", afternoon: "'s middags", evening: "'s avonds" };
const cijfer = n => n.includes('.') ? n.replace('.', ',') : n.replace(/,/g, '.');
const METING_NL = [
  [/^no secure connection \(HTTPS\)$/, () => 'er is geen beveiligde verbinding (HTTPS)'],
  [/^homepage took ([\d.]+) seconds to load from our server$/, m => `je homepage deed er ${cijfer(m[1])} seconden over om te laden vanaf onze server`],
  [/^no mobile viewport tag$/, () => 'de instelling die je pagina op mobiel laat passen ontbreekt'],
  [/^no page title$/, () => 'je homepage heeft geen paginatitel'],
  [/^page title is (\d+) characters/, m => `je paginatitel is ${m[1]} tekens lang, en zoekresultaten tonen er meestal zo'n 60`],
  [/^no meta description$/, () => 'je homepage heeft geen omschrijving voor Google'],
  [/^meta description is (\d+) characters/, m => `je omschrijving voor Google is ${m[1]} tekens lang, en zoekresultaten tonen er meestal zo'n 155`],
  [/^no H1 heading/, () => 'je homepage heeft geen hoofdkop (H1)'],
  [/^(\d+) H1 headings/, m => `je homepage heeft ${m[1]} hoofdkoppen (H1) in plaats van 1`],
  [/^no business details in structured data/, () => 'je bedrijfsgegevens staan niet in de code die zoekmachines lezen (structured data)'],
  [/^no social sharing image/, () => 'er is geen beeld ingesteld voor als iemand je site deelt'],
  [/^no language set/, () => 'de taal van je pagina is niet ingesteld'],
  [/^no WhatsApp link$/, () => 'er staat geen WhatsApp-link op je homepage'],
  [/^no phone link$/, () => 'er staat geen klikbaar telefoonnummer op je homepage'],
  [/^robots\.txt blocks OAI-SearchBot/, () => 'je site blokkeert OAI-SearchBot, de crawler die ChatGPT search gebruikt'],
  [/^no sitemap found$/, () => 'we vonden geen sitemap'],
  [/^Best performing format: (\w+) \(average ([\d.,]+) likes plus comments over (\d+) posts\)$/, m => VORM_NL[m[1]] && `je best scorende soort post: ${VORM_NL[m[1]]}, met gemiddeld ${cijfer(m[2])} likes en reacties over ${m[3]} posts`],
  [/^Best day: (\w+) \(average ([\d.,]+) over (\d+) posts\)$/, m => DAG_NL[m[1]] && `je beste dag is ${DAG_NL[m[1]]}, met gemiddeld ${cijfer(m[2])} likes en reacties over ${m[3]} posts`],
  [/^Best time of day: (\w+) \((\d+)-(\d+)h\) \(average ([\d.,]+) over (\d+) posts\)$/, m => DEEL_NL[m[1]] && `je scoort het best ${DEEL_NL[m[1]]} (${m[2]} tot ${m[3]} uur), met gemiddeld ${cijfer(m[4])} likes en reacties over ${m[5]} posts`],
  [/^Longest silence between two posts: (\d+) days$/, m => `je langste stilte tussen twee posts was ${m[1]} ${m[1] === '1' ? 'dag' : 'dagen'}`]
];
export const metingNl = en => { for (const [re, f] of METING_NL) { const m = String(en).match(re); if (m) return f(m) || ''; } return ''; };

// Zelfde opvolging als opvolging() in _scan-vragen.js, voor wie de Nederlandse scan invulde
export function opvolgingNl({ type = 'marketing', naam, bedrijf, locatie, sector, antwoorden, websitePunten = [], instagramFeit = null, ideeen = '', laagsteLabel, laagsteScore, totaalscore, telefoon, telefoon_nl }) {
  const hoi = naam ? `Hoi ${naam}` : 'Hoi';
  const scanNaam = type === 'social' ? 'Social Media Scan' : 'Marketing Scan';
  const wat = type === 'social' ? 'je laatste Instagram-posts' : 'je website';
  const metingen = (type === 'social' ? (instagramFeit?.extra || []).filter(e => !e.startsWith('Best post')) : websitePunten.slice(3))
    .map(metingNl).filter(Boolean).slice(0, 2)
    .map((m, i) => i === 0 ? `We keken nog wat dieper naar ${wat} en vonden iets dat niet in je rapport staat: ${m}.` : `Nog iets over ${wat} dat het rapport niet haalde: ${m}.`);
  const haken = [...metingen, ...laagsteAntwoorden(type, antwoorden, sector).map(q => `Op de vraag "${VRAAG_NL[q.key]}" antwoordde je "${ANTWOORD_NL[q.antwoord]}". Dat is een van je laagste scores in de scan, dus daar zou ik beginnen.`)];
  const idee = ideeen.match(/^\s*1\.\s*([^:\n]{3,80}):/m)?.[1]?.trim();
  const opCuracao = locatie === 'curacao';
  const uitnodiging = opCuracao ? `Ik kom graag gratis bij ${bedrijf} langs om de rest met je door te lopen.` : `Vertel me wat je nodig hebt voor ${bedrijf}, dan stuur ik je een offerte. We doen alles online.`;
  const afsluiting = 'Daisy\nFUNkiness! AI, Social Media & Marketing, Curaçao\nWhatsApp: +599 9 675 1737';
  const whatsapp = `${hoi}! Met Daisy van FUNkiness!. Je ${scanNaam} voor ${bedrijf} is net binnen, leuk dat je hem hebt gedaan. ${haken[0]} ${uitnodiging} ${opCuracao ? 'Welke dag komt jou deze week uit?' : 'Waar zou jij mee beginnen?'}`;
  return {
    whatsapp, whatsappLink: whatsappNaar(telefoon || telefoon_nl, whatsapp),
    dag3: {
      onderwerp: `${bedrijf}: nog één ding uit je scan`,
      tekst: [`${hoi},`,
        `Even kort. ${bedrijf} haalde ${totaalscore}/100 in de scan, en we zagen meer dan er in het rapport paste.`,
        haken[1] || haken[0],
        idee ? `Van de 3 ${type === 'social' ? 'postideeën' : 'campagne-ideeën'} in je rapport wil ik "${idee}" het liefst meteen met je maken.` : '',
        `${uitnodiging} ${opCuracao ? 'Stuur gerust een dag en tijd terug die jou uitkomen, of app me.' : 'Beantwoord gerust deze mail of app me.'}`, afsluiting].filter(Boolean).join('\n\n')
    },
    dag8: {
      onderwerp: `De deur staat open, ${naam || bedrijf}`,
      tekst: [`${hoi},`,
        `Laatste berichtje van mij, beloofd. Je laagste onderdeel in de scan was ${ONDERDEEL_NL[laagsteLabel]} (${laagsteScore}/100), dus daar zou ik met ${bedrijf} als eerste induiken.`,
        `Heb je er zin in? Beantwoord deze mail of app me, ${opCuracao ? 'dan plannen we je gratis bezoek' : 'dan stuur ik je een offerte'}.`,
        `Boring was never the plan,\n${afsluiting}`].join('\n\n')
    }
  };
}
