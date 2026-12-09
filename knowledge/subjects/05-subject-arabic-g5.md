# Subject style: Arabic language «العربية لغتي», grade 5 (`arabic-g5`)

> أسلوب مادة العربية لغتي للصف الخامس (الفصل الثاني) وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب الفصل الثاني مفرَّغاً بالطريقة «أ» (ص ١–١٣٢، بالتشكيل كما طُبع، والصور موصوفة، وأخطاء الكتاب في آخره). الأقرب سابقةً: `arabic-g4` (وحدة لكل درس، الأنماط P25–P29) و`arabic-g2` (معرّف البند برقم صفحته، دمج «أستمع» في النص).

**Version 1.1** · 9 Dec 2026 · 1.0 approved by the user the same day («اكمل»); the five points marked (ask) were not answered one by one, so each takes the proposal written here. 1.1 adds the building notes after all 12 units were built.

This file is for this subject only. General rules: `01`, `03`, `04`. Patterns P25–P29 are defined in `05-subject-arabic-g4.md` and P30 in `05-subject-arabic-g2.md` (not yet in `03`); they are reused here with the grade-5 changes below. Two new patterns, P31 and P32, are proposed here.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "arabic-g5", "subject": "arabic", "grade": 5, "title": "العربية لغتي", "source": "كتاب العربية لغتي، الصف الخامس الأساسي، الفصل الثاني (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ٤–٦ (ص ٣–١١٥)."}
```

- No `digits` field: Eastern digits are the default for a non-English course.
- Lesson source `arabic-g5-<unit>.hud`; delivered `deliver/arabic-g5-<unit>.hudhud.json`.
- The book continues the units of term 1 (الرابعة، الخامسة، السادسة), so unit ids start at `u4-…`; term 1 (not yet transcribed) will take `u1-…` to `u3-…` in the same course, ordered before it.

## Lesson map (approved as proposed)

The book: three units («السياحة والآثار»، «قيم اجتماعية»، «العالم من حولنا»), each opened by a page of objectives and closed by «تقويم الوحدة». Units 4 and 6 open with a listening lesson of 2 pages (كنوز الأجداد، القمر) whose text is not in the pupil's book. Every other lesson is 8–14 pages in a fixed order: بطاقة معلّقة (riddle) → أتأمّل → أستمع → أقرأ (the text, «معجم الكلمات») → الفهم القرائي → أتواصل شفويّاً → **قواعد اللغة** (a paragraph, observations, «أستنتج», «أطبّق», «القاعدة», «مثال معرب», «التقويم النهائي») → **إملاء** (the same steps) → الخط (two Ruqaa letters) → **أعبّر كتابيّاً** → ألعب وأتعلّم → أتواصل مع أسرتي.

As in `arabic-g4`, **one book lesson is one Hudhud unit**. Proposed Hudhud lessons in each unit:

1. `l1` النّصّ والفهم: the text, «معجم الكلمات», «الفهم القرائي», and the «أستمع» items the printed text answers.
2. `l2` القاعدة: «قواعد اللغة» (its four stages, the «أطبّق» and «التقويم النهائي» items, «مثال معرب» as the `show`), and a grammar game.
3. `l3` الإملاء: «إملاء».
4. `l4` التّعبير: the teachable part of «أتواصل شفويّاً» and «أعبّر كتابيّاً» (P32), and the games left.
5. `lt` the unit test (P19 as in `arabic-g4`).

A grammar rule with two parts that overflow 13 independent questions (الجموع، ضمائر الرفع والنصب، المضاف إليه) takes two lessons, `l2` and `l2b`. `l4` too short is merged into `l3` (`01` 2-3). Each «تقويم الوحدة» is a revision unit: `xl1` text and words, `xl2` rules (with the listening lesson's kept items), `xlr` cumulative review (P20).

- Unit id `u<book unit>-<lesson>`; revision `u<book unit>-x`. Units 4 and 6 have no `-1` (the listening lessons go into the revision units), so the book's lesson numbers are kept.
- `order` = 1000 × book unit + 10 × lesson; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الرَّابِعَةُ: الدَّرْسُ الثَّانِي»; revision «الْوَحْدَةُ الرَّابِعَةُ: تَقْوِيمُ الْوَحْدَةِ». `title` = the lesson's name as printed («عَرُوسُ الْبَادِيَةِ»).

| Unit id | order | Book lesson | Pages | Grammar · spelling · expression |
|---|---|---|---|---|
| u4-2 | 4020 | ٢ عروس البادية (شعر) | ٦–١٧ | الفاعل والمفعول به · الألف الليّنة في آخر الأسماء والأفعال · التقرير |
| u4-3 | 4030 | ٣ أفاميا (نثر) | ١٨–٢٧ | المثنّى · الألف الليّنة (تعزيز) · وصف المكان (خان أرنبة); riddles of ألعب وأتعلّم |
| u4-4 | 4040 | ٤ معرض دمشق الدولي (نثر) | ٢٨–٣٩ | الجموع الثلاثة (l2, l2b) · همزة القطع والوصل (تعزيز) · عناصر الرسالة; crossword, hamza cards |
| u4-x | 4900 | ١ كنوز الأجداد (استماع) · تقويم الوحدة الرابعة | ٤–٥، ٤٠–٤٢ | the test's items · listening items · cumulative review |
| u5-1 | 5010 | ١ وطن العصافير (قصّة) | ٤٤–٥٥ | ضمائر الرفع والنصب المتّصلة بالأفعال (l2, l2b) · الهمزة المتطرّفة · التلخيص |
| u5-2 | 5020 | ٢ دروس من الحياة (شعر) | ٥٦–٦٣ | المفرد والمثنّى والجمع (تعزيز) · الهمزة المتطرّفة (تعزيز) · التلخيص (تعزيز) |
| u5-3 | 5030 | ٣ أبناء الحياة (مسرحيّة شعريّة) | ٦٤–٧٧ | المضاف إليه (l2, l2b) · التاء المربوطة والمبسوطة (تعزيز) · معلومات عن شخصيّة (الفلّاح); the i'rab game p. 77 |
| u5-x | 5900 | تقويم الوحدة الخامسة | ٧٨–٨٠ | the test's items · cumulative review |
| u6-2 | 6020 | ٢ الشمس (حوار شعري) | ٨٤–٩٣ | الجارّ والمجرور · الهمزة المتوسّطة والمتطرّفة (تعزيز) · اليوميّات |
| u6-3 | 6030 | ٣ أبولودور الدمشقي (نثر) | ٩٤–١٠٣ | الفعل الصحيح والمعتلّ · الألف الليّنة (تعزيز) · أدوات الربط في اليوميّات; letter grid |
| u6-4 | 6040 | ٤ القهوة العربية (شعر حرّ) | ١٠٤–١١١ | تدريبات على ما سبق (all the term's rules) · تدريبات إملاء عامّة · مراحل تحضير القهوة; the palindrome riddle |
| u6-x | 6900 | ١ القمر (استماع) · تقويم الوحدة السادسة | ٨٢–٨٣، ١١٢–١١٥ | the test's items · listening items · cumulative review |

12 Hudhud units, about 55 lessons. No unit: the unit openers (pp. 3, 43, 81; their objectives are the revision units' coverage lines), the projects (pp. 116–130), the home Ruqaa practice (pp. 131–132).

**The listening lessons:** their texts are not in the pupil's book, so every question on them is excluded. Kept only what needs no story and has one answer: the plural of «فائدة» and the singular of «آثار» (p. 4); the plural of «قمر» and the singular of «ظواهر» (p. 82). Each is taught on a card first. Also excluded for the same reason: the test items that rest on the listening texts (p. 41 «الفكرة التي لم تذكر في نص كنوز الأجداد»; p. 113 «تقرّر جاذبيّة القمر حركة الموج»، «يعدّ القمر نجماً مشعّاً»).

## Source and inventory

- **The text:** the book in Markdown (`grade-5/arabic-s2.md` for the tutor skill; attached by the user on 9 Dec 2026, identical page by page to `arabic-g5-s2-book.txt` in the subject's Drive folder). Once it is in the student-tutor skill, build from the skill (project instructions, step 4); until then, from Drive. No notes file: keys are checked against the text only.
- **Reading the text:** `## الصفحة …` per page with its printed number; pictures, colours and underlines in `[ ]` («[الكلمات المُلوّنة بالأحمر: …]», «[تحته خطّ: …]»). The book's errors are listed at its end.
- **What an item is:** the banner riddle; each verse (two hemistichs) or each sentence of a prose text; each word of «معجم الكلمات»; each item of each activity; each line of «أستنتج», «القاعدة», «أتعلّم», «فائدة»; each line of a «مثال معرب»; each item of «تقويم الوحدة».
- **Item id** `<page>.<box><n>.<item>` with the item's **own page** (the converter adds `p`):
  `B` banner riddle · `0` أتأمّل · `L` أستمع · `R` the text (`R.3` verse 3; prose `R2.1` = section 2, sentence 1) · `M` معجم الكلمات · `C` الفهم القرائي · `O` أتواصل شفويّاً (`O0` its model text) · `G` قواعد اللغة: `G0` its paragraph, `G1.2` section ١ observation 2, `GS1` أستنتج, `GA1` أطبّق, `GQ1` القاعدة, `GX1` مثال معرب, `GT1.2` التقويم النهائي · `D` إملاء, the same sub-boxes (`D0`, `D1.2`, `DS`, `DA`, `DQ`, `DT`) · `K` الخط · `E` أعبّر كتابيّاً (`E0` its model text) · `P` ألعب وأتعلّم · `F` أتواصل مع أسرتي · `S` a listening lesson · `T` تقويم الوحدة · `U` unit opener.
  Examples: `8.C4.1`, `10.GA1.2`, `11.GT2.1`, `13.DQ2`, `22.G0.1`, `41.T3.2`.
- **Question reference** (short): `@src ص ٨، الفهم القرائي ٤` · `@src ص ١١، القواعد: التقويم ٢` · `@src ص ٤١، تقويم الوحدة ٣`.
- **Keys the book does not print** (nearly all): a key is used only when the lesson's own text decides it and no grade-5 teacher could argue it; the card or the passage shows that text. Open answers become a `mc` whose right option is the text's words and whose wrong options are plainly wrong, or are excluded.

## Usual unit structure (patterns)

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», two lines on the text in our own words, the grammar rule, the spelling rule and the expression form with one example each; tip «[[اقْرَأِ|اقْرَئِي]] النَّصَّ بِصَوْتٍ مَسْمُوعٍ مَعَ أَهْلِكَ».
2. **`l1`, the text (P25, grade 5):** `t1` words card (معجم الكلمات, plus words the questions ask about); `tx` the whole text, one `row:` per verse or sentence group, at most 6 rows a card (`tx2` for longer texts; the play of u5-3 takes one card per speaker group, the speaker before each line). Then the book's items in order: singular / plural / synonym → `fill` or `match`; «أبيّن معنى الكلمة الملوّنة» (a word in two senses) → two `mc`; «أصل الفكرة بالمقطع» → `sort` into «الْمَقْطَعُ الْأَوَّلُ / الثَّانِي»; «أرتّب الأحداث» → `order` with `joiner: " ← "`; «حقيقة / رأي / خيال» → `sort`; cause ⇔ result → `match` or `fill`; «التعبير الأجمل» → asked as «أَيُّ التَّعْبِيرَيْنِ مِنَ النَّصِّ؟» with a third, plainly wrong option; «أستبعد…» → `mc` with the odd one first; «أحفظ مقطعاً» → verse `order`. A question for each verse or sentence left uncovered.
3. **`l2`, the grammar rule (P26, grade 5):** `tell` with the book's «أستنتج» in its words and the forms as rows; **`show` from the book's «مثال معرب»**, one step per word (`step: التَّلَامِيذُ => فَاعِلٌ مَرْفُوعٌ، وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ`), when its sentence is not asked elsewhere; guided `fill` with vowel or ending options; then the book's «أطبّق» and «التقويم النهائي» items, and **«أعرب» items by P31**.
4. **`l3`, spelling (P27, grade 5):** the book's «أستنتج / القاعدة» as the `tell`; `show` on a word not asked; `sort` (مَمْدُودَةٌ / مَقْصُورَةٌ; on the letter ئ / ؤ / أ / on the line); `fill` of the missing letter with three forms (دع___ → ا / ى / ي); **«أعلّل كتابة…» → `match` word ⇔ reason, or `mc` «لِمَاذَا كُتِبَتِ الْأَلِفُ مَمْدُودَةً فِي (دَعَا)؟»** with the book's own reasons as options; `mc` «أَيُّ كِتَابَةٍ صَحِيحَةٌ؟»; `letters`; one heard spelling (`listen` `lang: ar`). «أستبدل بالكلمة الملوّنة كلمة بمعناها تنتهي بهمزة» → `mc` with one option that fits both meaning and hamza.
5. **`l4`, expression (P32, new):** below.
6. **«ألعب وأتعلّم» (P29):** riddles → `letters` (مَرْمًى، مُسْتَشْفًى، رُبًا، دَنَا p. 27); the crossword (p. 39) → `letters` per row where the given letter forces one word; hamza reasons (p. 39) → `match`; the i'rab cards (p. 77) → `match` word ⇔ i'rab; the letter grid (p. 103) → `mc` on what the remaining letters are called; the palindrome (p. 111) → `mc`.
7. **Unit test `lt`:** as in `arabic-g4`: reminder cards `k1…`, 9–11 questions, ~45% production: two `err` (a wrong ending: «زَارَ *التَّلَامِيذَ* مُتْحَفَ تَدْمُرَ» → التَّلَامِيذُ; a wrong alif: «*دَعَى*» → دَعَا), a `sort`, a verse `order`, a `match`, a `letters`, one heard spelling, two `tf` with `$GRAMMAR_TF`, the rest `fill` / `mc`.
8. **Revision units:** `xl1` the test's text and word items, `xl2` its rule items with the rule cards copied in, `xlr` cumulative review (~12 items).

**New pattern P31, «أعرب» (proposed for `03` with u4-2):** the child cannot type an i'rab. So:
- the book's «مثال معرب» → the `show` of the rule (above);
- «أعرب ما تحته خطّ» → `mc` «مَا إِعْرَابُ (قِصَصَ) فِي الْجُمْلَةِ؟» with three i'rab lines from the same rule (فَاعِلٌ مَرْفُوعٌ… / مَفْعُولٌ بِهِ مَنْصُوبٌ… / اسْمٌ مَجْرُورٌ…), the right one written in the book's words;
- the sign alone → `fill` «وَعَلَامَةُ رَفْعِهِ ___» (الْأَلِفُ / الضَّمَّةُ / الْوَاوُ);
- «أعرب كلمات الجملة» → `match` word ⇔ its i'rab (the book's own game form, p. 77), at most four pairs;
- a whole i'rab table («أستخرج… وأعربه», «أصمّم جدولاً») → `sort` by role (فَاعِلٌ / مَفْعُولٌ بِهِ / اسْمٌ مَجْرُورٌ) and `fill` of the sign.

**New pattern P32, a speaking or writing form with a printed model (proposed for `03` with u4-2):** «أتواصل شفويّاً» and «أعبّر كتابيّاً» often print a model and its elements: the report (p. 16, «تقرير الرحلة المدرسية»), place description (p. 21, «خان أرنبة»), a personal letter (p. 38, elements only), summary (pp. 53–54, the carpenter story and its summary), character information (p. 70, the farmer), diaries (pp. 91–92, the phone call). Build: `tell` with the elements as rows (`row: الْمُقَدِّمَةُ => الزَّمَانُ، الْمَكَانُ، الْمُشَارِكُونَ، الْمَهَمَّةُ`); the model text as a reading card; `show` that finds one element in the model; then `mc` / `fill` «مَا عُنْوَانُ التَّقْرِيرِ؟» from the model, `sort` of the model's lines into elements (صِفَاتٌ خَارِجِيَّةٌ / دَاخِلِيَّةٌ: سُمْرَتُهُ، قَامَتُهُ الشَّامِخَةُ / نَشَاطُهُ، عَطَاؤُهُ), `order` of the elements or of the summary steps, `mc` «أَيْنَ نَكْتُبُ مُرْفَقَاتِ التَّقْرِيرِ؟». The writing task itself («أكتب تقريراً عن…») is excluded.

## Language and display

- Everything in Arabic, the child addressed with `[[masc|fem]]`; the book's first-person lines stay first person.
- **Diacritics (grade 5):** only where ambiguous, **except** the tested word and every option of a vowel or ending question (full final vowel), each grammar term the first time a card shows it, and every i'rab line (fully vowelled, as the book prints them).
- **The text card:** copied with the book's own vowelling (the poems are fully vowelled), printing errors corrected and reported (the book file's list: «فِي كُلَّ دُرُوبي» → «كُلِّ» p. 67; «أَسْرَعْتُ أُختي» → «أَسْرَعَتْ» p. 91; «منْ النجوم» → «مِنَ» p. 87…). A footnote of the book («الأصل: تذهبين» p. 85) goes to the card's text line.
- **Grammar words:** the book's own terms (الفاعل، المفعول به، المثنّى، جمع المذكّر السالم، جمع المؤنّث السالم، جمع التكسير، الضمير المتّصل، في محلّ رفع / نصب / جرّ، المضاف، المضاف إليه، حرف الجرّ، الاسم المجرور، الفعل الصحيح، الفعل المعتلّ، حرف العلّة، الألف الليّنة الممدودة / المقصورة، الهمزة المتطرّفة، همزة القطع / الوصل) — grade 5 uses them, unlike `arabic-g2`.
- Numbers in words and Eastern digits; an Arabic line ends with an Arabic word (or «؟» «!» after one).
- **Two-option book items** («(المتفوّقِين – المتفوّقَين)», «(التلميذان – التلميذين)») get a third, plainly wrong option, never a second valid one.
- **Pictures:** proposed none. The texts and their questions are verbal; a picture an item rests on (the road signs p. 28, the coffee steps p. 107) becomes a short Arabic description in the question, from the book file's `[ ]`. Library pictures for stickers only.

## Traps specific to this subject (each gets an independent question when its unit comes)

- **الفاعل after other words:** «تروي تدمرُ قصصَ الشموخ» (تدمرُ the doer, قصصَ the object); «اكتسبت تدمرُ مكانةً»; a doer that is a person's name ends with tanween ḍamma (مازنٌ).
- **The dual's «ين» vs the sound plural's «ين»:** المتفوِّقَيْنِ (fatha before ي) is dual, المتفوِّقِينَ (kasra before ي) is plural (p. 23); the nun of the dual is kasra, of the plural fatha.
- **The dual's sign:** الألف in raf' (قلعتانِ), الياء in naṣb and jarr (أثرَيْنِ، مدينتَيْنِ); «فرح التلميذان بالجائزتين» (p. 42).
- **جمع المذكّر السالم** only from a rational masculine (المديرون، الزائرون); **جمع المؤنّث السالم** takes the kasra in naṣb (محاضراتٍ، not محاضراتً); **جمع التكسير** takes the singular's signs (كتباً، التلاميذُ).
- **One word, two plurals:** عالِم → علماء / عالِمون; شجرة → أشجار / شجرات; زائر → زوّار / زائرون (p. 34).
- **«نا» in two places:** ذهبْنا (doer, raf') vs تفيدُنا، أعجبَنا (object, naṣb); in a noun, أبناؤُنا (مضاف إليه, jarr).
- **The moving تاء vs the still feminine تاء:** سمعْتُ، أخذْتُ (a pronoun, doer) vs قرأَتْ، رفرفَتْ (a letter, not a pronoun).
- **ياء المخاطبة (تستطيعين) vs ياء المتكلّم** (أعجبَني object, with the nun; أرضِي، معلّمي مضاف إليه).
- **A pronoun on a noun is مضاف إليه, on a verb is مفعول به:** عِلمُكَ vs يميّزُكَ.
- **المضاف** has no «ال» and no tanween (معلّمةُ الأجيال, not المعلّمةُ الأجيال).
- **The jarr sign:** الكسرة for a singular, a broken plural and a sound feminine plural; الياء for a dual and a sound masculine plural (عن عالِمَيْنِ، للمهتمّين).
- **الصحيح والمعتلّ:** the hamza is not a weak letter (قرأ، سأل صحيحان); a weak letter in any place (وَجَدَ، قالَ، بَقِيَ، دعا).
- **الألف الليّنة:** in a three-letter word the origin decides (دعا ← يدعو → ا; رمى ← يرمي → ى; رُبا ← ربوة → ا; فتى ← فتيان → ى); above three letters a preceding ياء decides (دنيا، عليا، هدايا، يحيا → ا; ارتقى، انتهى، مستشفى، سلمى → ى). «مُنى» and «رؤى» to be checked against the book's rule when their unit comes.
- **الهمزة المتطرّفة:** after a vowel, the seat of that vowel (شاطئ، مرفأ، لؤلؤ، يجرؤ، سيّئ); after a sukun, on the line (دفء، جزء، شيء) — the ألف of «مساء، شتاء» counts as a sukun.
- **Fact / opinion / imagination** in poems: «يا طفلة الصحراء» (imagination), «يا روعة الأجداد» (opinion), «زنوبيا ملكة تدمر» (fact); «جاري شرطيّ للسير» (fact).
- **A word in two senses:** الرؤى (p. 8), جذب (p. 30), ينشر (p. 106), يصوغ (p. 112).

## Fixed people and scenes

None registered. The texts' characters (مازن، كرم، الدوري، النجّار، سعد، ليلى، هند، حسّان، نوّار، أبولودور) are text only; the play keeps its speakers as printed.

## Excluded, with reasons (starting set)

- **«أتأمّل»:** describing pictures, opinions; kept only an item the text also answers.
- **«أستمع» items the printed text does not answer**, and the listening lessons' story questions (above). **(ask)** p. 6 «يا طفلة ...... عودي بنا (حكايات – إني هنا – البادية)»: the printed poem says «يا طفلة الصحراء», so the heard text differs; proposed: excluded.
- **Reading aloud, reciting, acting** («أقرأ قراءة جهريّة»، «أحفظ وألقي»، «أمثّل»): the engine cannot hear the child; memorising becomes a verse `order`.
- **«أتواصل شفويّاً» without a printed model** (قراءة الصورة، تمثيل الأدوار، الحكواتي، نشاط يومي، وصف المضافة): oral talk.
- **الخط:** Ruqaa handwriting is manual, and the engine has no Ruqaa font for the child to see a letter shape. **(ask)** the «فائدة» lines (e.g. «يكتب النصف الثاني من العين والغين تحت السطر إذا كانا منفردين») could be kept as one `tf` each in `l3`; proposed: excluded (a rule about a shape the child cannot see).
- **Open writing and opinions** («أضع الأفعال في جمل من إنشائي»، «أكتب فقرة…»، «أكتب تقريراً / رسالة / يوميّاتي»، «أختار جملة أعجبتني»، «لو كنت…»، «أشعر بـ…»، «تعلّمت من…»): no single key; the rule they practise is asked elsewhere.
- **Games that need a die, a partner or pictures** (السلالم p. 17, matching picture cards p. 27, the pronoun hexagons p. 55, the story from pictures p. 63, sentence flipping p. 93 — several orders are right, the pipes puzzle p. 111): manual or several answers.
- **«أتواصل مع أسرتي»، المشروعات، التدريب المنزلي، the self-assessment tables** (pp. 42, 79–80, 115): home and manual work.
- **Rules taught in term 1 and only practised here** (همزة القطع والوصل p. 36, التاء المبسوطة والمربوطة p. 74, الهمزة المتوسّطة p. 90). **(ask)** The term-2 book does not restate them. Proposed: the card is written only from what term 2 prints (p. 39 «همزة قطع لفعل رباعي / همزة وصل لمصدر فعل خماسي / لفعل سداسي», the table headings of p. 36, the reasons asked on p. 109), and an item whose reason needs more is excluded until the term-1 book is transcribed.

## Engine features needed

Told to the user with this proposal; until then, the substitute.

1. **No handwriting, no Ruqaa font:** الخط excluded.
2. **No speech input:** reading aloud and reciting become verse `order` and the guide tip.
3. **No Arabic typing** (dictation, «أعرب»، «أعلّل»، «أكتب جمع…»): `fill`, `mc`, `match`, `sort`, `letters`, heard spelling (P31, P27).
4. **No «tap a word inside a sentence»** («أضع خطّاً تحت…»، «أستخرج من النصّ»): `mc` of the words, or `sort`.
5. **An Arabic voice on the device** for tapping card rows and `listen`; at most one or two heard questions a lesson.

## Building notes (all 12 units built, 9 Dec 2026)

- **Result:** 12 units, 55 lessons, 603 questions (and 103 cards, 27 `show`); 817 items in the inventory, 220 excluded with a reason. Every check passed; warnings only for production.
- **Production:** several lessons sit at 23–38 % (under the 40 % target, over the 20 % floor), mostly text and revision lessons; accepted as in `arabic-g2`. A lesson under 20 % is refused: add a `sort`, `wbank`, `letters` or `order`.
- **`err`:** exactly one whole word is starred; a starred word with a prefix (`وَ*…*`) fails. Rewrite the sentence so the wrong word stands alone.
- **`sort` size:** three bins of three long items overflow 390×844; use two bins or short items.
- **`rc`** must name a card in the same lesson; a revision lesson that needs a text from another lesson gets its own reading card.
- **An excluded item** may not appear in any `cv`.
- **Separators:** « / » inside a row or option splits it; use «، » or «؛ », and write dates without spaces (٧/٤/٢٠١٨).
- **Bridges** do not name another lesson (principle 9).
- **Listening lessons (القمر, …):** only the plural/singular items were kept; every item resting on the heard text, in the lesson and in «تقويم الوحدة» («جاذبية القمر حركة الموج»، «القمر نجم مشع»), is excluded.
- **Middle hamza** (`أرجائه` p. 109) is excluded: its rule is not printed in the term-2 book.
- **Book slips put right in cards:** p. 91 «أَسْرَعْتُ» → «أَسْرَعَتْ» (the sister hurried); p. 67 «كُلَّ» → «كُلِّ».
- **Revision units** (`u4-x`, `u5-x`, `u6-x`): `xl1` texts, `xl2` rules, `xlr` cumulative review; their `cv` points to the opener objectives (`U.n`) and the test items (`T.n`) of the same unit.

## Change log

- **1.0** (9 Dec 2026): first version, from the whole term-2 text (method «أ», pp. 1–132) and its map: 12 units (one book lesson a unit, the two listening lessons' items in the revision units, three «تقويم الوحدة» as revision units), five Hudhud lessons a unit (text, rule, spelling, expression, test; a two-part rule takes `l2b`), item ids by page with sub-boxes for the grammar and spelling steps, new patterns P31 («أعرب») and P32 (a speaking or writing form with a printed model), the grade-5 forms of P25–P29, the book's grammar terms, traps, exclusions, engine needs.
- **1.1** (9 Dec 2026): building notes added after all 12 units were built (55 lessons, 603 questions): production, `err`, `sort` size, `rc`, separators, listening items, middle hamza, book slips, revision units.
