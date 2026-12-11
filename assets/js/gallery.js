(() => {
  const viewer = document.querySelector('.work-viewer');
  if (!viewer || typeof viewer.showModal !== 'function') return;
  const stage = viewer.querySelector('.work-viewer-stage');
  const img = stage.querySelector('img');
  const title = viewer.querySelector('h2');
  const count = viewer.querySelector('.work-viewer-count');
  const controls = Object.fromEntries([...viewer.querySelectorAll('[data-action]')].map(button => [button.dataset.action, button]));
  let photos = [];
  let index = 0;
  let scale = 1;
  let opener;

  function resize(next, preserveCenter = false) {
    if (!img.naturalWidth || !img.naturalHeight) return;
    const cx = (stage.scrollLeft + stage.clientWidth / 2 - img.offsetLeft) / img.offsetWidth;
    const cy = (stage.scrollTop + stage.clientHeight / 2 - img.offsetTop) / img.offsetHeight;
    scale = Math.min(4, Math.max(1, next));
    const fit = Math.min(stage.clientWidth / img.naturalWidth, stage.clientHeight / img.naturalHeight, 1);
    img.style.width = img.naturalWidth * fit * scale + 'px';
    if (preserveCenter) {
      stage.scrollLeft = img.offsetLeft + cx * img.offsetWidth - stage.clientWidth / 2;
      stage.scrollTop = img.offsetTop + cy * img.offsetHeight - stage.clientHeight / 2;
    }
    controls.out.disabled = controls.reset.disabled = scale === 1;
    controls.in.disabled = scale === 4;
    controls.reset.textContent = Math.round(scale * 100) + '%';
  }

  function showPhoto(next) {
    index = (next + photos.length) % photos.length;
    scale = 1;
    img.removeAttribute('style');
    const photo = photos[index];
    title.textContent = photo.title;
    img.src = photo.src;
    img.alt = photo.title;
    stage.scrollTo(0, 0);
    count.textContent = (index + 1) + ' / ' + photos.length;
    controls.previous.disabled = controls.next.disabled = photos.length < 2;
    controls.out.disabled = controls.reset.disabled = true;
    controls.in.disabled = true;
    controls.reset.textContent = '100%';
    if (viewer.open && img.complete) resize(1);
  }

  img.addEventListener('load', () => resize(scale));
  window.addEventListener('resize', () => { if (viewer.open) resize(scale, true); });
  function connectGallery(selector, photosForCard) {
    const galleryPhotos = [];
    document.querySelectorAll(selector).forEach(card => {
      const firstPhoto = galleryPhotos.length;
      galleryPhotos.push(...photosForCard(card));
      card.addEventListener('click', event => {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        opener = card;
        photos = galleryPhotos;
        showPhoto(firstPhoto);
        viewer.showModal();
        if (img.complete) resize(1);
      });
    });
  }

  connectGallery('[data-photos]', card => {
    const workTitle = card.querySelector('b').textContent;
    return card.dataset.photos.split(' ').map(src => ({src, title: workTitle}));
  });
  connectGallery('[data-student-photo]', card => {
    const sources = card.dataset.studentPhotos?.split(' ') ?? [card.href];
    return sources.map(src => ({src, title: card.dataset.album}));
  });

  controls.close.addEventListener('click', () => viewer.close());
  controls.previous.addEventListener('click', () => showPhoto(index - 1));
  controls.next.addEventListener('click', () => showPhoto(index + 1));
  controls.out.addEventListener('click', () => resize(scale / 1.5, true));
  controls.in.addEventListener('click', () => resize(scale * 1.5, true));
  controls.reset.addEventListener('click', () => resize(1));
  viewer.addEventListener('keydown', event => {
    if (event.target === stage && scale > 1 && event.key.startsWith('Arrow')) return;
    const actions = {ArrowLeft: 'previous', ArrowRight: 'next', '+': 'in', '=': 'in', '-': 'out', '0': 'reset'};
    const action = actions[event.key];
    if (!action) return;
    event.preventDefault();
    controls[action].click();
  });
  viewer.addEventListener('close', () => {
    img.removeAttribute('src');
    opener.focus({preventScroll: true});
  });
})();
