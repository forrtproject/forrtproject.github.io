/* Card summaries (.ac-summary: the news list, Educators' Corner, category pages and the cards at the end of an
   article) are clamped to a few lines in CSS, and the browser's own ellipsis cuts the last word ("interactiv…").
   This shortens a clamped summary to the last whole word that fits, followed by "…", so the browser's ellipsis
   never shows. Screen readers still get the whole summary. Without JavaScript the CSS clamp applies as before.
   A summary is fitted again when its width changes, which also covers a card the news filter shows again, and
   once the web fonts have loaded. */
const ENDING = /[\s.,;:!?…—–-]+$/;
const state = new WeakMap();

function overflows(el) {
  return el.scrollHeight > el.clientHeight + 1;
}

function fit(el) {
  let s = state.get(el);
  if (!s) {
    s = { full: el.textContent.trim(), width: -1, shown: null };
    state.set(el, s);
  }
  // Hidden (a filtered-out card): fit it when it shows and its width changes.
  if (!el.getClientRects().length) return;
  s.width = el.clientWidth;
  // Start from the whole text, as plain text, to see whether it needs shortening at this width.
  if (s.shown) {
    el.textContent = s.full;
    s.shown = null;
  }
  if (!overflows(el)) return;
  // Split at ordinary spaces only, so a non-breaking space ("Round 3") still holds its words together.
  const words = s.full.split(/[ \t\n\r\f]+/);
  const shown = document.createElement('span');
  shown.setAttribute('aria-hidden', 'true');
  const whole = document.createElement('span');
  whole.className = 'visually-hidden';
  whole.textContent = s.full;
  el.textContent = '';
  el.append(shown, whole);
  const text = (n) => `${words.slice(0, n).join(' ').replace(ENDING, '')}…`;
  // The most words that fit: at least one, at most all but one (all of them overflowed).
  let lo = 1;
  let hi = words.length - 1;
  while (lo < hi) {
    const mid = Math.ceil((lo + hi) / 2);
    shown.textContent = text(mid);
    if (overflows(el)) hi = mid - 1;
    else lo = mid;
  }
  shown.textContent = text(lo);
  s.shown = shown;
}

const summaries = document.querySelectorAll('.ac-summary');
if (summaries.length && 'ResizeObserver' in window) {
  const observer = new ResizeObserver((entries) => {
    entries.forEach(({ target }) => {
      const s = state.get(target);
      if (!s || s.width !== target.clientWidth) fit(target);
    });
  });
  summaries.forEach((el) => observer.observe(el));
  if (document.fonts) document.fonts.ready.then(() => summaries.forEach(fit));
}
