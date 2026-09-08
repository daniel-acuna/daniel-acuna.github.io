(() => {
  'use strict';
  document.documentElement.classList.add('has-js');
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#main-nav');
  if (menu && nav) {
    const close = () => { menu.setAttribute('aria-expanded', 'false'); nav.classList.remove('is-open'); };
    menu.addEventListener('click', () => { const open = menu.getAttribute('aria-expanded') !== 'true'; menu.setAttribute('aria-expanded', String(open)); nav.classList.toggle('is-open', open); });
    nav.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') { close(); menu.focus(); } });
  }
  document.querySelectorAll('[data-back-top]').forEach(link => link.addEventListener('click', e => { e.preventDefault(); window.scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' }); document.querySelector('.wordmark')?.focus({ preventScroll: true }); }));
  const topicButtons = [...document.querySelectorAll('[data-topic]')];
  const panels = [...document.querySelectorAll('[data-topic-panel]')];
  const showTopic = (topic, animate = false) => {
    topicButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.topic === topic)));
    panels.forEach(panel => { panel.hidden = panel.dataset.topicPanel !== topic; panel.classList.toggle('is-changing', animate && !panel.hidden); });
  };
  if (topicButtons.length) { showTopic('integrity'); topicButtons.forEach(button => button.addEventListener('click', () => showTopic(button.dataset.topic, true))); }
  const browser = document.querySelector('[data-publications-browser]');
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  if (browser) {
    const controls = browser.querySelector('.filter-controls');
    const search = browser.querySelector('#pub-search');
    const year = browser.querySelector('#pub-year');
    const topic = browser.querySelector('#pub-topic');
    const format = browser.querySelector('#pub-format');
    const rows = [...browser.querySelectorAll('[data-publication]')];
    const searchable = new Map(rows.map(row => [row, normalize(row.querySelector('.pub-main').textContent)]));
    const count = browser.querySelector('.results-count');
    const empty = browser.querySelector('.empty-state');
    const readURL = () => { const params = new URLSearchParams(location.search); search.value = params.get('q') || ''; year.value = params.get('year') || ''; topic.value = params.get('topic') || ''; format.value = params.get('type') || ''; };
    const filter = (writeURL = true) => {
      const query = normalize(search.value.trim()); const terms = query.split(/\s+/).filter(Boolean);
      let visible = 0;
      rows.forEach(row => {
        const matches = (!year.value || row.dataset.year === year.value) && (!topic.value || row.dataset.topics.split(' ').includes(topic.value)) && (!format.value || row.dataset.format === format.value) && terms.every(term => searchable.get(row).includes(term));
        row.hidden = !matches; if (matches) visible += 1;
      });
      count.textContent = visible === rows.length ? `${visible} publications` : `${visible} of ${rows.length} publications`;
      empty.hidden = visible !== 0;
      if (writeURL) { const url = new URL(location.href); [['q', search.value.trim()], ['year', year.value], ['topic', topic.value], ['type', format.value]].forEach(([key, val]) => val ? url.searchParams.set(key, val) : url.searchParams.delete(key)); history.replaceState(null, '', url); }
    };
    const reset = () => { search.value = ''; year.value = ''; topic.value = ''; format.value = ''; filter(); search.focus(); };
    controls.hidden = false; readURL(); filter(false);
    search.addEventListener('input', () => filter()); [year, topic, format].forEach(control => control.addEventListener('change', () => filter()));
    browser.querySelectorAll('.filter-reset,[data-reset-filters]').forEach(button => button.addEventListener('click', reset));
    window.addEventListener('popstate', () => { readURL(); filter(false); });
  }
  document.querySelectorAll('[data-copy-citation]').forEach(button => button.addEventListener('click', async () => {
    const citation = button.closest('.citation'); const status = citation.querySelector('.copy-status');
    try {
      await navigator.clipboard.writeText(citation.querySelector('pre').textContent);
      status.textContent = 'Citation copied.';
      document.dispatchEvent(new CustomEvent('citation-copied', { detail: { paperId: button.dataset.paperId } }));
    }
    catch { status.textContent = 'Copy unavailable. Select the citation text to copy it.'; }
  }));
  const siteSearch = document.querySelector('[data-site-search]');
  if (siteSearch) {
    const input = siteSearch.querySelector('input'); const results = siteSearch.querySelector('[data-search-results]'); const status = siteSearch.querySelector('[role=status]');
    let records = [];
    const render = () => { const q = normalize(input.value.trim()); results.replaceChildren(); const matches = q ? records.filter(item => normalize(`${item.title} ${item.text}`).includes(q)) : []; status.textContent = q ? `${matches.length} results` : 'Search research, pages, and archived posts.'; for (const item of matches) { const article = document.createElement('article'); article.className = 'search-result'; const h = document.createElement('h2'); const a = document.createElement('a'); a.href = item.url; a.textContent = item.title; h.append(a); const p = document.createElement('p'); p.textContent = item.text.slice(0, 220) + (item.text.length > 220 ? '…' : ''); article.append(h,p); results.append(article); } };
    fetch(siteSearch.dataset.index).then(response => { if (!response.ok) throw new Error(); return response.json(); }).then(data => { records = data; input.disabled = false; render(); input.addEventListener('input', render); }).catch(() => { status.textContent = 'The search index could not load. Reload this page to try again, or browse Publications from the menu.'; });
  }
})();
