// The website survey: its invitation above each page (layouts/partials/survey_invitation.html) and its form on
// /website-survey/ (layouts/shortcodes/site_survey.html). Nothing is stored in the browser until a visitor closes
// the invitation or submits the survey; then one key keeps the invitation hidden until the survey ends.

// FORRT's feedback script (.feedback-appscript/Code.js), shared with the other feedback forms.
const FEEDBACK_URL = window.FORRT_FEEDBACK_URL
  || 'https://script.google.com/macros/s/AKfycbz0fGz3iLkkUOuO_r4o8_f-oHzgBzFVbBALJsy92GFijddYCTZ_Zav4kin6hVDMN6O-/exec';

// In place of a captcha, an invisible check that runs in the browser: it finds a number whose SHA-256 hash, together
// with a random salt, starts with POW_BITS zero bits. That takes about a second, and starts when the visitor first
// touches the form. The feedback script checks the result and accepts each salt once, so a script posting in bulk
// pays in computing time. Nothing is loaded from elsewhere and nothing about the visitor is sent.
const POW_BITS = 16; // keep in step with .feedback-appscript/Code.js

const zeroBits = (bytes) => {
  let bits = 0;
  for (const byte of bytes) {
    if (byte) return bits + Math.clz32(byte) - 24;
    bits += 8;
  }
  return bits;
};

const solve = async () => {
  const random = [...crypto.getRandomValues(new Uint8Array(8))].map((b) => b.toString(16).padStart(2, '0')).join('');
  const salt = `${Date.now()}.${random}`;
  const encoder = new TextEncoder();
  for (let nonce = 0; ; nonce += 1) {
    const hash = await crypto.subtle.digest('SHA-256', encoder.encode(`${salt}:${nonce}`));
    if (zeroBits(new Uint8Array(hash)) >= POW_BITS) return { pow_salt: salt, pow_nonce: nonce };
  }
};

const remember = (key, value) => {
  if (!key) return;
  try { localStorage.setItem(key, value); } catch { /* storage blocked: the invitation returns on the next page */ }
};

const invite = document.querySelector('.survey-invite');
invite?.querySelector('.survey-invite-close').addEventListener('click', () => {
  invite.hidden = true;
  remember(invite.dataset.surveyKey, 'dismissed');
  document.getElementById('main')?.focus({ preventScroll: true });
});

// The page the visitor came from, if it is on this site: its path only.
const fromPage = () => {
  try {
    const ref = new URL(document.referrer);
    return ref.host === location.host && ref.pathname !== location.pathname ? ref.pathname : '';
  } catch {
    return '';
  }
};

const form = document.querySelector('form.site-survey');
if (form) {
  const body = form.querySelector('.gform-body');
  const button = form.querySelector('.gform-submit');
  const status = form.querySelector('.gform-status');
  const other = form.querySelector('input[name=reasons][value=Other]');
  const text = (name) => form.elements[name].value.trim();
  const from = fromPage();
  let proof;
  const prove = () => (proof ??= solve());
  form.addEventListener('focusin', prove, { once: true });

  const refresh = () => {
    form.querySelectorAll('.gform-clear').forEach((clear) => {
      clear.hidden = !clear.closest('fieldset').querySelector('input[type=radio]:checked');
    });
  };

  const answers = () => {
    const reasons = [...form.querySelectorAll('input[name=reasons]:checked')].map((box) => box.value);
    return {
      type: 'site_survey',
      ts: Date.now(),
      from_page: from,
      reasons,
      reasons_other: other.checked ? text('reasons_other') : '',
      found: form.elements.found.value,
      looking_for: text('looking_for'),
      ease: form.elements.ease.value,
      difficulties: text('difficulties'),
      role: form.elements.role.value,
      anything_else: text('anything_else'),
    };
  };

  form.addEventListener('input', (event) => {
    // Typing another reason ticks "Other".
    if (event.target.name === 'reasons_other' && event.target.value.trim()) other.checked = true;
    refresh();
  });

  form.addEventListener('click', (event) => {
    if (!event.target.matches('.gform-clear')) return;
    const group = event.target.closest('fieldset');
    group.querySelectorAll('input[type=radio]').forEach((radio) => { radio.checked = false; });
    refresh();
    group.querySelector('input[type=radio]').focus();
  });

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    if (form.elements.website.value) return;
    button.disabled = true;
    status.classList.remove('is-error');
    status.textContent = 'Sending…';
    try {
      const check = await prove();
      proof = null; // a retry gets a fresh salt, since the script accepts each one once
      // Plain text keeps this a simple request, which the script accepts without a preflight; its reply
      // cannot be read from here, so a sent request counts as received.
      await fetch(FEEDBACK_URL, {
        method: 'POST', mode: 'no-cors', credentials: 'omit', referrerPolicy: 'no-referrer',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify({ ...answers(), ...check }),
        signal: AbortSignal.timeout(60000),
      });
      body.hidden = true;
      status.textContent = 'Thank you. The website team will read your answers and use them to improve the site.';
      status.focus();
      remember(form.dataset.surveyKey, 'done');
    } catch {
      status.classList.add('is-error');
      status.textContent = 'Sorry, that did not work. Your answers are still here, so please try again.';
    } finally {
      button.disabled = false;
    }
  });

  button.disabled = false;
  refresh();
}
