/* Shared modal dialog for full-size videos and images.
   Uses native <dialog> (showModal) with a sticky top bar so Close is always reachable without scrolling,
   scroll-locks the page behind without shifting it, and returns focus to the opener without jumping. */

const IMAGE_PATH = /\.(?:webp|png|jpe?g|gif|svg)$/i;

function canShowModal() {
  return 'HTMLDialogElement' in window && typeof HTMLDialogElement.prototype.showModal === 'function';
}

export function openMediaDialog({ className = '', label = '', body, actions = [], trigger = null }) {
  if (!canShowModal()) return null;
  document.querySelectorAll('dialog.media-dialog[open]').forEach((open) => open.close());

  const dialog = document.createElement('dialog');
  dialog.className = `media-dialog ${className}`.trim();
  if (label) dialog.setAttribute('aria-label', label);

  const inner = document.createElement('div');
  inner.className = 'media-dialog-inner';

  const bar = document.createElement('div');
  bar.className = 'media-dialog-bar';
  bar.append(...actions);

  const closeBtn = document.createElement('button');
  closeBtn.className = 'media-dialog-close';
  closeBtn.type = 'button';
  closeBtn.setAttribute('aria-label', 'Close');
  closeBtn.title = 'Close';
  closeBtn.innerHTML = '<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 4l12 12M16 4 4 16"/></svg>';
  bar.append(closeBtn);

  inner.append(bar, body);
  dialog.append(inner);
  document.body.append(dialog);

  const root = document.documentElement;
  const hadScrollbar = window.innerWidth > root.clientWidth;
  root.classList.add('media-dialog-lock');
  if (hadScrollbar) root.classList.add('media-dialog-gutter');

  closeBtn.addEventListener('click', () => dialog.close());
  // Padding sits on .media-dialog-inner, so a click on the dialog itself is always on the backdrop.
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
  // Keep Tab cycling between the dialog's own controls unless the browser handles controls inside an iframe or video.
  if (!body.matches('iframe, video[controls]') && !body.querySelector('iframe, video[controls]')) {
    dialog.addEventListener('keydown', (event) => {
      if (event.key !== 'Tab') return;
      const stops = [...dialog.querySelectorAll('a[href],button:not([disabled]),[tabindex]:not([tabindex="-1"])')]
        .filter((el) => el.getClientRects().length);
      if (stops.length < 2) return;
      const first = stops[0];
      const last = stops[stops.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    });
  }
  dialog.addEventListener('close', () => {
    dialog.remove();
    if (!document.querySelector('dialog.media-dialog[open]')) {
      root.classList.remove('media-dialog-lock', 'media-dialog-gutter');
    }
    if (trigger?.isConnected) trigger.focus({ preventScroll: true });
  });

  dialog.showModal();
  // Focus starts on Close so Escape or Enter closes cleanly without scrolling the page behind.
  closeBtn.focus({ preventScroll: true });
  return dialog;
}

function imageTarget(link) {
  if (!link || link.hasAttribute('download')) return null;
  let url;
  try {
    url = new URL(link.href, location.href);
  } catch {
    return null;
  }
  if (url.origin !== location.origin || !IMAGE_PATH.test(url.pathname)) return null;
  return url;
}

function imageAlt(link, targetHref) {
  const own = link.querySelector('img')?.alt?.trim();
  if (own) return own;
  const scope = link.closest('main') || document;
  // Text links such as "Open the full-size wheel" share a target href with the hero/figure image link
  // (whose <img> src may be a resized derivative), or match an image's src directly.
  for (const other of scope.querySelectorAll('a[href]')) {
    if (other === link || other.href !== targetHref) continue;
    const alt = other.querySelector('img')?.alt?.trim();
    if (alt) return alt;
  }
  for (const img of scope.querySelectorAll('img')) {
    if ((img.src === targetHref || img.currentSrc === targetHref) && img.alt.trim()) {
      return img.alt.trim();
    }
  }
  return (link.getAttribute('aria-label') || link.textContent || '').replace(/\s+/g, ' ').trim() || 'Full-size image';
}

// One delegated listener for every same-origin full-size image link inside main content.
document.addEventListener('click', (event) => {
  if (event.defaultPrevented || event.button !== 0) return;
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  const link = event.target.closest('main a[href]');
  const url = imageTarget(link);
  if (!url || !canShowModal()) return;

  event.preventDefault();
  const alt = imageAlt(link, url.href);

  const original = document.createElement('a');
  original.className = 'image-dialog-original';
  original.href = url.href;
  original.target = '_blank';
  original.rel = 'noopener';
  original.textContent = 'Open original';

  const zoom = document.createElement('button');
  zoom.className = 'image-dialog-zoom';
  zoom.type = 'button';
  zoom.textContent = 'Zoom in';
  zoom.hidden = true;

  const img = document.createElement('img');
  img.className = 'image-dialog-img';
  img.alt = alt;
  img.decoding = 'async';
  const view = document.createElement('div');
  view.className = 'image-dialog-view';
  view.append(img);

  // The image's description is its alt text. As the dialog's name it would be read out twice.
  const dialog = openMediaDialog({
    className: 'image-dialog',
    label: 'Image viewer',
    actions: [original, zoom],
    body: view,
    trigger: link,
  });

  const setRatio = (image) => {
    if (image?.naturalWidth && image.naturalHeight) {
      dialog.style.setProperty('--img-ratio', String(image.naturalWidth / image.naturalHeight));
    }
  };
  // Zoomed in, the view scrolls and the bar with Close stays in place. Very large files stop short of their own
  // size, at which a phone would show only a corner of them.
  const setZoom = (on) => {
    img.style.width = on ? `${Math.min(img.naturalWidth, Math.max(img.clientWidth * 2.5, 1400))}px` : '';
    dialog.classList.toggle('is-zoomed', on);
    zoom.textContent = on ? 'Fit image' : 'Zoom in';
    if (on) {
      view.tabIndex = 0;
      view.setAttribute('role', 'group');
      view.setAttribute('aria-label', 'Enlarged image, scroll to move around');
      view.scrollTo((view.scrollWidth - view.clientWidth) / 2, (view.scrollHeight - view.clientHeight) / 2);
    } else {
      ['tabindex', 'role', 'aria-label'].forEach((name) => view.removeAttribute(name));
      offerZoom();
    }
  };
  // Offered only where zooming would show clearly more.
  const offerZoom = () => {
    if (!dialog.classList.contains('is-zoomed')) zoom.hidden = img.naturalWidth < img.clientWidth * 1.2;
  };
  zoom.addEventListener('click', () => setZoom(!dialog.classList.contains('is-zoomed')));
  addEventListener('resize', offerZoom);
  dialog.addEventListener('close', () => removeEventListener('resize', offerZoom));

  setRatio(link.querySelector('img'));
  img.addEventListener('load', () => {
    setRatio(img);
    offerZoom();
  });
  img.addEventListener('error', () => {
    const message = document.createElement('p');
    message.className = 'image-dialog-error';
    message.setAttribute('role', 'alert');
    message.textContent = 'This image couldn’t be loaded.';
    view.replaceChildren(message);
  });
  img.src = url.href;
});
