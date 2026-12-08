{
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const main = $('#main');
let LIB = null;
// ---------- progress store ----------
const KEY = 'praxlab.v1';
let ST = { read: {}, drill: {}, sims: {}, quiz: {}, last: '' };
try { ST = Object.assign(ST, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(ST)); } catch {} };
const ROM = n => { let r = '', v = [[10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']]; for (const [k, l] of v) while (n >= k) { r += l; n -= k; } return r; };
const chLabel = c => c.book.id === 'ha' ? (c.num ? `Chapter ${ROM(c.num)}` : 'Introduction') : c.part ? `${c.part}, ch. ${c.num}` : `Chapter ${c.num}`;
const shortNum = c => c.book.id === 'ha' ? (c.num ? 'ch. ' + ROM(c.num) : 'Intro') : (c.part === 'Power and Market' ? 'P&M ch. ' : 'ch. ') + c.num;
const chapters = () => LIB.books.flatMap(b => b.chapters.map(c => ({ ...c, book: b })));
const chap = id => chapters().find(c => c.id === id);
const pagesOf = id => LIB.pages.map((p, i) => [p, i]).filter(([p]) => p[3] === id);
function chStats(c) { const ps = pagesOf(c.id), n = ps.length; const read = ps.filter(([p]) => ST.read[p[0] + ':' + p[1]]).length, drilled = ps.filter(([p]) => ST.drill[p[0] + ':' + p[1]]).length; const sims = (CONTENT[c.id]?.sims || []).filter(s => ST.sims[s]).length, simN = (CONTENT[c.id]?.sims || []).length; const q = ST.quiz[c.id] || 0; return { n, read, drilled, sims, simN, q, pct: Math.round(100 * (read / n * 0.35 + drilled / n * 0.35 + (simN ? sims / simN : 1) * 0.15 + q * 0.15)) }; }

// ---------- views ----------
const V = {};
V.home = () => {
  const all = chapters(); const tot = all.reduce((a, c) => { const s = chStats(c); a.r += s.read; a.d += s.drilled; return a; }, { r: 0, d: 0 });
  const last = ST.last && chap(ST.last);
  main.innerHTML = `<section class="hero band"><div class="herotext"><h1>Praxeology Lab</h1><p class="lede">A training simulator for every chapter of Mises’s <i>Human Action</i> and Rothbard’s <i>Man, Economy, and State with Power and Market</i> and <i>Economic Thought Before Adam Smith</i>. Run the theories as live models, drill every page, and ask the library questions answered from the text with page citations.</p>
  <div class="stats"><div><b>${LIB.books.length}</b>books</div><div><b>${all.length}</b>chapters</div><div><b>${LIB.pages.length.toLocaleString()}</b>pages indexed</div><div><b>${Object.keys(SIMS).length}</b>simulations</div></div>
  <div class="row">${last ? `<a class="btn" href="#ch-${last.id}">Continue: ${esc(last.title)}</a>` : `<a class="btn" href="#ch-mes-mes1">Start with Chapter 1</a>`}<a class="btn ghost" href="#ask">Ask the library</a><a class="btn ghost" href="#drill">Page drill</a></div>
  <p class="note">Your progress: ${tot.r} pages read, ${tot.d} pages drilled, ${Object.keys(ST.sims).length} simulations mastered.</p></div>
  <div class="herosim card" id="heroSim"></div></section>
  ${LIB.books.map(b => `<section class="band"><h2>${esc(b.title)}</h2><div class="chgrid">${b.chapters.map(c => { const s = chStats(c); return `<a class="chcard" href="#ch-${c.id}"><span class="part">${esc(chLabel({ ...c, book: b }))}</span><b>${esc(c.title)}</b><span class="meta">${s.n} pages · ${(CONTENT[c.id]?.sims || []).length} sims</span><span class="meter"><i style="width:${s.pct}%"></i></span></a>`; }).join('')}</div></section>`).join('')}`;
  mountSim($('#heroSim'), 'horseMarket', true);
};

function mountSim(box, name, compact) {
  const sim = SIMS[name]; box.innerHTML = `<div class="simhead"><h3>${esc(sim.title)}</h3>${ST.sims[name] ? '<span class="ok">Mastered</span>' : ''}</div>${compact ? '' : `<p>${esc(sim.theory)}</p>`}<p class="task"><b>Training task:</b> ${esc(sim.task)}</p><div class="simbody"></div><p class="done" hidden></p>`;
  sim.mount(box.querySelector('.simbody'), msg => { const d = box.querySelector('.done'); d.hidden = false; d.textContent = '✓ ' + msg; if (!ST.sims[name]) { ST.sims[name] = Date.now(); save(); const tag = box.querySelector('.simhead'); if (!tag.querySelector('.ok')) tag.insertAdjacentHTML('beforeend', '<span class="ok">Mastered</span>'); } });
}

V.chapter = id => {
  const c = chap(id); if (!c) return V.home();
  ST.last = id; save(); const K = CONTENT[id] || { sum: '', theories: [], sims: [], quiz: [] }; const ps = pagesOf(id); const s = chStats(c);
  main.innerHTML = `<section class="band chhead"><a class="crumb" href="#home">${esc(c.book.title)}</a><h1>${esc(chLabel(c))}: ${esc(c.title)}</h1><p class="lede">${esc(K.sum)}</p>
   <div class="row"><span class="pill">${c.book.short} pp. ${c.start}–${c.endPdf - (c.startPdf - c.start)}</span><span class="pill">${s.read}/${s.n} read</span><span class="pill">${s.drilled}/${s.n} drilled</span><span class="pill">quiz ${Math.round(s.q * 100)}%</span></div>
   <nav class="tabs scroll"><a href="#" data-t="theory" class="on">Theories</a><a href="#" data-t="sims">Simulations</a><a href="#" data-t="pages">Every page</a><a href="#" data-t="quiz">Chapter check</a></nav></section>
   <section class="band" id="tab"></section>`;
  const tabs = {
    theory: el => { el.innerHTML = `<div class="theories">${K.theories.map(([n, t]) => `<div class="th"><h3>${esc(n)}</h3><p>${esc(t)}</p><button class="btn ghost sm" data-q="${esc(n)}">Find it in the text</button></div>`).join('')}</div>
      <h3>Sections</h3><ol class="secs">${(c.sections || []).map(sx => `<li><a href="#" data-p="${sx.pdf}">${esc(sx.title)}</a> <span class="meta">p. ${sx.page}</span></li>`).join('')}</ol>`;
      el.querySelectorAll('[data-q]').forEach(b => b.onclick = () => { ASKQ = b.dataset.q + ' ' + c.title; location.hash = 'ask'; });
      el.querySelectorAll('[data-p]').forEach(a => a.onclick = e => { e.preventDefault(); show('pages', +a.dataset.p); }); },
    sims: el => { el.innerHTML = K.sims.map((n, i) => `<div class="card simcard" id="sim${i}"></div>`).join('') || '<p>No simulation for this chapter.</p>'; K.sims.forEach((n, i) => mountSim($('#sim' + i), n)); },
    pages: (el, start) => pageReader(el, c, ps, start),
    quiz: el => quiz(el, c, K)
  };
  const show = (t, arg) => { main.querySelectorAll('.tabs a').forEach(a => a.classList.toggle('on', a.dataset.t === t)); tabs[t]($('#tab'), arg); };
  main.querySelectorAll('.tabs a').forEach(a => a.onclick = e => { e.preventDefault(); show(a.dataset.t); });
  show('theory');
};

function cloze(text) {
  const ss = (text.match(/[^.!?]+[.!?]+/g) || []).map(s => s.trim().replace(/^\d+\s+/, '')).filter(s => s.length > 70 && s.length < 320 && !/\d{3,}|ibid|op\. cit/i.test(s));
  if (!ss.length) return null;
  const vocab = VOCAB.slice().sort((a, b) => b.length - a.length);
  let best = null;
  for (const s of ss) { const low = s.toLowerCase(); for (const v of vocab) { const i = low.search(new RegExp('\\b' + v.replace(/ /g, '\\s') + '\\b')); if (i >= 0) { const score = v.length + (s.length < 220 ? 5 : 0); if (!best || score > best.score) best = { s, v, i, score }; break; } } }
  if (!best) { const s = ss[0]; const words = s.match(/\b[a-z]{7,}\b/g); if (!words) return null; const w = words.sort((a, b) => RAG.idf(stemish(b)) - RAG.idf(stemish(a)))[0]; best = { s, v: w, i: s.toLowerCase().indexOf(w) }; }
  const ans = best.s.substr(best.i, best.v.length);
  const pool = VOCAB.filter(v => v !== best.v.toLowerCase() && v.split(' ').length === best.v.split(' ').length); const opts = [ans]; while (opts.length < 4 && pool.length) opts.push(pool.splice(Math.floor(Math.random() * pool.length), 1)[0]);
  return { before: best.s.slice(0, best.i), after: best.s.slice(best.i + best.v.length), ans, opts: opts.sort(() => Math.random() - 0.5) };
}
const stemish = w => w.toLowerCase();

function pageReader(el, c, ps, startPdf) {
  let i = Math.max(0, ps.findIndex(([p]) => p[1] === startPdf)); if (startPdf == null) { const firstUnread = ps.findIndex(([p]) => !ST.read[p[0] + ':' + p[1]]); i = firstUnread < 0 ? 0 : firstUnread; }
  const render = () => {
    const [p] = ps[i]; const key = p[0] + ':' + p[1]; ST.read[key] = 1; save(); const q = cloze(p[4]);
    el.innerHTML = `<div class="reader"><div class="pnav"><button class="btn ghost sm" id="pv" ${i ? '' : 'disabled'}>‹ Prev</button><input type="range" min="0" max="${ps.length - 1}" value="${i}" id="pr" aria-label="Page"><span>p. ${p[2]} <span class="meta">(${i + 1}/${ps.length})</span></span><button class="btn ghost sm" id="nx" ${i < ps.length - 1 ? '' : 'disabled'}>Next ›</button></div>
      <div class="pgrid"><article class="page">${p[4].split(/\n\n/).map(x => `<p>${esc(x)}</p>`).join('')}</article>
      <aside class="drill card"><h3>Page drill</h3>${q ? `<p class="clz">${esc(q.before)}<span class="gap">_____</span>${esc(q.after)}</p><div class="opts">${q.opts.map(o => `<button class="btn ghost sm" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div><p class="fb" aria-live="polite"></p>` : '<p class="meta">No drillable sentence on this page (notes or tables). Mark it read and move on.</p>'}
      ${ST.drill[key] ? '<p class="ok">Drilled</p>' : ''}<button class="btn sm" id="ex">Explain this page with Claude</button><div class="exout"></div></aside></div></div>`;
    $('#pv', el).onclick = () => { i--; render(); }; $('#nx', el).onclick = () => { i++; render(); }; $('#pr', el).oninput = e => { i = +e.target.value; render(); };
    el.querySelectorAll('[data-o]').forEach(b => b.onclick = () => { const right = b.dataset.o.toLowerCase() === q.ans.toLowerCase(); $('.fb', el).textContent = right ? 'Correct.' : `Not quite: the text says “${q.ans}”.`; b.classList.add(right ? 'right' : 'wrong'); if (right && !ST.drill[key]) { ST.drill[key] = 1; save(); } });
    $('#ex', el).onclick = () => explain(p, $('.exout', el));
  };
  render();
}
async function explain(p, out) {
  out.innerHTML = '<p class="meta">Thinking…</p>';
  const hits = [{ page: p, text: p[4] }, ...RAG.search(p[4].slice(0, 400), 3).filter(h => h.page !== p)];
  try { const t = await RAG.generate(`Explain the key economic theory on ${RAG.cite(p)} in plain language, with one concrete example.`, hits, txt => out.innerHTML = fmtAns(txt, hits)); if (t == null) out.innerHTML = '<p class="meta">Claude is not available here. On claude.ai this page asks Claude directly; when run locally, add your API key on the Ask page.</p>'; else out.innerHTML = fmtAns(t, hits); }
  catch (e) { out.innerHTML = `<p class="meta">${esc(e.message || e.code || 'Request failed')}</p>`; }
}
function fmtAns(t, hits) { return '<div class="ans">' + esc(t).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\[(\d+)\]/g, (m, n) => hits[n - 1] ? `<sup title="${esc(RAG.cite(hits[n - 1].page))}">[${n}: ${esc(RAG.cite(hits[n - 1].page))}]</sup>` : m).split(/\n\n+/).map(x => `<p>${x.replace(/\n/g, '<br>')}</p>`).join('') + '</div>'; }

function quiz(el, c, K) {
  const qs = K.quiz.map(([q, o, a]) => { const opts = o.map((t, i) => [t, i === a]).sort(() => Math.random() - 0.5); return { q, opts }; });
  // add two page-based questions drawn from the chapter
  const ps = pagesOf(c.id); for (let k = 0; k < 3 && ps.length; k++) { const [p] = ps[Math.floor(Math.random() * ps.length)]; const z = cloze(p[4]); if (z) qs.push({ q: `Complete the sentence (${RAG.cite(p)}): “${z.before}_____${z.after}”`, opts: z.opts.map(o => [o, o === z.ans]) }); }
  let right = 0, answered = 0;
  el.innerHTML = `<ol class="quiz">${qs.map((x, i) => `<li><p>${esc(x.q)}</p><div class="opts">${x.opts.map(([t, ok]) => `<button class="btn ghost sm" data-i="${i}" data-ok="${ok ? 1 : 0}">${esc(t)}</button>`).join('')}</div></li>`).join('')}</ol><p class="big" id="qs"></p><button class="btn" id="again">New questions</button>`;
  el.querySelectorAll('[data-i]').forEach(b => b.onclick = () => { const li = b.closest('li'); if (li.dataset.done) return; li.dataset.done = 1; answered++; if (b.dataset.ok === '1') right++; b.classList.add(b.dataset.ok === '1' ? 'right' : 'wrong'); li.querySelector('[data-ok="1"]').classList.add('right');
    $('#qs', el).textContent = `${right}/${answered} correct`; if (answered === qs.length) { ST.quiz[c.id] = Math.max(ST.quiz[c.id] || 0, right / qs.length); save(); } });
  $('#again', el).onclick = () => quiz(el, c, K);
}

V.sims = () => { main.innerHTML = `<section class="band"><h1>Simulations</h1><p class="lede">Each model trains one theory. Complete its task to mark it mastered. Linked chapters show where Rothbard develops it.</p><div class="chgrid">${Object.entries(SIMS).map(([k, s]) => `<a class="chcard" href="#sim-${k}"><b>${esc(s.title)}</b><span class="meta">${chapters().filter(c => CONTENT[c.id]?.sims.includes(k)).map(c => c.book.short + ' ' + shortNum(c)).join(' · ')}</span>${ST.sims[k] ? '<span class="ok">Mastered</span>' : ''}</a>`).join('')}</div></section>`; };
V.sim = k => { if (!SIMS[k]) return V.sims(); const links = chapters().filter(c => CONTENT[c.id]?.sims.includes(k)); main.innerHTML = `<section class="band"><a class="crumb" href="#sims">All simulations</a><div class="card simcard" id="one"></div><h3>Where this theory appears</h3><ul>${links.map(c => `<li><a href="#ch-${c.id}">${esc(c.book.short)} ${esc(shortNum(c))}: ${esc(c.title)}</a></li>`).join('')}</ul></section>`; mountSim($('#one'), k); };

let ASKQ = '';
V.ask = () => {
  main.innerHTML = `<section class="band ask"><h1>Ask the library</h1><p class="lede">Your question is matched against ${RAG.P.length.toLocaleString()} passages from all three books. The best passages are shown with page citations and passed to Claude, which answers only from them.</p>
  <form id="af" class="askf"><input id="aq" placeholder="e.g. Why does credit expansion cause a depression?" autocomplete="off"><select id="ab"><option value="">All books</option>${LIB.books.map((b, i) => `<option value="${i}">${esc(b.short)}</option>`).join('')}</select><button class="btn">Ask</button></form>
  <div class="row sugg">${['What is time preference?', 'How is the market price formed?', 'What did Oresme say about debasement?', 'Is a general sales tax shifted to consumers?', 'Who was Cantillon’s entrepreneur?', 'Why do cartels break up?', 'Why is economic calculation impossible under socialism?', 'What is the regression theorem?'].map(s => `<button class="btn ghost sm">${s}</button>`).join('')}</div>
  <div id="aout"></div>
  <details class="keybox"><summary>Using this outside claude.ai?</summary><p>On claude.ai the page asks Claude itself. When you run the site on your own computer, paste an Anthropic API key to enable generated answers. It is stored only in this browser.</p><input id="key" type="password" placeholder="sk-ant-…" value="${esc(RAG.apiKey())}"><button class="btn ghost sm" id="sk">Save key</button></details></section>`;
  $('#sk').onclick = () => { try { localStorage.setItem('praxlab.key', $('#key').value.trim()); } catch {} };
  main.querySelectorAll('.sugg button').forEach(b => b.onclick = () => { $('#aq').value = b.textContent; run(); });
  let ctl = null;
  const run = async () => {
    const q = $('#aq').value.trim(); if (!q) return; const bk = $('#ab').value; const hits = RAG.search(q, 8, bk === '' ? null : p => p[0] === +bk); const out = $('#aout');
    if (!hits.length) { out.innerHTML = '<p>No passages matched. Try other words.</p>'; return; }
    out.innerHTML = `<div class="answer card"><h3>Answer</h3><div id="gen"><p class="meta">Asking Claude…</p></div></div><h3>Retrieved passages</h3><ol class="hits">${hits.map((h, i) => { const c = chap(h.page[3]); return `<li><div class="hm"><b>[${i + 1}] ${esc(RAG.cite(h.page))}</b> · <a href="#ch-${c.id}" data-pdf="${h.page[1]}" data-ch="${c.id}">${esc(c.title)}</a></div><p>${hl(RAG.bestSentences(h.text, h.terms, 3).join(' … '), h.terms)}</p></li>`; }).join('')}</ol>`;
    out.querySelectorAll('[data-pdf]').forEach(a => a.onclick = e => { e.preventDefault(); location.hash = 'ch-' + a.dataset.ch; setTimeout(() => { main.querySelector('[data-t=pages]').click(); }, 0); PENDING = +a.dataset.pdf; });
    ctl?.abort(); ctl = new AbortController();
    try { const t = await RAG.generate(q, hits, txt => $('#gen').innerHTML = fmtAns(txt, hits), ctl.signal); if (t == null) $('#gen').innerHTML = `<p class="meta">Generated answers are off here (no Claude connection). Extractive answer from the top passages:</p>` + hits.slice(0, 3).map((h, i) => `<p>${esc(RAG.bestSentences(h.text, h.terms, 2).join(' '))} <sup>[${i + 1}: ${esc(RAG.cite(h.page))}]</sup></p>`).join(''); }
    catch (e) { $('#gen').innerHTML = `<p class="meta">${esc(e.code === 'not_granted' ? 'Claude access was not granted. The passages below still answer from the text.' : (e.message || 'Request failed.'))}</p>`; }
  };
  $('#af').onsubmit = e => { e.preventDefault(); run(); };
  if (ASKQ) { $('#aq').value = ASKQ; ASKQ = ''; run(); }
};
const hl = (s, terms) => esc(s).replace(/\b([A-Za-z][\w-]+)\b/g, w => terms.includes(w.toLowerCase().replace(/s$/, '')) || terms.includes(w.toLowerCase()) ? `<mark>${w}</mark>` : w);
let PENDING = null;

V.drill = () => {
  main.innerHTML = `<section class="band"><h1>Page drill</h1><p class="lede">A sentence from a random page, with a key term removed. Every page of every book is in the pool; pages you have not drilled come first.</p><div class="row"><select id="db"><option value="">All books</option>${LIB.books.map((b, i) => `<option value="${i}">${esc(b.short)}</option>`).join('')}</select><span class="pill" id="dscore">0 / 0</span></div><div class="card" id="dbox"></div></section>`;
  let r = 0, n = 0;
  const next = () => {
    const bk = $('#db').value; const pool = LIB.pages.filter(p => (bk === '' || p[0] === +bk) && !ST.drill[p[0] + ':' + p[1]]); const src = pool.length ? pool : LIB.pages;
    let p, z, tries = 0; do { p = src[Math.floor(Math.random() * src.length)]; z = cloze(p[4]); } while (!z && ++tries < 30);
    const c = chap(p[3]);
    $('#dbox').innerHTML = `<p class="meta">${esc(RAG.cite(p))} · ${esc(c.title)}</p><p class="clz big2">${esc(z.before)}<span class="gap">_____</span>${esc(z.after)}</p><div class="opts">${z.opts.map(o => `<button class="btn ghost" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div><p class="fb"></p><div class="row"><button class="btn" id="dn">Next page</button><a class="btn ghost" href="#ch-${c.id}">Open chapter</a></div>`;
    $('#dbox').querySelectorAll('[data-o]').forEach(b => b.onclick = () => { if (b.parentNode.dataset.done) return; b.parentNode.dataset.done = 1; n++; const ok = b.dataset.o.toLowerCase() === z.ans.toLowerCase(); if (ok) { r++; ST.drill[p[0] + ':' + p[1]] = 1; save(); } b.classList.add(ok ? 'right' : 'wrong'); $('.fb').textContent = ok ? 'Correct.' : `The text says “${z.ans}”.`; $('#dscore').textContent = `${r} / ${n}`; });
    $('#dn').onclick = next;
  };
  $('#db').onchange = next; next();
};

V.progress = () => {
  const rows = chapters().map(c => [c, chStats(c)]);
  main.innerHTML = `<section class="band"><h1>Progress</h1><p class="lede">Saved in this browser only.</p><div class="scroll"><table class="stack"><thead><tr><th>Chapter</th><th>Read</th><th>Drilled</th><th>Sims</th><th>Quiz</th><th>Overall</th></tr></thead><tbody>${rows.map(([c, s]) => `<tr><td><a href="#ch-${c.id}">${esc(c.book.short)} ${esc(shortNum(c))}. ${esc(c.title)}</a></td><td class="n">${s.read}/${s.n}</td><td class="n">${s.drilled}/${s.n}</td><td class="n">${s.sims}/${s.simN}</td><td class="n">${Math.round(s.q * 100)}%</td><td><span class="meter"><i style="width:${s.pct}%"></i></span></td></tr>`).join('')}</tbody></table></div><button class="btn ghost" id="rst">Reset progress</button><p class="fb"></p></section>`;
  $('#rst').onclick = e => { if (e.target.dataset.c) { ST = { read: {}, drill: {}, sims: {}, quiz: {}, last: '' }; save(); V.progress(); } else { e.target.dataset.c = 1; e.target.textContent = 'Click again to erase all progress'; } };
};

function route() {
  if (!LIB) return; const h = location.hash.slice(1) || 'home';
  document.querySelectorAll('.nav a').forEach(a => a.classList.toggle('on', h === a.getAttribute('href').slice(1) || (h.startsWith('sim-') && a.getAttribute('href') === '#sims')));
  if (h.startsWith('ch-')) V.chapter(h.slice(3)); else if (h.startsWith('sim-')) V.sim(h.slice(4)); else (V[h] || V.home)();
  if (PENDING != null && h.startsWith('ch-')) { const p = PENDING; PENDING = null; const tab = $('#tab'); pageReader(tab, chap(h.slice(3)), pagesOf(h.slice(3)), p); main.querySelectorAll('.tabs a').forEach(a => a.classList.toggle('on', a.dataset.t === 'pages')); }
  window.scrollTo(0, 0);
}
addEventListener('hashchange', route);
$('#gs').onsubmit = e => { e.preventDefault(); ASKQ = $('#gq').value; $('#gq').value = ''; if (location.hash === '#ask') V.ask(); else location.hash = 'ask'; };

// ---------- load corpus with progress ----------
(async () => {
  const bar = $('#lbar'), lt = $('#ltext');
  try {
    const res = await fetch('data/corpus.json'); if (!res.ok) throw new Error('HTTP ' + res.status);
    const reader = res.body.getReader(); const parts = []; let got = 0;
    for (;;) { const { done, value } = await reader.read(); if (done) break; parts.push(value); got += value.length; lt.textContent = `Loading the library… ${(got / 1048576).toFixed(1)} MB`; bar.style.width = Math.min(95, got / 6.7e6 * 100) + '%'; }
    const text = new TextDecoder().decode(await new Blob(parts).arrayBuffer());
    LIB = JSON.parse(text); lt.textContent = 'Building the search index…'; await new Promise(r => setTimeout(r, 20));
    RAG.build(LIB); $('#load').remove(); route();
  } catch (e) { lt.textContent = 'Could not load data/corpus.json (' + e.message + '). Build it with pipeline/build_corpus.py and serve the folder over http.'; }
})();
}
