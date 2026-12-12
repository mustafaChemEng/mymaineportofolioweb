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
  var lb = document.createElement('div');
  lb.className = 'lb';
  lb.setAttribute('role', 'dialog');
  lb.setAttribute('aria-label', 'Enlarged figure');
  lb.innerHTML = '<img alt="">';
  document.body.appendChild(lb);
  var last = null;
  document.querySelectorAll('.fig a.zoom').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var img = a.querySelector('img');
      lb.firstChild.src = a.getAttribute('href');
      lb.firstChild.alt = img ? img.alt : '';
      lb.classList.add('on');
      last = a;
    });
  });
  function close() { lb.classList.remove('on'); if (last) last.focus(); }
  lb.addEventListener('click', close);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && lb.classList.contains('on')) close(); });
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
