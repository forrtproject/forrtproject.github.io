/* Pause states for what moves on its own on the home page. Each `[data-motion-host]` figure has its
   own, named by that attribute (castle, quotes), and the `.motion-toggle` button inside it shows and
   sets only that one. A pause is remembered between visits, and the operating system's
   reduced-motion setting always wins. */
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const paused = {};
const listeners = {};
const key = (name) => `forrt-motion-paused-${name}`;

function remember(name) {
  try {
    if (paused[name]) localStorage.setItem(key(name), '1');
    else localStorage.removeItem(key(name));
  } catch {
    // Private browsing can refuse storage. The pause still works for this visit.
  }
}

function stored(name) {
  try {
    return localStorage.getItem(key(name)) === '1';
  } catch {
    return false;
  }
}

export const isPaused = (name) => reduced.matches || Boolean(paused[name]);
export const prefersReduced = () => reduced.matches;
export const onMotionChange = (name, listener) => {
  (listeners[name] = listeners[name] || []).push(listener);
};

const hosts = [...document.querySelectorAll('[data-motion-host]')].map((host) => ({
  name: host.dataset.motionHost,
  button: host.querySelector('.motion-toggle'),
}));
hosts.forEach(({ name }) => {
  paused[name] = stored(name);
});

// One pause used to cover both. A visitor who used it keeps both paused.
try {
  if (localStorage.getItem('forrt-motion-paused') === '1') {
    hosts.forEach(({ name }) => {
      paused[name] = true;
      remember(name);
    });
    localStorage.removeItem('forrt-motion-paused');
  }
} catch {
  // As above.
}

function showState(name, button) {
  if (!button) return;
  button.textContent = `${isPaused(name) ? 'Play' : 'Pause'} ${button.dataset.what}`;
  button.title = button.textContent;
  button.classList.toggle('is-paused', isPaused(name));
}

function changed(name, button) {
  showState(name, button);
  (listeners[name] || []).forEach((listener) => listener());
}

// Safari before 14 has only addListener.
function onReducedChange(listener) {
  if (reduced.addEventListener) reduced.addEventListener('change', listener);
  else reduced.addListener(listener);
}

hosts.forEach(({ name, button }) => {
  onReducedChange(() => changed(name, button));
  if (!button) return;
  button.hidden = reduced.matches;
  onReducedChange(() => {
    button.hidden = reduced.matches || button.dataset.unusable === 'true';
  });
  button.addEventListener('click', () => {
    paused[name] = !paused[name];
    remember(name);
    changed(name, button);
  });
  showState(name, button);
});
