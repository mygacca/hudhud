"""يصنع نسخًا مصغّرة (woff2) من الخطوط المفتوحة المرخّصة (OFL) لتضمينها في ملف اللعبة،
فيعمل الملف بخطوطه الصحيحة حتى دون إنترنت.
المصدر: ملفات الخطوط من مستودع google/fonts في ~/.fonts
الاستخدام: python3 tools/fonts.py
"""
import os, subprocess, sys

HOME_FONTS = os.path.expanduser('~/.fonts')
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts')
os.makedirs(OUT, exist_ok=True)

ARABIC = ('U+0020-007E,U+00A0-00FF,U+0600-06FF,U+0750-077F,U+0870-089F,U+08A0-08FF,'
          'U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+2010-2027,U+202A-202E,U+2030-205E,U+25CC')
LATIN = 'U+0020-007E,U+00A0-024F,U+2010-2027,U+2030-205E,U+20AC'

JOBS = [
    ('BalooBhaijaan2[wght].ttf', 'baloo.woff2', ARABIC),
    ('NotoNaskhArabic[wght].ttf', 'naskh.woff2', ARABIC),
    ('Andika-Regular.ttf', 'andika-400.woff2', LATIN),
    ('Andika-Bold.ttf', 'andika-700.woff2', LATIN),
    ('AmiriQuran-Regular.ttf', 'amiri-quran.woff2', ARABIC),
]

for src, dst, uni in JOBS:
    path = os.path.join(HOME_FONTS, src)
    if not os.path.exists(path):
        print('❌ الخط غير موجود:', path)
        sys.exit(1)
    out = os.path.join(OUT, dst)
    subprocess.run(['pyftsubset', path, '--unicodes=' + uni, '--layout-features=*', '--flavor=woff2',
                    '--no-hinting', '--output-file=' + out], check=True)
    print('✅', dst, round(os.path.getsize(out) / 1024), 'ك.ب')
