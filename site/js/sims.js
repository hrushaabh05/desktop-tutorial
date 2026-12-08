// Interactive simulations. Each sim: {title, theory, task, mount(root, done)}.
// done(msg) marks the training task completed.
{
const h = (tag, attrs = {}, kids = []) => { const e = document.createElement(tag); for (const k in attrs) { if (k === 'text') e.textContent = attrs[k]; else if (k.startsWith('on')) e.addEventListener(k.slice(2), attrs[k]); else e.setAttribute(k, attrs[k]); } for (const c of [].concat(kids)) if (c != null) e.append(c); return e; };
const fmt = (x, d = 0) => Number(x).toLocaleString(undefined, { maximumFractionDigits: d, minimumFractionDigits: d });
function slider(parent, label, min, max, step, val, on, f = v => v) {
  const out = h('output'); const inp = h('input', { type: 'range', min, max, step, value: val });
  const row = h('label', { class: 'sl' }, [h('span', { text: label }), inp, out]);
  const upd = () => { out.textContent = f(+inp.value); on(+inp.value); };
  inp.addEventListener('input', upd); parent.append(row); out.textContent = f(+val);
  return { get v() { return +inp.value; }, set v(x) { inp.value = x; upd(); }, upd };
}
function btn(parent, label, on, cls = '') { const b = h('button', { class: 'btn ' + cls, type: 'button', text: label, onclick: on }); parent.append(b); return b; }
// Line / step chart. series: [{name, pts:[[x,y]], color, step, dash}] ; opts {xl, yl, xmin,xmax,ymin,ymax, marks:[{x,label}], hlines:[{y,label}]}
function chart(box, series, o = {}) {
  const W = box.clientWidth || 560, H = box.clientHeight || 300, m = { l: 48, r: 14, t: 14, b: 36 };
  const all = series.flatMap(s => s.pts);
  const xmin = o.xmin ?? Math.min(...all.map(p => p[0])), xmax = o.xmax ?? Math.max(...all.map(p => p[0]));
  const ymin = o.ymin ?? Math.min(0, ...all.map(p => p[1])), ymax = o.ymax ?? (Math.max(...all.map(p => p[1])) * 1.08 || 1);
  const X = x => m.l + (x - xmin) / ((xmax - xmin) || 1) * (W - m.l - m.r), Y = y => H - m.b - (y - ymin) / ((ymax - ymin) || 1) * (H - m.t - m.b);
  let s = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img">`;
  for (let i = 0; i <= 4; i++) { const yv = ymin + (ymax - ymin) * i / 4; s += `<line x1="${m.l}" x2="${W - m.r}" y1="${Y(yv)}" y2="${Y(yv)}" class="grid"/>`; if (W > 360) s += `<text x="${m.l - 6}" y="${Y(yv) + 4}" text-anchor="end" class="tick">${fmt(yv, (ymax - ymin) < 5 ? 1 : 0)}</text>`; }
  for (let i = 0; i <= 5; i++) { const xv = xmin + (xmax - xmin) * i / 5; s += `<text x="${X(xv)}" y="${H - m.b + 16}" text-anchor="middle" class="tick">${fmt(xv, (xmax - xmin) < 5 ? 1 : 0)}</text>`; }
  for (const hl of o.hlines || []) s += `<line x1="${m.l}" x2="${W - m.r}" y1="${Y(hl.y)}" y2="${Y(hl.y)}" class="hl"/><text x="${W - m.r - 4}" y="${Y(hl.y) - 5}" text-anchor="end" class="lab">${hl.label}</text>`;
  for (const mk of o.marks || []) s += `<line x1="${X(mk.x)}" x2="${X(mk.x)}" y1="${m.t}" y2="${H - m.b}" class="hl"/><text x="${X(mk.x) + 4}" y="${m.t + 12}" class="lab">${mk.label}</text>`;
  for (const se of series) {
    let d = ''; se.pts.forEach((p, i) => { if (se.step && i) d += `H${X(p[0])}V${Y(p[1])}`; else d += (i ? 'L' : 'M') + X(p[0]) + ',' + Y(p[1]); });
    s += `<path d="${d}" fill="none" stroke="${se.color}" stroke-width="2.5" ${se.dash ? 'stroke-dasharray="6 5"' : ''}/>`;
    if (se.dots) for (const p of se.pts) s += `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="3.5" fill="${se.color}"/>`;
  }
  s += `<text x="${W - m.r}" y="${H - 4}" text-anchor="end" class="axl">${o.xl || ''}</text><text x="${m.l}" y="${m.t - 2 < 10 ? 10 : m.t - 2}" class="axl">${o.yl || ''}</text>`;
  const leg = series.filter(x => x.name).map(x => `<span><i style="background:${x.color}"></i>${x.name}</span>`).join('');
  box.innerHTML = s + '</svg>' + (leg ? `<div class="leg">${leg}</div>` : '');
}
function bars(box, rows, max, unit = '') { box.innerHTML = rows.map(r => `<div class="bar"><span>${r[0]}</span><b style="width:${Math.max(0, Math.min(100, r[1] / max * 100))}%;background:${r[2] || 'var(--a)'}"></b><em>${fmt(r[1], r[3] ?? 0)}${unit}</em></div>`).join(''); }
const C = { a: 'var(--a)', b: 'var(--b)', c: 'var(--c)', d: 'var(--mut)' };
function layout(root) { const ctl = h('div', { class: 'ctl' }), fig = h('div', { class: 'fig sim' }), read = h('div', { class: 'read' }); root.append(h('div', { class: 'simgrid' }, [h('div', {}, [ctl, read]), fig])); return { ctl, fig, read }; }
function watch(fig, draw) { const ro = new ResizeObserver(() => draw()); ro.observe(fig); return ro; }

const S = window.SIMS = {};

S.valueScale = { title: 'Value scale and marginal utility', theory: 'Each unit of a good is devoted to the most valued end not yet satisfied. Add units and the marginal (last) unit serves a less valued end, so its value falls. This resolves the water–diamond paradox.', task: 'Raise the supply until the marginal unit serves the 5th-ranked end or lower.',
  mount(root, done) {
    const ends = ['Drinking (survival)', 'Cooking', 'Washing', 'Watering garden', 'Washing the cart', 'Pet’s bath', 'Fountain', 'Water fight'];
    const { ctl, fig, read } = layout(root); let n = 2;
    slider(ctl, 'Units of water owned', 0, 8, 1, n, v => { n = v; draw(); }, v => v + ' units');
    const draw = () => { fig.innerHTML = '<div class="ladder">' + ends.map((e, i) => `<div class="rung ${i < n ? 'on' : ''} ${i === n - 1 ? 'mu' : ''}"><b>${i + 1}</b><span>${e}</span>${i === n - 1 ? '<em>marginal unit</em>' : ''}</div>`).join('') + '</div>';
      read.innerHTML = n ? `<p class="big">Marginal unit serves end <b>#${n}</b></p><p>Lose one unit and you give up <b>${ends[n - 1]}</b>, not survival. That is why a plentiful good is valued low per unit even when its total use is vital.</p>` : '<p class="big">No water: the first unit would go to survival.</p>';
      if (n >= 5) done('The marginal unit now serves a low-ranked end.'); };
    draw();
  } };

S.crusoe = { title: 'Crusoe: saving and capital formation', theory: 'Crusoe can pick berries by hand, or eat less today while he spends days making a stick that doubles his output. Capital is formed only by saving, and it pays only if his time preference is low enough.', task: 'Find a plan where Crusoe builds the stick and ends with more total berries than picking by hand.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let save = 2, tp = 10, days = 20;
    slider(ctl, 'Days spent building the stick', 0, 6, 1, save, v => { save = v; draw(); }, v => v + ' d');
    slider(ctl, 'Time preference (% per day discount)', 0, 30, 1, tp, v => { tp = v; draw(); }, v => v + '%');
    const draw = () => {
      const hand = [], cap = []; let a = 0, b = 0, ap = 0, bp = 0;
      for (let d = 1; d <= days; d++) { a += 10; const out = d <= save ? 0 : (save >= 3 ? 20 : 10 + save * 2); b += out; const df = Math.pow(1 + tp / 100, -d); ap += 10 * df; bp += out * df; hand.push([d, a]); cap.push([d, b]); }
      chart(fig, [{ name: 'By hand', pts: hand, color: C.d }, { name: 'Build stick first', pts: cap, color: C.a }], { xl: 'day', yl: 'cumulative berries' });
      const worth = bp > ap;
      read.innerHTML = `<p class="big">${b > a ? 'More berries' : 'Fewer berries'} with the plan: ${fmt(b)} vs ${fmt(a)}</p><p>Valued at his time preference the plan is worth <b>${fmt(bp)}</b> against <b>${fmt(ap)}</b> by hand: ${worth ? 'he would choose to save.' : 'too impatient: he keeps picking by hand.'} A stick needs at least 3 days of saved labor.</p>`;
      if (save >= 3 && b > a && worth) done('Crusoe saved, built capital and came out ahead.');
    }; watch(fig, draw);
  } };

S.horseMarket = { title: 'Böhm-Bawerk’s horse market', theory: 'Each buyer will pay up to his top valuation; each seller will not sell below his minimum. The market price settles in the zone between the marginal pairs, and exactly as many horses change hands as buyers and sellers with gainful valuations.', task: 'Set a price at which the number of buyers equals the number of sellers.',
  mount(root, done) {
    const buyers = [30, 28, 26, 24, 22, 21, 20, 18, 17, 15], sellers = [10, 11, 15, 17, 20, 21.5, 25, 26, 28, 30];
    const { ctl, fig, read } = layout(root); let p = 14;
    slider(ctl, 'Asking price (ounces of gold)', 8, 32, 0.5, p, v => { p = v; draw(); }, v => fmt(v, 1));
    const draw = () => {
      const D = [], Sp = []; for (let x = 8; x <= 32; x += 0.5) { D.push([buyers.filter(b => b >= x).length, x]); Sp.push([sellers.filter(s => s <= x).length, x]); }
      const qd = buyers.filter(b => b >= p).length, qs = sellers.filter(s => s <= p).length;
      chart(fig, [{ name: 'Demand (buyers willing)', pts: D, color: C.a, step: true }, { name: 'Supply (sellers willing)', pts: Sp, color: C.b, step: true }], { xmin: 0, xmax: 10, ymin: 8, ymax: 32, xl: 'horses', yl: 'price', hlines: [{ y: p, label: 'price ' + fmt(p, 1) }] });
      read.innerHTML = `<p class="big">${qd} buyers, ${qs} sellers: ${qd > qs ? 'shortage — bid up' : qd < qs ? 'surplus — price falls' : 'market clears'}</p><p>Buyer valuations: ${buyers.join(', ')}.<br>Seller minimums: ${sellers.join(', ')}.<br>Clearing zone is set by the marginal pairs (20–21).</p>`;
      if (qd === qs) done(`Cleared at ${fmt(p, 1)} with ${qd} horses traded.`);
    }; watch(fig, draw);
  } };

S.division = { title: 'Division of labor and comparative advantage', theory: 'Even when one person is better at everything, both gain if each specializes where his relative advantage is greatest and they trade (Ricardo’s law of association).', task: 'Find a specialization plan that yields more of both goods than self-sufficiency.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let a = 50, b = 50;
    // per hour: A: 6 fish or 3 cloth; B: 1 fish or 2 cloth; 10 hours each.
    slider(ctl, 'Ann: % of time fishing', 0, 100, 10, a, v => { a = v; draw(); }, v => v + '%');
    slider(ctl, 'Bob: % of time fishing', 0, 100, 10, b, v => { b = v; draw(); }, v => v + '%');
    const draw = () => {
      const fish = 10 * (6 * a / 100 + 1 * b / 100), cloth = 10 * (3 * (1 - a / 100) + 2 * (1 - b / 100));
      bars(fig, [['Fish (plan)', fish, 'var(--a)', 0], ['Fish (both 50/50)', 35, 'var(--mut)'], ['Cloth (plan)', cloth, 'var(--b)'], ['Cloth (both 50/50)', 25, 'var(--mut)']], 70);
      read.innerHTML = `<p class="big">${fish > 35 && cloth > 25 ? 'Both goods up — gains from trade' : 'Not better on both goods yet'}</p><p>Ann: 6 fish or 3 cloth per hour. Bob: 1 fish or 2 cloth. Ann is better at both, yet Bob’s opportunity cost of cloth is lower (½ fish vs 2 fish).</p>`;
      if (fish > 35 && cloth > 25) done('Specialization by comparative advantage raised total output.');
    }; draw();
  } };

S.exchangeGains = { title: 'Voluntary exchange versus coercion', theory: 'In a voluntary exchange both parties expect to gain, or they would not trade. A coerced transfer benefits one party at the other’s expense (the hegemonic principle). Demonstrated preference shows gains only where choice is free.', task: 'Run 20 rounds of each and compare total utility.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let log = { vol: 0, coerce: 0, v: 0, c: 0 };
    const trade = forced => { const va = 5 + Math.random() * 10, vb = 5 + Math.random() * 10; // A values own apple va in pears; B values one pear vs apple
      if (!forced) { const ga = Math.random() * 10 - 5, gb = Math.random() * 10 - 5; if (ga > 0 && gb > 0) log.vol += ga + gb; log.v++; } else { const ga = Math.random() * 6 + 1, gb = -(Math.random() * 10 + 1); log.coerce += ga + gb; log.c++; } draw(); };
    btn(ctl, 'Offer 20 voluntary trades', () => { for (let i = 0; i < 20; i++) trade(false); });
    btn(ctl, 'Impose 20 forced transfers', () => { for (let i = 0; i < 20; i++) trade(true); }, 'ghost');
    btn(ctl, 'Reset', () => { log = { vol: 0, coerce: 0, v: 0, c: 0 }; draw(); }, 'ghost');
    const draw = () => { bars(fig, [['Voluntary: net gain', Math.max(0, log.vol), 'var(--c)'], ['Coerced: net change', Math.abs(log.coerce), log.coerce < 0 ? 'var(--a)' : 'var(--c)']], Math.max(50, log.vol, Math.abs(log.coerce)));
      read.innerHTML = `<p class="big">Voluntary ${fmt(log.vol)} · Coerced ${log.coerce < 0 ? '−' : ''}${fmt(Math.abs(log.coerce))}</p><p>Voluntary offers are refused unless both sides gain, so the total never falls. Forced transfers make the victim worse off; no one can show that the winner’s gain exceeds the loser’s loss.</p>`;
      if (log.v >= 20 && log.c >= 20) done('Compared contractual and hegemonic exchange.'); };
    draw();
  } };

S.moneyEmergence = { title: 'The emergence of money', theory: 'Traders who cannot find a double coincidence of wants accept the most marketable good to trade again. Each round, more people hold it, making it more marketable still, until one commodity becomes the general medium of exchange.', task: 'Run the market until one good is accepted by over 90% of traders.',
  mount(root, done) {
    const goods = ['Salt', 'Cattle', 'Silver', 'Fish', 'Cloth']; let sale = [0.3, 0.2, 0.35, 0.1, 0.15], round = 0, hist = [];
    const { ctl, fig, read } = layout(root); let speed = 0.25;
    slider(ctl, 'Speed of imitation', 0.05, 0.6, 0.05, speed, v => speed = v, v => fmt(v, 2));
    const step = () => { round++; const best = sale.indexOf(Math.max(...sale)); sale = sale.map((s, i) => s + speed * ((i === best ? 1 : 0) - s) * (0.5 + Math.random())); const t = sale.reduce((a, b) => a + b); sale = sale.map(s => s / t); hist.push([...sale]); draw(); };
    btn(ctl, 'Next trading round', step); btn(ctl, 'Run 10 rounds', () => { for (let i = 0; i < 10; i++) step(); }, 'ghost');
    btn(ctl, 'Restart', () => { sale = [0.3, 0.2, 0.35, 0.1, 0.15]; round = 0; hist = []; draw(); }, 'ghost');
    const cols = ['var(--b)', 'var(--mut)', 'var(--a)', 'var(--c)', '#8a6d3b'];
    const draw = () => { if (hist.length) chart(fig, goods.map((g, i) => ({ name: g, pts: hist.map((r, k) => [k + 1, r[i] * 100]), color: cols[i] })), { ymin: 0, ymax: 100, xl: 'round', yl: '% accepting' }); else bars(fig, goods.map((g, i) => [g, sale[i] * 100, cols[i], 0]), 100, '%');
      const m = Math.max(...sale), g = goods[sale.indexOf(m)]; read.innerHTML = `<p class="big">Round ${round}: ${g} accepted by ${fmt(m * 100)}%</p><p>No one decreed money. Each trader followed his own interest in acquiring the good easiest to resell.</p>`;
      if (m > 0.9) done(`${g} has become money.`); };
    watch(fig, draw);
  } };

S.speculation = { title: 'Speculation and the stock', theory: 'Sellers who hold back stock in expectation of higher prices form a reservation demand. Correct speculation spreads supply over time and moves prices toward the final price sooner; wrong speculation is penalized by losses.', task: 'Choose a reservation that keeps the price within 10% of the true future price in both periods.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let hold = 0, fore = 15;
    slider(ctl, 'Stock held back today (of 100)', 0, 60, 5, hold, v => { hold = v; draw(); }, v => v + ' units');
    slider(ctl, 'Speculators’ forecast of tomorrow’s price', 5, 25, 1, fore, v => { fore = v; draw(); }, v => '$' + v);
    const price = q => 30 - 0.25 * q; // demand each period, 2nd period no new supply
    const draw = () => { const p1 = price(100 - hold), p2 = price(hold), pl = Math.abs(p1 - p2) <= 0.1 * p2 + 0.01;
      bars(fig, [['Price today', p1, 'var(--a)', 2], ['Price tomorrow', p2, 'var(--b)', 2], ['Forecast', fore, 'var(--mut)']], 30, '');
      const profit = hold * (p2 - p1); read.innerHTML = `<p class="big">Speculators ${profit >= 0 ? 'gain' : 'lose'} $${fmt(Math.abs(profit), 0)}</p><p>Holding back stock raises today’s price and lowers tomorrow’s. The profitable amount is where the two prices meet (50 units); the forecast they act on decides whether they get there.</p>`;
      if (pl && hold > 0) done('Correct speculation evened out prices across time.'); };
    draw();
  } };

S.hayekTriangle = { title: 'Structure of production', theory: 'Production runs through stages from land and labor to consumer goods. Interest is the price spread between stages. Lower time preference (more saving) lowers interest and lengthens the structure: more stages, more capital, more output later.', task: 'Lower time preference until the structure has at least 7 stages.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let tp = 8;
    slider(ctl, 'Time preference / pure interest rate', 2, 15, 0.5, tp, v => { tp = v; draw(); }, v => fmt(v, 1) + '%');
    const draw = () => { const n = Math.round(3 + (15 - tp) * 0.45), out = 100 * Math.pow(1.06, n - 3), W = fig.clientWidth || 500, H = fig.clientHeight || 300;
      let s = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">`; const base = H - 40, bw = (W - 60) / n;
      for (let i = 0; i < n; i++) { const v = out / Math.pow(1 + tp / 100, n - 1 - i) * (i + 1) / n; const hh = v / (out * 1.1) * (base - 20); s += `<rect x="${40 + i * bw}" y="${base - hh}" width="${bw - 4}" height="${hh}" rx="3" fill="var(--a)" opacity="${0.35 + 0.65 * (i + 1) / n}"/>`; }
      s += `<text x="40" y="${H - 16}" class="lab">earliest stage (land, labor)</text><text x="${W - 10}" y="${H - 16}" text-anchor="end" class="lab">consumer goods</text></svg>`; fig.innerHTML = s;
      read.innerHTML = `<p class="big">${n} stages · output ${fmt(out)}</p><p>Each bar is the value of goods in process at a stage. The gap between bars is the interest return, about ${fmt(tp, 1)}% per stage.</p>`;
      if (n >= 7) done('Lower time preference lengthened the structure of production.'); };
    watch(fig, draw);
  } };

S.timeMarket = { title: 'The time market and the rate of interest', theory: 'Savers trade present goods for future goods; borrowers and capitalists demand present goods. Each person’s time preference schedule decides how much he supplies at each rate. The pure rate of interest clears this market.', task: 'Move the rate to where present goods supplied equal present goods demanded.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let r = 10, thrift = 1;
    const sav = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12], dem = [18, 16, 14, 12, 11, 10, 9, 8, 6, 4];
    slider(ctl, 'Interest rate', 0, 20, 0.5, r, v => { r = v; draw(); }, v => fmt(v, 1) + '%');
    slider(ctl, 'Society’s thriftiness (shifts time preference)', 0.5, 2, 0.1, thrift, v => { thrift = v; draw(); }, v => '×' + fmt(v, 1));
    const draw = () => { const sup = x => sav.filter(t => t / thrift <= x).length * 10, de = x => dem.filter(t => t >= x).length * 10;
      const S1 = [], D1 = []; for (let x = 0; x <= 20; x += 0.5) { S1.push([sup(x), x]); D1.push([de(x), x]); }
      chart(fig, [{ name: 'Supply of present goods (savers)', pts: S1, color: C.c, step: true }, { name: 'Demand for present goods', pts: D1, color: C.a, step: true }], { xmin: 0, xmax: 100, ymin: 0, ymax: 20, xl: 'present goods', yl: 'rate %', hlines: [{ y: r, label: fmt(r, 1) + '%' }] });
      const s = sup(r), d = de(r); read.innerHTML = `<p class="big">Supplied ${s} · demanded ${d}</p><p>${s === d ? 'The time market clears: this is the pure rate.' : s > d ? 'Excess saving: the rate falls.' : 'Excess demand: the rate rises.'} Raise thriftiness to see the rate fall.</p>`;
      if (s === d && s > 0) done('Found the market rate of interest.'); };
    watch(fig, draw);
  } };

S.dmvp = { title: 'Discounted marginal value product', theory: 'A firm hires units of a factor while the marginal value product, discounted for the time until sale, exceeds its price. With other factors fixed, marginal physical product first rises then falls (law of returns).', task: 'Hire the number of workers that maximizes the firm’s net return.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let n = 3, w = 40, price = 5, i = 5;
    const tp = k => 30 * k + 6 * k * k - 0.6 * k * k * k; // total product
    slider(ctl, 'Workers hired', 1, 10, 1, n, v => { n = v; draw(); });
    slider(ctl, 'Wage per worker', 10, 120, 5, w, v => { w = v; draw(); }, v => '$' + v);
    slider(ctl, 'Product price', 1, 10, 0.5, price, v => { price = v; draw(); }, v => '$' + fmt(v, 1));
    slider(ctl, 'Interest (discount)', 0, 20, 1, i, v => { i = v; draw(); }, v => v + '%');
    const draw = () => { const mp = k => tp(k) - tp(k - 1), dm = k => mp(k) * price / (1 + i / 100); const pts = [], ap = [];
      for (let k = 1; k <= 10; k++) { pts.push([k, dm(k)]); ap.push([k, tp(k) / k * price / (1 + i / 100)]); }
      const net = k => tp(k) * price / (1 + i / 100) - k * w; let best = 1; for (let k = 1; k <= 10; k++) if (net(k) > net(best)) best = k;
      chart(fig, [{ name: 'DMVP of marginal worker', pts, color: C.a, dots: true }, { name: 'Average (discounted)', pts: ap, color: C.d, dash: true }], { xl: 'workers', yl: '$', hlines: [{ y: w, label: 'wage $' + w }], marks: [{ x: n, label: 'hired' }], ymin: Math.min(0, ...pts.map(p => p[1])) });
      read.innerHTML = `<p class="big">Net return $${fmt(net(n))} (best: ${best} workers, $${fmt(net(best))})</p><p>The marginal worker adds ${fmt(mp(n), 1)} units worth $${fmt(dm(n), 1)} today. Hire while DMVP ≥ wage.</p>`;
      if (n === best) done('Hiring stops where DMVP meets the wage.'); };
    watch(fig, draw);
  } };

S.capitalization = { title: 'Capitalization and rent', theory: 'The price of a durable asset (land, a machine) tends toward the sum of its expected future rents discounted at the rate of interest. Rents are imputed; the asset’s price follows.', task: 'Find the price of land yielding $100 a year forever at 5% (answer: $2,000).',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let rent = 100, r = 8, yrs = 50;
    slider(ctl, 'Annual rent', 10, 300, 10, rent, v => { rent = v; draw(); }, v => '$' + v);
    slider(ctl, 'Interest rate', 1, 15, 0.5, r, v => { r = v; draw(); }, v => fmt(v, 1) + '%');
    slider(ctl, 'Years of service (100 = perpetual)', 1, 100, 1, yrs, v => { yrs = v; draw(); }, v => v === 100 ? '∞' : v + ' y');
    const draw = () => { const pts = []; let tot = 0; const N = yrs === 100 ? 400 : yrs; for (let t = 1; t <= Math.min(N, 60); t++) pts.push([t, rent / Math.pow(1 + r / 100, t)]); for (let t = 1; t <= N; t++) tot += rent / Math.pow(1 + r / 100, t);
      chart(fig, [{ name: 'Present value of each year’s rent', pts, color: C.b }], { xl: 'year', yl: '$' });
      read.innerHTML = `<p class="big">Capital value $${fmt(tot)}</p><p>Distant rents are worth little today. A perpetual rent is capitalized at rent ÷ rate.</p>`;
      if (Math.abs(tot - 2000) < 30 && rent === 100) done('Correct: $100 ÷ 5% = $2,000.'); };
    watch(fig, draw);
  } };

S.entrepreneur = { title: 'Entrepreneurship: buy factors, forecast prices', theory: 'The entrepreneur buys factors at known prices to sell the product later at an uncertain price. Profits reward forecasts better than the market’s; losses penalize worse ones and shift resources away.', task: 'Finish 8 rounds with a positive cumulative profit.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let q = 10, round = 0, cash = 0, hist = [[0, 0]], price = 10, trend = 0.4;
    slider(ctl, 'Units to produce this round (cost $8 each)', 0, 30, 1, q, v => q = v, v => v + ' units');
    const info = h('p', { class: 'note' }); ctl.append(info);
    btn(ctl, 'Produce and sell', () => { if (round >= 8) return; round++; trend += (Math.random() - 0.5) * 0.6; price = Math.max(4, price + trend + (Math.random() - 0.5) * 2); const demandCut = q * 0.05; const sell = price - demandCut; cash += q * (sell - 8); hist.push([round, cash]); draw(); });
    btn(ctl, 'New game', () => { round = 0; cash = 0; hist = [[0, 0]]; price = 10; trend = 0.4; draw(); }, 'ghost');
    const draw = () => { info.textContent = `Last price $${fmt(price, 2)}. Recent trend ${trend > 0 ? 'rising' : 'falling'}. Selling many units lowers your price a little.`;
      chart(fig, [{ name: 'Cumulative profit', pts: hist, color: cash >= 0 ? C.c : C.a, dots: true }], { xmin: 0, xmax: 8, xl: 'round', yl: '$' });
      read.innerHTML = `<p class="big">Round ${round}/8 · ${cash >= 0 ? 'profit' : 'loss'} $${fmt(Math.abs(cash))}</p><p>Your costs were certain; the selling price was not. That uncertainty is the entrepreneurial function.</p>`;
      if (round === 8 && cash > 0) done('You out-forecast the market.'); };
    watch(fig, draw);
  } };

S.cartel = { title: 'Cartel instability', theory: 'A cartel restricts output to raise price. But each member gains by secretly producing more at the high price, and outsiders are drawn in. Without state enforcement the cartel erodes toward the competitive outcome.', task: 'Let members cheat and watch the cartel price collapse below $12.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let cheat = 0, entry = 0;
    slider(ctl, 'Members exceeding quota', 0, 5, 1, cheat, v => { cheat = v; draw(); }, v => v + ' of 5');
    slider(ctl, 'New entrants', 0, 5, 1, entry, v => { entry = v; draw(); });
    const draw = () => { const quota = 6, q = 5 * quota + cheat * 6 + entry * 8, p = Math.max(2, 40 - 0.5 * q), cost = 6;
      const loyal = quota * (p - cost), cheater = (quota + 6) * (p - cost);
      bars(fig, [['Market price', p, 'var(--a)', 1], ['Profit of a loyal member', loyal, 'var(--mut)'], ['Profit of a cheater', cheater, 'var(--b)'], ['Profit if nobody cheated', quota * (25 - cost), 'var(--c)']], 160);
      read.innerHTML = `<p class="big">Total output ${q} · price $${fmt(p, 1)}</p><p>As long as the price is above cost, a cheater earns more than a loyal member, so the pressure to cheat never stops.</p>`;
      if (p < 12) done('The voluntary cartel collapsed.'); };
    draw();
  } };

S.cantillon = { title: 'Cantillon effects: who gets new money first', theory: 'New money enters at particular points: the mint, the banks, government contractors. The first receivers spend it at old prices; prices rise as it spreads; the last receivers and fixed incomes buy at higher prices and lose.', task: 'Inject money and follow it until all six groups have received it.',
  mount(root, done) {
    const groups = ['Bank / mint', 'Govt. contractors', 'Their suppliers', 'Shopkeepers', 'Wage earners', 'Pensioners (fixed)'];
    const { ctl, fig, read } = layout(root); let step = 0, inj = 20;
    slider(ctl, 'New money injected (% of stock)', 5, 50, 5, inj, v => { inj = v; step = 0; draw(); }, v => v + '%');
    btn(ctl, 'Next round of spending', () => { if (step < groups.length) step++; draw(); }); btn(ctl, 'Reset', () => { step = 0; draw(); }, 'ghost');
    const draw = () => { const pl = 100 * (1 + inj / 100 * step / groups.length);
      const rows = groups.map((g, i) => { const got = i < step; const inc = got ? 100 * (1 + inj / 100 * (groups.length - i) / groups.length * 1.2) : 100; const real = (i === groups.length - 1 ? 100 : inc) / pl * 100; return [g, real, real >= 100 ? 'var(--c)' : 'var(--a)', 0]; });
      bars(fig, rows, 140, ''); read.innerHTML = `<p class="big">Price level ${fmt(pl)} · round ${step}/${groups.length}</p><p>Bars show each group’s real income (100 = before injection). Early receivers gain; those reached last, or never, lose.</p>`;
      if (step === groups.length) done('Traced the redistribution of new money.'); };
    draw();
  } };

S.abct = { title: 'The Austrian business cycle', theory: 'Bank credit expansion pushes the loan rate below the rate set by time preference. Entrepreneurs start longer projects than real savings can complete. When credit stops, the malinvestments are revealed: the bust is the necessary liquidation.', task: 'Run a credit expansion and see the boom turn to bust.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let credit = 4, stopAt = 8, data = [];
    slider(ctl, 'Credit expansion (% per period)', 0, 10, 1, credit, v => { credit = v; run(); }, v => v + '%');
    slider(ctl, 'Period when expansion stops', 4, 14, 1, stopAt, v => { stopAt = v; run(); });
    const run = () => { data = []; let nat = 6, mal = 0, out = 100; for (let t = 0; t <= 20; t++) { const c = t < stopAt ? credit : 0; const loan = Math.max(0.5, nat - c * 0.8); if (c > 0) { mal += c; out += c * 0.8; } else if (mal > 0) { const cut = Math.min(mal, 6); mal -= cut; out -= cut * 1.1; } else out += 0.8; data.push({ t, loan, mal, out, nat }); } draw(); };
    const draw = () => { chart(fig, [{ name: 'Output', pts: data.map(d => [d.t, d.out]), color: C.a }, { name: 'Malinvestment (×5)', pts: data.map(d => [d.t, 100 + d.mal * 5]), color: C.b, dash: true }], { ymin: 80, xl: 'period', yl: 'index', marks: [{ x: stopAt, label: 'credit stops' }] });
      const peak = Math.max(...data.map(d => d.out)), trough = Math.min(...data.filter(d => d.t >= stopAt).map(d => d.out));
      read.innerHTML = `<p class="big">Loan rate ${fmt(data[1].loan, 1)}% vs natural 6%</p><p>Boom peak ${fmt(peak)}; bust trough ${fmt(trough)}. ${credit ? 'The longer and larger the expansion, the deeper the liquidation.' : 'No credit expansion: steady growth from real saving.'}</p>`;
      if (credit >= 3 && peak - trough > 8) done('Credit boom ended in bust.'); };
    watch(fig, run);
  } };

S.gresham = { title: 'Gresham’s law and debasement', theory: 'When the law fixes an exchange rate between two moneys, the one overvalued by law drives the undervalued one out of circulation: people spend the “bad” money and hoard or export the “good”.', task: 'Set the legal ratio far enough from the market ratio that one coin disappears from circulation.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let legal = 15, market = 15.5, debase = 0;
    slider(ctl, 'Legal ratio silver : gold', 10, 20, 0.5, legal, v => { legal = v; draw(); }, v => fmt(v, 1) + ' : 1');
    slider(ctl, 'Market ratio silver : gold', 10, 20, 0.5, market, v => { market = v; draw(); }, v => fmt(v, 1) + ' : 1');
    slider(ctl, 'Debasement of silver coin (%)', 0, 50, 5, debase, v => { debase = v; draw(); }, v => v + '%');
    const draw = () => { const eff = market / (1 - debase / 100); const gap = (eff - legal) / legal; const gold = Math.max(0, Math.min(100, 50 + gap * 400)), silver = 100 - gold;
      bars(fig, [['Gold coins in circulation', gold, 'var(--b)'], ['Silver coins in circulation', silver, 'var(--mut)']], 100, '%');
      read.innerHTML = `<p class="big">${Math.abs(gap) < 0.02 ? 'Both circulate' : gap > 0 ? 'Silver undervalued: silver leaves' : 'Gold undervalued: gold leaves'}</p><p>Debasement lowers the metal content of a coin while the law keeps its face value, making it the overvalued “bad” money.</p>`;
      if (gold < 5 || silver < 5) done('Bad money drove out good.'); };
    draw();
  } };

S.priceControl = { title: 'Price controls: maximum and minimum prices', theory: 'A maximum price below the market price raises quantity demanded and lowers quantity supplied: shortages, queues and rationing. A minimum price (or minimum wage) above it creates unsold surpluses (or unemployment).', task: 'Impose a control that causes a shortage, then one that causes a surplus.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let p = 10; const seen = { s: 0, u: 0 };
    slider(ctl, 'Legally fixed price', 2, 18, 0.5, p, v => { p = v; draw(); }, v => '$' + fmt(v, 1));
    const D = x => 100 - 5 * x, Sp = x => 5 * x; // eq 10
    const draw = () => { const dp = [], sp = []; for (let x = 0; x <= 20; x++) { dp.push([D(x), x]); sp.push([Sp(x), x]); }
      chart(fig, [{ name: 'Demand', pts: dp, color: C.a }, { name: 'Supply', pts: sp, color: C.b }], { xmin: 0, xmax: 100, ymin: 0, ymax: 20, xl: 'quantity', yl: 'price', hlines: [{ y: p, label: 'controlled $' + fmt(p, 1) }] });
      const d = D(p), s = Sp(p); if (d > s + 4) seen.s = 1; if (s > d + 4) seen.u = 1;
      read.innerHTML = `<p class="big">${d > s ? 'Shortage of ' + fmt(d - s) : s > d ? 'Surplus of ' + fmt(s - d) : 'No distortion'} (traded ${fmt(Math.min(d, s))})</p><p>The market price is $10. Only the smaller of demand and supply can change hands; the rest is a queue or an unsold pile.</p>`;
      if (seen.s && seen.u) done('Saw both shortage and surplus.'); };
    watch(fig, draw);
  } };

S.taxation = { title: 'Taxation and the production structure', theory: 'Taxes transfer resources from producers to the state. An income tax lowers the reward for saving and work; because it falls on income already low in value at the margin, it reduces saving more than consumption and shortens the structure of production.', task: 'Raise the tax rate and see how capital accumulation responds.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let t = 20; const seen = new Set();
    slider(ctl, 'Income tax rate', 0, 70, 5, t, v => { t = v; draw(); }, v => v + '%');
    const draw = () => { const pts = [], base = []; let k = 100, k0 = 100; for (let y = 0; y <= 20; y++) { pts.push([y, k]); base.push([y, k0]); const inc = k * 0.1, net = inc * (1 - t / 100); const sr = 0.3 * Math.pow(1 - t / 100, 0.6); k += net * sr - k * 0.02; k0 += inc * 0.3 - k0 * 0.02; }
      chart(fig, [{ name: 'Capital with tax', pts, color: C.a }, { name: 'No tax', pts: base, color: C.d, dash: true }], { xl: 'year', yl: 'capital stock' });
      seen.add(t >= 40 ? 'hi' : t <= 10 ? 'lo' : 'mid');
      read.innerHTML = `<p class="big">After 20 years: ${fmt(pts[20][1])} vs ${fmt(base[20][1])} untaxed</p><p>Revenue is spent by the state on its own ends. The lost capital means lower real wages later.</p>`;
      if (seen.has('hi') && seen.has('lo')) done('Compared low and high taxation.'); };
    watch(fig, draw);
  } };

S.tradeBalance = { title: 'Mercantilism and the price-specie flow', theory: 'Mercantilists sought a permanent export surplus to pile up gold. But specie inflows raise domestic prices and lower them abroad, so exports fall and imports rise until the balance reverses: the surplus cannot last (Cantillon, Hume).', task: 'Force a big export surplus and watch it correct itself.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let sub = 30;
    slider(ctl, 'Export subsidies / import bans (strength)', 0, 60, 5, sub, v => { sub = v; draw(); });
    const draw = () => { const g = [], pr = [], bal = []; let gold = 100, gf = 100; for (let t = 0; t <= 24; t++) { const p = gold / 100, pf = gf / 100; const b = sub * Math.pow(0.85, t) + 60 * (pf - p); gold += b * 0.3; gf -= b * 0.3; g.push([t, gold]); pr.push([t, p * 100]); bal.push([t, 100 + b]); }
      chart(fig, [{ name: 'Home gold stock', pts: g, color: C.b }, { name: 'Home price level', pts: pr, color: C.a }, { name: 'Trade balance (+100)', pts: bal, color: C.d, dash: true }], { xl: 'year', yl: 'index' });
      const final = bal[24][1] - 100; read.innerHTML = `<p class="big">Gold peaks at ${fmt(Math.max(...g.map(x => x[1])))} and the balance turns ${final < 0 ? 'negative' : 'back toward zero'}</p><p>The gold gained raises prices at home: the extra money buys nothing extra.</p>`;
      if (sub >= 30) done('The trade surplus corrected through prices.'); };
    watch(fig, draw);
  } };

S.probability = { title: 'Class probability versus case probability', theory: 'For a class of events (dice, mortality) we know the frequency of the whole class but nothing about each case; that risk can be insured. For a unique case (an election, a new product) we know some factors but not all; no frequency exists and the judgment is the entrepreneur’s understanding, not a number.', task: 'Roll the die 200 times and see the frequency settle; then try to “compute” the case event.',
  mount(root, done) {
    const { ctl, fig, read } = layout(root); let rolls = [], hist = [], caseSeen = false;
    const check = () => { if (caseSeen && rolls.length >= 200) done('Distinguished class from case probability.'); };
    btn(ctl, 'Roll the die 50 times', () => { for (let i = 0; i < 50; i++) { rolls.push(1 + Math.floor(Math.random() * 6)); hist.push([rolls.length, rolls.filter(r => r === 6).length / rolls.length * 100]); } draw(); });
    btn(ctl, 'Try to compute: will the new product succeed?', () => { caseSeen = true; read.innerHTML = '<p class="big">No frequency to compute</p><p>This launch happens once. Its success depends on unique factors: rivals’ plans, tastes, timing. Mises calls this <b>case probability</b>: entrepreneurs judge it by understanding, and profit or loss shows who judged better.</p>'; check(); }, 'ghost');
    const draw = () => { chart(fig, [{ name: 'Share of sixes so far', pts: hist.length ? hist : [[0, 0]], color: C.a }], { ymin: 0, ymax: 40, xl: 'rolls', yl: '%', hlines: [{ y: 100 / 6, label: '1/6 = 16.7%' }] });
      read.innerHTML = `<p class="big">${rolls.length} rolls · sixes ${rolls.length ? fmt(rolls.filter(r => r === 6).length / rolls.length * 100, 1) : 0}%</p><p>Class probability: the share converges on 1/6, yet nothing tells you the next roll. Insurers price such risks.</p>`; check(); };
    watch(fig, draw);
  } };

S.calculation = { title: 'Economic calculation: market vs socialist planner', theory: 'To know which way of producing a good wastes fewer resources, inputs must be reduced to a common unit. Market prices for the means of production do this. A socialist planner, without private ownership of the means of production, has only physical quantities and cannot tell which plan is cheaper (Human Action, ch. XXVI).', task: 'Pick the cheaper bridge design using market prices, then try again as the planner.',
  mount(root, done) {
    const plans = [{ n: 'Steel bridge', q: { steel: 120, concrete: 40, labor: 900, energy: 300 } }, { n: 'Concrete bridge', q: { steel: 30, concrete: 260, labor: 1300, energy: 180 } }, { n: 'Timber bridge', q: { steel: 10, concrete: 20, labor: 1600, energy: 90, timber: 400 } }];
    const prices = { steel: 900, concrete: 120, labor: 40, energy: 60, timber: 55 }; let socialist = false; const picked = { m: false, s: false };
    const { ctl, fig, read } = layout(root);
    const mode = btn(ctl, 'Switch to socialist planner (no market for inputs)', () => { socialist = !socialist; mode.textContent = socialist ? 'Switch back to the market economy' : 'Switch to socialist planner (no market for inputs)'; draw(); });
    btn(ctl, 'Shock: steel becomes scarce', () => { prices.steel *= 1.8; draw(); }, 'ghost');
    const choice = h('div', { class: 'opts' }); ctl.append(choice);
    const cost = p => Object.entries(p.q).reduce((a, [k, v]) => a + v * prices[k], 0);
    const pick = p => { const best = plans.reduce((a, b) => cost(a) < cost(b) ? a : b);
      if (socialist) { picked.s = true; read.innerHTML = '<p class="big">Was that right? The planner cannot know.</p><p>Tons of steel, cubic meters of concrete and hours of labor cannot be added together. Without prices for the means of production there is no way to tell which plan uses less of society’s scarce resources.</p>'; }
      else { if (p === best) picked.m = true; read.innerHTML = p === best ? `<p class="big">Correct: ${p.n} costs least ($${fmt(cost(p))})</p><p>Prices made every input comparable in one unit.</p>` : `<p class="big">Not the cheapest</p><p>${best.n} costs $${fmt(cost(best))}. Read the totals.</p>`; }
      if (picked.m && picked.s) done('You saw why calculation needs market prices.'); };
    const draw = () => {
      fig.innerHTML = `<div class="scroll"><table><thead><tr><th>Input</th>${plans.map(p => `<th>${p.n}</th>`).join('')}</tr></thead><tbody>${Object.keys(prices).map(k => `<tr><td>${k}${socialist ? '' : ` <span class="meta">@ $${fmt(prices[k])}</span>`}</td>${plans.map(p => `<td class="n">${p.q[k] || 0}</td>`).join('')}</tr>`).join('')}<tr><td><b>Total cost</b></td>${plans.map(p => `<td class="n"><b>${socialist ? '?' : '$' + fmt(cost(p))}</b></td>`).join('')}</tr></tbody></table></div>`;
      choice.innerHTML = ''; plans.forEach(p => btn(choice, 'Build: ' + p.n, () => pick(p), 'ghost sm'));
      if (!read.innerHTML) read.innerHTML = '<p>Choose a design.</p>';
    };
    draw();
  } };

S.regression = { title: 'The regression theorem', theory: 'People demand money today because of the purchasing power it had yesterday; that purchasing power rested on the day before, back to the day the good was first used as a medium of exchange, when its value came only from its use as a commodity (Human Action, ch. XVII).', task: 'Trace the purchasing power of gold back to its origin as a commodity.',
  mount(root, done) {
    const steps = [['Today', 'You accept gold coins because you expect them to buy what they bought yesterday.'], ['Yesterday', 'Yesterday’s purchasing power depended on the demand for money the day before.'], ['Decades ago', 'Each day’s value of money rests on the previous day’s experience of its prices.'], ['First day of indirect exchange', 'Gold was first accepted in exchange because it was already valued.'], ['Before money', 'Gold’s value came only from direct use: ornament, craft. Here the regress ends: money must begin as a commodity.']];
    const { ctl, fig, read } = layout(root); let i = 0;
    btn(ctl, 'Go one step further back', () => { if (i < steps.length - 1) i++; draw(); }); btn(ctl, 'Restart', () => { i = 0; draw(); }, 'ghost');
    const draw = () => { fig.innerHTML = '<div class="ladder">' + steps.map((s, k) => `<div class="rung ${k <= i ? 'on' : ''} ${k === i ? 'mu' : ''}"><b>${k + 1}</b><span>${s[0]}</span>${k === i ? '<em>you are here</em>' : ''}</div>`).join('') + '</div>';
      read.innerHTML = `<p class="big">${steps[i][0]}</p><p>${steps[i][1]}</p>`; if (i === steps.length - 1) done('Purchasing power regresses to a commodity origin.'); };
    draw();
  } };

S.interventionism = { title: 'The interventionist spiral', theory: 'A single intervention fails by its own standards and creates new problems. The government must either repeal it or add more controls, step by step, until the whole economy is controlled. Mises’ example is a price ceiling on milk (Human Action, chs. XXVII–XXX).', task: 'Play the government through the milk example and reach an outcome.',
  mount(root, done) {
    const steps = [
      { s: 'Milk is expensive. The government sets a maximum price below the market price.', a: ['Keep the ceiling', 'Repeal it'] },
      { s: 'Marginal dairy farmers lose money and sell their cows for meat. Milk is scarcer than before.', a: ['Cap the prices of feed and labor too', 'Repeal all controls'] },
      { s: 'Feed producers cut output; capital and labor move to uncontrolled industries.', a: ['Control those industries as well', 'Repeal all controls'] },
      { s: 'Every price is fixed; the government decides what is produced, how and for whom.', a: [] }];
    const { ctl, fig, read } = layout(root); let i = 0, out = null;
    const draw = () => { fig.innerHTML = '<div class="ladder">' + steps.map((x, k) => `<div class="rung ${k <= i ? 'on' : ''} ${k === i && !out ? 'mu' : ''}"><b>${k + 1}</b><span>${x.s}</span></div>`).join('') + '</div>';
      ctl.innerHTML = '';
      if (!out && !steps[i].a.length) { out = '<p class="big">Outcome: socialism of the German pattern</p><p>Every price is set by decree; the market is gone in all but name. Interventionism was not a stable middle way.</p>'; done('Followed interventionism to its end.'); }
      if (out) { read.innerHTML = out; btn(ctl, 'Play again', () => { i = 0; out = null; draw(); }, 'ghost'); return; }
      steps[i].a.forEach((t, k) => btn(ctl, t, () => { if (k === 1) { out = '<p class="big">Outcome: back to the market</p><p>Prices rise to clear the market and supply recovers. The only alternative to the spiral is repeal.</p>'; done('Chose to return to the market.'); } else i++; draw(); }, k ? 'ghost' : ''));
      read.innerHTML = '<p>What will you do?</p>'; };
    draw();
  } };
}
