(function () {
  document.addEventListener('click', function (ev) {
    var btn = ev.target && ev.target.closest ? ev.target.closest('.yt-lite-play') : null;
    if (!btn) return;
    var card = btn.closest('.yt-lite-card');
    if (!card || card.dataset.ytLoaded === '1') return;
    var id = card.getAttribute('data-yt-id');
    if (!id) return;
    var title = card.getAttribute('data-yt-title') || 'Engineering Video';
    var thumb = card.querySelector('.yt-lite-thumb');
    if (!thumb) return;
    card.dataset.ytLoaded = '1';
    var frameWrap = document.createElement('div');
    frameWrap.className = 'yt-lite-frame';
    var iframe = document.createElement('iframe');
    iframe.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
    iframe.title = title;
    iframe.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share');
    iframe.setAttribute('allowfullscreen', '');
    iframe.loading = 'lazy';
    frameWrap.appendChild(iframe);
    thumb.replaceWith(frameWrap);
  });
})();
