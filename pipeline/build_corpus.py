#!/usr/bin/env python3
"""Build the Praxeology Lab corpus from the source PDFs.

Usage:
  python3 pipeline/build_corpus.py --pdf-dir /path/to/pdfs --out site/data/corpus.json

Each book is described in pipeline/books.json (file name, page offset, chapter
starts). To add a new book (e.g. Human Action) add an entry there and re-run.
Requires `pdftotext` (poppler-utils).
"""
import argparse, json, re, subprocess, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def extract_pages(pdf):
    txt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True, check=True).stdout
    return txt.split('\f')

def clean(page, running_heads, head_re=None, ocr=False):
    lines = [l.rstrip() for l in page.split('\n')]
    out = []
    for i, l in enumerate(lines):
        s = l.strip()
        if not s:
            out.append(''); continue
        if re.fullmatch(r'[\divxlc]{1,5}', s):            # bare page numbers
            continue
        if (i < 4 or i > len(lines) - 4) and (any(s.startswith(h) for h in running_heads) or (head_re and re.match(head_re, s))):
            continue
        out.append(s)
    text = '\n'.join(out)
    text = re.sub(r'(\w)-\n(\w)', r'\1\2', text)           # de-hyphenate
    text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)           # unwrap lines
    text = re.sub(r'\n{2,}', '\n\n', text)
    text = re.sub(r'[ \t]{2,}', ' ', text)
    if ocr:  # join OCR-split words such as 'T h e' and fix common misreads
        text = re.sub(r'\b([A-Z])((?: [a-z]){1,})\b', lambda m: m.group(1) + m.group(2).replace(' ', ''), text)
        text = text.replace('wouId', 'would').replace('IabO', 'labo').replace('~', '')
    return text.strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf-dir', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--books', default=os.path.join(HERE, 'books.json'))
    a = ap.parse_args()
    books = json.load(open(a.books))
    lib = {'books': [], 'pages': []}
    for bi, b in enumerate(books):
        pdf = os.path.join(a.pdf_dir, b['file'])
        if not os.path.exists(pdf):
            print('skip (missing):', pdf, file=sys.stderr); continue
        raw = extract_pages(pdf)
        off = b['offset']
        chapters = b['chapters']
        last_pdf = b['end'] + off
        for ci, ch in enumerate(chapters):
            ch['startPdf'] = ch['start'] + off
            nxt = chapters[ci + 1]['start'] + off - 1 if ci + 1 < len(chapters) else last_pdf
            ch['endPdf'] = nxt
            ch['id'] = f"{b['id']}-{ch['key']}"
            for s in ch.get('sections', []):
                s['pdf'] = s['page'] + off
        for ch in chapters:
            for p in range(ch['startPdf'], ch['endPdf'] + 1):
                if p - 1 >= len(raw): break
                t = clean(raw[p - 1], b.get('runningHeads', []), b.get('headRegex'), b.get('ocrFix', False))
                if len(t) < 40: continue
                lib['pages'].append([bi, p, p - off, ch['id'], t])
        lib['books'].append({k: b[k] for k in ('id', 'title', 'short', 'author', 'chapters')})
        print(b['short'], 'pages indexed:', sum(1 for x in lib['pages'] if x[0] == bi), file=sys.stderr)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, 'w') as f:
        json.dump(lib, f, ensure_ascii=False, separators=(',', ':'))
    print('wrote', a.out, os.path.getsize(a.out), 'bytes', file=sys.stderr)

if __name__ == '__main__':
    main()
