// Laatste 6 eigen Instagram-berichten voor de homepage, via de Instagram Graph API (IG_USER_ID + IG_ACCESS_TOKEN).
// Een uur bewaard in de CDN; lukt het ophalen niet, dan een lege lijst en verbergt de homepage het blok.
const VELDEN = 'media_type,media_url,thumbnail_url,permalink,caption,timestamp';

export function naarTegels(data) {
  return (Array.isArray(data) ? data : [])
    .map(m => ({
      beeld: m.media_type === 'VIDEO' ? m.thumbnail_url : m.media_url,
      link: m.permalink,
      soort: m.media_type,
      tekst: String(m.caption || '').split('\n')[0].slice(0, 120)
    }))
    .filter(t => /^https:\/\//.test(t.beeld || '') && /^https:\/\/www\.instagram\.com\//.test(t.link || ''))
    .slice(0, 6);
}

export default async function handler(req, res) {
  const id = process.env.IG_USER_ID, token = process.env.IG_ACCESS_TOKEN;
  let tegels = [];
  if (id && token) {
    try {
      const r = await fetch(`https://graph.facebook.com/v26.0/${id}/media?fields=${VELDEN}&limit=12&access_token=${encodeURIComponent(token)}`, { signal: AbortSignal.timeout(8000) });
      const d = await r.json();
      if (r.ok) tegels = naarTegels(d.data);
      else console.error('Instagram feed:', d.error?.message);
    } catch (err) { console.error('Instagram feed:', err.message); }
  }
  // Vercel-CDN-Cache-Control gaat voor op de no-store uit vercel.json, alleen voor de CDN
  res.setHeader('Vercel-CDN-Cache-Control', tegels.length ? 'max-age=3600, stale-while-revalidate=86400' : 'max-age=300');
  return res.status(200).json({ tegels });
}
