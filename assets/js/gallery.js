const english = document.documentElement.lang === 'en';
for (const carousel of document.querySelectorAll('.photo-carousel')) {
  const links = [...carousel.querySelectorAll('[data-slide]')];
  const stage = carousel.querySelector('.photo-stage');
  const strip = carousel.querySelector('.photo-strip');
  const open = stage.querySelector('a');
  const img = open.querySelector('img');
  const count = stage.querySelector('.photo-count');
  let current = 0;
  let dialog;
  function show(index) {
    current = (index + links.length) % links.length;
    const link = links[current];
    img.classList.remove('zoomed');
    img.src = open.href = link.href;
    img.alt = link.firstElementChild.alt;
    count.textContent = (current + 1) + ' / ' + links.length;
    links.forEach((item, i) => {
      if (i === current) item.setAttribute('aria-current', 'true');
      else item.removeAttribute('aria-current');
    });
    strip.scrollLeft = link.offsetLeft - strip.clientWidth / 2 + link.clientWidth / 2;
  }
  links.forEach((link, index) => link.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    show(index);
  }));
  stage.querySelector('.prev').onclick = () => show(current - 1);
  stage.querySelector('.next').onclick = () => show(current + 1);
  carousel.addEventListener('keydown', event => {
    if (!['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    show(current + (event.key === 'ArrowLeft' ? -1 : 1));
    if (strip.contains(event.target)) links[current].focus({preventScroll:true});
  });
  open.onclick = event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    if (!dialog) {
      dialog = document.createElement('dialog');
      dialog.className = 'photo-dialog';
      const close = document.createElement('button');
      close.textContent = english ? 'Close ×' : 'Закрыть ×';
      close.onclick = () => dialog.close();
      dialog.append(close);
      carousel.append(dialog);
      dialog.addEventListener('close', () => {
        carousel.prepend(stage);
        img.classList.remove('zoomed');
        open.focus({preventScroll:true});
      });
    }
    if (dialog.open) img.classList.toggle('zoomed');
    else {
      dialog.setAttribute('aria-label', english ? 'Photo viewer' : 'Просмотр фотографий');
      dialog.append(stage);
      dialog.showModal();
    }
  };
  let touch;
  stage.addEventListener('touchstart', event => { touch = event.touches[0]; }, {passive:true});
  stage.addEventListener('touchend', event => {
    if (!touch || img.classList.contains('zoomed')) return;
    const dx = event.changedTouches[0].clientX - touch.clientX;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(event.changedTouches[0].clientY - touch.clientY)) show(current + (dx < 0 ? 1 : -1));
  }, {passive:true});
  carousel.classList.add('ready');
  show(0);
}
if (location.search === '?r=students') document.querySelector('#by-students')?.scrollIntoView();
