// Retrieval-augmented generation over the corpus.
// Retrieval: BM25 over ~150-word passages (with page + chapter citations), built in the browser.
// Generation: Claude via the artifact "sample" capability when hosted on claude.ai,
// or via the Anthropic SDK with the reader's own API key when run locally; otherwise extractive.
{
const STOP = new Set('a an the and or of to in on at by for with from as is are was were be been being it its this that these those which who whom whose what when where why how not no but if then than so such into upon also there their they them he his him she her we our you your i me my do does did done have has had can could would should will shall may might must one ones other others more most much many any some all each every only own same very just over under between because about after before during while through against again further here out up down off nor too'.split(' '));
const tok = s => (s.toLowerCase().normalize('NFKD').replace(/[^a-z0-9\s-]/g, ' ').match(/[a-z][a-z0-9-]{1,}/g) || []).filter(w => !STOP.has(w)).map(stem);
function stem(w) { if (w.length > 5) { for (const suf of ['ations', 'ation', 'ings', 'ing', 'ness', 'ments', 'ment', 'ities', 'ity', 'ies', 'ed', 'es', 's']) if (w.endsWith(suf) && w.length - suf.length >= 4) return w.slice(0, -suf.length); } else if (w.length > 3 && w.endsWith('s')) return w.slice(0, -1); return w; }

const R = window.RAG = { ready: false };
R.build = function (lib) {
  const P = []; // passages: [pageIdx, text]
  lib.pages.forEach((pg, pi) => { const words = pg[4].split(/\s+/); for (let i = 0; i < words.length; i += 120) { P.push([pi, words.slice(Math.max(0, i - 20), i + 150).join(' ')]); if (i + 150 >= words.length) break; } });
  const df = new Map(), docs = P.map(p => { const t = tok(p[1]); const tf = new Map(); for (const w of t) tf.set(w, (tf.get(w) || 0) + 1); for (const w of tf.keys()) df.set(w, (df.get(w) || 0) + 1); return { tf, len: t.length }; });
  const avg = docs.reduce((a, d) => a + d.len, 0) / docs.length, N = docs.length;
  const inv = new Map(); docs.forEach((d, i) => { for (const [w, f] of d.tf) { let a = inv.get(w); if (!a) inv.set(w, a = []); a.push(i, f); } });
  Object.assign(R, { lib, P, docs, df, inv, avg, N, ready: true });
};
R.idf = w => { const n = R.df.get(w) || 0; return Math.log(1 + (R.N - n + 0.5) / (n + 0.5)); };
R.search = function (q, k = 8, filter) {
  const terms = [...new Set(tok(q))]; const sc = new Map(), k1 = 1.4, b = 0.75;
  for (const w of terms) { const post = R.inv.get(w); if (!post) continue; const idf = R.idf(w); for (let i = 0; i < post.length; i += 2) { const d = post[i], f = post[i + 1], L = R.docs[d].len; sc.set(d, (sc.get(d) || 0) + idf * f * (k1 + 1) / (f + k1 * (1 - b + b * L / R.avg))); } }
  // phrase bonus
  const ql = q.toLowerCase().trim(); const out = [];
  for (const [d, s] of sc) { const pg = R.lib.pages[R.P[d][0]]; if (filter && !filter(pg)) continue; out.push([d, s + (ql.length > 6 && R.P[d][1].toLowerCase().includes(ql) ? 4 : 0)]); }
  out.sort((a, b) => b[1] - a[1]);
  const seen = new Set(), res = [];
  for (const [d, s] of out) { const pi = R.P[d][0]; if (seen.has(pi)) continue; seen.add(pi); res.push({ pi, page: R.lib.pages[pi], text: R.P[d][1], score: s, terms }); if (res.length >= k) break; }
  return res;
};
R.cite = pg => { const b = R.lib.books[pg[0]]; return `${b.short}, p. ${pg[2]}`; };
R.bestSentences = function (text, terms, n = 2) {
  const ss = text.match(/[^.!?]+[.!?]+/g) || [text]; const tset = new Set(terms);
  return ss.map((s, i) => [i, s.trim(), tok(s).filter(w => tset.has(w)).length / Math.sqrt(1 + s.length / 120)]).sort((a, b) => b[2] - a[2]).slice(0, n).sort((a, b) => a[0] - b[0]).map(x => x[1]);
};

// ---- generation ----
let samplePromise = null;
R.sampler = () => samplePromise || (samplePromise = (window.claude && window.claude.use ? window.claude.use('sample').catch(() => null) : Promise.resolve(null)));
R.apiKey = () => { try { return localStorage.getItem('praxlab.key') || ''; } catch { return ''; } };
const SYS = 'You are a tutor in Austrian economics. Answer ONLY from the numbered source passages, which come from Ludwig von Mises\'s "Human Action" (HA) and Murray Rothbard\'s "Man, Economy, and State with Power and Market" (MES) and "Economic Thought Before Adam Smith" (HET-I). Some HA passages come from OCR and contain scanning errors; read through them. Cite every claim inline as [n] using the passage numbers. If the passages do not contain the answer, say so plainly. Explain clearly for a student, then end with one short practice question.';
R.prompt = (q, hits) => `${SYS}\n\nSOURCE PASSAGES\n${hits.map((h, i) => `[${i + 1}] (${R.cite(h.page)}; ${R.chapterTitle(h.page[3])})\n${h.text}`).join('\n\n')}\n\nQUESTION: ${q}`;
R.chapterTitle = id => { for (const b of R.lib.books) for (const c of b.chapters) if (c.id === id) return c.title; return ''; };
R.generate = async function (q, hits, onText, signal) {
  const sample = await R.sampler();
  if (sample) {
    const tools = [{ name: 'search_library', description: 'Search Human Action and the two Rothbard books for more passages. Returns passages with citations; cite them as [S#].', inputSchema: { type: 'object', properties: { query: { type: 'string' } }, required: ['query'] },
      execute: ({ query }) => R.search(query, 4).map((h, i) => `[S${i + 1}] (${R.cite(h.page)}) ${h.text.slice(0, 900)}`).join('\n\n') }];
    const r = await sample(R.prompt(q, hits), { onText: ({ text }) => onText(text), signal, tools, modelTier: 'default', cache: false });
    return r.text;
  }
  const key = R.apiKey();
  if (key) {
    const { default: Anthropic } = await import('https://cdn.jsdelivr.net/npm/@anthropic-ai/sdk/+esm');
    const client = new Anthropic({ apiKey: key, dangerouslyAllowBrowser: true });
    const stream = client.beta.messages.stream({ model: 'claude-opus-5-5', max_tokens: 16000, thinking: { type: 'adaptive' }, betas: ['server-side-fallback-2026-07-01'], fallbacks: 'default', messages: [{ role: 'user', content: R.prompt(q, hits) }] }, { signal });
    let acc = ''; stream.on('text', d => { acc += d; onText(acc); });
    const msg = await stream.finalMessage();
    if (msg.stop_reason === 'refusal') throw new Error('Claude declined this request.');
    return acc;
  }
  return null; // caller falls back to extractive answer
};
}
