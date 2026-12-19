// /about/visitors/ (layouts/shortcodes/ga_visitors.html): the switch between the two periods, the world map and the
// chart of visitors by day. The figures come from the page; the country shapes from countries.geojson. Each period's
// map and chart are drawn the first time it is shown, so the hidden one is never drawn at zero size.

// Google Analytics names that the shapes file spells differently.
const ALIASES = {
  'Bahamas': 'The Bahamas',
  'Bosnia & Herzegovina': 'Bosnia and Herzegovina',
  'Congo - Brazzaville': 'Republic of the Congo',
  'Congo - Kinshasa': 'Democratic Republic of the Congo',
  'Eswatini': 'Swaziland',
  'Guinea-Bissau': 'Guinea Bissau',
  'North Macedonia': 'Macedonia',
  'Palestine': 'West Bank',
  'Timor-Leste': 'East Timor',
  'Trinidad & Tobago': 'Trinidad and Tobago',
};
// The other way, so a country with no visitors is named as Google Analytics names it.
const NAMES = Object.fromEntries(Object.entries(ALIASES).map(([ga, shape]) => [shape, ga]));
// Equirectangular, cut to the inhabited latitudes.
const WIDTH = 1000;
const NORTH = 84;
const SOUTH = -58;
const HEIGHT = Math.round(((NORTH - SOUTH) / 360) * WIDTH);
const SVG = 'http://www.w3.org/2000/svg';
const number = new Intl.NumberFormat('en-GB');
const dayLong = (iso) => new Date(`${iso}T00:00:00Z`).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const dayShort = (iso) => new Date(`${iso}T00:00:00Z`).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', timeZone: 'UTC' });
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const monthShort = (iso) => MONTHS[Number(iso.slice(5, 7)) - 1];

const root = document.querySelector('.vis');
if (root) init(root);

function init(root) {
  let shapes;
  const loadShapes = () => {
    shapes = shapes || fetch(root.dataset.geo).then((response) => response.json()).then(toPaths);
    return shapes;
  };
  const drawn = new Set();
  const reveal = (period) => {
    if (!period || drawn.has(period)) return;
    drawn.add(period);
    const map = period.querySelector('.vis-map');
    if (map) loadShapes().then((paths) => drawMap(map, paths)).catch(() => map.closest('.vis-panel').remove());
    const chart = period.querySelector('.vis-chart-panel .vis-chart');
    if (chart) (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => drawChart(root, chart));
  };

  const tabs = [...root.querySelectorAll('[role=tab]')];
  const panelOf = (tab) => document.getElementById(tab.getAttribute('aria-controls'));
  const select = (tab, focus) => {
    tabs.forEach((other) => {
      const on = other === tab;
      other.setAttribute('aria-selected', String(on));
      other.tabIndex = on ? 0 : -1;
      panelOf(other).hidden = !on;
    });
    if (focus) tab.focus();
    reveal(panelOf(tab));
  };
  tabs.forEach((tab, index) => {
    const panel = panelOf(tab);
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', tab.id);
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
  if (tabs.length) select(linked || tabs[0]);
  else reveal(root.querySelector('.vis-period'));
}

// Each country as one path, keyed by its name in the shapes file.
function toPaths(geojson) {
  const x = (lon) => (((lon + 180) / 360) * WIDTH).toFixed(1);
  const y = (lat) => (((NORTH - lat) / 360) * WIDTH).toFixed(1);
  const ring = (points) => {
    // A ring that crosses the date line is drawn whole on the eastern side, so it never streaks across the map.
    const wraps = points.some((point, i) => i && Math.abs(point[0] - points[i - 1][0]) > 180);
    return `M${points.map(([lon, lat]) => `${x(wraps && lon < 0 ? lon + 360 : lon)} ${y(lat)}`).join('L')}Z`;
  };
  return geojson.features.map((feature) => {
    const { type, coordinates } = feature.geometry || {};
    const polygons = type === 'Polygon' ? [coordinates] : type === 'MultiPolygon' ? coordinates : [];
    return { name: feature.properties.name, d: polygons.flat().map(ring).join('') };
  }).filter((shape) => shape.d);
}

function drawMap(container, paths) {
  const bins = JSON.parse(container.dataset.bins);
  const counts = {};
  const places = JSON.parse(container.parentElement.querySelector('.vis-map-data').textContent);
  places.forEach((place) => { counts[ALIASES[place.country] || place.country] = place; });
  const step = (users) => bins.filter((low) => users >= low).length;

  const svg = document.createElementNS(SVG, 'svg');
  svg.setAttribute('viewBox', `0 0 ${WIDTH} ${HEIGHT}`);
  svg.setAttribute('aria-hidden', 'true');
  svg.setAttribute('focusable', 'false');
  paths.forEach((shape) => {
    const path = document.createElementNS(SVG, 'path');
    const place = counts[shape.name];
    path.setAttribute('d', shape.d);
    path.setAttribute('class', `vis-step-${place ? step(place.users) : 0}`);
    path.dataset.label = place
      ? `${place.country}: ${number.format(place.users)} ${place.users === 1 ? 'visitor' : 'visitors'}`
      : `${NAMES[shape.name] || shape.name}: no visitors reported`;
    svg.appendChild(path);
  });
  const tip = document.createElement('div');
  tip.className = 'vis-tip';
  tip.hidden = true;
  container.append(svg, tip);

  // Hover with a mouse, tap on a touch screen: the country's name and count sit by the pointer.
  const show = (event) => {
    const path = event.target.closest('path');
    if (!path) { tip.hidden = true; return; }
    if (path !== svg.lastChild) svg.appendChild(path); // its outline on top of its neighbours'
    const box = container.getBoundingClientRect();
    tip.textContent = path.dataset.label;
    tip.hidden = false;
    const left = Math.min(Math.max(event.clientX - box.left, tip.offsetWidth / 2 + 4), box.width - tip.offsetWidth / 2 - 4);
    tip.style.left = `${left}px`;
    tip.style.top = `${event.clientY - box.top}px`;
    tip.classList.toggle('vis-tip-below', event.clientY - box.top < tip.offsetHeight + 16);
  };
  svg.addEventListener('pointermove', show);
  svg.addEventListener('click', show);
  svg.addEventListener('pointerleave', (event) => { if (event.pointerType === 'mouse') tip.hidden = true; });
}

function drawChart(root, container) {
  if (!window.Chart) { container.closest('.vis-panel').remove(); return; }
  const { days, median } = JSON.parse(container.parentElement.querySelector('.vis-chart-data').textContent);
  const css = getComputedStyle(root);
  const token = (name) => css.getPropertyValue(name).trim();
  const labels = days.map((day) => day.date);
  const values = days.map((day) => day.users);
  const peak = values.indexOf(Math.max(...values));
  const long = days.length > 62;
  const Chart = window.Chart;
  Chart.defaults.font.family = token('--text');
  Chart.defaults.font.size = 15;
  Chart.defaults.color = token('--soft');

  new Chart(container.querySelector('canvas'), {
    type: 'line',
    data: {
      labels,
      datasets: [
        {
          label: 'Visitors',
          data: values,
          borderColor: token('--link'),
          backgroundColor: token('--res-bg'),
          borderWidth: 2,
          fill: 'origin',
          tension: long ? 0 : 0.25,
          pointRadius: values.map((_, i) => (i === peak ? 5 : 0)),
          pointHoverRadius: values.map((_, i) => (i === peak ? 6 : 4)),
          pointBackgroundColor: values.map((_, i) => (i === peak ? token('--hot') : token('--link'))),
          pointBorderColor: '#fff',
          pointBorderWidth: 2,
        },
        {
          label: 'Median',
          data: values.map(() => median),
          borderColor: token('--soft'),
          borderWidth: 1.5,
          borderDash: [5, 5],
          pointRadius: 0,
          pointHoverRadius: 0,
          fill: false,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      animation: false,
      interaction: { mode: 'index', intersect: false },
      plugins: {
        legend: { display: false },
        tooltip: {
          filter: (item) => item.datasetIndex === 0,
          backgroundColor: token('--ink'),
          titleFont: { weight: '600' },
          padding: 10,
          displayColors: false,
          callbacks: {
            title: (items) => dayLong(labels[items[0].dataIndex]),
            label: (item) => `${number.format(item.raw)} ${item.raw === 1 ? 'visitor' : 'visitors'}`,
          },
        },
      },
      scales: {
        x: {
          grid: { display: false },
          border: { color: token('--line') },
          ticks: { autoSkip: false, maxRotation: 0, callback: (value) => (long ? monthShort(labels[value]) : dayShort(labels[value])) },
          // A week apart over 30 days; over a year, the first of every second month (every third on a narrow chart).
          afterBuildTicks: (axis) => {
            const every = axis.width < 420 ? 3 : 2;
            let months = 0;
            axis.ticks = labels.map((date, i) => i).filter((i) => {
              if (!long) return i % 7 === 3;
              if (!labels[i].endsWith('-01')) return false;
              months += 1;
              return (months - 1) % every === 0;
            }).map((value) => ({ value }));
          },
        },
        y: {
          beginAtZero: true,
          grid: { color: '#e3e7ea' },
          border: { display: false },
          ticks: { maxTicksLimit: 5, callback: (value) => number.format(value) },
        },
      },
    },
  });
}
