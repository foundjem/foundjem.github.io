// ----- Theme toggle -----
(function () {
  const root = document.documentElement;
  const btn = document.getElementById('theme-toggle');
  const icon = document.getElementById('theme-icon');

  function currentTheme() {
    return root.getAttribute('data-theme') || 'light';
  }

  function setTheme(theme) {
    root.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
    if (icon) {
      icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
    }
  }

  // Sync icon on load
  setTheme(currentTheme());

  btn?.addEventListener('click', () => {
    setTheme(currentTheme() === 'dark' ? 'light' : 'dark');
  });
})();

// ----- Mobile nav -----
const toggle = document.getElementById('nav-toggle');
const nav = document.getElementById('site-nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => nav.classList.toggle('open'));
  nav.querySelectorAll('a').forEach(a => {
    a.addEventListener('click', () => nav.classList.remove('open'));
  });
}

// ----- Publications: search, filters, copy BibTeX -----
(function () {
  const timeline = document.getElementById('pubs-timeline');
  if (!timeline) return;

  const searchInput = document.getElementById('pub-search');
  const typeFilters = document.getElementById('type-filters');
  const topicFilters = document.getElementById('topic-filters');
  const emptyMsg = document.getElementById('pubs-empty');
  const cards = () => [...timeline.querySelectorAll('.pub-card')];
  const groups = () => [...timeline.querySelectorAll('.pubs-year-group')];

  let activeType = 'all';
  let activeTopic = 'all';

  function applyFilters() {
    const q = (searchInput?.value || '').trim().toLowerCase();
    let visible = 0;

    cards().forEach(card => {
      const type = card.dataset.type || '';
      const topics = (card.dataset.topics || '').split(',').map(t => t.trim());
      const hay = (card.dataset.search || '').toLowerCase();

      const matchType = activeType === 'all' || type === activeType;
      const matchTopic = activeTopic === 'all' || topics.includes(activeTopic);
      const matchSearch = !q || hay.includes(q);

      const show = matchType && matchTopic && matchSearch;
      card.classList.toggle('hidden', !show);
      if (show) visible++;
    });

    groups().forEach(g => {
      const any = [...g.querySelectorAll('.pub-card')].some(c => !c.classList.contains('hidden'));
      g.classList.toggle('hidden', !any);
    });

    if (emptyMsg) emptyMsg.hidden = visible > 0;
  }

  function wireChips(container, attr, onChange) {
    if (!container) return;
    container.querySelectorAll('.chip').forEach(chip => {
      chip.addEventListener('click', () => {
        container.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
        chip.classList.add('active');
        onChange(chip.getAttribute(attr));
        applyFilters();
      });
    });
  }

  wireChips(typeFilters, 'data-type', v => { activeType = v; });
  wireChips(topicFilters, 'data-topic', v => { activeTopic = v; });
  searchInput?.addEventListener('input', applyFilters);

  timeline.querySelectorAll('.pub-copy-bib').forEach(btn => {
    btn.addEventListener('click', async () => {
      const url = btn.dataset.bib;
      if (!url) return;
      try {
        const res = await fetch(url);
        const text = await res.text();
        await navigator.clipboard.writeText(text);
        const prev = btn.textContent;
        btn.textContent = 'Copied!';
        setTimeout(() => { btn.textContent = prev; }, 1500);
      } catch {
        btn.textContent = 'Failed';
        setTimeout(() => { btn.textContent = 'Copy BibTeX'; }, 1500);
      }
    });
  });

  document.getElementById('download-all-bib')?.addEventListener('click', async () => {
    const btns = [...timeline.querySelectorAll('.pub-copy-bib')];
    const urls = [...new Set(btns.map(b => b.dataset.bib).filter(Boolean))];
    if (!urls.length) return;
    try {
      const parts = await Promise.all(urls.map(u => fetch(u).then(r => r.text())));
      const blob = new Blob([parts.join('\n\n')], { type: 'text/plain' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'publications.bib';
      a.click();
      URL.revokeObjectURL(a.href);
    } catch (e) {
      console.error(e);
    }
  });
})();
