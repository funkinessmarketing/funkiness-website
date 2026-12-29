const TOTAL_STEPS = 5;
let currentStep = 0;
const answers = {};
const fieldSelections = {};
let scanType = null;

// Taal van de pagina: /scan is Engels, /nl/scan is Nederlands
const NL = document.documentElement.lang === 'nl';
const L = (en, nl) => NL ? nl : en;

// Advertentiebron (utm_source) onthouden, zodat de sheet ziet welke aanvragen uit een advertentie komen
const scanBron = (() => {
  try {
    const u = new URLSearchParams(location.search).get('utm_source');
    if (u) sessionStorage.setItem('scanBron', u);
    return (sessionStorage.getItem('scanBron') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 30);
  } catch { return ''; }
})();

const STEP_HEADERS = {
  social: {
    2: { eyebrow: L('Step 1: Your Channels', 'Stap 1: Je kanalen'),  h2: L('Where are you<br><span class="scan-pink">showing up?</span>', 'Waar laat jij<br><span class="scan-pink">je zien?</span>') },
    3: { eyebrow: L('Step 2: Video & Profile', 'Stap 2: Video & Profiel'), h2: L('Let\'s look at<br><span class="scan-pink">your profile.</span>', 'We duiken in<br><span class="scan-pink">je profiel.</span>') },
    4: { eyebrow: L('Step 3: Engagement', 'Stap 3: Interactie'),      h2: L('Are people actually<br><span class="scan-pink">interacting?</span>', 'Gebeurt er ook<br><span class="scan-pink">echt iets?</span>') },
    5: { eyebrow: L('Step 4: Content', 'Stap 4: Content'),         h2: L('What does your<br><span class="scan-pink">content look like?</span>', 'Hoe ziet jouw<br><span class="scan-pink">content eruit?</span>') },
  },
  marketing: {
    2: { eyebrow: L('Step 1: Brand & Positioning', 'Stap 1: Merk & Positionering'),  h2: L('What makes you<br><span class="scan-pink">different?</span>', 'Wat maakt jou<br><span class="scan-pink">anders?</span>') },
    3: { eyebrow: L('Step 2: Audience & Market', 'Stap 2: Doelgroep & Markt'),    h2: L('Who are you<br><span class="scan-pink">talking to?</span>', 'Tegen wie<br><span class="scan-pink">praat je?</span>') },
    4: { eyebrow: L('Step 3: Channels & Reach', 'Stap 3: Kanalen & Bereik'),     h2: L('How do people<br><span class="scan-pink">find you?</span>', 'Hoe vinden<br><span class="scan-pink">mensen jou?</span>') },
    5: { eyebrow: L('Step 4: Strategy & Execution', 'Stap 4: Strategie & Uitvoering'), h2: L('Do you have<br><span class="scan-pink">a real plan?</span>', 'Heb je een<br><span class="scan-pink">echt plan?</span>') },
  }
};

function showStep(n) {
  document.querySelectorAll('.scan-step').forEach(s => s.classList.remove('active'));
  const target = document.querySelector(`.scan-step[data-step="${n}"]`);
  if (target) {
    target.classList.add('active');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }
  updateProgress(n);

  const progressWrap = document.getElementById('scanProgressWrap');
  if (progressWrap) {
    progressWrap.style.display = (n === 0 || n >= 6) ? 'none' : 'flex';
  }

  if (n === 1 && scanType) {
    const eyebrow = document.getElementById('step1Eyebrow');
    if (eyebrow) eyebrow.textContent = scanType === 'social' ? 'Social Media Scan' : 'Marketing Strategy Scan';
  }

  if (n >= 2 && n <= 5 && scanType && target) {
    const headers = STEP_HEADERS[scanType][n];

    if (headers) {
      const eyebrow = target.querySelector('.scan-eyebrow');
      const h2 = target.querySelector('.scan-h2');
      if (eyebrow) eyebrow.textContent = headers.eyebrow;
      if (h2) h2.innerHTML = headers.h2;
    }
    target.querySelectorAll('.scan-qs').forEach(qs => {
      qs.style.display = qs.dataset.scanType === scanType ? 'block' : 'none';
    });
    // Vragen die alleen voor bepaalde sectoren gelden
    target.querySelectorAll('.scan-question[data-sectors]').forEach(q => {
      const zichtbaar = q.dataset.sectors.split(',').includes(fieldSelections['sector']);
      q.style.display = zichtbaar ? '' : 'none';
      if (!zichtbaar) delete answers[q.dataset.key];
    });
  }
}

function updateProgress(step) {
  const fill = document.getElementById('progressFill');
  const label = document.getElementById('progressLabel');
  if (!fill || !label) return;
  // steps 1-5 visible (1=contact, 2-5=questions), 5 total
  const visibleStep = step; // step 1 = info, 2-5 = questions
  const pct = visibleStep >= 5 ? 100 : Math.round((visibleStep / 5) * 100);
  fill.style.width = pct + '%';
  if (visibleStep === 1) label.textContent = L('Your details', 'Jouw gegevens');
  else if (visibleStep >= 2 && visibleStep <= 5) label.textContent = L(`Question ${visibleStep - 1} of 4`, `Vraag ${visibleStep - 1} van 4`);
  else label.textContent = L('Done!', 'Klaar!');
}

function nextStep() {
  if (!validateStep(currentStep)) return;
  currentStep++;
  showStep(currentStep);
}

function validateStep(step) {
  if (step === 0) {
    if (!scanType) {
      document.querySelectorAll('.scan-type-card').forEach(c => {
        c.classList.add('pulse');
        setTimeout(() => c.classList.remove('pulse'), 600);
      });
      return false;
    }
    return true;
  }

  if (step === 1) {
    const fields = ['bedrijf', 'naam', 'functie', 'email'];
    for (const id of fields) {
      const val = document.getElementById(id).value.trim();
      const ok = id === 'email' ? /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val) : val.length > 0;
      if (!ok) { shake(id); return false; }
    }
    const cw = document.getElementById('telefoon').value.replace(/\D/g, '').replace(/^0+/, '');
    const minCijfers = document.getElementById('landcode').value === '+31' ? 9 : 7;
    if (cw.length < minCijfers) { shake('telefoon'); return false; }
    const siteIn = document.getElementById('site_url').value.trim();
    const socialIn = document.getElementById('social_profiel').value.trim();
    if (!siteIn && !socialIn) { shake('social_profiel'); return false; }
    for (const [veld, tekst] of [['locatie', L('your island', 'je eiland')], ['doel', L('your main goal', 'je belangrijkste doel')], ['publiek', L('who your customers are', 'wie je klanten zijn')], ['wie', L('who does your marketing', 'wie je marketing doet')], ['fase', L('where your business stands', 'waar je bedrijf nu staat')]]) {
      if (!fieldSelections[veld]) {
        alert(L(`Please select ${tekst}.`, `Kies nog even ${tekst}.`));
        return false;
      }
    }
    if (!fieldSelections['sector']) {
      alert(L('Please select your sector.', 'Kies nog even je branche.'));
      return false;
    }
    return true;
  }

  const stepEl = document.querySelector(`.scan-step[data-step="${step}"]`);
  const activeQs = stepEl.querySelector(`.scan-qs[data-scan-type="${scanType}"]`);
  const questions = activeQs ? activeQs.querySelectorAll('.scan-question') : [];
  for (const q of questions) {
    if (q.style.display === 'none') continue;
    if (!answers[q.dataset.key]) {
      // Duidelijk laten zien welke vraag nog open staat
      q.scrollIntoView({ behavior: 'smooth', block: 'center' });
      q.classList.add('scan-question-missing');
      if (!q.querySelector('.scan-missing-note')) {
        q.querySelector('.scan-q-label').insertAdjacentHTML('afterend', `<p class="scan-missing-note">${L('Pick one answer to continue', 'Kies een antwoord om verder te gaan')}</p>`);
      }
      q.querySelectorAll('.scan-option-btn').forEach(b => b.classList.add('pulse'));
      setTimeout(() => q.querySelectorAll('.scan-option-btn').forEach(b => b.classList.remove('pulse')), 600);
      return false;
    }
  }
  return true;
}

function shake(id) {
  const el = document.getElementById(id);
  if (!el) return;
  el.style.borderColor = '#f21b7a';
  el.classList.add('scan-shake');
  el.focus();
  setTimeout(() => el.classList.remove('scan-shake'), 500);
}

document.addEventListener('click', (e) => {
  const typeCard = e.target.closest('.scan-type-card');
  if (typeCard) {
    document.querySelectorAll('.scan-type-card').forEach(c => c.classList.remove('selected'));
    typeCard.classList.add('selected');
    scanType = typeCard.dataset.scanType;
    for (const key in answers) delete answers[key];
    // Kaart kiezen is meteen starten
    if (currentStep === 0) nextStep();
    return;
  }

  const btn = e.target.closest('.scan-option-btn');
  if (!btn) return;
  const group = btn.closest('[data-field]');
  const question = btn.closest('.scan-question');
  if (group) {
    group.querySelectorAll('.scan-option-btn').forEach(b => b.classList.remove('selected'));
    btn.classList.add('selected');
    fieldSelections[group.dataset.field] = btn.dataset.value;
    // Afspraak plannen kan alleen op Curaçao: boekknoppen in het menu verdwijnen voor Aruba en Bonaire
    if (group.dataset.field === 'locatie') document.body.classList.toggle('geen-bezoek', btn.dataset.value !== 'curacao');
    // Landcode volgt het eiland, behalve als iemand zelf +31 koos
    const code = document.getElementById('landcode');
    if (group.dataset.field === 'locatie' && code && code.value !== '+31') code.value = btn.dataset.value === 'aruba' ? '+297' : '+599';
  } else if (question && question.dataset.multi) {
    // Meerdere antwoorden: aan/uit zetten, 'None' sluit de rest uit
    const isNone = btn.dataset.value === 'None';
    question.querySelectorAll('.scan-option-btn').forEach(b => {
      if (isNone ? b !== btn : b.dataset.value === 'None') b.classList.remove('selected');
    });
    btn.classList.toggle('selected');
    const gekozen = [...question.querySelectorAll('.scan-option-btn.selected')].map(b => b.dataset.value);
    if (gekozen.length) answers[question.dataset.key] = { value: gekozen.join(', '), category: 'context' };
    else delete answers[question.dataset.key];
    question.classList.remove('scan-question-missing');
    question.querySelector('.scan-missing-note')?.remove();
  } else if (question) {
    question.querySelectorAll('.scan-option-btn').forEach(b => b.classList.remove('selected'));
    btn.classList.add('selected');
    question.classList.remove('scan-question-missing');
    question.querySelector('.scan-missing-note')?.remove();
    answers[question.dataset.key] = {
      value: btn.dataset.value,
      category: question.dataset.category
    };
  }
});

async function submitScan() {
  if (!validateStep(5)) return;

  const bedrijf     = document.getElementById('bedrijf').value.trim();
  const naam        = document.getElementById('naam').value.trim();
  const functie     = document.getElementById('functie').value.trim();
  const email       = document.getElementById('email').value.trim();
  const cw_input    = document.getElementById('telefoon').value.trim();
  // Curaçao en Bonaire (+599), Aruba (+297) of een Nederlands nummer (+31); een 0 vooraan (06...) valt weg zodat WhatsApp-links werken
  const landcode    = document.getElementById('landcode')?.value || '+599';
  const telefoon    = cw_input ? `${landcode} ${cw_input.replace(/^0+/, '')}` : '';
  const telefoon_nl = '';
  const social      = document.getElementById('social_profiel')?.value.trim() || '';
  // Social Media Scan: lege Instagram-vraag aanvullen met het profiel uit stap 1 als dat Instagram is
  const igVeld      = document.getElementById('instagram')?.value.trim() || '';
  const instagram   = igVeld || (/^@|instagram\.com/i.test(social) ? social : '');
  const bio         = document.getElementById('bio')?.value.trim() || '';
  const sector      = fieldSelections['sector'];
  const locatie     = fieldSelections['locatie']; // curacao, aruba of bonaire (Daisy, 29-12-2026: online is voor de ABC-eilanden)
  const context     = {
    doel: fieldSelections['doel'], publiek: fieldSelections['publiek'], wie: fieldSelections['wie'], fase: fieldSelections['fase']
  };
  const site        = document.getElementById('site_url').value.trim();
  const honeypot    = document.getElementById('honeypot')?.value || '';

  document.getElementById('loadingName').textContent = bedrijf;
  currentStep = 6;
  showStep(6);

  const antwoorden = {};
  for (const [key, data] of Object.entries(answers)) {
    antwoorden[key] = data.value;
  }

  const apiEndpoint = scanType === 'social' ? '/api/scan' : '/api/marketing-scan';

  // FUNky Letter: alleen als het vakje is aangevinkt, los van de scan zelf
  if (document.getElementById('funkyLetter')?.checked) {
    fetch('/api/newsletter', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, taal: L('en', 'nl'), bron: 'scan-' + scanType, honeypot })
    }).catch(() => {});
  }

  try {
    const res = await fetch(apiEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ bedrijf, sector, locatie, email, telefoon, telefoon_nl, naam, functie, instagram, social, bio, site, antwoorden, context, honeypot, bron: scanBron, taal: L('en', 'nl') })
    });
    const data = await res.json();
    if (!data.success) throw new Error(data.error);

    // Meta-pixel: alleen als de bezoeker cookies heeft toegestaan (anders bestaat fbq niet)
    if (typeof window.fbq === 'function') window.fbq('track', 'Lead', { content_name: scanType + ' scan' });

    renderReport(data.rapport, data.bedrijf, data.naam, data.functie, email);
    currentStep = 7;
    showStep(7);
  } catch {
    alert(L('Something went wrong. Please try again.', 'Er ging iets mis. Probeer het nog een keer.'));
    currentStep = 5;
    showStep(5);
  }
}

function escHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function renderReport(rapport, bedrijf, naam, functie, email) {
  const isSocial = scanType === 'social';

  document.getElementById('reportEyebrow').textContent = isSocial
    ? L('Your Social Media Scan', 'Jouw Social Media Scan')
    : L('Your Marketing Strategy Scan', 'Jouw Marketing Strategy Scan');

  document.getElementById('reportTitle').innerHTML = isSocial
    ? L(`${escHtml(bedrijf)}'s socials.<br><span class="scan-pink">Exposed.</span>`, `De socials van ${escHtml(bedrijf)}.<br><span class="scan-pink">Open en bloot.</span>`)
    : L(`${escHtml(bedrijf)}'s marketing.<br><span class="scan-pink">Exposed.</span>`, `De marketing van ${escHtml(bedrijf)}.<br><span class="scan-pink">Open en bloot.</span>`);

  document.getElementById('reportIntro').textContent = rapport.intro;
  document.getElementById('totalScore').textContent = rapport.totaalscore;
  document.getElementById('whatsWorking').textContent = rapport.whats_working;
  document.getElementById('topQuickwin').textContent = rapport.top_quickwin;
  // Eye-opener bovenaan en 'We saw more' met een WhatsApp-uitnodiging voor het gesprek
  document.getElementById('eyeWrap').style.display = rapport.eye_opener ? 'block' : 'none';
  document.getElementById('eyeText').textContent = rapport.eye_opener || '';
  const meer = rapport.meer || [];
  document.getElementById('moreWrap').style.display = meer.length ? 'block' : 'none';
  document.getElementById('moreList').innerHTML = meer.map(m => `<li>${escHtml(m)}</li>`).join('');
  const afspraak = rapport.afspraak || { zin: 'We come to you and walk you through all of it, free, at your business.', knop: 'Plan your free visit', wens: "I'd like to plan a visit." };
  document.getElementById('afspraakZin').textContent = afspraak.zin;
  document.getElementById('afspraakKnop').textContent = afspraak.knop;
  const opCuracao = afspraak.bezoek !== false;
  document.getElementById('bookSub').textContent = opCuracao ? L('Book online, at a time that suits you. We come to you, anywhere on Curaçao, free.', 'Kies online een moment dat jou uitkomt. We komen naar je toe, waar je ook zit op Curaçao, gratis.') : afspraak.sub.replace(/^[^.]*\.\s*/, ''); // eerste zin staat al als kop erboven
  document.getElementById('ideasSub').textContent = L('Made for your answers. ', 'Gemaakt op basis van jouw antwoorden. ') + (afspraak.ideeen || L('We walk you through them at your place, free.', 'We lopen ze met je door bij jou op de zaak, gratis.'));
  // Aruba en Bonaire: geen afspraak plannen, wel een offerte aanvragen
  if (!opCuracao) document.querySelectorAll('.scan-step[data-step="7"] [data-book]').forEach(knop => {
    const offerte = document.createElement('a');
    offerte.href = L('/contact', '/nl/contact') + '?quote=scan#formContent';
    offerte.className = 'scan-btn-cta';
    offerte.textContent = L('Get a quote', 'Vraag een offerte aan') + ' →';
    knop.replaceWith(offerte);
  });
  // Booking buttons in the report open Cal.com with name, email and scan result already filled in
  window.funkinessBookPrefill = {
    name: naam,
    email: email,
    notes: `${isSocial ? 'Social Media' : 'Marketing Strategy'} Scan for ${bedrijf}, score ${rapport.totaalscore}/100`
  };
  document.getElementById('ideasTitle').textContent = L(`3 ${isSocial ? 'post' : 'campaign'} ideas for ${bedrijf}`, `3 ${isSocial ? 'postideeën' : 'campagne-ideeën'} voor ${bedrijf}`);
  document.getElementById('challengeWrap').style.display = rapport.challenge_answer ? 'block' : 'none';
  document.getElementById('challengeText').textContent = rapport.challenge_answer || '';
  // Alleen de namen van de ideeen: het hele idee bespreken we bij het bezoek
  const namen = String((isSocial ? rapport.post_ideas : rapport.campaign_ideas) || '').split('\n')
    .map(r => r.match(/^\s*\d\.\s*\[?([^\]:]+?)\]?\s*:/)).filter(Boolean).map(m => m[1].trim()).slice(0, 3);
  const lijst = document.getElementById('ideasList');
  lijst.innerHTML = '';
  for (const n of namen) { const li = document.createElement('li'); li.textContent = n; lijst.appendChild(li); }
  document.getElementById('ideasWrap').style.display = namen.length ? 'block' : 'none';
  document.getElementById('ctaHook').textContent = rapport.cta_dynamic;
  document.getElementById('reportEmailNote').textContent = L(`We also sent a copy to ${email}. Don't see it? Check your spam folder.`, `Er staat ook een kopie in je mail (${email}). Zie je hem niet? Kijk even bij je spam.`)
    + (NL && rapport.vertaling_mislukt ? ' Het vertalen lukte deze keer niet, dus je krijgt je rapport in het Engels.' : '');

  const waMsg = encodeURIComponent(
    L(`Hi FUNkiness! I just completed the ${isSocial ? 'Social Media' : 'Marketing Strategy'} Scan.\n\nName: ${naam}\nJob title: ${functie}\nBusiness: ${bedrijf}\nScore: ${rapport.totaalscore}/100\n\n${opCuracao ? 'Can you come by and walk me through it?' : "I'd like a quote. This is what I need: "}`,
      `Hoi FUNkiness! Ik heb net de ${isSocial ? 'Social Media' : 'Marketing Strategy'} Scan gedaan.\n\nNaam: ${naam}\nFunctie: ${functie}\nBedrijf: ${bedrijf}\nScore: ${rapport.totaalscore}/100\n\n${opCuracao ? 'Kunnen jullie langskomen en hem met me doorlopen?' : 'Ik wil graag een offerte. Dit heb ik nodig: '}`)
  );
  document.getElementById('btnWhatsApp').href = `https://wa.me/59996751737?text=${waMsg}`;

  const radarLabels = isSocial
    ? L(['Platforms', 'Video & Profile', 'Engagement', 'Content'], ['Platforms', 'Video & Profiel', 'Interactie', 'Content'])
    : L(['Brand', 'Audience', 'Channels', 'Strategy'], ['Merk', 'Doelgroep', 'Kanalen', 'Strategie']);

  const radarData = isSocial
    ? [rapport.platforms.score, rapport.instagram.score, rapport.engagement.score, rapport.content.score]
    : [rapport.brand.score, rapport.audience.score, rapport.channels.score, rapport.strategy.score];

  const existingChart = Chart.getChart('radarChart');
  if (existingChart) existingChart.destroy();

  const ctx = document.getElementById('radarChart').getContext('2d');
  new Chart(ctx, {
    type: 'radar',
    data: {
      labels: radarLabels,
      datasets: [{
        data: radarData,
        backgroundColor: 'rgba(242, 27, 122, 0.12)',
        borderColor: '#f21b7a',
        borderWidth: 2.5,
        pointBackgroundColor: '#f21b7a',
        pointRadius: 5
      }]
    },
    options: {
      scales: {
        r: {
          beginAtZero: true, max: 100,
          ticks: { display: false },
          grid: { color: 'rgba(0,0,0,0.08)' },
          pointLabels: { font: { family: 'Poppins', size: 13, weight: '700' }, color: '#3a251b' }
        }
      },
      plugins: { legend: { display: false } }
    }
  });

  const categories = isSocial
    ? [
        { label: L('Platforms & Reach', 'Platforms & Bereik'), data: rapport.platforms },
        { label: L('Video & Profile', 'Video & Profiel'),   data: rapport.instagram },
        { label: L('Engagement', 'Interactie'),        data: rapport.engagement },
        { label: 'Content',           data: rapport.content }
      ]
    : [
        { label: L('Brand & Positioning', 'Merk & Positionering'),  data: rapport.brand },
        { label: L('Audience & Market', 'Doelgroep & Markt'),    data: rapport.audience },
        { label: L('Channels & Reach', 'Kanalen & Bereik'),     data: rapport.channels },
        { label: L('Strategy & Execution', 'Strategie & Uitvoering'), data: rapport.strategy }
      ];

  document.getElementById('categoryCards').innerHTML = categories.map(({ label, data }) => {
    const s = data.score;
    const pill = s >= 70 ? 'high' : s >= 40 ? 'mid' : 'low';
    return `<div class="scan-cat-card">
      <div class="scan-cat-header">
        <span class="scan-cat-name">${label}</span>
        <span class="scan-cat-pill ${pill}">${s}/100</span>
      </div>
      <div class="scan-cat-bar"><div class="scan-cat-bar-fill" style="width:${s}%"></div></div>
      <p class="scan-cat-feedback">${escHtml(data.feedback)}</p>
    </div>`;
  }).join('');

  const bioWrap = document.getElementById('bioWrap');
  if (bioWrap) {
    if (isSocial && rapport.bio_feedback) {
      bioWrap.style.display = 'block';
      document.getElementById('bioFeedback').textContent = rapport.bio_feedback;
    } else {
      bioWrap.style.display = 'none';
    }
  }

  document.getElementById('teaserWins').textContent = rapport.teaser_wins;

  document.getElementById('fomoWrap').innerHTML = `
    <h3>${L('Worth knowing', 'Goed om te weten')}</h3>
    ${(rapport.feiten || []).map(w => `<p>${escHtml(w.tekst)} <sup>[${w.nr}]</sup></p>`).join('')}`;

  // Bronnen van alle feiten in het rapport, zodat alles herleidbaar is
  const bronnen = rapport.bronnen || [];
  document.getElementById('bronnenWrap').innerHTML = bronnen.length
    ? `<strong>${L('Sources', 'Bronnen')}</strong><br>` + bronnen.map(b => `[${b.nr}] <a href="${escHtml(b.url)}" target="_blank" rel="noopener">${escHtml(b.bron)}</a>`).join('<br>')
    : '';
}

// Maakt direct een pdf-bestand van het rapport (html2pdf), valt terug op afdrukken als dat niet lukt
async function downloadReport() {
  const btn = document.querySelector('.scan-btn-download');
  const label = btn.innerHTML;
  btn.disabled = true;
  btn.textContent = L('Preparing your PDF...', 'Je pdf wordt gemaakt...');
  try {
    if (!window.html2pdf) throw new Error('html2pdf niet geladen');
    // Het echte rapport omzetten (html2pdf kopieert de grafiek zelf); knoppen tijdelijk verbergen
    const bron = document.querySelector('#reportStep .scan-step-inner');
    document.body.classList.add('scan-pdf-mode');
    // html2canvas fotografeert vanaf de scrollpositie: eerst naar boven, anders blijft de pdf leeg
    var terugNaar = window.scrollY;
    window.scrollTo(0, 0);
    const bedrijf = (document.getElementById('bedrijf').value.trim() || 'report').replace(/[^\w-]+/g, '-');
    await html2pdf().set({
      margin: 0,
      filename: `FUNkiness-scan-${bedrijf}.pdf`,
      image: { type: 'jpeg', quality: 0.95 },
      html2canvas: { scale: 2, backgroundColor: '#f7efe7', useCORS: true, scrollX: 0, scrollY: 0 },
      jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' },
      pagebreak: { mode: ['avoid-all', 'css'], avoid: ['.scan-cat-card', '.scan-working-wrap', '.scan-quickwin-wrap', '.scan-fomo-wrap', '.scan-radar-wrap', '.scan-kansen-wrap', '.scan-bio-wrap', '.scan-plan-wrap'] }
    }).from(bron).save();
  } catch (err) {
    console.error('PDF error:', err);
    printReport();
  } finally {
    document.body.classList.remove('scan-pdf-mode');
    if (typeof terugNaar === 'number') window.scrollTo(0, terugNaar);
    btn.disabled = false;
    btn.innerHTML = label;
  }
}

function printReport() {
  const kopie = document.getElementById('reportStep').cloneNode(true);
  const chart = Chart.getChart('radarChart');
  const canvas = kopie.querySelector('#radarChart');
  if (chart && canvas) {
    const img = document.createElement('img');
    img.src = chart.toBase64Image();
    img.style.width = '100%';
    canvas.replaceWith(img);
  }
  const content = kopie.innerHTML;
  const printWindow = window.open('', '_blank');
  printWindow.document.write(`<!DOCTYPE html>
<html><head>
  <meta charset="UTF-8"/>
  <title>${L('FUNkiness! Scan Report', 'FUNkiness! Scanrapport')}</title>
  <link href="https://fonts.googleapis.com/css2?family=Permanent+Marker&family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet"/>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"><\/script>
  <style>
    *{box-sizing:border-box;margin:0;padding:0}
    body{font-family:'Poppins',sans-serif;background:#f7efe7;color:#3a251b;padding:32px 24px}
    h2{font-family:'Permanent Marker',cursive;font-size:2rem;font-weight:400;line-height:1.15;margin-bottom:16px}
    h3{font-size:1rem;font-weight:700;margin-bottom:10px}
    .scan-pink{color:#f21b7a}
    .scan-step-inner{max-width:600px;margin:0 auto}
    .scan-intro-text{font-size:1rem;line-height:1.7;color:#444;margin-bottom:32px;padding:18px;background:white;border-radius:14px;border-left:4px solid #f21b7a}
    .scan-radar-wrap{background:white;border-radius:14px;padding:20px;margin-bottom:20px;max-width:380px;margin-left:auto;margin-right:auto}
    .scan-score-badge-wrap{display:flex;justify-content:center;margin-bottom:28px}
    .scan-score-badge{display:flex;flex-direction:column;align-items:center;background:#f21b7a;color:white;border-radius:50%;width:100px;height:100px;justify-content:center}
    .scan-score-num{font-size:2.2rem;font-weight:900;line-height:1}
    .scan-score-label{font-size:0.6rem;font-weight:700;text-transform:uppercase;opacity:.9}
    .scan-working-wrap{background:#3a251b;color:white;border-radius:14px;padding:20px 24px;margin-bottom:24px}
    .scan-working-label{font-size:.75rem;font-weight:800;text-transform:uppercase;letter-spacing:1.5px;color:#f21b7a;margin-bottom:8px}
    .scan-category-cards{display:flex;flex-direction:column;gap:14px;margin-bottom:28px}
    .scan-cat-card{background:white;border-radius:14px;padding:18px 20px}
    .scan-cat-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}
    .scan-cat-name{font-weight:800;font-size:.85rem;text-transform:uppercase;letter-spacing:.5px}
    .scan-cat-pill{padding:3px 10px;border-radius:99px;font-weight:800;font-size:.85rem}
    .scan-cat-pill.high{background:#d4f0d4;color:#1a6b1a}
    .scan-cat-pill.mid{background:#fff3cd;color:#856404}
    .scan-cat-pill.low{background:#fde8f0;color:#f21b7a}
    .scan-cat-bar{height:5px;background:rgba(0,0,0,.08);border-radius:99px;overflow:hidden;margin-bottom:10px}
    .scan-cat-bar-fill{height:100%;background:#f21b7a;border-radius:99px;print-color-adjust:exact;-webkit-print-color-adjust:exact}
    .scan-cat-feedback{font-size:.88rem;color:#555;line-height:1.6}
    .scan-bio-wrap{background:white;border-radius:14px;padding:18px 20px;margin-bottom:20px;border-left:4px solid #3a251b}
    .scan-kansen-wrap{background:white;border-radius:14px;padding:20px;margin-bottom:20px}
    .scan-quickwin-wrap{background:#f21b7a;color:white;border-radius:14px;padding:20px;margin-bottom:28px;print-color-adjust:exact;-webkit-print-color-adjust:exact}
    .scan-quickwin-wrap h3{color:white;opacity:.85}
    .scan-quickwin-wrap p{font-size:.95rem;line-height:1.6;font-weight:600}
    .scan-fomo-wrap{background:white;border-radius:14px;padding:20px 24px;margin-bottom:24px;border-top:3px solid #f21b7a}
    .scan-fomo-wrap h3{color:#f21b7a;margin-bottom:8px}
    .scan-download-wrap,.scan-cta-wrap,.scan-email-note{display:none}
  </style>
</head><body>
  <div class="scan-step-inner">${content}</div>
  <script>window.onload=function(){setTimeout(function(){window.print()},800)}<\/script>
</body></html>`);
  printWindow.document.close();
}

showStep(0);

// Voorbeeldnummer past zich aan aan de gekozen landcode
document.getElementById('landcode')?.addEventListener('change', e => {
  document.getElementById('telefoon').placeholder = e.target.value === '+31' ? '6 1234 5678' : '9 123 4567';
});
