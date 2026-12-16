// Keyboard and screen-reader support for the top bar (2026-12-16, from the site audit; WAI-ARIA Authoring Practices
// "Disclosure navigation" and "Button"; WCAG 2.1.1 and 4.1.2).
// - The menu button gets a name in the page language and aria-expanded that follows the folded list.
// - Escape closes the open menu and puts focus back on the button.
// - The theme toggle is a link without href (the menu script treats every <button> in #site-nav as the menu button, so it cannot be one),
//   so it gets Tab focus, Enter and Space, a name, and aria-pressed.
(function () {
  var nav = document.getElementById('site-nav');
  if (!nav) return;
  var root = document.documentElement;
  var btn = nav.querySelector(':scope > button');
  var menu = document.getElementById('site-menu');
  var tgl = document.querySelector('#theme-toggle a');

  function name(el, fallback) {
    var lg = root.getAttribute('data-lang') || 'en';
    el.setAttribute('aria-label', el.getAttribute('data-l-' + lg) || fallback);
  }
  function sync() {
    if (btn) {
      name(btn, 'Menu');
      btn.setAttribute('aria-expanded', String(!!menu && !menu.classList.contains('hidden')));
    }
    if (tgl) {
      name(tgl, 'Dark mode');
      tgl.setAttribute('aria-pressed', String(root.getAttribute('data-theme') === 'dark'));
    }
  }
  sync();
  new MutationObserver(sync).observe(root, { attributes: true, attributeFilter: ['data-lang', 'data-theme'] });
  if (menu) new MutationObserver(sync).observe(menu, { attributes: true, attributeFilter: ['class'] });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && btn && menu && !menu.classList.contains('hidden')) { btn.click(); btn.focus(); }
  });
  if (tgl) tgl.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tgl.click(); }
  });
})();
