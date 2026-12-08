# Praxeology Lab

A training simulator for Austrian economics built on Murray Rothbard's
*Man, Economy, and State with Power and Market* (MES, 1,355 text pages) and
*Economic Thought Before Adam Smith* (HET-I, 477 text pages).

- **Theories**: each of the 36 chapters lists the theories it develops, with section links.
- **Simulations**: 19 interactive models (value scale, Crusoe capital formation, Böhm-Bawerk horse market,
  comparative advantage, emergence of money, speculation, structure of production, time market, DMVP,
  capitalization, entrepreneurship, cartels, Cantillon effects, business cycle, Gresham's law, price controls,
  taxation, price-specie flow, voluntary vs coerced exchange). Each has a training task.
- **Every page**: read every page of every chapter, with a fill-in-the-blank drill generated from that page,
  and "Explain this page with Claude".
- **Ask the library (RAG)**: BM25 retrieval over ~5,900 passages with page citations; the retrieved passages
  are sent to Claude, which answers only from them and can call a `search_library` tool for more.
- **Progress** tracking in the browser.

## Run it locally

```bash
# 1. put the PDFs in ./pdfs (file names as in pipeline/books.json)
python3 pipeline/build_corpus.py --pdf-dir pdfs --out site/data/corpus.json   # needs poppler-utils (pdftotext)
# 2. serve the site
cd site && python3 -m http.server 8000   # open http://localhost:8000
```

Generated answers: on claude.ai the page asks Claude directly. Locally, paste an Anthropic API key on the Ask page
(kept in your browser only); without one you get extractive answers from the retrieved passages.

## Adding another book (e.g. Mises, *Human Action*)

1. Get the PDF (the Mises Institute publishes it free at mises.org).
2. Add an entry to `pipeline/books.json`: `id`, `file`, `title`, `short`, `author`, `offset`
   (PDF page number minus printed page number), `end` (last printed text page), `runningHeads`,
   and `chapters` (`key`, `num`, `part`, `title`, `start` printed page).
3. Re-run `build_corpus.py`. Add curated theories/sims for the new chapter ids in `site/js/content.js`
   (ids are `<book id>-<chapter key>`); pages, drills, search and Claude answers work without that step.
