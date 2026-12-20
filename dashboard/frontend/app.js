// The Python backend calculates every result. This file asks for them, draws them and moves the dots.
const get = id => document.getElementById(id);
const perspectives = ['Background', 'Access', 'Habits'];
const pens = ['var(--pen1)', 'var(--pen2)', 'var(--pen3)', 'var(--pen4)'];
const filters = {school: '', Background: '', Access: '', Habits: ''};
let students = [], page = null, arrange = 'grade', colour = 'Background', moment = 'start', measure = 'below_10';

// The code of a profile, such as B3, is the start of its name. Its number also chooses its colour.
const code = profile => profile.slice(0, 2);
const pen = profile => pens[profile[1] - 1];

// Send a request to backend.py. Show a message if it fails and ignore answers that arrive too late.
const latest = {};
async function ask(address, options) {
  const path = address.split('?')[0], number = latest[path] = (latest[path] || 0) + 1;
  try {
    const response = await fetch(address, options), result = await response.json();
    if (number !== latest[path]) return null;
    if (!response.ok) throw new Error(result.error);
    get('problem').hidden = true;
    return result;
  } catch (error) {
    get('problem').textContent = error instanceof TypeError ? 'The backend is not running. Start backend.py and reload this page.' : error.message;
    get('problem').hidden = false;
    return null;
  }
}

// Count from the number on the page to the new one.
const shown = {};
function count(id, value, decimals, unit = '') {
  const start = shown[id] ?? 0, began = performance.now();
  shown[id] = value;
  if (value === undefined) { get(id).textContent = '–'; return; }
  const write = now => {
    const part = Math.min((now - began) / 400, 1), eased = 1 - (1 - part) ** 3;
    if (shown[id] !== value) return;
    get(id).textContent = (start + (value - start) * eased).toFixed(decimals) + unit;
    if (part < 1) requestAnimationFrame(write);
  };
  requestAnimationFrame(write);
}

// Connect a group of buttons where one is always selected.
function choose(id, change) {
  get(id).querySelectorAll('button').forEach(button => button.onclick = () => {
    press(id, button.dataset.value); change(button.dataset.value);
  });
}
const press = (id, value) => get(id).querySelectorAll('button').forEach(b => {
  b.classList.toggle('active', b.dataset.value === value);
  b.setAttribute('aria-pressed', b.dataset.value === value);
});

function supportHtml(o) {
  return `<div class="offer"><h3><span class="pen" style="background:${pen(o.profile)}"></span>${o.profile}</h3>
    <dl><div><dt>In this group</dt><dd>${o.stands_out}</dd></div><div><dt>Possible support</dt><dd>${o.support}</dd></div>
    <div><dt>Check first</dt><dd>${o.check}</dd></div></dl>
    ${o.also_close_to ? `<p class="alert alert-light-primary">Also close to ${o.also_close_to}, so read both</p>` : ''}</div>`;
}

// ---------- The dots ----------
// Place dot number i of a group on a spiral, like the seeds of a sunflower.
const spiral = (i, gap) => [gap * Math.sqrt(i + 0.5) * Math.cos(i * 2.39996), gap * Math.sqrt(i + 0.5) * Math.sin(i * 2.39996)];

function drawDots() {
  if (!page || !students.length) return;
  const width = get('stage').clientWidth, height = get('stage').clientHeight, chosen = new Set(page.ids);
  if (!width) return;

  // Selected students come first in their group. Then equal colours stay together and lower grades come first.
  const byProfile = arrange === 'profile', byChange = arrange.endsWith('change'), places = {};
  const ordered = [...students].sort((a, b) => chosen.has(b.id) - chosen.has(a.id) ||
    (byProfile ? a.G3 - b.G3 : b[colour].localeCompare(a[colour])) || a.id - b.id);

  // Columns are profiles, final grades, or grade changes. The average of G1 and G2 also gives half points.
  // Changes of 6 or more share the last column on each side.
  const step = arrange === 'g3_change' ? 0.5 : 1;
  const names = byProfile ? page.bars[colour].map(b => b.profile)
    : byChange ? Array.from({length: 12 / step + 1}, (_, i) => -6 + i * step) : [...Array(21).keys()];
  const group = s => byProfile ? s[colour] : byChange ? Math.max(-6, Math.min(6, s[arrange])) : s.G3;
  const groups = names.map(name => ordered.filter(s => group(s) === name));
  const column = width / names.length, largest = Math.max(...groups.map(g => g.length));
  let size;

  if (!byProfile) {
    // Find the largest dots that let the tallest column fit.
    size = 12;
    const perRow = () => Math.max(1, Math.floor((column - Math.min(6, column / 5)) / size));
    while (Math.ceil(largest / perRow()) * size > height - 72) size -= 0.25;
    groups.forEach((group, g) => group.forEach((s, i) => {
      const inRow = perRow();
      places[s.id] = [column * (g + 0.5) + (i % inRow - (inRow - 1) / 2) * size, height - 28 - (Math.floor(i / inRow) + 0.5) * size];
    }));
  } else {
    // Use the same spacing in every group, so a larger circle means more students.
    const gap = Math.min((height - 84) / 2, column / 2 - 8) / Math.sqrt(largest);
    size = gap * 1.7;
    groups.forEach((group, g) => group.forEach((s, i) => {
      const [x, y] = spiral(i, gap);
      places[s.id] = [column * (g + 0.5) + x, (height - 60) / 2 + y];
    }));
  }

  // Move the existing circles instead of drawing new ones, so each student can be followed.
  students.forEach((s, i) => {
    const dot = get('dots').children[i], [x, y] = places[s.id], on = chosen.has(s.id);
    dot.style.transform = `translate(${x}px, ${y}px) scale(${size * 0.41})`;
    dot.style.transitionDelay = `${(x / width) * 160}ms`;
    dot.style.fill = on ? pen(s[colour]) : 'var(--off)';
    dot.classList.toggle('low', byProfile && on && s.G3 < 10);
  });

  // Write the axis or the group names under the dots.
  const inGroup = test => students.filter(s => chosen.has(s.id) && test(s[arrange])).length;
  const label = name => !byChange ? name : name % 1 ? '' : name === -6 ? '≤ −6' : name === 6 ? '≥ +6' : signed(name);
  const changes = byChange ? [[0.22, inGroup(x => x < 0), 'went down'], [0.5, inGroup(x => x === 0), 'same'], [0.78, inGroup(x => x > 0), 'went up']] : [];
  get('labels').innerHTML = (byProfile ? '' : '<div class="base"></div>') +
    changes.map(([place, number, text]) => `<div class="change" style="left:${width * place}px"><b>${number}</b>${text}</div>`).join('') +
    (arrange === 'grade' ? `<div class="ten" style="left:${column * 10}px"><span>Below 10</span><span>10 or above</span></div>` : '') +
    names.map((name, g) => `<div style="left:${column * (g + 0.5)}px;${byProfile ? `width:${column - 12}px` : 'white-space:nowrap'}">` +
      (!byProfile ? label(name) : `<b>${width < 600 ? code(name) : name}</b>${groups[g].filter(s => chosen.has(s.id)).length} students`) + '</div>').join('');
  const title = {grade: 'final grade', profile: colour + ' profile', g2_change: 'change from G1 to G2', g3_change: 'change from the average of G1 and G2 to G3'}[arrange];
  get('chartTitle').textContent = `Students by ${title}`;
  get('axisTitle').textContent = byProfile ? '' : byChange ? 'Change in grade points' : 'Final grade (G3)';
  get('caption').textContent = byChange ? `Each dot is one student, placed by ${arrange === 'g2_change' ? 'G2 minus G1' : 'G3 minus the average of G1 and G2'}. Changes of 6 or more are together at each end. Students outside the filters are grey.`
    : !byProfile ? 'Each dot is one student, placed above their final grade (G3). Students outside the filters are grey.'
    : 'Each dot is one student. A ring marks a final grade below 10. The position inside a group has no other meaning.';
  get('dots').setAttribute('aria-label', `${page.selected.students} selected students, one dot each, arranged by ${title}`);
}

// Show who a dot is when the pointer is on it.
get('dots').onpointermove = event => {
  const s = students[event.target.dataset?.i];
  get('tip').hidden = !s;
  if (!s) return;
  get('tip').innerHTML = `Student ${s.id}, ${s.school}<div>G1 ${s.G1}, G2 ${s.G2}, G3 ${s.G3}</div>` +
    (arrange.endsWith('change') ? `<div>Change ${signed(s[arrange])}</div>` : '') + perspectives.map(p => `<div>${s[p]}</div>`).join('');
  get('tip').style.left = Math.min(event.clientX + 16, innerWidth - 336) + 'px';
  get('tip').style.top = event.clientY + 16 + 'px';
};
get('dots').onpointerleave = () => get('tip').hidden = true;
get('dots').onclick = event => { const s = students[event.target.dataset?.i]; if (s) openStudent(s.id); };

// ---------- Profiles page ----------
async function showProfiles() {
  const result = await ask('/api/profiles?' + new URLSearchParams(filters));
  if (!result) return;
  page = result;
  const {selected, all} = page;
  count('n_below_10', selected.below_10, 1, '%');
  count('n_students', selected.students, 0);
  count('n_mean_g3', selected.mean_g3, 2);
  count('n_mean_absences', selected.mean_absences, 2);
  count('n_median_study', selected.median_study, 0, ' min');
  // Compare with everyone only when a filter is on.
  const compare = (id, text) => get(id).textContent = selected.students === all.students ? 'All students' : text + ' for all';
  compare('all_below_10', `${all.below_10.toFixed(1)}%`);
  compare('all_mean_g3', all.mean_g3.toFixed(2));
  compare('all_mean_absences', all.mean_absences.toFixed(2));
  compare('all_median_study', `${all.median_study.toFixed(0)} min`);
  get('context').textContent = [filters.school || 'Both schools', ...perspectives.map(p => filters[p])].filter(Boolean).join(' · ');
  get('small').hidden = selected.students >= 20;

  // Build the filter buttons once, then only update them.
  if (!get('bars').children.length) {
    get('bars').innerHTML = perspectives.map(p => `<div class="group"><h3><button class="group-title" data-group="${p}" aria-expanded="${p === colour}" aria-controls="group_${p}"><span>${p}</span><span class="chosen"></span><i class="bi bi-chevron-down arrow"></i></button></h3>
      <div class="group-bars" id="group_${p}" ${p === colour ? '' : 'hidden'}>` + page.bars[p].map(b =>
      `<button class="bar" data-perspective="${p}" data-profile="${b.profile}"><span>${b.profile}</span><span></span><div class="track"><div></div></div></button>`).join('') + '</div></div>').join('');
    // Each perspective opens and closes on its own, so several can be open together.
    document.querySelectorAll('.group-title').forEach(title => title.onclick = () => openGroup(title.dataset.group, title.getAttribute('aria-expanded') === 'false'));
    document.querySelectorAll('.bar').forEach(bar => bar.onclick = () => {
      const {perspective, profile} = bar.dataset;
      filters[perspective] = filters[perspective] === profile ? '' : profile;
      colour = perspective; press('colour', colour);
      showProfiles();
    });
  }
  get('offers').innerHTML = page.support.map(supportHtml).join('') ||
    '<p class="mb-0">Select a profile under Filters to see what stands out and what could be offered</p>';
  drawFilters(); drawDots(); drawMap();
}

// ---------- Heat map of all perspectives combined ----------
// One block per Background cluster. Rows are Access and columns are Habits.
function drawMap() {
  const {cells, totals, all, largest} = page.combined, names = p => page.bars[p].map(b => b.profile);
  const school = filters.school || 'Both schools', low = measure === 'below_10';
  const change = value => value === null ? '–' : value ? signed(value.toFixed(2)) : '0.00';
  const outside = (...profiles) => perspectives.some((p, i) => filters[p] && filters[p] !== profiles[i]);

  // Each measure has its own text and colour. A change has its strongest colour from 1 grade point up or down.
  const draw = c => low ? {main: c.below_10, note: `of ${c.students}`, share: Math.round(100 * c.below_10 / largest), hue: '--action'}
    : {main: change(c[measure]), note: `n = ${c.students}`, share: Math.round(100 * Math.min(Math.abs(c[measure]), 1)), hue: c[measure] < 0 ? '--pen3' : '--action'};
  const total = name => low ? `${totals[name].below_10} of ${totals[name].students}` : change(totals[name][measure]);
  get('mapScale').hidden = low;
  get('combinedMap').className = low ? '' : 'change-map';
  get('mapText').textContent = low
    ? `${school}: ${all.below_10} of ${all.students} students finished below 10. Each cell shows how many of them belong to that combination of clusters, then the size of the combination. A stronger blue means more students below 10.`
    : `${school}: the mean change from ${measure === 'g2_change' ? 'G1 to G2' : 'the average of G1 and G2 to G3'} is ${change(all[measure])} grade points. Each cell shows the mean change of that combination of clusters, then its number of students (n). Combinations with few students can have large changes.`;

  get('combinedMap').innerHTML = '<div class="low-map">' + names('Background').map((background, block) => {
    // The numbers give each cell its row, its column inside the block and the place of the block.
    const at = (row, column) => `--row:${row};--column:${column};--block:${block}`;
    const heads = names('Habits').map((habit, h) => `<span class="low-top" style="${at(2, h + 2)}" title="${habit}">${code(habit)}</span>`).join('');
    const rows = names('Access').map((access, a) => `<span class="low-side" style="${at(a + 3, 1)}" title="${access}">${code(access)}</span>` +
      names('Habits').map((habit, h) => {
        const cell = cells.find(c => c.Background === background && c.Access === access && c.Habits === habit);
        const {main, note, share, hue} = cell ? draw(cell) : {share: 0, hue: '--action'};
        return `<div class="low-cell ${share > 85 ? 'full' : ''} ${cell ? '' : 'empty'} ${outside(background, access, habit) ? 'out' : ''}" style="${at(a + 3, h + 2)};--part:${share}%;--hue:var(${hue})" data-names="${[background, access, habit].join('|')}">` +
          (cell ? `<b>${main}</b><small>${note}</small>` : '<small>no students</small>') + '</div>';
      }).join('')).join('');
    return `<div class="low-block"><h3 class="low-head" style="${at(1, 1)}"><span class="pen" style="background:${pen(background)}"></span><span>${background}<small>${total(background)} ${low ? 'below 10' : `for ${totals[background].students} students`}</small></span></h3>${heads}${rows}</div>`;
  }).join('') + '</div>' +
    // Explain the codes of the rows and columns with the total of each cluster.
    '<div class="low-names">' + [['Access', 'rows'], ['Habits', 'columns']].map(([p, place]) => `<div><h3>${p} (${place})</h3>` +
      names(p).map(name => `<div><span>${name}</span><b>${total(name)}</b></div>`).join('') + '</div>').join('') + '</div>';
}

// Show the three cluster names of a cell when the pointer is on it.
get('combinedMap').onpointermove = event => {
  const cell = event.target.closest('.low-cell');
  get('tip').hidden = !cell;
  if (!cell) return;
  get('tip').innerHTML = cell.dataset.names.split('|').map(name => `<div>${name}</div>`).join('');
  get('tip').style.left = Math.min(event.clientX + 16, innerWidth - 336) + 'px';
  get('tip').style.top = Math.min(event.clientY + 16, innerHeight - 110) + 'px';
};
get('combinedMap').onpointerleave = () => get('tip').hidden = true;

function openGroup(perspective, open) {
  get('group_' + perspective).hidden = !open;
  document.querySelector(`[data-group=${perspective}]`).setAttribute('aria-expanded', open);
}

function drawFilters() {
  // Show the selected profile in the title, so it is visible when the list is closed.
  document.querySelectorAll('.group-title').forEach(title => title.children[1].textContent = filters[title.dataset.group] && code(filters[title.dataset.group]));
  document.querySelectorAll('.bar').forEach(bar => {
    const {perspective, profile} = bar.dataset, b = page.bars[perspective].find(x => x.profile === profile), fillBar = bar.querySelector('.track div');
    bar.classList.toggle('on', filters[perspective] === profile);
    bar.setAttribute('aria-pressed', filters[perspective] === profile);
    bar.title = `${b.share.toFixed(1)}% of the students`;
    bar.children[1].textContent = b.students;
    fillBar.style.transform = `scaleX(${b.share / 100})`;
    fillBar.style.backgroundColor = perspective === colour ? pen(profile) : '';
  });
}

// ---------- Early contact page ----------
async function showContact() {
  const meetings = get('places').value;
  const result = await ask('/api/contact?' + new URLSearchParams({moment, school: get('contactSchool').value, meetings}));
  if (!result) return;
  const rows = result.students, withG1 = moment === 'g1';
  get('slider').max = result.total;
  get('slider').value = meetings;
  get('rule').textContent = result.rule;
  get('contactTitle').textContent = `${rows.length} of ${result.total} students can be met`;

  // One dot per student in order of contact. Those with a meeting take the colour of their Background.
  const queue = get('queue');
  while (queue.children.length < result.total) queue.append(document.createElement('i'));
  while (queue.children.length > result.total) queue.lastChild.remove();
  [...queue.children].forEach((dot, i) => dot.style.backgroundColor = rows[i] ? pen(rows[i].Background) : '');
  const used = p => [...new Set(rows.map(s => s[p]))].sort();
  get('queueLegend').innerHTML = used('Background').map(name => `<span><i class="pen" style="background:${pen(name)}"></i>${name}</span>`).join('') +
    (rows.length < result.total ? '<span><i class="pen" style="background:var(--off)"></i>No meeting yet</span>' : '');

  // The table repeats the order with G1 on a scale from 0 to 20 and a line at 10.
  const g1 = grade => `<td><div class="g1"><b>${grade}</b><div class="scale"><i style="left:${5 * grade}%"></i></div></div></td>`;
  get('list').innerHTML = `<thead><tr><th>Student</th><th>School</th><th class="number">Prior failures</th>${withG1 ? '<th>G1 (0 to 20)</th>' : ''}<th>Profiles and possible support</th></tr></thead><tbody>` +
    rows.map(s => `<tr><td><button class="student-link" data-student="${s.id}" aria-label="Open student ${s.id}">${s.id}</button></td><td>${s.school}</td><td class="number">${s.failures}</td>${withG1 ? g1(s.G1) : ''}<td>` +
      perspectives.map((p, i) => `<div class="offer-line" title="${s[p]}"><span class="pen" style="background:${i ? 'none' : pen(s[p])}"></span><span class="code">${code(s[p])}</span>${s.support[i]}</div>`).join('') +
      '</td></tr>').join('') + '</tbody>';
  get('codes').innerHTML = perspectives.map(p => `<div><h3>${p}</h3>${used(p).map(name => `<div>${name}</div>`).join('')}</div>`).join('');
}

// ---------- New student page ----------
async function showForm() {
  const fields = await ask('/api/form');
  if (!fields) return;
  // Short answers become buttons, long answers a list and numbers a box.
  const question = f => {
    if (!f.options) return `<label class="field">${f.label}<input class="form-control" name="${f.name}" type="number" required min="${f.min}" max="${f.max}" value="${f.value}"></label>`;
    if (f.options.some(([, text]) => text.length > 8)) return `<label class="field">${f.label}<select class="form-select" name="${f.name}">${f.options.map(([value, text]) =>
      `<option value="${value}" ${value === f.value ? 'selected' : ''}>${text}</option>`).join('')}</select></label>`;
    return `<div class="field" role="radiogroup" aria-label="${f.label}">${f.label}<div class="btn-group">${f.options.map(([value, text]) =>
      `<input class="btn-check" type="radio" name="${f.name}" id="${f.name}_${value}" value="${value}" ${value === f.value ? 'checked' : ''}><label class="btn btn-outline-primary" for="${f.name}_${value}">${text}</label>`).join('')}</div></div>`;
  };

  // Start a new group of questions at the first input of each perspective.
  const starts = {age: 'Background', famsize: 'Access', freetime: 'Habits'}, groups = [];
  fields.forEach(f => { if (starts[f.name]) groups.push([starts[f.name], []]); groups.at(-1)[1].push(f); });
  get('fields').innerHTML = groups.map(([title, list]) =>
    `<div class="card" role="group" aria-label="${title}"><div class="card-header"><h4>${title}</h4></div><div class="card-body fields">${list.map(question).join('')}</div></div>`).join('');
  get('result').innerHTML = perspectives.map(p => `<div class="card placed" id="placed_${p}"><div class="card-body"><div class="perspective">${p}</div>${groupsSvg(p)}<div class="text"></div></div></div>`).join('');
  sendForm();
}

// Draw the students of every group of a perspective. The chosen student is the ring.
const centres = {};
function groupsSvg(p) {
  const names = [...new Set(students.map(s => s[p]))].sort(), step = 360 / names.length;
  return `<svg class="groups" viewBox="0 0 360 88" preserveAspectRatio="xMinYMid" aria-hidden="true">` + names.map((name, g) => {
    centres[name] = step * (g + 0.5);
    return `<g data-profile="${name}">` + students.filter(s => s[p] === name).map((s, i) => {
      const [x, y] = spiral(i, 2.3);
      return `<circle cx="${(centres[name] + x).toFixed(1)}" cy="${(44 + y).toFixed(1)}" r="1.7"/>`;
    }).join('') + '</g>';
  }).join('') + '<circle class="you" r="6" cy="44"/></svg>';
}

// Colour the group of the student and move the ring to it.
function markGroup(card, profile) {
  card.querySelectorAll('g').forEach(g => g.style.fill = g.dataset.profile === profile ? pen(profile) : '');
  card.querySelector('.you').style.transform = `translateX(${centres[profile]}px)`;
}

async function sendForm() {
  if (!get('form').checkValidity()) return;
  const result = await ask('/api/place', {method: 'POST', body: JSON.stringify(Object.fromEntries(new FormData(get('form'))))});
  if (!result) return;
  result.forEach(r => {
    const card = get('placed_' + r.perspective), html = supportHtml(r);
    markGroup(card, r.profile);
    // Replace the text only when the profile changes.
    if (card.dataset.text !== html) { card.dataset.text = html; card.querySelector('.text').innerHTML = html; }
  });
}

// Write a change with its sign.
const signed = value => value > 0 ? '+' + value : String(value).replace('-', '−');

// ---------- Grade progression page ----------
// Draw one row per cluster: the two means, a bar for the change and the shares.
// The bar scale goes from -0.2 to 0.8 grade points and is the same for every cluster.
const changePlace = change => 100 * (change + 0.2);
function progressionRow(r, colour, later) {
  const zero = changePlace(0), end = changePlace(r.change);
  const share = kind => `<div class="${kind}" style="flex-basis:${r[kind]}%" title="${{down: 'Went down', same: 'Same grade', up: 'Went up'}[kind]}: ${r[kind].toFixed(1)}%">${Math.round(r[kind])}%</div>`;
  return `<div class="move" role="row"><div role="cell" class="move-name"><span class="pen" style="background:${colour}"></span><div><b>${r.name}</b><small>${r.students} students</small></div></div>
    <div role="cell" class="move-grades"><span>Mean grade </span>${r.before.toFixed(2)} → ${r.after.toFixed(2)}</div>
    <div role="cell" class="move-scale" aria-label="From ${r.before.toFixed(2)} to ${r.after.toFixed(2)}">
      <i class="change-bar" style="left:${Math.min(zero, end)}%;width:${Math.abs(end - zero)}%;background:${colour}"></i>
      <b class="move-change" style="left:${Math.max(zero, end)}%">${r.change ? signed(r.change.toFixed(2)) : '0.00'}</b></div>
    <div role="cell" class="shares">${['down', 'same', 'up'].map(share).join('')}</div>
    <div role="cell" class="move-zeros"><span>${later} of 0: </span>${r.zeros}</div></div>`;
}

async function showProgression(step) {
  const r = await ask('/api/progression?' + new URLSearchParams({step}));
  if (!r) return;
  const ticks = [0, 0.2, 0.4, 0.6].map(change => `<i style="left:${changePlace(change)}%">${change ? '+' + change : 0}</i>`).join('');
  const later = step === 'g2' ? 'G2' : 'G3';
  get('progressionCards').innerHTML = perspectives.map(p => `<div class="card"><div class="card-header"><h4>${p}</h4></div><div class="card-body" role="table" aria-label="Grade progression by ${p} cluster">
    <div class="move move-head" role="row"><div role="columnheader">Cluster</div><div role="columnheader">Mean grade</div><div role="columnheader" class="move-ticks">Mean change in grade points<div class="ticks">${ticks}</div></div><div role="columnheader">Share of students</div><div role="columnheader" class="move-zeros">${later} of 0</div></div>` +
    r.perspectives[p].map(row => progressionRow(row, pen(row.name), later)).join('') + progressionRow(r.all, 'var(--edge)', later) + '</div></div>').join('');
}

// ---------- Student details page ----------
// One line per feature: the student's value, then the comparison with all students.
const factHtml = f => `<div class="fact"><span>${f.label}</span><b>${f.value}</b>` +
  (f.position === undefined ? '' : `<div class="scale" style="--mean:${f.mean_position}%"><i style="left:${f.position}%"></i></div>`) +
  `<small>${f.compare}${f.used ? `. Counted as ${f.used} in the clusters` : ''}</small></div>`;

// Draw the three grades of the student with the mean of all students and the line at 10.
function gradeChart(r) {
  const x = i => 60 + i * 180, y = grade => 190 - grade * 8.5;
  const line = grades => grades.map((grade, i) => `${x(i)},${y(grade)}`).join(' ');
  return `<svg class="grade-chart" viewBox="0 0 480 240" role="img" aria-label="G1 ${r.grades[0]}, G2 ${r.grades[1]}, G3 ${r.grades[2]}">` +
    [0, 10, 20].map(grade => `<line class="${grade === 10 ? 'ten' : ''}" x1="28" x2="456" y1="${y(grade)}" y2="${y(grade)}"/><text x="20" y="${y(grade) + 4}" text-anchor="end">${grade}</text>`).join('') +
    `<polyline class="mean" points="${line(r.mean_grades)}"/><polyline class="own" points="${line(r.grades)}"/>` +
    r.grades.map((grade, i) => `<circle cx="${x(i)}" cy="${y(grade)}" r="6"/><text class="own" x="${x(i)}" y="${y(grade) - 13}" text-anchor="middle">${grade}</text>
      <text class="name" x="${x(i)}" y="214" text-anchor="middle">G${i + 1}</text><text x="${x(i)}" y="232" text-anchor="middle">mean ${r.mean_grades[i].toFixed(2)}</text>`).join('') + '</svg>' +
    `<p class="legend"><span><i class="pen" style="background:var(--action)"></i>This student</span><span><i class="pen" style="background:var(--edge)"></i>Mean of all students</span></p>
    <dl class="changes"><div><dt>G1 to G2</dt><dd>${signed(r.g2_change)}</dd></div><div><dt>Average of G1 and G2 to G3</dt><dd>${signed(r.g3_change)}</dd></div></dl>`;
}

async function showStudent(id) {
  const r = await ask('/api/student?' + new URLSearchParams({id}));
  if (!r) return;
  get('studentId').value = r.id;
  get('studentId').max = students.length - 1;
  get('previous').disabled = r.id === 0;
  get('next').disabled = r.id === students.length - 1;
  get('detailsTitle').textContent = `Student ${r.id}`;
  get('detailsText').textContent = [r.school, ...r.profiles.map(p => p.profile)].join(' · ');
  get('gradeChart').innerHTML = gradeChart(r);
  get('facts_Other').innerHTML = r.features.Other.map(factHtml).join('');

  // One column per perspective: the profile first, then the features that were used for it.
  if (!get('studentProfiles').children.length) {
    get('studentProfiles').innerHTML = perspectives.map(p => `<div class="col-12 col-lg-4"><div class="card placed" id="own_${p}"><div class="card-header"><h4>${p}</h4></div>
      <div class="card-body">${groupsSvg(p)}<div class="text"></div><h3 class="facts-title">Features used for this cluster</h3><div class="facts"></div></div></div></div>`).join('');
  }
  r.profiles.forEach(p => {
    const card = get('own_' + p.perspective);
    markGroup(card, p.profile);
    card.querySelector('.text').innerHTML = supportHtml(p);
    card.querySelector('.facts').innerHTML = r.features[p.perspective].map(factHtml).join('');
  });
}

// Open the page of one student from a dot or from the contact list.
function openStudent(id) {
  get('tip').hidden = true;
  openPage('details');
  showSubMenus(true);
  showStudent(id);
  scrollTo(0, 0);
}

// ---------- Overview page ----------
// Every slide has a title and short text. The figure is bars, a table, scatterplots, heat maps, an image or text columns.
let slides = [], slideAt = 0;
const barsHtml = panel => `<div class="panel"><h3>${panel.title}</h3>` + panel.bars.map(b => `<div class="slide-bar"><span>${b.label}${b.note ? `<small>${b.note}</small>` : ''}</span>
  <div><i class="${b.strong ? 'strong' : ''}" style="width:${80 * b.value / panel.max}%"></i><b>${b.text}</b></div></div>`).join('') + '</div>';
const tableHtml = t => `<div class="slide-scroll"><table class="slide-table ${t.plain ? 'plain' : ''} ${t.compact ? 'compact' : ''} ${t.dense ? 'dense' : ''} ${t.pairs ? 'pairs' : ''}"><thead><tr>${t.head.map(h => `<th>${h}</th>`).join('')}</tr></thead><tbody>` +
  t.rows.map(row => `<tr>${row.map(cell => `<td>${cell}</td>`).join('')}</tr>`).join('') + '</tbody></table></div>';
const columnsHtml = columns => columns.map(c => `<div class="panel"><h3>${c.title}</h3><ul>${c.items.map(item => `<li>${item}</li>`).join('')}</ul></div>`).join('');

// The dashed line marks the same grade in both periods.
function scatterHtml(plot) {
  const x = grade => 44 + grade * 18, y = grade => 384 - grade * 18;
  return `<div class="panel"><h3>${plot.y} against ${plot.x}</h3><svg class="scatter" viewBox="0 0 420 430" role="img" aria-label="${plot.y} against ${plot.x} for every student">` +
    [0, 5, 10, 15, 20].map(grade => `<line x1="${x(0)}" x2="${x(20)}" y1="${y(grade)}" y2="${y(grade)}"/><text x="32" y="${y(grade) + 5}" text-anchor="end">${grade}</text><text x="${x(grade)}" y="408" text-anchor="middle">${grade}</text>`).join('') +
    `<line class="same" x1="${x(0)}" y1="${y(0)}" x2="${x(20)}" y2="${y(20)}"/>` +
    plot.points.map(([a, b, zero]) => `<circle class="${zero ? 'zero' : ''}" cx="${x(a)}" cy="${y(b)}" r="3.5"/>`).join('') +
    `<text class="axis" x="${x(10)}" y="427" text-anchor="middle">${plot.x}</text></svg></div>`;
}

// Small heat maps with one row per Access group and one column per Habits group.
const mapsHtml = maps => maps.list.map(map => `<div class="panel ${map.change ? 'change-map' : ''}"><h3>${map.title}</h3><div class="low-map slide-map"><span></span>` +
  maps.columns.map(column => `<span class="low-top">${column}</span>`).join('') + maps.rows.map(row => `<span class="low-side">${row}</span>` + maps.columns.map(column => {
    const cell = map.cells.find(c => c.row === row && c.column === column);
    return cell ? `<div class="low-cell ${cell.part > 85 ? 'full' : ''} ${cell.most ? 'most' : ''}" style="--part:${cell.part}%;--hue:var(${cell.down ? '--pen3' : '--action'})"><b>${cell.main}</b><small>${cell.note}</small></div>`
      : '<div class="low-cell empty"><small>none</small></div>';
  }).join('')).join('') + '</div></div>').join('');

// Title cards follow the green slides of NOVA IMS. The pixel pattern is on the right of the cover and the last slide, and on the left of a section.
const PIXELS = {
  cover: ['793 0 663 819', 'xMaxYMid', 'M1049 0h205v100h-205zM1356 0h100v100h-100zM947 100h102v103h-102zM1151 152h305v102h-305zM844 203h103v205h-103zM1049 254h102v103h-102zM947 357h102v205h-102zM793 408h51v103h-51zM844 511h103v205h-103zM1049 562h102v103h-102zM1151 665h305v102h-305zM947 716h102v103h-102z'],
  thanks: ['733 0 723 819', 'xMaxYMin', 'M733 0h33v32h-33zM766 32h66v131h-66zM832 0h66v65h-66zM898 65h65v65h-65zM963 130h197v66h-197zM1160 65h66v65h-66zM1226 0h65v65h-65zM1291 32h66v131h-66zM1357 0h32v32h-32zM832 163h66v66h-66zM1226 163h65v66h-65zM898 229h131v65h-131zM1094 229h132v65h-132zM1029 294h65v33h-65z'],
  section: ['0 -84 334 819', 'xMinYMid', document.querySelector('.pixels path').getAttribute('d')]
};
function cardHtml(s) {
  const [box, side, path] = PIXELS[s.card], logo = '<img class="card-logo" src="nova/logo-white.png" alt="NOVA IMS Information Management School">';
  return `<svg class="card-pixels" viewBox="${box}" preserveAspectRatio="${side}" aria-hidden="true"><path d="${path}"/></svg>${logo}<div class="card-title">` +
    (s.number ? `<b>${s.number}</b>` : '') + `<h2>${s.title}</h2><p>${s.subtitle}</p></div>` + (s.students ? `<ul>${s.students.map(student => `<li>${student}</li>`).join('')}</ul>` : '');
}

function showSlide(number) {
  slideAt = Math.max(0, Math.min(number, slides.length - 1));
  const s = slides[slideAt];
  get('deck').classList.toggle('title-card', Boolean(s.card));
  get('deck').classList.toggle('white-card', s.card === 'thanks');
  const figure = s.card ? '' : s.panels ? s.panels.map(barsHtml).join('') : s.table ? tableHtml(s.table) : s.scatter ? s.scatter.map(scatterHtml).join('') : s.maps ? mapsHtml(s.maps) : s.image ? `<img class="slide-image" src="${s.image.file}" alt="${s.image.text}">` : columnsHtml(s.columns);
  get('slide').innerHTML = s.card ? cardHtml(s) : `<div class="slide-text"><h2>${s.title}</h2>${s.text.map(t => `<p>${t}</p>`).join('')}</div><div class="figure ${s.table ? 'has-table' : ''}">${figure}</div>`;
  get('slide').className = s.card || (s.table ? 'wide' : s.columns ? 'wide text-only' : s.maps || s.panels?.length === 3 ? 'wide three' : s.image ? 'map' : '');
  get('slideSource').textContent = s.card ? 'NOVA IMS | Data Mining I' : `${s.part} · ${s.source}`;
  get('slideNumber').textContent = `${slideAt + 1} of ${slides.length}`;
  get('slideBack').disabled = slideAt === 0;
  get('slideNext').disabled = slideAt === slides.length - 1;
  press('part', s.part);
}

// Load the slides once. The part buttons open the title card of each part. The cover and the last slide have no button.
async function loadSlides() {
  const parts = await ask('/api/slides');
  if (!parts) return;
  slides = Object.entries(parts).flatMap(([part, list]) => list.map(s => ({...s, part})));
  get('part').innerHTML = Object.keys(parts).filter(part => !['Cover', 'End'].includes(part)).map(part => `<button class="btn btn-outline-primary" data-value="${part}">${part}</button>`).join('');
  choose('part', part => showSlide(slides.findIndex(s => s.part === part)));
  showSlide(0);
}

// ---------- Connect the controls and load the first results ----------
get('slideBack').onclick = () => showSlide(slideAt - 1);
get('slideNext').onclick = () => showSlide(slideAt + 1);
get('fullscreen').onclick = () => get('deck').requestFullscreen();
addEventListener('keydown', event => {
  if (get('presentation').hidden || !slides.length) return;
  if (['ArrowRight', 'PageDown'].includes(event.key)) { event.preventDefault(); showSlide(slideAt + 1); }
  if (['ArrowLeft', 'PageUp'].includes(event.key)) { event.preventDefault(); showSlide(slideAt - 1); }
});
choose('arrange', value => { arrange = value; drawDots(); });
// The open list also explains the colours of the dots, so it opens with the chosen colour.
choose('colour', value => { colour = value; openGroup(colour, true); drawFilters(); drawDots(); });
choose('measure', value => { measure = value; drawMap(); });
choose('step', showProgression);
choose('moment', value => { moment = value; showContact(); });
get('school').onchange = event => { filters.school = event.target.value; showProfiles(); };
get('clear').onclick = () => { Object.keys(filters).forEach(key => filters[key] = ''); get('school').value = ''; showProfiles(); };
get('contactSchool').onchange = showContact;
get('slider').oninput = () => { get('places').value = get('slider').value; showContact(); };
get('places').onchange = showContact;
get('studentId').onchange = () => showStudent(get('studentId').value);
get('previous').onclick = () => showStudent(+get('studentId').value - 1);
get('next').onclick = () => showStudent(+get('studentId').value + 1);
get('list').onclick = event => { const id = event.target.dataset.student; if (id) openStudent(id); };
get('form').oninput = sendForm;
get('form').onsubmit = event => event.preventDefault();
// On small screens the menu opens over the page.
function openMenu(open) {
  get('sidebar').classList.toggle('active', open);
  get('backdrop').hidden = !open;
}
get('burger').onclick = () => openMenu(true);
get('backdrop').onclick = () => openMenu(false);
addEventListener('keydown', event => { if (event.key === 'Escape') openMenu(false); });

// Change the theme and remember it for the next visit.
get('dark').checked = document.documentElement.dataset.bsTheme === 'dark';
get('dark').onchange = () => {
  document.documentElement.dataset.bsTheme = get('dark').checked ? 'dark' : 'light';
  localStorage.setItem('theme', document.documentElement.dataset.bsTheme);
};

function openPage(name) {
  document.querySelectorAll('[role=tab]').forEach(t => {
    t.setAttribute('aria-selected', t.dataset.tab === name);
    t.parentElement.classList.toggle('active', t.dataset.tab === name);
  });
  openMenu(false);
  ['profiles', 'progression', 'details', 'contact', 'student', 'presentation'].forEach(id => get(id).hidden = id !== name);
  if (name === 'profiles') drawDots();
}
document.querySelectorAll('[role=tab]').forEach(tab => tab.onclick = () => openPage(tab.dataset.tab));

// Profiles also works as a drop-down: one click shows its sub-menus and the next click hides them.
const profilesTab = document.querySelector('[data-tab=profiles]');
function showSubMenus(show) {
  document.querySelectorAll('.sub').forEach(item => item.hidden = !show);
  profilesTab.setAttribute('aria-expanded', show);
}
profilesTab.onclick = () => {
  const show = profilesTab.getAttribute('aria-expanded') === 'false', menuOpen = get('sidebar').classList.contains('active');
  openPage('profiles');
  showSubMenus(show);
  if (show && menuOpen) openMenu(true);    // On phones the menu stays open, so a sub-menu can be chosen.
};
addEventListener('resize', drawDots);

async function start() {
  students = await ask('/api/students') || [];
  get('dots').innerHTML = students.map((s, i) => `<circle r="1" data-i="${i}"/>`).join('');
  await showProfiles();
  if (students.length) { showContact(); showForm(); showStudent(0); showProgression('g2'); loadSlides(); }
}
start();
