"""Join a subject's saved page-text files into one file, on request.
usage: python3 add_pages.py <course-id> "<book title in Arabic>" <file1>.txt [<file2>.txt ...] > <course>-pages.txt
Files are read in order and a later file wins: a page sent again replaces the old one, with its book errors.
Pages come out in printed order under one header, with a line listing the pages not yet transcribed."""
import sys, re
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'); EN = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
course, title, files = sys.argv[1], sys.argv[2], sys.argv[3:]
bar = '=' * 73
ERR = bar + '\nأخطاء الكتاب في هذه الصفحات\n' + bar
blocks, errors = {}, []
first_page = lambda s: (lambda m: int(m.group(1).translate(EN)) if m else None)(re.search(r'ص\s*([\d٠-٩]+)', s))
for f in files:
    txt = open(f, encoding='utf-8').read()
    body, _, errs = txt.partition(ERR)
    new = {}
    for m in re.finditer(bar + r'\n(الصفحة [^\n]+)\n' + bar + r'\n(.*?)(?=\n' + bar + r'\n|\Z)', body, re.S):
        n = re.search(r'[\d٠-٩]+', m.group(1))
        k = int(n.group(0).translate(EN)) if n else 10**6 + len(blocks) + len(new)
        new[k] = (m.group(1), m.group(2).rstrip())
    errors = [e for e in errors if first_page(e) not in new]        # a page sent again brings its own errors
    errors += [e for e in errs.strip().splitlines() if e.strip() and 'لا شيء' not in e and e not in errors]
    blocks.update(new)
ks = sorted(k for k in blocks if k < 10**6)
rng = '%s–%s' % (str(ks[0]).translate(AR), str(ks[-1]).translate(AR)) if ks else '؟'
out = ['تفريغ نصي لصفحات %s من %s' % (rng, title), bar,
       'النص منقول كما هو مطبوع في الكتاب، بما فيه الأخطاء (مذكورة في آخر الملف).',
       'ما بين [ ] وصفٌ لصورة أو علامة، وليس من نص الكتاب.', 'المادة: %s' % course, '']
missing = [str(k).translate(AR) for k in range(ks[0], ks[-1] + 1) if k not in blocks] if ks else []
if missing: out += ['صفحات لم تُفرَّغ بعد: ' + '، '.join(missing), '']
for k in sorted(blocks):
    h, b = blocks[k]; out += [bar, h, bar, b, '']
errors.sort(key=lambda e: first_page(e) or 10**6)
out += [ERR] + (errors or ['- (لا شيء)']) + ['']
print('\n'.join(out))
