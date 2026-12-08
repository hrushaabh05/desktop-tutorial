"""Parse the table of contents of Man, Economy, and State (MES) into a section list."""
import re, json, sys
src = open(sys.argv[1]).read()
lines = [l.strip() for l in src.split('\n')]
entries, buf = [], ''
for l in lines:
    if not l or l.startswith('=== p') or re.fullmatch(r'[ivxlc]+', l) or l.startswith('Man, Economy, and State'):
        continue
    buf = (buf + ' ' + l).strip()
    m = re.match(r'^(.*?)[\s.]*?\s(\d{1,4})$', buf)
    if m and (' . ' in buf or re.search(r'\.\s*\d+$', buf) or buf.startswith('CHAPTER')):
        title = re.sub(r'(\s*\.)+\s*$', '', m.group(1)).strip()
        entries.append((title, int(m.group(2)))); buf = ''
    elif m and not re.search(r'[a-z]', buf.split()[-2] if len(buf.split())>1 else ''):
        entries.append((m.group(1).strip(' .'), int(m.group(2)))); buf = ''
out, part = [], 'MES'
for title, page in entries:
    if title.startswith('CHAPTER'):
        if page == 1047: part = 'PM'
        num, name = re.match(r'CHAPTER (\d+)\W+(.*)', title).groups()
        out.append({'type': 'chapter', 'part': part, 'num': int(num), 'title': name.title(), 'page': page})
    elif re.match(r'^(\d+\.|[A-Z]\.|Appendix)', title):
        if out: out.append({'type': 'section', 'part': part, 'title': title, 'page': page})
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(len(out), sum(e['type']=='chapter' for e in out))
