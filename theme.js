(function () {
  var KEY = 'aidogood-theme';
  var root = document.documentElement;

  function saved() {
    try { var v = localStorage.getItem(KEY); return v === 'light' || v === 'dark' ? v : ''; }
    catch (e) { return ''; }
  }
  function current() {
    return saved() || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  }

  // Runs in <head>, before the page paints, so there is no flash of the wrong mode.
  root.style.colorScheme = saved() || '';   // '' falls back to "light dark" in the CSS

  function label() {
    var btn = document.querySelector('[data-theme-toggle]');
    if (!btn) return;
    var next = current() === 'dark' ? 'Light mode' : 'Dark mode';
    btn.textContent = next;
    btn.setAttribute('aria-label', 'Switch to ' + next.toLowerCase());
  }

  document.addEventListener('DOMContentLoaded', function () {
    label();
    var btn = document.querySelector('[data-theme-toggle]');
    if (!btn) return;
    btn.addEventListener('click', function () {
      var next = current() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(KEY, next); } catch (e) {}
      root.style.colorScheme = next;
      label();
    });
  });

  // If the visitor never chose, follow the device when it changes.
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', label);
})();
