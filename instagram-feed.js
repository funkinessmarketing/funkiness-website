// Vult het Instagram-blok op de homepage. Geen berichten: blok blijft verborgen.
(function () {
  var blok = document.getElementById('insta-feed');
  if (!blok) return;
  var grid = blok.querySelector('.insta-feed-grid');
  fetch('/api/instagram-feed').then(function (r) { return r.json(); }).then(function (d) {
    var tegels = (d && d.tegels) || [];
    if (!tegels.length) return;
    tegels.forEach(function (t) {
      var a = document.createElement('a');
      a.className = 'insta-feed-item' + (t.soort === 'VIDEO' ? ' insta-feed-item--reel' : '');
      a.href = t.link; a.target = '_blank'; a.rel = 'noopener';
      var img = document.createElement('img');
      img.src = t.beeld; img.loading = 'lazy'; img.decoding = 'async';
      img.alt = t.tekst || 'FUNkiness! on Instagram';
      a.appendChild(img); grid.appendChild(a);
    });
    blok.hidden = false;
  }).catch(function () {});
})();
