(() => {
  const menuButton = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.primary-nav');
  if (menuButton && nav) {
    menuButton.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', String(open));
      menuButton.querySelector('b').textContent = open ? 'Close navigation' : 'Open navigation';
    });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      nav.classList.remove('open');
      menuButton.setAttribute('aria-expanded', 'false');
    }));
  }

  const backdrop = document.querySelector('[data-search-backdrop]');
  const openSearch = document.querySelector('[data-search-open]');
  const closeSearch = document.querySelector('[data-search-close]');
  const input = document.querySelector('#site-search');
  const results = document.querySelector('[data-search-results]');
  const defaultResults = results?.innerHTML || '';
  const pages = [
    ['The Institution','Identity, vision, values, editorial charter','/institution/'],
    ['Magazine','Culture, history, international perspective','/magazine/'],
    ['Publishing','Books, research, dossiers, institutional publications','/publishing/'],
    ['News Flash','Verified reporting, source attribution, corrections','/news-flash/'],
    ['Spotlight','Profiles, conversations, exploration, discovery','/spotlight/'],
    ['Digital Library','Historical records, maps, research resources','/library/'],
    ['Multimedia','Interviews, documentaries, podcasts, video','/multimedia/'],
    ['Dialogue & Cooperation','Institutional engagement, cultural exchange','/cooperation/'],
    ['Terrapromessa','Professional services, document architecture','/terrapromessa/'],
    ['Contact AMBALANDIA','Institutional and editorial correspondence','/contact/'],
  ];
  const close = () => {
    if (!backdrop) return;
    backdrop.hidden = true;
    document.body.style.overflow = '';
    openSearch?.focus();
  };
  openSearch?.addEventListener('click', () => {
    backdrop.hidden = false;
    document.body.style.overflow = 'hidden';
    input?.focus();
  });
  closeSearch?.addEventListener('click', close);
  backdrop?.addEventListener('click', event => { if (event.target === backdrop) close(); });
  document.addEventListener('keydown', event => { if (event.key === 'Escape' && backdrop && !backdrop.hidden) close(); });
  input?.addEventListener('input', () => {
    const query = input.value.trim().toLowerCase();
    if (!query) { results.innerHTML = defaultResults; return; }
    const matches = pages.filter(([title, description]) => `${title} ${description}`.toLowerCase().includes(query));
    results.innerHTML = matches.length
      ? matches.map(([title, description, href]) => `<a href="${href}">${title}<small>${description}</small></a>`).join('')
      : '<p class="search-hint">No matching section. Try “news”, “archive”, “magazine”, or “cooperation”.</p>';
  });
})();
