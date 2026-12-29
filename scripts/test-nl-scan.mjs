// Test de Nederlandse scan zonder echte AI, mail, sheet of kosten:
//   node scripts/test-nl-scan.mjs
// Een lokale nep-server speelt de AI, nodemailer wordt vervangen door een lijst in het geheugen.
import { register } from 'module';
import http from 'http';
import { readFileSync } from 'fs';
import assert from 'assert/strict';

let modus = 'goed';
const server = http.createServer((req, res) => {
  let b = '';
  req.on('data', d => b += d).on('end', () => {
    const { tools, messages } = JSON.parse(b), tool = tools[0], prompt = messages[0].content, props = tool.input_schema.properties;
    let input = {};
    if (tool.name === 'submit_checked_report') input = JSON.parse(prompt.match(/DRAFT REPORT TEXT[^\n]*\n([\s\S]*?\n\})/)[1]);
    else if (tool.name === 'submit_translation') {
      const en = JSON.parse(prompt.match(/REPORT FIELDS \(JSON\):\n([\s\S]*?\n\})/)[1]);
      input = Object.fromEntries(Object.entries(en).map(([k, v]) => [k, 'NL ' + v.replace(/(\d),(\d{3})/g, '$1.$2')]));
      if (modus === 'fout') input[Object.keys(input)[0]] += ' 47% meer klanten';
    } else for (const k of Object.keys(props)) {
      input[k] = k === 'chosen_facts' ? props[k].items.enum.slice(0, 3)
        : /_ideas$/.test(k) ? '1. Sunset Stories: Reel, a hook.\n2. Local Heroes: carousel, a hook.\n3. Ask Us: Story, a hook.'
        : k === 'top_quickwin' ? 'Start here.\n1. Pick one goal.\n2. Write it down.\n3. Share it.' : `English text for ${k}.`;
    }
    res.setHeader('content-type', 'application/json');
    res.end(JSON.stringify({ id: 'm', type: 'message', role: 'assistant', model: 'nep', stop_reason: 'tool_use', usage: { input_tokens: 1, output_tokens: 1 }, content: [{ type: 'tool_use', id: 't', name: tool.name, input }] }));
  });
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
Object.assign(process.env, { ANTHROPIC_BASE_URL: `http://127.0.0.1:${server.address().port}`, ANTHROPIC_API_KEY: 'nep', TITAN_PASSWORD: 'nep' });
for (const k of ['GSHEET_WEBHOOK_URL', 'IG_USER_ID', 'IG_ACCESS_TOKEN', 'BREVO_API_KEY']) delete process.env[k];
globalThis.testMails = [];
const nepMail = 'data:text/javascript,' + encodeURIComponent('export default { createTransport: () => ({ sendMail: async m => { globalThis.testMails.push(m); } }) }');
register('data:text/javascript,' + encodeURIComponent(`export async function resolve(s, c, n) { return s === 'nodemailer' ? { url: ${JSON.stringify(nepMail)}, shortCircuit: true } : n(s, c); }`));
for (const m of ['warn', 'error']) console[m] = () => {};

const { VRAGEN } = await import('../api/_scan-vragen.js');
const { MAIL_NL, FEIT_NL, ANTWOORD_NL, VRAAG_NL, metingNl, opvolgingNl, vertaalFout } = await import('../api/_scan-nl.js');
const { FEITEN, CONTEXT, EXTRA_KANALEN } = await import('../api/_scan-vragen.js');

const roep = async (type, taal, locatie = 'curacao', verwacht = 200) => {
  globalThis.testMails.length = 0;
  const { default: handler } = await import(`../api/${type === 'social' ? 'scan' : 'marketing-scan'}.js`);
  const antwoorden = Object.fromEntries(Object.entries(VRAGEN[type]).filter(([, v]) => !v.sectoren).map(([k, v]) => [k, Object.keys(v.scores)[1]]));
  if (type === 'social') antwoorden.other_channels = 'Facebook, TikTok';
  const body = { bedrijf: 'Testbedrijf BV', sector: 'retail', locatie, email: 'test@example.com', telefoon: '+599 91234567', naam: 'Test', functie: 'Eigenaar', social: '@test', instagram: '', bio: type === 'social' ? 'Our bio' : '', site: '', antwoorden, honeypot: '',
    context: { doel: 'Fill quiet periods', publiek: 'Mostly locals', wie: 'I do it myself', fase: 'Established, 5+ years' }, ...(taal ? { taal } : {}) };
  let status = 200, uit;
  await handler({ method: 'POST', body }, { status(s) { status = s; return this; }, json(j) { uit = j; } });
  assert.equal(status, verwacht, JSON.stringify(uit));
  if (verwacht !== 200) return { fout: uit.error, mails: [...globalThis.testMails] };
  return { rapport: uit.rapport, mails: [...globalThis.testMails] };
};

let n = 0;
const check = (naam, f) => { f(); n++; console.log('ok  ' + naam); };

check('elk antwoord heeft een vertaling', () => {
  for (const t of Object.values(VRAGEN)) for (const v of Object.values(t)) for (const a of Object.keys(v.scores)) assert.ok(ANTWOORD_NL[a], a);
  for (const a of [...EXTRA_KANALEN, ...Object.values(CONTEXT).flatMap(c => c.opties)]) assert.ok(ANTWOORD_NL[a], a);
});
check('vaste feiten: zelfde getallen in het Nederlands', () => {
  for (const f of FEITEN.filter(f => !f.locaties.length || ['curacao', 'aruba', 'bonaire'].some(l => f.locaties.includes(l)))) assert.equal(vertaalFout(f.tekst, FEIT_NL[f.id]), '', f.id);
});
check('vragen in de opvolging zijn gelijk aan nl/scan.html', () => {
  const pagina = readFileSync('nl/scan.html', 'utf8').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ');
  for (const t of Object.values(VRAGEN)) for (const k of Object.keys(t)) assert.ok(VRAAG_NL[k] && pagina.includes(VRAAG_NL[k]), k);
});
check('elk website- en Instagram-meetpunt heeft een Nederlandse zin', () => {
  const bron = readFileSync('api/_scan-vragen.js', 'utf8'), blok = bron.slice(bron.indexOf('const punten = ['), bron.indexOf('].filter(([fout]) => fout)'));
  const zinnen = [...blok.matchAll(/['`]([^'`]{8,})['`](?=\s*[\]:])/g)].map(m => m[1].replace(/\$\{seconden[^}]*\}/, '4.2').replace(/\$\{[^}]*\}/g, '99'));
  assert.ok(zinnen.length >= 15, String(zinnen.length));
  for (const z of [...zinnen, 'Best performing format: Reels (average 1,204 likes plus comments over 6 posts)', 'Best day: Friday (average 45.5 over 4 posts)', 'Best time of day: evening (17-24h) (average 45.5 over 4 posts)', 'Longest silence between two posts: 21 days']) assert.ok(metingNl(z), z);
  const v = opvolgingNl({ type: 'marketing', naam: 'Test', bedrijf: 'Zaak', locatie: 'aruba', sector: 'retail', antwoorden: {}, websitePunten: ['a', 'b', 'c', 'no sitemap found', 'no phone link'], laagsteLabel: 'Channels & Reach', laagsteScore: 20, totaalscore: 40, telefoon: '+297 5601234' });
  assert.match(v.whatsapp, /geen sitemap/); assert.match(v.whatsappLink, /wa\.me\/2975601234\?/); assert.match(v.whatsapp, /offerte/);
});
const gebruikt = new Set();
for (const type of ['social', 'marketing']) {
  modus = 'goed';
  const en = await roep(type), enExpliciet = await roep(type, 'en'), nl = await roep(type, 'nl');
  const klant = r => r.mails.find(m => m.to === 'test@example.com'), lead = r => r.mails.find(m => m.to === 'sayhello@funkiness.ai');
  check(`${type}: Engels zonder taal is gelijk aan taal=en`, () => { assert.deepEqual(en.rapport, enExpliciet.rapport); assert.equal(klant(en).html, klant(enExpliciet).html); });
  check(`${type}: Nederlands rapport vertaald, scores gelijk`, () => {
    assert.equal(nl.rapport.taal, 'nl'); assert.equal(nl.rapport.totaalscore, en.rapport.totaalscore);
    assert.match(nl.rapport.intro, /^NL /); assert.match(nl.rapport.feiten[0].tekst, /Curaçao telt 126\.000/); assert.match(nl.rapport.cta_dynamic, /laten we samen/);
  });
  check(`${type}: leadmail Engels, met taalregel`, () => { assert.match(lead(nl).html, />Language<.*>Dutch</s); assert.match(lead(nl).html, /Hoi Test! Met Daisy van FUNkiness!/); assert.match(lead(en).html, /Hi Test! Daisy from FUNkiness! here/); assert.match(lead(nl).html, /English text for intro/); assert.doesNotMatch(lead(en).html, />Language</); });
  check(`${type}: klantmail helemaal Nederlands`, () => {
    for (const [a] of MAIL_NL) if (klant(en).html.includes(a)) gebruikt.add(a);
    assert.match(klant(nl).subject, /staat klaar/);
    const tekst = klant(nl).html.replace(/<[^>]+>/g, '\n').split('\n').map(s => s.trim()).filter(s => s && !s.startsWith('NL '));
    const engels = tekst.filter(s => /\b(the|your|you|and|with|free|to|for|or|our)\b/i.test(s) && !/Social Media & Marketing|DataReportal|Instagram Ranking|Google Business/.test(s) && !/\b(je|jij|jou|en|een|bij)\b/i.test(s));
    assert.deepEqual(engels, []);
  });
  for (const [eiland, naam, zin] of [['aruba', 'Aruba', /Aruba telt 105\.000/], ['bonaire', 'Bonaire', /Bonaire, Sint Eustatius en Saba tellen/]]) {
    const e = await roep(type, 'en', eiland), d = await roep(type, 'nl', eiland);
    check(`${type}: ${naam} krijgt eigen feiten en een offerteaanvraag, nergens een afspraak`, () => {
      assert.match(d.rapport.feiten[0].tekst, zin); assert.equal(e.rapport.afspraak.bezoek, false); assert.match(d.rapport.afspraak.zin, /offerte/); assert.match(d.rapport.cta_dynamic, /offerte/);
      for (const m of e.mails) assert.doesNotMatch(m.html, /free visit|come by|come to you|cal\.com|meeting|Book your|Which day|suits you/);
      assert.doesNotMatch(klant(d).html, /komen naar je toe|bezoek|langs,|afspraak|moment dat|Get a quote|Tell us/);
      assert.match(lead(e).html, /send you a quote/); assert.match(lead(d).html, /stuur ik je een offerte/); assert.match(klant(d).html, /nl\/contact\?quote=scan/);
      for (const [a] of MAIL_NL) if (klant(e).html.includes(a)) gebruikt.add(a);
    });
  }
  const buiten = await roep(type, 'en', 'elders', 400);
  check(`${type}: buiten de ABC-eilanden wordt geweigerd, zonder mail`, () => { assert.match(buiten.fout, /Curaçao, Aruba and Bonaire/); assert.equal(buiten.mails.length, 0); });
  modus = 'fout';
  const mis = await roep(type, 'nl');
  check(`${type}: verzonnen getal in vertaling geeft Engels rapport, geen half rapport`, () => { assert.equal(mis.rapport.vertaling_mislukt, true); assert.equal(mis.rapport.intro, en.rapport.intro); assert.match(klant(mis).html, /Your eye-opener/); });
}
check('elke mailvertaling raakt een echte tekst', () => assert.deepEqual(MAIL_NL.map(m => m[0]).filter(a => !gebruikt.has(a) && !/challenge/.test(a)), []));
console.log(`${n} controles geslaagd`);
server.close();
process.exit(0);
