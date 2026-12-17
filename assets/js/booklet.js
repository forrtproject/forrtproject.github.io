// The links and :target handle reading, deep links and history on their own.
const book = document.querySelector('.booklet');
const spreads = [...book.querySelectorAll('.spread')];
const single = matchMedia('(max-width: 56.25em)');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const current = () => book.querySelector(':target')?.closest('.spread') || spreads[0];
let open = current();

// Size changes include the consent banner closing and fonts loading.
function markOverflow() {
  const leaves = open.querySelector('.leaves');
  open.classList.toggle('more-below', leaves.scrollHeight - leaves.scrollTop > leaves.clientHeight + 1);
}
const sizes = new ResizeObserver(markOverflow);
function trackPage(leaves) {
  sizes.disconnect();
  sizes.observe(leaves);
  for (const face of leaves.querySelector('.sheets').children) sizes.observe(face);
  markOverflow();
}
trackPage(open.querySelector('.leaves'));
book.addEventListener('scroll', markOverflow, { capture: true, passive: true });

function turn(forward) {
  const link = current().querySelector(forward ? '.forward' : '.previous, .show-cover');
  if (link?.offsetWidth) link.click();
}

document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && document.fullscreenElement) document.exitFullscreen();
  if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey ||
      document.querySelector('dialog[open]') || (!book.parentElement.contains(event.target) && event.target !== document.body)) return;
  if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
    event.preventDefault();
    turn(event.key === 'ArrowRight');
  }
});

// Leave page scrolling, selection and pinch zoom to the browser.
let start;
book.addEventListener('touchstart', event => {
  start = event.touches.length === 1 ? event.touches[0] : null;
}, { passive: true });
book.addEventListener('touchend', event => {
  if (!start || event.touches.length || !window.getSelection().isCollapsed) return;
  const end = event.changedTouches[0];
  const dx = end.clientX - start.clientX;
  if (Math.abs(dx) > 64 && Math.abs(dx) > 2 * Math.abs(end.clientY - start.clientY)) turn(dx < 0);
}, { passive: true });

// For a turn, keep the outgoing spread behind the new one. The old recto
// and new verso meet edge-on at the spine. Never clone links or IDs.
let finishTurn;
addEventListener('hashchange', () => {
  finishTurn?.();
  const old = open;
  open = current();
  const leaves = open.querySelector('.leaves');
  // Leave the browser's fragment scroll intact for the contents below
  // the cover in the stacked layout, and for targets outside the reader.
  const target = open.querySelector(':target');
  if (target === leaves || !location.hash) leaves.scrollTop = 0;
  trackPage(leaves);
  if (location.hash && !target) return;
  if (old === open || calm.matches || !book.animate || !CSS.supports('selector(:has(*))')) return;
  const forward = spreads.indexOf(open) > spreads.indexOf(old);
  if (single.matches) {
    leaves.animate([{ transform: 'perspective(1800px) rotateX(-22deg)' }, { transform: 'none' }],
      { duration: 320, easing: 'ease-out' });
    return;
  }
  old.inert = true;
  old.classList.add('turning');
  const outgoing = old.querySelector('.sheets').children[forward ? 1 : 0];
  const incoming = leaves.querySelector('.sheets').children[forward ? 0 : 1];
  const edge = angle => ({
    transform: `perspective(9800px) rotateY(${angle}deg)`,
    filter: angle ? 'brightness(.84)' : 'brightness(1)',
  });
  const out = outgoing.animate([edge(0), edge(forward ? -90 : 90)], { duration: 270, easing: 'ease-in', fill: 'forwards' });
  const into = incoming.animate([edge(forward ? 90 : -90), edge(0)], { delay: 270, duration: 270, easing: 'ease-out', fill: 'backwards' });
  incoming.style.zIndex = 2;
  finishTurn = () => {
    into.onfinish = null;
    out.cancel();
    into.cancel();
    incoming.style.zIndex = '';
    old.classList.remove('turning');
    old.inert = false;
    markOverflow();
    finishTurn = null;
  };
  into.onfinish = finishTurn;
});

const full = book.querySelector('.book-tools button');
if (document.fullscreenEnabled) {
  full.hidden = false;
  full.addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch {
      full.hidden = true;
    }
  });
  document.addEventListener('fullscreenchange', () => {
    full.setAttribute('aria-pressed', String(!!document.fullscreenElement));
  });
}
