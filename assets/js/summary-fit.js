/* Texts clamped to a few lines in CSS (FITTED lists them, and site.js adds the About directories' long descriptions,
   which have a "more" button) would end in the browser's own ellipsis, which cuts the last word ("interactiv…").
   This shortens a clamped text to the last whole word that fits, followed by "…", so the browser's ellipsis never
   shows. Highlights in the text (search matches) are kept, and screen readers still get the whole text. Without
   JavaScript the CSS clamp applies as before. Some texts are left to it (LEFT says which).
   A text is fitted as it comes near the screen, so a page of hundreds of cards costs little, and again when its box
   changes size (a new width, a card a filter shows again, a view with fewer lines), once the web fonts have loaded,
   and when a script adds it (search results, the resources directory's filters, the tags page). */
const FITTED = [
  '.ac-summary', // news, Educators' Corner, category pages, read-next cards
  '.res-desc', // resources directory, resource rows on cluster pages, the tags page
  '.term-group li p', // glossary: the terms of a language
  '.term-cards p', // glossary: related terms on a term's page
  '.post-nav-def', // glossary: previous and next term
  '.search-hits p', // site search
  '.notice-list p', // home page: the noticeboard
  '.game-desc', // open research games, once the search is shown
  '.clusters-overview__desc', // clusters: the list of clusters
  '.fc-summary', // cluster pages: featured resources
  '.cluster-nav-name', // cluster pages: long sub-cluster names in the side list
].join(',');
// Left to the CSS clamp: a text with a link or other control in it, so nothing focusable hides in the shortened copy,
// and one of several paragraphs, where the "…" would not follow the last line.
const LEFT = 'a[href],button,input,select,textarea,[tabindex],:scope > p,:scope > ul,:scope > ol,:scope > div';
const ENDING = /[\s.,;:!?…—–\-，。、；：！？،؛؟]+$/;
// An abbreviation keeps its last full stop ("e.g.…", not "e.g…").
const ABBREVIATION = /(^|[^\p{L}])\p{L}(\.\p{L})+$/u;
// Words end at ordinary spaces only, so a non-breaking space ("Round 3") still holds its words together. Chinese and
// Japanese, written without spaces, may end after any character.
const CJK = '\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef';
const WORD = new RegExp(`[${CJK}]|[^ \\t\\n\\r\\f${CJK}]+`, 'g');
const state = new WeakMap();
const copies = new WeakSet();

const overflows = (el) => el.scrollHeight > el.clientHeight + 1;

function textNodes(root) {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  return nodes;
}

// A copy of the whole text, cut after the word that ends at `end` (an offset into its text, whose text nodes start
// at `starts`), with "…" after it and any space or punctuation before that dropped.
function shortened(whole, starts, end) {
  const copy = document.createElement('span');
  copy.append(...[...whole.childNodes].map((node) => node.cloneNode(true)));
  const nodes = textNodes(copy);
  let i = starts.length - 1;
  while (i > 0 && starts[i] >= end) i -= 1;
  const range = document.createRange();
  range.setStart(nodes[i], end - starts[i]);
  range.setEnd(copy, copy.childNodes.length);
  range.deleteContents();
  for (let j = i; j >= 0; j -= 1) {
    const kept = nodes[j].data.replace(ENDING, '');
    nodes[j].data = kept + (ABBREVIATION.test(kept) && nodes[j].data[kept.length] === '.' ? '.' : '');
    if (nodes[j].data) break;
  }
  copy.append('…');
  return copy.childNodes;
}

// Puts the whole text back, as it was before fitting (site.js measures it so).
export function unfit(el) {
  const s = state.get(el);
  if (!s?.shown) return;
  // Unless a script has since replaced what fit() put there.
  if (el.childNodes.length === 2 && el.firstChild === s.shown && el.lastChild === s.whole) {
    el.replaceChildren(...s.whole.childNodes);
  }
  s.shown = null;
  s.whole = null;
}

const hidden = (el) => (el.checkVisibility ? !el.checkVisibility() : !el.getClientRects().length);

// Fits texts together, in rounds that change them all and then measure them all, so that a page of many texts lays
// itself out a few times rather than a few times per text.
function fit(els) {
  els.forEach((el) => {
    if (!state.has(el)) state.set(el, { width: -1, height: -1, shown: null, whole: null });
    unfit(el);
  });
  // A hidden text (a filtered-out card, a closed disclosure) is fitted when it shows and its size changes.
  const jobs = els.filter((el) => !hidden(el) && overflows(el) && !el.querySelector(LEFT)).map((el) => {
    const shown = document.createElement('span');
    shown.setAttribute('aria-hidden', 'true');
    copies.add(shown);
    const whole = document.createElement('span');
    whole.className = 'visually-hidden';
    whole.append(...el.childNodes);
    el.append(shown, whole);
    Object.assign(state.get(el), { shown, whole });
    const starts = [];
    let text = '';
    textNodes(whole).forEach((node) => {
      starts.push(text.length);
      text += node.data;
    });
    const ends = [...text.matchAll(WORD)].map((m) => m.index + m[0].length);
    const show = (n) => shown.replaceChildren(...shortened(whole, starts, ends[n - 1]));
    // The most words that fit: at least one, at most all but one (all of them overflowed).
    return { el, show, words: ends.length, lo: 1, hi: ends.length - 1 };
  });
  for (let open = jobs.filter((j) => j.lo < j.hi); open.length; open = open.filter((j) => j.lo < j.hi)) {
    open.forEach((j) => {
      j.mid = Math.ceil((j.lo + j.hi) / 2);
      j.show(j.mid);
    });
    open.forEach((j) => {
      if (overflows(j.el)) j.hi = j.mid - 1;
      else j.lo = j.mid;
    });
  }
  jobs.forEach((j) => j.words && j.show(j.lo));
  // Not even one word fits (a long address): the CSS clamp is the better cut.
  jobs.forEach((j) => overflows(j.el) && unfit(j.el));
  els.forEach((el) => Object.assign(state.get(el), hidden(el)
    ? { width: -1, height: -1 } : { width: el.clientWidth, height: el.clientHeight }));
}

const supported = 'ResizeObserver' in window && 'IntersectionObserver' in window;
// A text far from the screen is fitted once it comes within a screen's height of it (scrollMargin does the same in
// a scrolling list, such as the search results, where the browser supports it).
const near = supported && new IntersectionObserver((entries) => {
  const els = entries.filter((e) => e.isIntersecting).map((e) => e.target);
  els.forEach((el) => near.unobserve(el));
  if (els.length) fit(els);
}, { rootMargin: '100% 0px', scrollMargin: '100% 0px' });

// Fits texts again: now those on or near the screen, so the browser's ellipsis never shows; the rest later.
export function refit(...els) {
  if (!supported) return;
  const now = [];
  els.forEach((el) => {
    const box = el.getBoundingClientRect();
    if (box.bottom > -innerHeight && box.top < 2 * innerHeight) {
      near.unobserve(el);
      now.push(el);
    } else {
      near.observe(el);
    }
  });
  if (now.length) fit(now);
}

const resized = supported && new ResizeObserver((entries) => {
  refit(...entries.map((e) => e.target).filter((el) => {
    const s = state.get(el);
    return !s || s.width !== el.clientWidth || s.height !== el.clientHeight;
  }));
});

// Keeps a text fitted from now on.
export function watch(el) {
  if (supported) resized.observe(el);
}

if (supported) {
  const watchAll = (root) => {
    if (root.matches(FITTED)) watch(root);
    root.querySelectorAll(FITTED).forEach(watch);
  };
  watchAll(document.documentElement);
  // Texts that scripts add later. What fit() itself adds goes into a text it knows or a shortened copy.
  new MutationObserver((records) => {
    records.forEach((record) => record.addedNodes.forEach((node) => {
      if (node.nodeType !== 1 || !node.isConnected) return;
      if (state.has(node.parentElement) || copies.has(node.parentElement)) return;
      watchAll(node);
    }));
  }).observe(document.body, { childList: true, subtree: true });
  document.fonts?.ready.then(() => refit(...document.querySelectorAll(FITTED)));
}
