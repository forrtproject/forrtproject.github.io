// The community map (layouts/partials/doors/community_map.html): FORRT's contributors by city (or Slack members
// by time-zone hub) on an SVG world map, with zoom and pan, ranked locations beside it, and a tab switch on
// /community-map/ between the two views (drawing each view lazily on first reveal so a hidden map is never measured
// at zero width, as on /about/visitors/). Country shapes come from countries.geojson.

// Equirectangular, cut to the inhabited latitudes.
const WIDTH = 1000;
const NORTH = 84;
const SOUTH = -58;
const HEIGHT = Math.round(((NORTH - SOUTH) / 360) * WIDTH);
const MAX_ZOOM = 12;
const CITY_ZOOM = 4; // how far a city chosen from the list is zoomed in to, at least
const SVG = 'http://www.w3.org/2000/svg';
const number = new Intl.NumberFormat('en-GB');
const still = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const x = (lon) => ((lon + 180) / 360) * WIDTH;
const y = (lat) => ((NORTH - lat) / 360) * WIDTH;
const placeLabel = (city) => city.label || city.city;

let shapes;
const loadShapes = (url) => {
  shapes = shapes || fetch(url).then((response) => response.json()).then(toPaths);
  return shapes;
};

function mountMap(root) {
  if (!root || root.dataset.ready) return;
  root.dataset.ready = 'true';
  const panel = root.querySelector('.cmap-map-panel');
  if (!panel) return;
  loadShapes(root.dataset.geo).then(
    (paths) => init(root, panel, paths),
    () => {
      if (root.classList.contains('cmap-compact')) root.classList.remove('cmap-js');
      else panel.remove();
    },
  );
}

// View tabs on /community-map/ (Contributors by affiliation | Slack members by time zone).
document.querySelectorAll('.map-page').forEach((page) => {
  const tabs = [...page.querySelectorAll('.cmap-tabs [role=tab]')];
  if (!tabs.length) return;
  const panelOf = (tab) => document.getElementById(tab.getAttribute('aria-controls'));
  const select = (tab, focus = false) => {
    tabs.forEach((other) => {
      const on = other === tab;
      other.setAttribute('aria-selected', String(on));
      other.tabIndex = on ? 0 : -1;
      const view = panelOf(other);
      if (view) {
        view.hidden = !on;
        view.removeAttribute('data-inactive');
      }
    });
    if (focus) tab.focus();
    const active = panelOf(tab);
    if (active) active.querySelectorAll('.cmap').forEach(mountMap);
  };
  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => select(tab));
    tab.addEventListener('keydown', (event) => {
      const last = tabs.length - 1;
      const to = { ArrowRight: index + 1, ArrowLeft: index - 1, Home: 0, End: last }[event.key];
      if (to === undefined) return;
      event.preventDefault();
      select(tabs[(to + tabs.length) % tabs.length], true);
    });
  });
  const linked = tabs.find((tab) => `#${tab.getAttribute('aria-controls')}` === window.location.hash);
  select(linked || tabs[0]);
});

// Standalone maps (e.g. {{< community_map >}} inside an article) mount straight away.
document.querySelectorAll('.cmap').forEach((root) => {
  if (!root.closest('.cmap-view')) mountMap(root);
});

// Each country as one path.
function toPaths(geojson) {
  const ring = (points) => {
    // A ring that crosses the date line is drawn whole on the eastern side, so it never streaks across the map.
    const wraps = points.some((point, i) => i && Math.abs(point[0] - points[i - 1][0]) > 180);
    return `M${points.map(([lon, lat]) => `${x(wraps && lon < 0 ? lon + 360 : lon).toFixed(1)} ${y(lat).toFixed(1)}`).join('L')}Z`;
  };
  return geojson.features.map((feature) => {
    const { type, coordinates } = feature.geometry || {};
    const polygons = type === 'Polygon' ? [coordinates] : type === 'MultiPolygon' ? coordinates : [];
    return polygons.flat().map(ring).join('');
  }).filter(Boolean);
}

// A hexagon standing on a corner, by its centre and width.
function hexagon(cx, cy, w) {
  const h = w / Math.sqrt(3);
  const p = (px, py) => `${(cx + px).toFixed(2)} ${(cy + py).toFixed(2)}`;
  return `M${p(0, -h)}L${p(w / 2, -h / 2)}L${p(w / 2, h / 2)}L${p(0, h)}L${p(-w / 2, h / 2)}L${p(-w / 2, -h / 2)}Z`;
}

// The land as one path of hexagon tiles: the countries are painted on a canvas, and a tile stands where its centre is land.
function hexLand(paths, bounds) {
  const canvas = document.createElement('canvas');
  canvas.width = WIDTH;
  canvas.height = HEIGHT;
  const context = canvas.getContext('2d', { willReadFrequently: true });
  paths.forEach((d) => context.fill(new Path2D(d), 'evenodd'));
  const { data } = context.getImageData(0, 0, WIDTH, HEIGHT);
  const tile = 8.2;
  const rowStep = (tile * Math.sqrt(3)) / 2;
  let d = '';
  for (let row = 0, cy = bounds.y; cy < bounds.y + bounds.h; row += 1, cy += rowStep) {
    for (let cx = bounds.x + (row % 2 ? tile / 2 : 0); cx < bounds.x + bounds.w; cx += tile) {
      if (data[(Math.round(cy) * WIDTH + Math.round(cx)) * 4 + 3] > 100) d += hexagon(cx, cy, tile * 0.86);
    }
  }
  return d;
}

function init(root, panel, paths) {
  const cities = JSON.parse(root.querySelector('.cmap-data').textContent);
  const bins = JSON.parse(root.dataset.bins);
  // Nowhere Lab's map: hexagons on a land of hexagon tiles. A hexagon's area follows its number of members.
  const hex = root.classList.contains('cmap-hex');
  const rawBounds = root.dataset.bounds ? JSON.parse(root.dataset.bounds) : null;
  const bounds = rawBounds
    ? {
      x: x(rawBounds.west),
      y: y(rawBounds.north),
      w: x(rawBounds.east) - x(rawBounds.west),
      h: y(rawBounds.south) - y(rawBounds.north),
    }
    : { x: 0, y: 0, w: WIDTH, h: HEIGHT };
  const unitSingular = root.dataset.unitSingular || 'contributor';
  const unitPlural = root.dataset.unitPlural || 'contributors';
  const placeNoun = root.dataset.placeNoun || 'cities';
  const formatCount = (count) => `${number.format(count)} ${count === 1 ? unitSingular : unitPlural}`;
  const maxCount = cities.reduce((m, c) => Math.max(m, c.count), 1);
  // Scale bubble radii to fit either dense contributor hubs (1–21) or large timezone hubs (1–483).
  const minRadius = maxCount > 100 ? 3 : 2.5;
  const baseRadius = maxCount > 100
    ? (count) => 1.6 + 0.85 * Math.sqrt(count)
    : (count) => 1.8 + 1.45 * Math.sqrt(count);
  const step = (count) => bins.filter((low) => count >= low).length;
  const map = panel.querySelector('.cmap-map');
  if (rawBounds) map.style.aspectRatio = `${bounds.w} / ${bounds.h}`;
  const zoomIn = panel.querySelector('.cmap-in');
  const zoomOut = panel.querySelector('.cmap-out');
  const reset = panel.querySelector('.cmap-reset');

  const svg = document.createElementNS(SVG, 'svg');
  svg.setAttribute('role', 'group');
  svg.setAttribute(
    'aria-label',
    root.dataset.svgLabel || `World map of FORRT's ${unitPlural} across ${cities.length} ${placeNoun}. Each circle is a location; the ranked list gives the same figures.`,
  );
  const land = document.createElementNS(SVG, 'g');
  land.setAttribute('class', 'cmap-land');
  land.setAttribute('aria-hidden', 'true');
  (hex ? [hexLand(paths, bounds)] : paths).forEach((d) => {
    const path = document.createElementNS(SVG, 'path');
    path.setAttribute('d', d);
    land.appendChild(path);
  });
  // Largest first, so smaller cities nearby sit on top and stay within reach. The order also runs by rank for the
  // keyboard.
  const dots = document.createElementNS(SVG, 'g');
  dots.setAttribute('class', 'cmap-cities');
  const circles = cities.map((city, i) => {
    const circle = document.createElementNS(SVG, 'circle');
    circle.setAttribute('cx', x(city.lon).toFixed(2));
    circle.setAttribute('cy', y(city.lat).toFixed(2));
    circle.setAttribute('class', `cmap-step-${step(city.count)}`);
    circle.setAttribute('tabindex', '0');
    circle.setAttribute('role', 'button');
    circle.setAttribute('aria-label', `${placeLabel(city)}: ${formatCount(city.count)}`);
    circle.dataset.city = String(i);
    dots.appendChild(circle);
    // The circle stays the target; the hexagon drawn over it is what shows.
    if (hex) dots.appendChild(document.createElementNS(SVG, 'path')).setAttribute('class', 'cmap-hexagon');
    return circle;
  });
  const ring = document.createElementNS(SVG, 'circle');
  ring.setAttribute('class', 'cmap-ring');
  ring.setAttribute('aria-hidden', 'true');
  ring.style.display = 'none';
  svg.append(land, dots, ring);
  const tip = document.createElement('div');
  tip.className = 'cmap-tip';
  tip.hidden = true;
  tip.setAttribute('aria-hidden', 'true'); // the circle's own label says the same
  map.append(svg, tip);

  // The view: a viewBox shaped like the map's box, so a zoomed map fills it.
  let zoom = 1;
  let view = { x: bounds.x, y: bounds.y, w: bounds.w, h: bounds.h };
  let shown = -1; // the city in the tooltip
  let pinned = -1; // the city chosen by a click, tap, Enter or the list: its tooltip returns after a hover elsewhere
  let frame = 0;
  const aspect = () => (map.clientWidth ? map.clientHeight / map.clientWidth : bounds.h / bounds.w);
  const fit = (cx, cy, z) => {
    const w = bounds.w / z;
    const h = w * aspect();
    const left = Math.min(Math.max(cx - w / 2, bounds.x), bounds.x + bounds.w - w);
    const top = h >= bounds.h
      ? bounds.y + (bounds.h - h) / 2
      : Math.min(Math.max(cy - h / 2, bounds.y), bounds.y + bounds.h - h);
    return { x: left, y: top, w, h };
  };
  const centre = () => [view.x + view.w / 2, view.y + view.h / 2];
  const scale = () => (map.clientWidth || bounds.w) / view.w; // px per map unit

  // Widths in pixels, the same at every zoom; the legend's are set with them.
  const hexWidth = (count) => Math.max(Math.min(Math.max(map.clientWidth / 64, 6.4), 9.2) * Math.sqrt(count), 9);
  const draw = () => {
    if (hex) panel.querySelectorAll('.cmap-hexkey').forEach((key) => key.style.setProperty('--d', `${hexWidth(Number(key.dataset.count)).toFixed(1)}px`));
    zoom = bounds.w / view.w;
    svg.setAttribute('viewBox', `${view.x.toFixed(2)} ${view.y.toFixed(2)} ${view.w.toFixed(2)} ${view.h.toFixed(2)}`);
    const s = scale();
    const floor = minRadius / s;
    circles.forEach((circle, i) => {
      const r = hex
        ? hexWidth(cities[i].count) / 2 / s
        : Math.max(baseRadius(cities[i].count) / Math.sqrt(zoom), floor);
      circle.setAttribute('r', r.toFixed(2));
      if (hex) circle.nextSibling.setAttribute('d', hexagon(Number(circle.getAttribute('cx')), Number(circle.getAttribute('cy')), 2 * r));
    });
    map.dataset.zoom = String(Math.round(zoom * 100) / 100);
    // Keep zoom controls focusable via aria-disabled so keyboard users do not lose focus on reaching a limit or pressing Reset.
    zoomIn.setAttribute('aria-disabled', String(zoom >= MAX_ZOOM - 0.01));
    zoomOut.setAttribute('aria-disabled', String(zoom <= 1.01));
    reset.setAttribute('aria-disabled', String(zoom <= 1.01));
    place();
  };

  // Moves to a view, smoothly unless motion is reduced; the map is marked as moving until it settles.
  const go = (target, smooth = true) => {
    cancelAnimationFrame(frame);
    if (!smooth || still()) { view = target; delete map.dataset.moving; draw(); return; }
    const from = view;
    const start = performance.now();
    map.dataset.moving = 'true';
    const tick = (now) => {
      const t = Math.min((now - start) / 280, 1);
      const e = 1 - (1 - t) ** 3;
      // Interpolating the width on a log scale keeps the zoom speed even.
      const w = from.w * (target.w / from.w) ** e;
      const p = Math.abs(target.w - from.w) < 1e-6 ? e : (w - from.w) / (target.w - from.w);
      view = { x: from.x + (target.x - from.x) * p, y: from.y + (target.y - from.y) * p, w, h: from.h + (target.h - from.h) * p };
      draw();
      if (t < 1) frame = requestAnimationFrame(tick);
      else { view = target; delete map.dataset.moving; draw(); }
    };
    frame = requestAnimationFrame(tick);
  };
  // Zooms by a factor about a point of the map (its centre by default), keeping that point where it is on screen.
  const zoomBy = (factor, point, smooth = true) => {
    const z = Math.min(Math.max(zoom * factor, 1), MAX_ZOOM);
    const [px, py] = point || centre();
    const w = bounds.w / z;
    const h = w * aspect();
    const cx = px + (view.x + view.w / 2 - px) * (w / view.w);
    const cy = py + (view.y + view.h / 2 - py) * (h / view.h);
    go(fit(cx, cy, z), smooth);
  };
  const toMap = (event) => {
    const box = map.getBoundingClientRect();
    return [view.x + ((event.clientX - box.left) / box.width) * view.w, view.y + ((event.clientY - box.top) / box.height) * view.h];
  };

  // The tooltip sits above its city, inside the map's box; below it when there is no room above.
  function place() {
    if (shown < 0) { tip.hidden = true; ring.style.display = 'none'; return; }
    const circle = circles[shown];
    const r = Number(circle.getAttribute('r'));
    ring.setAttribute('cx', circle.getAttribute('cx'));
    ring.setAttribute('cy', circle.getAttribute('cy'));
    ring.setAttribute('r', (r + 1.5 / scale()).toFixed(2));
    ring.style.display = '';
    const box = map.getBoundingClientRect();
    if (!box.width || !box.height) { tip.hidden = true; return; }
    const at = circle.getBoundingClientRect();
    const left = (at.left + at.right) / 2 - box.left;
    const top = at.top - box.top;
    const bottom = at.bottom - box.top;
    if (left < 0 || left > box.width || bottom < 0 || top > box.height) { tip.hidden = true; return; }
    tip.hidden = false;
    const half = tip.offsetWidth / 2;
    const minLeft = Math.min(half + 4, box.width / 2);
    const maxLeft = Math.max(box.width - half - 4, box.width / 2);
    tip.style.left = `${Math.min(Math.max(left, minLeft), maxLeft)}px`;
    const below = top < tip.offsetHeight + 14;
    tip.style.top = `${below ? Math.min(bottom, Math.max(box.height - tip.offsetHeight - 14, 4)) : top}px`;
    tip.classList.toggle('cmap-tip-below', below);
  }
  const show = (i) => {
    shown = i;
    tip.textContent = `${placeLabel(cities[i])}: ${formatCount(cities[i].count)}`;
    place();
  };
  // Back to the chosen city, if there is one, once a hover or the focus moves on.
  const settle = () => {
    if (pinned >= 0) show(pinned);
    else { shown = -1; place(); }
  };
  const pin = (i) => { pinned = i; show(i); markList(i); };
  const unpin = () => { pinned = -1; markList(-1); settle(); };
  // Brings a city into view without changing the zoom, unless it is already in view.
  const reveal = (i, z = zoom) => {
    const cx = Number(circles[i].getAttribute('cx'));
    const cy = Number(circles[i].getAttribute('cy'));
    const margin = 0.08;
    const inside = cx > view.x + view.w * margin && cx < view.x + view.w * (1 - margin)
      && cy > view.y + view.h * margin && cy < view.y + view.h * (1 - margin);
    if (z !== zoom || !inside) go(fit(cx, cy, z));
  };

  // Pointer: hover shows a city; a click or tap keeps it; a drag moves a zoomed map; two fingers zoom.
  const pointers = new Map();
  let drag = null;
  let dragged = false;
  let pinch = 0;
  svg.addEventListener('pointerdown', (event) => {
    pointers.set(event.pointerId, [event.clientX, event.clientY]);
    dragged = false;
    if (pointers.size === 1) drag = { x: event.clientX, y: event.clientY, view, id: event.pointerId };
    if (pointers.size === 2) {
      const [a, b] = [...pointers.values()];
      pinch = Math.hypot(a[0] - b[0], a[1] - b[1]);
      drag = null;
    }
  });
  svg.addEventListener('pointermove', (event) => {
    if (!pointers.has(event.pointerId)) return;
    // A mouse released outside the page never sent its pointerup here.
    if (event.pointerType === 'mouse' && !event.buttons) { lift(event); return; }
    pointers.set(event.pointerId, [event.clientX, event.clientY]);
    if (pointers.size === 2 && pinch) {
      const [a, b] = [...pointers.values()];
      const distance = Math.hypot(a[0] - b[0], a[1] - b[1]);
      zoomBy(distance / pinch, toMap({ clientX: (a[0] + b[0]) / 2, clientY: (a[1] + b[1]) / 2 }), false);
      pinch = distance;
      dragged = true;
      return;
    }
    if (!drag || zoom <= 1.01) return;
    const dx = event.clientX - drag.x;
    const dy = event.clientY - drag.y;
    if (!dragged && Math.hypot(dx, dy) < 5) return;
    if (!dragged) {
      dragged = true;
      // Captured only once a drag starts, so a plain click still reaches the circle under it.
      svg.setPointerCapture(event.pointerId);
      map.classList.add('cmap-dragging');
    }
    const s = scale();
    const [cx, cy] = [drag.view.x + drag.view.w / 2 - dx / s, drag.view.y + drag.view.h / 2 - dy / s];
    go(fit(cx, cy, zoom), false);
  });
  function lift(event) {
    pointers.delete(event.pointerId);
    if (pointers.size < 2) pinch = 0;
    if (!pointers.size) { drag = null; map.classList.remove('cmap-dragging'); }
  }
  // On the window, so a button released off the map still ends the drag.
  window.addEventListener('pointerup', lift);
  window.addEventListener('pointercancel', lift);
  svg.addEventListener('pointerover', (event) => {
    const circle = event.target.closest('circle[data-city]');
    if (circle && event.pointerType === 'mouse') show(Number(circle.dataset.city));
  });
  svg.addEventListener('pointerout', (event) => {
    if (event.pointerType === 'mouse' && event.target.closest('circle[data-city]') && document.activeElement !== event.target) settle();
  });
  svg.addEventListener('click', (event) => {
    if (dragged) { dragged = false; return; }
    const circle = event.target.closest('circle[data-city]');
    if (circle) pin(Number(circle.dataset.city));
    else unpin();
  });
  svg.addEventListener('dblclick', (event) => {
    event.preventDefault();
    zoomBy(event.shiftKey ? 0.5 : 2, toMap(event));
  });
  // Only a wheel with Ctrl (or ⌘) held zooms, which is also how a trackpad pinch arrives; plain scrolling scrolls the
  // page.
  map.addEventListener('wheel', (event) => {
    if (!event.ctrlKey && !event.metaKey) return;
    event.preventDefault();
    zoomBy(Math.exp(-event.deltaY * (event.deltaMode ? 0.05 : 0.0025)), toMap(event), false);
  }, { passive: false });

  // Keyboard: each city takes the focus in turn, by rank; Enter or Space keeps its tooltip, Escape closes it, and + or
  // − zoom.
  svg.addEventListener('focusin', (event) => {
    const circle = event.target.closest('circle[data-city]');
    if (!circle) return;
    const i = Number(circle.dataset.city);
    const keyboard = circle.matches(':focus-visible');
    ring.classList.toggle('cmap-ring-focus', keyboard);
    show(i);
    // A city reached with the keyboard is brought into view; one clicked is already there.
    if (keyboard) reveal(i);
  });
  svg.addEventListener('focusout', () => {
    ring.classList.remove('cmap-ring-focus');
    settle();
  });
  // Escape closes the tooltip from the map or the list.
  root.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && (shown >= 0 || pinned >= 0)) unpin();
  });
  panel.addEventListener('keydown', (event) => {
    const circle = event.target.closest && event.target.closest('circle[data-city]');
    if (circle && (event.key === 'Enter' || event.key === ' ')) {
      event.preventDefault();
      pin(Number(circle.dataset.city));
    } else if ((event.key === '+' || event.key === '=') && !event.target.closest('button')) {
      event.preventDefault();
      zoomBy(2);
    } else if (event.key === '-' && !event.target.closest('button')) {
      event.preventDefault();
      zoomBy(0.5);
    }
  });

  zoomIn.addEventListener('click', () => { if (zoomIn.getAttribute('aria-disabled') !== 'true') zoomBy(2); });
  zoomOut.addEventListener('click', () => { if (zoomOut.getAttribute('aria-disabled') !== 'true') zoomBy(0.5); });
  reset.addEventListener('click', () => { if (reset.getAttribute('aria-disabled') !== 'true') go(fit(bounds.x + bounds.w / 2, bounds.y + bounds.h / 2, 1)); });
  if (window.ResizeObserver) {
    new ResizeObserver(() => {
      if (!map.clientWidth) return;
      const [cx, cy] = centre();
      view = fit(cx, cy, zoom);
      draw();
    }).observe(map);
  }

  // The ranked locations become buttons that show them on the map. Focus stays in the list, so the keyboard
  // can run down it; on a phone the map scrolls into view.
  const buttons = [];
  root.querySelectorAll('.cmap-places .cmap-name[data-city]').forEach((name) => {
    const i = Number(name.dataset.city);
    if (!cities[i]) return;
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'cmap-name';
    button.dataset.city = String(i);
    const labelText = name.textContent.trim();
    button.append(...name.childNodes);
    button.setAttribute('aria-label', `${labelText}: show on the map`);
    name.replaceWith(button);
    buttons.push(button);
    button.addEventListener('click', (event) => {
      // Before the zoom: focus moves the map on its own, at the zoom it has.
      if (root.classList.contains('cmap-compact') && event.detail === 0) circles[i].focus({ preventScroll: true });
      pin(i);
      reveal(i, Math.max(zoom, CITY_ZOOM));
      const box = map.getBoundingClientRect();
      if (box.top < 0 || box.bottom > window.innerHeight) map.scrollIntoView({ block: 'center', behavior: still() ? 'auto' : 'smooth' });
    });
  });
  function markList(i) {
    buttons.forEach((button) => {
      if (Number(button.dataset.city) === i) button.setAttribute('aria-current', 'true');
      else button.removeAttribute('aria-current');
    });
  }

  view = fit(bounds.x + bounds.w / 2, bounds.y + bounds.h / 2, 1);
  draw();
}
