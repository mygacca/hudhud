"""Raw source-text skeleton from the book pages a lesson arrives with.
usage: python3 src_pages.py <course-id> "<book title in Arabic>" page1.pdf [page2.pdf ...] > raw.txt
Each PDF may hold one page or several. The printed page number (not the PDF index) names the page:
it is the number standing alone on the first or last text line. The output is the file layout of
the new pages of a batch, which Claude cleans by hand and adds to the book file in Drive (see 08)."""
import subprocess, sys, re
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
course, title, files = sys.argv[1], sys.argv[2], sys.argv[3:]
pages = []
for f in files:
    info = subprocess.run(['pdfinfo', f], capture_output=True, text=True)
    m = re.search(r'Pages:\s+(\d+)', info.stdout)
    if not m: sys.exit('cannot read ' + f + ': ' + info.stderr.strip())
    n = int(m.group(1))
    for i in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-layout', '-f', str(i), '-l', str(i), f, '-'], capture_output=True, text=True).stdout
        lines = [l.rstrip() for l in t.replace('\f', '').split('\n')]
        while lines and not lines[0].strip(): lines.pop(0)
        while lines and not lines[-1].strip(): lines.pop()
        num = None
        for cand in (lines[:2] + lines[-2:]):
            m = re.fullmatch(r'\s*(\d{1,3})\s*', cand)
            if m: num = int(m.group(1))
        pages.append((num if num is not None else 10**6, f, i, lines))
pages.sort(key=lambda p: p[0])
nums = [p[0] for p in pages if p[0] < 10**6]
rng = '%s–%s' % (str(min(nums)).translate(AR), str(max(nums)).translate(AR)) if nums else '؟'
bar = '=' * 73
out = ['تفريغ نصي لصفحات %s من %s' % (rng, title), bar,
       'النص منقول كما هو مطبوع في الكتاب، بما فيه الأخطاء (مذكورة في آخر الملف).',
       'ما بين [ ] وصفٌ لصورة أو علامة، وليس من نص الكتاب.', 'المادة: %s' % course, '']
for num, f, i, lines in pages:
    head = 'الصفحة %s' % (str(num).translate(AR) if num < 10**6 else '؟ (%s ص%d)' % (f, i))
    out += [bar, head, bar] + lines + ['']
out += [bar, 'أخطاء الكتاب في هذه الصفحات', bar, '- (لا شيء)', '']
print('\n'.join(out))
