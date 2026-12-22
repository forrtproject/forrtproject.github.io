// Use the same WebVTT track for the inline caption strip and native fullscreen playback.
export function captionButton(video) {
  const track = video.querySelector('track[kind="captions"]').track;
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'film-cc';
  button.textContent = 'CC';
  button.setAttribute('aria-label', 'English captions');

  const strip = document.createElement('div');
  strip.className = 'film-captions';
  function paint() {
    strip.textContent = Array.from(track.activeCues || [], cue => cue.text).join('\n');
    strip.style.whiteSpace = 'pre-line';
  }

  function sync() {
    const on = track.mode !== 'disabled';
    button.setAttribute('aria-pressed', String(on));
    // A hidden track still supplies timed cues, without painting over the slide.
    const inline = on && document.fullscreenElement !== video && !video.webkitDisplayingFullscreen;
    if (on) track.mode = inline ? 'hidden' : 'showing';
    if (inline) {
      if (!strip.isConnected) video.after(strip);
      paint();
    } else {
      strip.remove();
    }
  }

  track.addEventListener('cuechange', paint);
  video.textTracks.addEventListener('change', sync);
  video.addEventListener('loadedmetadata', sync);
  video.addEventListener('fullscreenchange', sync);
  video.addEventListener('webkitbeginfullscreen', sync);
  video.addEventListener('webkitendfullscreen', sync);
  button.addEventListener('click', () => {
    const top = button.getBoundingClientRect().top;
    track.mode = track.mode === 'disabled' ? 'hidden' : 'disabled';
    sync();
    // Keep an inline button under the pointer as the strip appears or disappears.
    if (!button.closest('dialog')) window.scrollBy({ top: button.getBoundingClientRect().top - top, behavior: 'instant' });
  });
  sync();
  return button;
}
