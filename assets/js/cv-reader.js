(() => {
  'use strict';
  const reader = document.querySelector('[data-pdf-reader]');
  if (!reader) return;
  const fallback = reader.querySelector('iframe');
  const toolbar = reader.querySelector('.pdf-toolbar');
  const stage = reader.querySelector('.pdf-stage');
  const status = reader.querySelector('[role=status]');
  const total = reader.querySelector('[data-page-total]');
  const zoom = reader.querySelector('#pdf-zoom');
  const pages = [];
  let pdf, pdfjs, observer;

  const renderPage = async record => {
    if (record.rendered || record.pending) return;
    const revision = record.revision;
    record.pending = true;
    const canvas = document.createElement('canvas');
    canvas.setAttribute('aria-hidden', 'true');
    const text = document.createElement('div');
    text.className = 'textLayer';
    const viewport = record.viewport;
    const resolution = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(viewport.width * resolution);
    canvas.height = Math.floor(viewport.height * resolution);
    canvas.style.width = `${viewport.width}px`;
    canvas.style.height = `${viewport.height}px`;
    record.paper.replaceChildren(canvas, text);
    try {
      record.task = record.page.render({
        canvasContext: canvas.getContext('2d'), viewport,
        transform: resolution !== 1 ? [resolution, 0, 0, resolution, 0, 0] : null
      });
      await record.task.promise;
      if (revision !== record.revision) return;
      const content = await record.page.getTextContent();
      if (revision !== record.revision) return;
      record.layer = new pdfjs.TextLayer({ textContentSource: content, container: text, viewport });
      await record.layer.render();
      if (revision !== record.revision) return;
      // Preserve the PDF's clickable links in the canvas-based preview too.
      const annotations = await record.page.getAnnotations({ intent: 'display' });
      if (revision !== record.revision) return;
      const links = document.createElement('div');
      links.className = 'pdf-link-layer';
      for (const annotation of annotations) {
        if (annotation.subtype !== 'Link' || !annotation.url) continue;
        const target = new URL(annotation.url, location.href);
        if (!['https:', 'http:', 'mailto:'].includes(target.protocol)) continue;
        const rect = annotation.rect;
        const [x1, y1] = viewport.convertToViewportPoint(rect[0], rect[1]);
        const [x2, y2] = viewport.convertToViewportPoint(rect[2], rect[3]);
        const link = document.createElement('a');
        link.href = target.href;
        const label = content.items.filter(item => item.str &&
          item.transform[4] < rect[2] && item.transform[4] + item.width > rect[0] &&
          item.transform[5] >= rect[1] - 2 && item.transform[5] <= rect[3] + 2
        ).map(item => item.str).join(' ').trim();
        link.setAttribute('aria-label', label || annotation.url);
        link.title = label || annotation.url;
        Object.assign(link.style, {
          left: `${Math.min(x1, x2)}px`, top: `${Math.min(y1, y2)}px`,
          width: `${Math.abs(x2 - x1)}px`, height: `${Math.abs(y2 - y1)}px`
        });
        links.append(link);
      }
      record.paper.append(links);
      record.rendered = true;
      record.paper.dataset.rendered = 'true';
    } catch (error) {
      if (revision !== record.revision || error.name === 'RenderingCancelledException' || error.name === 'AbortException') return;
      const message = document.createElement('p');
      message.className = 'pdf-page-error';
      const link = document.createElement('a');
      link.href = `${reader.dataset.pdfReader}#page=${record.number}`;
      link.textContent = `Page ${record.number} could not render. Open it in the PDF.`;
      message.append(link);
      record.paper.replaceChildren(message);
      status.textContent = 'A page could not render. You can open the PDF directly or use the text version.';
    } finally {
      if (revision === record.revision) record.pending = false;
    }
  };

  const layout = (preservePosition = true) => {
    // Keep the same reading position when zooming or fitting a resized window.
    const readingLine = toolbar.getBoundingClientRect().bottom + 16;
    const anchor = preservePosition && stage.getBoundingClientRect().top < readingLine
      ? pages.find(record => record.paper.getBoundingClientRect().bottom > readingLine) : null;
    const bounds = anchor?.paper.getBoundingClientRect();
    const fraction = bounds ? Math.max(0, Math.min(1, (readingLine - bounds.top) / bounds.height)) : 0;
    observer?.disconnect();
    const available = Math.max(220, Math.min(1000, stage.clientWidth - 32));
    pages.forEach(record => {
      record.revision++;
      record.task?.cancel();
      record.layer?.cancel();
      record.pending = false;
      record.rendered = false;
      record.paper.dataset.rendered = 'false';
      record.paper.replaceChildren();
      const natural = record.page.getViewport({ scale: 1 });
      const scale = zoom.value === 'fit' ? available / natural.width : Number(zoom.value);
      record.viewport = record.page.getViewport({ scale });
      record.paper.style.width = `${record.viewport.width}px`;
      record.paper.style.height = `${record.viewport.height}px`;
      record.paper.style.setProperty('--scale-factor', scale);
      record.paper.style.setProperty('--total-scale-factor', scale);
    });
    if (anchor) window.scrollBy({ top: anchor.paper.getBoundingClientRect().top + fraction * anchor.viewport.height - readingLine, behavior: 'instant' });
    if (zoom.value === 'fit') stage.scrollLeft = 0;
    if (observer) pages.forEach(record => observer.observe(record.paper));
    else pages.forEach(renderPage);
  };

  (async () => {
    try {
      pdfjs = await import('./pdfjs/pdf.min.mjs');
      const script = document.querySelector('script[data-cv-reader-script]');
      pdfjs.GlobalWorkerOptions.workerSrc = new URL('./pdfjs/pdf.worker.min.mjs', script.src).href;
      status.textContent = 'Loading the CV…';
      pdf = await pdfjs.getDocument({ url: reader.dataset.pdfReader }).promise;
      const documents = await Promise.all(Array.from({ length: pdf.numPages }, (_, index) => pdf.getPage(index + 1)));
      documents.forEach((page, index) => {
        const number = index + 1;
        const section = document.createElement('section');
        section.className = 'pdf-page';
        section.setAttribute('aria-label', `Page ${number} of ${pdf.numPages}`);
        const label = document.createElement('p');
        label.className = 'pdf-page-label';
        label.textContent = `Page ${number} of ${pdf.numPages}`;
        const paper = document.createElement('div');
        paper.className = 'pdf-paper';
        paper.dataset.pageNumber = number;
        section.append(label, paper);
        stage.append(section);
        pages.push({ page, paper, number, revision: 0 });
      });
      total.textContent = pdf.numPages;
      toolbar.hidden = false;
      stage.hidden = false;
      fallback.hidden = true;
      if ('IntersectionObserver' in window) {
        observer = new IntersectionObserver(entries => {
          entries.forEach(entry => {
            if (entry.isIntersecting) renderPage(pages[Number(entry.target.dataset.pageNumber) - 1]);
          });
        }, { rootMargin: '1000px 0px' });
      }
      layout(false);
      const followPageLink = () => {
        const params = new URLSearchParams(location.hash.slice(1));
        if (!params.has('page')) return;
        const number = Math.max(1, Math.min(pdf.numPages, Number.parseInt(params.get('page'), 10) || 1));
        pages[number - 1].paper.scrollIntoView({ block: 'start', behavior: 'instant' });
      };
      followPageLink();
      window.addEventListener('hashchange', followPageLink);
      status.textContent = `${pdf.numPages} pages. Scroll to read the complete CV.`;
      zoom.addEventListener('change', () => layout());
      let resizeTimer;
      window.addEventListener('resize', () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => { if (zoom.value === 'fit') layout(); }, 150);
      });
    } catch {
      status.textContent = 'The built-in reader could not load. Open the PDF directly or use the text version.';
      toolbar.hidden = true;
      stage.hidden = true;
      fallback.hidden = false;
    }
  })();
})();
