# ملف المادة (`<course>.hudhud.json`)

ملف واحد لكل مادة. يصنعه Claude ويسلّمه، ويضيفه وليّ الأمر إلى اللعبة من لوحته: «المناهج» ← «اختيار ملف» (أو يلصق نصّه). المحرّك لا يُعاد بناؤه لإضافة مادة أو وحدة.

```json
{
  "hudhud": "units/1",
  "course": {"id": "english-g4", "subject": "english", "grade": 4, "title": "الإنكليزية", "source": "كتاب الطالب …"},
  "notes":  {"status": "# حالة المادة … (Markdown)"},
  "units":  [{"order": 10, "unit": {"id": "u1", "label": "الوحدة الأولى", "title": "…", "guide": [...], "sticker": {...},
                                    "inventory": [...], "lessons": [...]}},
             {"order": 20, "unit": {...}}]
}
```

- `course.id`: `<subject>-g<grade>` (`english-g4`، `math-g3`، `islamic-g2`…). `subject` واحد من: arabic، english، math، science، social، islamic.
- `order`: مكان الوحدة في الدرب. مسافات ١٠ (10، 20، 30…) حتى تُدرج وحدة بين اثنتين (مثل 125) دون إعادة ترقيم.
- `unit`: الوحدة كاملة بالصيغة الموثّقة في `pack-format.md`.
- `notes.status`: حالة المادة لمن يتابع البناء في محادثة لاحقة (الوحدات المنجزة وجردها، والمستبعد وأسبابه، والخطوة التالية). المحرّك يحفظها ولا يعرضها للطفل.

## ماذا يفعل المحرّك عند الإضافة

1. يقرأ الملف (ويقبل النص الملصوق ولو كان داخل علامات ```)، ويقبل أيضًا «نسخة المناهج» `{"hudhud": "library/1", "packages": [...]}` وحزمة `format: 1` قديمة.
2. يدمجه مع ما في اللعبة: الوحدة بالمعرّف نفسه تحلّ محلّ القديمة، والجديدة تُدرج بحسب `order`.
3. يدقّق المادة كلها بالمدقّق نفسه (`src/js/00-validate.js`). أي خطأ يمنع الإضافة، ويُعرض لوليّ الأمر ليرسله إلى Claude.
4. يعرض الخطة: وحدات جديدة، ومحدّثة، وبلا تغيير، وتنبيهًا إن اختفى سؤال كان موجودًا (يضيع تقدّم الطفل فيه).
5. يحفظ المكتبة على الجهاز (IndexedDB، أو localStorage).

ومن اللوحة نفسها: «تنزيل ملفها» لكل مادة، و«حفظ نسخة المناهج» (كل المواد في ملف)، و«حفظ لعبة كاملة» (ملف HTML واحد فيه المحرّك والمواد، يفتحه الطفل مباشرة).

## الأدوات في المحادثة

```bash
node tools/validate.js deliver/<course>.hudhud.json                        # المدقّق نفسه الذي في المحرّك
node tools/compare_packages.js <الملف السابق> deliver/<course>.hudhud.json  # لا سؤال قديم تغيّر أو حُذف
node tools/build.js --packs deliver --no-samples --out dist/test.html      # لعبة للتجربة فيها المادة
node tools/test_harness.js dist/test.html                                  # يلعب كل الدروس
node tools/build.js --packs /tmp/empty --no-samples --out dist/engine.html # المحرّك الفارغ
node tools/test_import.js dist/engine.html deliver/<course>.hudhud.json    # الإضافة كما يفعلها وليّ الأمر
```

وفي بايثون (`scripts/unit_kit.py`): `load_package`، `package_pack` (لـ `old()`)، `put_unit`، `set_status`، `save_package`، `new_package`.
