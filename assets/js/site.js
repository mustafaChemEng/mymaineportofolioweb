// Menu toggle, figure lightbox and footer year. No animation effects.
(function () {
  var btn = document.querySelector('.menu');
  var links = document.getElementById('links');
  if (btn && links) {
    btn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    links.addEventListener('click', function (e) {
      if (e.target.closest('a')) { links.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }
  // Lightbox for evidence figures (links stay plain links without JS).
  // The dialog markup is in the page (footer) so its labels are translated.
  var lb = document.querySelector('.lb');
  if (lb) {
    var img = document.createElement('img'), x = lb.querySelector('.lb-x'), last = null;
    img.alt = ''; // added to the dialog on first use, so the page holds no <img> without a source
    document.querySelectorAll('.fig a.zoom').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var src = a.querySelector('img');
        img.src = a.getAttribute('href');
        if (!img.parentNode) lb.appendChild(img);
        img.alt = src ? src.alt : '';
        lb.classList.add('on');
        last = a;
        x.focus();
      });
    });
    var close = function () { lb.classList.remove('on'); if (last) last.focus(); };
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target === img || e.target.closest('.lb-x')) close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('on')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'Tab') { e.preventDefault(); x.focus(); } // the close button is the only control in the dialog
    });
  }
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
