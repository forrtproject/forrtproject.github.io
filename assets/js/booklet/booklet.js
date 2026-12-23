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
  const links = current().querySelectorAll(forward ? '.forward' : '.previous, .show-cover');
  [...links].find(link => link.offsetWidth)?.click();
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

// :target can paint the destination a frame before hashchange. On popstate,
// wait for the browser to update :target, then start the turn before paint.
// Whichever event gets there first handles this navigation exactly once.
let lastHash = location.hash;
let finishTurn;
addEventListener('popstate', () => requestAnimationFrame(changePage));
addEventListener('hashchange', changePage);

function changePage() {
  if (location.hash === lastHash) return;
  const fromIndex = lastHash === '#contents';
  lastHash = location.hash;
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
  if (!CSS.supports('selector(:has(*))')) return;
  // WebKit can scroll the whole document when revisiting a scrolled sheet.
  if (target && book.getBoundingClientRect().top < -1) book.scrollIntoView({ block: 'start' });
  if (calm.matches || !book.animate) return;
  // On phones the cover and contents are two pages of the same spread.
  const toIndex = location.hash === '#contents';
  const flip = old === open;
  if (flip && (!single.matches || fromIndex === toIndex)) return;
  const forward = flip ? toIndex : spreads.indexOf(open) > spreads.indexOf(old);
  const previous = old.querySelector(!flip ? '.leaves' : toIndex ? '.front' : '.book-index');
  if (flip) {
    old.classList.add('flipping');
    previous.classList.add('outgoing');
  } else {
    old.inert = true;
    old.classList.add('turning');
    if (fromIndex) old.classList.add('from-index');
  }

  // Keep the old sheet over the destination until it has turned away.
  const edge = angle => ({
    transform: `perspective(9800px) rotateY(${angle}deg)`,
    filter: angle ? 'brightness(.84)' : 'brightness(1)',
  });
  let out, into;
  if (single.matches) {
    const transformOrigin = forward ? 'left' : 'right';
    out = previous.animate([0, forward ? -90 : 90].map(angle => ({ ...edge(angle), transformOrigin })),
      { duration: 360, easing: 'ease-in-out', fill: 'forwards' });
  } else {
    // The two faces of the turning leaf meet edge-on at the spine.
    const outgoing = previous.querySelector('.sheets').children[forward ? 1 : 0];
    const incoming = leaves.querySelector('.sheets').children[forward ? 0 : 1];
    out = outgoing.animate([edge(0), edge(forward ? -90 : 90)],
      { duration: 270, easing: 'ease-in', fill: 'forwards' });
    into = incoming.animate([forward ? 90 : -90, 0].map(angle => ({ ...edge(angle), zIndex: 2 })),
      { delay: 270, duration: 270, easing: 'ease-out', fill: 'both' });
  }
  const last = into || out;
  finishTurn = () => {
    last.onfinish = null;
    out.cancel();
    into?.cancel();
    old.classList.remove('turning', 'from-index', 'flipping');
    previous.classList.remove('outgoing');
    old.inert = false;
    markOverflow();
    finishTurn = null;
  };
  last.onfinish = finishTurn;
}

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
