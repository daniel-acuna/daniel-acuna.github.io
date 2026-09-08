(() => {
  'use strict';
  const track = (event, paperId, resourceType) => {
    if (typeof window.gtag !== 'function' || !paperId) return;
    // Only catalog identifiers and resource types: no search text or clipboard contents.
    window.gtag('event', event, {
      paper_id: paperId,
      ...(resourceType ? { resource_type: resourceType } : {})
    });
  };
  document.addEventListener('click', event => {
    const link = event.target.closest('a[data-research-resource]');
    if (link) track('paper_resource_click', link.dataset.paperId, link.dataset.researchResource);
  });
  document.addEventListener('citation-copied', event => track('citation_copy', event.detail.paperId));
})();
