(() => {
  'use strict';
  const reader = document.querySelector('[data-pdf-reader]');
  if (!reader) return;
  const fallback = reader.querySelector('iframe');
  const toolbar = reader.querySelector('.pdf-toolbar');
  const stage = reader.querySelector('.pdf-stage');
  const paper = reader.querySelector('.pdf-paper');
  const canvas = reader.querySelector('canvas');
  const textLayer = reader.querySelector('.textLayer');
  const status = reader.querySelector('[role=status]');
  const pageInput = reader.querySelector('#pdf-page');
  const total = reader.querySelector('[data-page-total]');
  const previous = reader.querySelector('[data-pdf-previous]');
  const next = reader.querySelector('[data-pdf-next]');
  const zoom = reader.querySelector('#pdf-zoom');
  let pdf, pdfjs, pageNumber = 1, generation = 0, renderTask, layer;
  const render = async () => {
    const current = ++generation;
    renderTask?.cancel(); layer?.cancel();
    previous.disabled = true; next.disabled = true;
    status.textContent = `Loading page ${pageNumber}…`;
    try {
      const page = await pdf.getPage(pageNumber);
      if (current !== generation) return;
      const natural = page.getViewport({ scale: 1 });
      const available = Math.max(220, Math.min(1000, stage.clientWidth - 32));
      const scale = zoom.value === 'fit' ? available / natural.width : Number(zoom.value);
      const viewport = page.getViewport({ scale });
      const resolution = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.floor(viewport.width * resolution);
      canvas.height = Math.floor(viewport.height * resolution);
      canvas.style.width = `${viewport.width}px`;
      canvas.style.height = `${viewport.height}px`;
      canvas.setAttribute('aria-label', `Curriculum vitae, page ${pageNumber} of ${pdf.numPages}`);
      paper.style.width = `${viewport.width}px`; paper.style.height = `${viewport.height}px`;
      paper.style.setProperty('--scale-factor', scale); paper.style.setProperty('--total-scale-factor', scale);
      textLayer.replaceChildren();
      renderTask = page.render({ canvasContext: canvas.getContext('2d'), viewport, transform: resolution !== 1 ? [resolution,0,0,resolution,0,0] : null });
      await renderTask.promise;
      if (current !== generation) return;
      layer = new pdfjs.TextLayer({ textContentSource: await page.getTextContent(), container: textLayer, viewport });
      await layer.render();
      if (current !== generation) return;
      status.textContent = `Page ${pageNumber} of ${pdf.numPages}`;
      pageInput.value = pageNumber;
      previous.disabled = pageNumber <= 1; next.disabled = pageNumber >= pdf.numPages;
      const url = new URL(location.href); url.hash = `page=${pageNumber}`; history.replaceState(null, '', url);
    } catch (error) {
      if (error.name === 'RenderingCancelledException' || error.name === 'AbortException' || current !== generation) return;
      status.textContent = 'This page could not render. Open the PDF directly or use the text version.';
      fallback.hidden = false;
    }
  };
  const changePage = value => { pageNumber = Math.max(1, Math.min(pdf.numPages, Number.parseInt(value, 10) || 1)); render(); stage.scrollTo(0,0); };
  (async () => {
    try {
      pdfjs = await import('./pdfjs/pdf.min.mjs');
      // Resolve from this script's own site-relative location (also supports a Jekyll baseurl).
      const script = document.querySelector('script[data-cv-reader-script]');
      pdfjs.GlobalWorkerOptions.workerSrc = new URL('./pdfjs/pdf.worker.min.mjs', script.src).href;
      pdf = await pdfjs.getDocument({ url: reader.dataset.pdfReader }).promise;
      const params = new URLSearchParams(location.hash.slice(1));
      pageNumber = Math.max(1, Math.min(pdf.numPages, Number.parseInt(params.get('page'), 10) || 1));
      total.textContent = pdf.numPages; pageInput.max = pdf.numPages;
      toolbar.hidden = false; stage.hidden = false; fallback.hidden = true;
      previous.addEventListener('click', () => changePage(pageNumber - 1));
      next.addEventListener('click', () => changePage(pageNumber + 1));
      pageInput.addEventListener('change', () => changePage(pageInput.value));
      zoom.addEventListener('change', render);
      let resizeTimer;
      window.addEventListener('resize', () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(() => { if (zoom.value === 'fit') render(); }, 150); });
      await render();
    } catch {
      status.textContent = 'The built-in reader could not load. Open the PDF directly or use the text version.';
      fallback.hidden = false;
    }
  })();
})();
