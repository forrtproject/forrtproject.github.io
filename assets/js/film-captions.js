// Both this button and the native CC menu control the same English WebVTT track.
export function captionButton(video) {
  const track = video.querySelector('track[kind="captions"]').track;
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'film-cc';
  button.textContent = 'CC';
  button.setAttribute('aria-label', 'English captions');
  function sync() {
    const on = track.mode === 'showing';
    button.setAttribute('aria-pressed', String(on));
    video.classList.toggle('film-captioned', on);
  }
  video.textTracks.addEventListener('change', sync);
  button.addEventListener('click', () => {
    track.mode = track.mode === 'showing' ? 'disabled' : 'showing';
    sync();
  });
  sync();
  return button;
}
