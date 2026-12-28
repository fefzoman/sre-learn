(() => {
  const root = document.documentElement;
  let theme = new URLSearchParams(location.search).get('theme');
  if (theme !== 'light' && theme !== 'dark') {
    try { theme = localStorage.getItem('sre-theme'); } catch {}
  }
  root.dataset.theme = theme === 'dark' ? 'dark' : 'light';
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('#theme-toggle');
    const apply = () => {
      const dark = root.dataset.theme === 'dark';
      button.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
      button.setAttribute('aria-label', button.title);
      button.setAttribute('aria-pressed', String(dark));
      document.querySelector('meta[name="theme-color"]').content = dark ? '#151c20' : '#f7f5ef';
    };
    button.addEventListener('click', () => {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('sre-theme', root.dataset.theme); } catch {}
      apply();
    });
    apply();
    root.classList.add('enhanced');
  });
})();
