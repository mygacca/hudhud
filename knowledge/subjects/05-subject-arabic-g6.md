# Subject style: Arabic language «العربية لغتي», grade 6 (`arabic-g6`)

> أسلوب مادة العربية لغتي للصف السادس (الفصل الأول، ثم الفصل الثاني في آخر الملف) وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب الفصل الأول مفرَّغاً بالطريقة «أ» (ص ١–١٦٠، بالتشكيل كما طُبع، والصور موصوفة، وأخطاء الكتاب في آخره). الأقرب سابقةً: `arabic-g5` (السلسلة نفسها وترتيب الدرس نفسه).

**Version 2.1** · 25 Dec 2026 · term 2 built in full (12 units); its section was approved by the user on 24 Dec («اعتمد وأكمل دون توقف») · term 1 built in full (12 units) · 1.0 approved by the user the same day («ابدأ»), with its three open points (map, unprinted rules, book errors) as proposed

This file is for this subject only. General rules: `01`, `03`, `04`. Patterns P25–P29 are defined in `05-subject-arabic-g4.md`, P31 («أعرب») and P32 (a speaking or writing form with a printed model) in `05-subject-arabic-g5.md`. Three new patterns, P33–P35, are proposed here.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "arabic-g6", "subject": "arabic", "grade": 6, "title": "العربية لغتي", "source": "كتاب العربية لغتي، الصف السادس الأساسي، الفصل الأول (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الوحدات ١–٣ (ص ٣–١٥٢)."}
```

- No `digits` field: Eastern digits are the default for a non-English course.
- Lesson source `arabic-g6-<unit>.hud`; delivered `deliver/arabic-g6-<unit>.hudhud.json`.
- Term 2 (units ٤–٦, already transcribed) continues the same course with `u4-…` to `u6-…`; its `source` line is widened then.

## Lesson map (approved)

The book: three units («المواطنة والانتماء»، «لغتنا العربية»، «مواهب وهوايات»), each opened by a page of objectives and closed by «تقويم الوحدة». Units 1 and 3 open with a listening lesson (شركاء النجاح، مخترع من بلدي) whose text is not in the pupil's book. Every other lesson is 11–18 pages in a fixed order: عبارة مفتاحية → أتأمّل → أستمع → أقرأ (the text, «معجم الكلمات») → الفهم القرائي → أتواصل شفويّاً → **قواعد اللغة** (paragraph, observations, «أستنتج», «أطبّق», «القاعدة», «مثال معرب», «التقويم النهائي») → **إملاء** (the same steps) → الخط → **أعبّر كتابيّاً** → ألعب وأتعلّم → أنا وأسرتي.

As in `arabic-g5`, **one book lesson is one Hudhud unit**:

1. `l1` النّصّ والفهم: the text, «معجم الكلمات», «الفهم القرائي», and the «أستمع» items the printed text answers.
2. `l2` القاعدة: «قواعد اللغة» in its four stages; a rule that overflows 13 independent questions takes `l2` and `l2b`.
3. `l3` الإملاء.
4. `l4` التّعبير: the teachable part of «أتواصل شفويّاً» and «أعبّر كتابيّاً» (P32), and the games left. Too short: merged into `l3`.
5. `lt` the unit test (P19 as in `arabic-g4`).

Each «تقويم الوحدة» is a revision unit: `xl1` its text and words, `xl2` its rules, `xlr` cumulative review (P20).

- Unit id `u<book unit>-<lesson>`; revision `u<book unit>-x`. Units 1 and 3 have no `-1` (their listening lessons), so the book's lesson numbers are kept.
- `order` = 1000 × book unit + 10 × lesson; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسُ الثَّانِي»; revision «الْوَحْدَةُ الْأُولَى: تَقْوِيمُ الْوَحْدَةِ». `title` = the lesson's name as printed («يَوْمٌ لَا يُنْسَى»).

| Unit id | order | Book lesson | Pages | Grammar · spelling · expression |
|---|---|---|---|---|
| u1-2 | 1020 | ٢ يوم لا ينسى (نثر) | ٧–١٨ | تدريبات عامّة (P33) · علامات الترقيم · توليد المفردات (merged into `l3`) |
| u1-3 | 1030 | ٣ شاعر وانتماء (نثر) | ١٩–٣١ | بناء الفعل الماضي: الفتح (l2)، السكون والضمّ (l2b) · الهمزة الأوّليّة (مراجعة) · عناصر الرسالة; the dice road |
| u1-4 | 1040 | ٤ مبادرون (شعر) | ٣٢–٤٩ | أنواع الفاعل: ظاهر ومتّصل (l2)، مستتر (l2b) · المدّ · الفكر الرئيسة والفرعية; punctuation pegs |
| u1-x | 1900 | تقويم الوحدة الأولى | ٥٠–٥٤ | the poem of الرافعي, the prose of العيسى · all the unit's rules · cumulative review |
| u2-1 | 2010 | ١ أسرار الكلمات (نثر) | ٥٦–٦٧ | اللازم والمتعدّي · الهمزة المتوسّطة (تعزيز) · التقديم والتأخير; the word puzzle |
| u2-2 | 2020 | ٢ أنا الفصحى (شعر) | ٦٨–٨٠ | المبنيّ للمعلوم وللمجهول (l2)، نائب الفاعل (l2b) · علامات الترقيم (تعزيز); the riddle |
| u2-3 | 2030 | ٣ عشقت الضاد (شعر) | ٨١–٩٤ | تدريبات على ما سبق · الحالات الخاصّة للهمزة المتوسّطة · بناء موضوع من رؤوس الأقلام; the hamza wheel |
| u2-x | 2900 | تقويم الوحدة الثانية | ٩٥–٩٩ | جمال الخطّ العربيّ (نثر) · all the unit's rules · cumulative review |
| u3-2 | 3020 | ٢ تزيّن أوقاتي (شعر) | ١٠٥–١١٩ | ضمائر الرفع المنفصلة · الألف اللّيّنة (تعزيز) · جدول تنظيم الوقت; the three riddles |
| u3-3 | 3030 | ٣ صنعها الأبطال (نثر) | ١٢٠–١٣٥ | ضمائر النصب المنفصلة · تنوين النصب · الندوة وعناصرها; the snakes-and-ladders questions |
| u3-4 | 3040 | ٤ درب الريادة (شعر) | ١٣٦–١٤٧ | الميزان الصرفيّ (P35) · تنوين النصب (تعزيز, merged with the scales game) |
| u3-x | 3900 | تقويم الوحدة الثالثة · ١ مخترع من بلدي (استماع) | ١٠١–١٠٤، ١٤٨–١٥٢ | the poem of الشابّي, the prose of أحمد أمين · the unit's rules · cumulative review |

12 Hudhud units, 53 lessons, 651 questions (all built). No unit: the cover and contents (pp. 1–2), the objectives pages (3, 55, 100: coverage lines of the revision units), the home Ruqaa practice (153–154), the projects (155–160).

**The listening lessons:** every question on their story is excluded. «شركاء النجاح» (pp. 4–6) leaves nothing with one answer, so all of it is excluded. «مخترع من بلدي» keeps the plural of «بحث» (أبحاث، بحوث: never both among the options) and the singular of «الأجيال» (p. 102), taught on a card first; the synonym of «ميوله» only if its three options are clean.

## Source and inventory

- **The text:** `arabic-g6-s1-book.txt` with `arabic-g6-s1-map.txt` in the subject's Drive folder (method «أ»); once the book is in the student-tutor skill, build from the skill. No notes file: keys are checked against the text only.
- **What an item is:** the opening saying; each verse or each sentence of a prose text; each word of «معجم الكلمات»; each item of each activity; each line of «أتذكّر»، «أستنتج»، «القاعدة»; each line of a «مثال معرب»; each item of «تقويم الوحدة».
- **Item id** `<page>.<box><n>.<item>`, the boxes of `arabic-g5`: `B` opening saying · `0` أتأمّل · `L` أستمع · `R` the text · `M` معجم الكلمات · `C` الفهم القرائي · `O` أتواصل شفويّاً · `G` قواعد اللغة (`G0` paragraph, `G1.2` observations, `GR` أتذكّر, `GS1` أستنتج, `GA1` أطبّق, `GQ1` القاعدة, `GX1` مثال معرب, `GT1.2` التقويم النهائي) · `D` إملاء (the same sub-boxes) · `K` الخط · `E` أعبّر كتابيّاً · `P` ألعب وأتعلّم · `F` أنا وأسرتي · `S` a listening lesson · `T` تقويم الوحدة · `U` unit opener.
- **Question reference** (short): `@src ص ٩، الفهم القرائي ١` · `@src ص ٤٠، القواعد: التقويم ١` · `@src ص ٩٧، تقويم الوحدة ٨`.
- **Keys the book does not print** (nearly all): a key is used only when the lesson's own text or rule decides it and no grade-6 teacher could argue it. Open answers become a `mc` whose right option is the text's words and whose wrong options are plainly wrong, or are excluded.

## Usual unit structure (patterns)

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», two lines on the text in our own words, the grammar rule, the spelling rule and the expression form with one example each.
2. **`l1` (P25):** `t1` words card; the whole text in `tx`, `tx2`… (at most 6 rows a card, one verse or sentence group a row); then the book's items in order. Recurring here: plural / singular / opposite / verbal noun → `fill` or `match`; **one word in several senses** (لمعت p. 9, قضى p. 21, تلوّن p. 58, مدّ p. 83, دليل p. 138) → `match` sentence ⇔ meaning; «أرتّب الفكر» → `order`; «حقيقة / رأي / خيال» → `sort`; the ideas diagram → `match` section ⇔ idea; cause ⇔ result → `match`; «أستبعد…» → `mc`. A question for each verse or sentence left uncovered.
3. **`l2` (P26, P31):** `tell` in the book's words, `show` from «مثال معرب», guided, then «أطبّق» and «التقويم النهائي»; «أعرب» by P31.
4. **`l3` (P27; punctuation by P34).**
5. **`l4` (P32):** عناصر الرسالة (p. 30, applied to the printed text on أبي خليل القبّاني), title → main idea → sub-ideas (pp. 46–47), reordering a sentence without losing its meaning (p. 66), from headings to a finished text (pp. 90–92), the daily schedule (pp. 116–117), the seminar and its elements (pp. 124–125).
6. **Unit test and revision units:** as in `arabic-g5`.

**New pattern P33, general grammar drills on a text (pp. 12, 85–86):** the book practises many earlier rules on one text, with no rule printed. Build: the text as a reading card; one short reminder card per group of rules (the form and one example each); then «أستخرج» → `mc` of the word or `sort` by kind; «أحوّل» → `fill` with three forms, or `wbank` for a whole sentence; the vowel after a tool (لِيُبَيِّنْ، كَيْ يُبَيِّنَ) → `fill` with vowel options. An item with several right words («جمع تكسير») becomes a `sort`, or a `mc` whose other options are of another kind.

**New pattern P34, punctuation (pp. 13–15, 49, 77, 98):** `tell` with one row per mark (name, shape, use, in the book's words); `show` on two short sentences; `match` mark ⇔ use; `fill` with the blank where the mark goes and three marks written with their names; `sort` of sentences by the mark they end with; `mc` «أَيُّ كِتَابَةٍ صَحِيحَةٌ؟» for the story «اللعب غير مسموح» (p. 13), where moving the comma changes the meaning. Only places the printed rule decides are asked. The semicolon peg (p. 49) is excluded: the book gives no rule for it.

**New pattern P35, the morphological scale (pp. 141–144, 147, 152):** `tell` with the letters in rows (ف ⇔ first letter, ع ⇔ second, ل ⇔ third); `show` on بَدَأَ (the book's own); `match` verb ⇔ its scale; `sort` ثلاثيّ / رباعيّ; `mc` «مَا عَيْنُ الْفِعْلِ فِي (نَظَرَ)؟»; `fill` of the scale with its vowels (فَعَلَ / فَعِلَ / فَعُلَ). The scale and its verb are always fully vowelled.

## Language and display

- Everything in Arabic, the child addressed with `[[masc|fem]]`; the book's first-person lines stay first person.
- **Diacritics (grade 6):** only where ambiguous, **except** the tested word and every option of a vowel, ending, passive or scale question, each grammar term the first time a card shows it, and every i'rab line.
- **Text cards:** the book's own vowelling; printing slips corrected and reported.
- **Grammar words:** the book's own terms (مبنيّ على الفتح / السكون / الضمّ، ضمير متّصل / مستتر تقديره، فعل لازم / متعدٍّ، مبنيّ للمعلوم / للمجهول، نائب الفاعل، ضمير رفع / نصب منفصل، الميزان الصرفيّ).
- Two-option book items get a third, plainly wrong option. An Arabic line ends with an Arabic word (or «؟» «!» after one).
- **Pictures:** proposed none; a picture an item rests on becomes a short description from the book file's `[ ]`. Library pictures for stickers only.
- **Production:** target 40%, never under 20%.

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Building the past verb:** تاء التأنيث الساكنة (مَلَأَتْ: الفتح) vs the moving تاء (قَرَأْتُ: السكون); ألف الاثنين (رَافَقَا: الفتح) vs واو الجماعة (حَفِظُوا: الضمّ); «كَبُرَ» vs «كَبُرْنَا» (p. 27).
- **The doer:** تاء التأنيث is a letter, never the doer (سَطَعَتْ: the doer is hidden, هي); a noun before the verb is not its doer (المبادراتُ تبقى → هي); «نا» in «رسمْنا» (doer) vs «علّمَنا» (object).
- **المدّ:** أَأْكُلُ → آكُلُ, أَانَسَ → آنَسَ; مُفَاجَأَات → مُفَاجَآت; مَرْفَأَان → مَرْفَآن; أَذْهَبُ stays as it is.
- **اللازم vs المتعدّي:** a prepositional phrase is not an object (فرحَ الطفلُ بالهديّةِ); an attached pronoun can be the object (تلاه، خطّه p. 63).
- **The passive:** the past takes ḍamma then kasra (حُفِظَ), the present ḍamma then fatha (يُحْفَظُ); the object becomes a raised نائب فاعل (شرحَ → شرحُ); the verb follows it in gender (تُنْقَلُ علومُ); the doer disappears from the sentence.
- **Middle hamza:** the stronger vowel decides (سُئِلَ، رُؤْية); the special cases break the rule: قراءة, مملوءة, ضوءَها, ضوءُها on the line; بيئة, هيئة after a still ياء. General vs special in one line (p. 88: نسأل، رؤية / أقرباءنا، هيئتهم).
- **Detached pronouns:** أَنْتَ vs أَنْتِ, إِيَّاكَ vs إِيَّاكِ (the vowel decides); هما and أنتما for both genders; الرفع stands for the mubtada, النصب for the object that comes before its verb.
- **Tanween of naṣb:** an extra alif (فوزًا), but none after ة (معلنةً), after a hamza on an alif (مبدأً), or after a hamza preceded by an alif (رداءً).
- **الألف اللّيّنة:** سما, نما / روى, سقى, اغتنى; the plurals رُبا، قُرى، ذُرا (p. 114).
- **The scale's middle vowel:** عَلِمَ, نَسِيَ (فَعِلَ); كَبُرَ, حَسُنَ (فَعُلَ); رَسَمَ (فَعَلَ).
- **Fact / opinion / imagination:** «يومٌ بألف يوم» (imagination), «للّغة العربيّة ثمانية وعشرون حرفًا» (fact), «اللوحة ليست جميلة» (opinion).

## Rules practised here but not printed in this book (approved)

| Rule | Where it is practised | Where the same series prints it |
|---|---|---|
| همزة القطع والوصل | pp. 28, 41 | grade 4 term 1 («سوف أبدو وردة»); grade 5 term 2 p. 39 (reasons) |
| الألف اللّيّنة | pp. 113–114 | grade 5 term 2 pp. 12–13 («القاعدة») |
| اسم الفاعل واسم المفعول | pp. 12, 18, 64 | grade 4 term 1 («كرة القدم») |

Proposed: the reminder card quotes the rule as those earlier books print it, and the report names the book. An item whose rule none of the transcribed books prints is excluded with that reason.

## Book errors (approved)

- **Corrected in the card and reported:** ص ٨ «كُنْتُ»; ص ٧٢ and ٧٤ «ماجد» → «مازن» as in the paragraph; ص ١٠٧ «تنظم الوقت» → «تنظيم الوقت»; ص ١٣٥ «ضميرُ رفعٍ»; small spelling slips (pp. 46, 68, 84, 96).
- **ص ١٤٨:** the poem has four verses, but the diagram asks for five. Its printed ideas fit verses 2 and 4, so verses 1–2 make the first section and 3–4 the second; «البيت الخامس» is excluded.
- **Not taught and not asked:** ص ٧٠ the date of اليوم العالميّ للّغة الأمّ (printed 21/1; the known day is 21 February); ص ٣٦ handball vs badminton; ص ١٤٠ the caption's year; ص ٣١ the title «نشيد الحجر» (the cover on p. 19 says «نشيد الحجارة»).
- **ص ٢٥:** item 3 repeats item 2, so it is excluded.

## Fixed people and scenes

None registered. The texts' characters (كندة، كنان، الجدّة، مازن، نبيل، لينا) are text only.

## Excluded, with reasons (starting set)

- **«أتأمّل»**, and «أستمع» items the printed text does not answer.
- **Reading aloud, reciting, acting, oral talk, debates and class contests** (pp. 60, 72): the engine cannot hear the child; memorising becomes a verse `order`.
- **الخط:** Ruqaa handwriting is manual, and the engine has no Ruqaa font (so the six flagged pages are not needed).
- **Open writing and opinions** («أكتب فقرة…»، «أختار عبارة أعجبتني»، «أنثر بيتاً…»، «أتحدّث لمدّة دقيقة…»، «تعلّمت من درس…»), including the picture of the martyrs' memorial (p. 17): no single key.
- **Games that need a die, a partner or a class** (pp. 31, 49, 135, 147): the game is excluded, and its questions with one answer are kept (مثنّى «منشأ», نائب الفاعل in «تُعمَّر الحضارة», ضمير نصب للمثنّى المخاطب…).
- **«مرّ» in the scale exercise (p. 143):** the book does not explain a doubled letter in the scale.
- **«أنا وأسرتي»، المشروعات، التدريب المنزلي، the self-assessment tables** (pp. 54, 98–99): home and manual work.

## Engine features needed

The substitutes of `arabic-g5` serve, and nothing blocks the building: no handwriting or Ruqaa font (excluded); no speech input (verse `order`); no Arabic typing (`fill`, `mc`, `match`, `letters`, heard spelling); no tapping a word or a punctuation place inside a text (`fill` with a blank, `mc`); an Arabic voice on the device for heard spelling (at most one or two a lesson).

## Building notes (u1-2)

- **Two grammar lessons in u1-2:** the drills of p. 12 overflow one lesson, so `l2` holds the nouns and `l2b` the verbs, each with its own copy of the poem card.
- **Punctuation tiles:** a mark is its own tile in `wbank` / `order` («قَالَتْ كِنْدَةُ : حَقًّا…») and may be the starred word in `err`; in `fill`, the options are the mark's name with its sign («النُّقْطَتَانِ (:)»). Never offer «،» as a distractor after a vocative: it is acceptable there too.
- **A passage of several lines** is written as a quoted JSON string (`pas: "…\n…"`); an unquoted `\n` shows as text.
- **لام الأمر** (p. 12) is excluded: no transcribed book of the series prints its rule.

## Building notes (u1-3 to u3-x)

| Unit | Lessons | Questions | Inventory | Excluded |
|---|---|---|---|---|
| u1-2 | 5 | 64 | 104 | 14 |
| u1-3 | 5 | 64 | 95 | 21 |
| u1-4 | 6 | 75 | 91 | 13 |
| u1-x | 3 | 35 | 37 | 5 |
| u2-1 | 4 | 48 | 72 | 11 |
| u2-2 | 5 | 60 | 73 | 12 |
| u2-3 | 5 | 61 | 68 | 12 |
| u2-x | 3 | 35 | 37 | 4 |
| u3-2 | 5 | 62 | 72 | 10 |
| u3-3 | 5 | 62 | 78 | 12 |
| u3-4 | 4 | 49 | 46 | 9 |
| u3-x | 3 | 36 | 39 | 7 |
| **Term 1** | **53** | **651** | **812** | **130** |

- **Production:** about 40% to 60% in every lesson; short of it, turn a `mc`/`fill` into `letters` (one word), `wbank` (a whole sentence or an i'rab line) or a two-bin `sort`.
- **I'rab with long terms** (ضمير رفع منفصل…) passes the tile limit in `wbank`: make it an `order` of four chunks (kind / building / place / role).
- **Three-bin `sort`** fits the phone only with one-word items; phrases («ساكنة قبلها كسرة») take two bins, and the third case moves to a `match`.
- **Copied texts:** each verse row is checked to its last word. «خِذلانَها للشَّرقِ خِذلانُ» (p. 82) was once cut at its first «خذلان»; it is corrected in u2-3 and u2-x.
- **A rule card's examples are never the words asked** beside it; the book's asked words are kept for the questions.
- **Revision units** quote the rule cards of the units they review, word for word; `xlr` of units 1, 2 and 3 reviews its own unit's objectives.
- **Long prose** (p. 121) is split over three cards, one sentence group a row.
- **Rules excluded because no transcribed book of the series prints them:** لام الأمر (p. 12), الجزم (pp. 54, 152); also the weight of the doubled verb «مرّ» (p. 143).
- **Listening lesson of unit 3:** only «أبحاث» and «جيل» are asked; the synonym of «ميوله» is excluded with the rest of the story.
- **Verses with more than one right choice** (p. 149, items 3 and 4) are excluded.
- **Hints** use «نحن» or `[[masc|fem]]`, never a bare masculine imperative.

---

# Term 2 (units ٤–٦)

> أسلوب الفصل الثاني: خريطة وحداته، وما يخصّه من أنماط وفخاخ وأخطاء ومستبعَد. كلّ ما لم يُذكر هنا يبقى كما في الفصل الأول أعلاه.
> المصدر: `arabic-g6-s2-book.txt` وخريطته (الطريقة «أ»، ص ١–١٦٠، بلا صفحة معلَّمة). قُرئ الكتاب كاملاً قبل كتابة هذا القسم.

Everything above holds (lesson shape, item ids, patterns, language, traps already taught). Below is only what term 2 adds.

## Term 2: lesson map

The book has the same shape as term 1. Units 4 and 6 open with a listening lesson (اخترت لكم pp. 4–7, لماذا نرى من زاوية واحدة؟ pp. 106–109) whose text is not in the pupil's book. Unit ids, labels and `order` follow the same formula and never meet term 1's (u1–u3, orders 1020–3900).

| Unit id | order | Book lesson | Pages | Grammar · spelling · expression | Hudhud lessons |
|---|---|---|---|---|---|
| u4-2 | 4020 | ٢ العيد (شعر) | ٨–٢١ | أسماء الإشارة · تثنية الأسماء المهموزة الآخر · بطاقة التهنئة | l1 l2 l3 lt |
| u4-3 | 4030 | ٣ جديرون بالحياة (نثر) | ٢٢–٣٧ | الأسماء الموصولة · تثنية الأفعال المهموزة الآخر · مخطّط المشاركة بمناسبة | l1 l2 l3 lt |
| u4-4 | 4040 | ٤ يناديني الصباح (شعر) | ٣٨–٥١ | الأسماء الخمسة: علاماتها (l2)، ياء المتكلّم والإعراب (l2b) · تعزيز تثنية المهموز | l1 l2 l2b l3 lt |
| u4-x | 4900 | تقويم الوحدة الرابعة · ١ اخترت لكم (استماع) | ٤–٧، ٥٢–٥٦ | texts and words · the unit's rules · cumulative review | xl1 xl2 xlr |
| u5-1 | 5010 | ١ لأنهم يستحقون (نثر) | ٥٨–٧١ | المبتدأ والخبر (l2)، علامات الرفع والإعراب (l2b) · تعزيز الهمزات | l1 l2 l2b l3 lt |
| u5-2 | 5020 | ٢ يبنون عزّ الأوطان (شعر) | ٧٢–٨٣ | الأفعال الناقصة (l2)، علامات الاسم والخبر (l2b) · ألف التفريق; the number puzzle | l1 l2 l2b l3 lt |
| u5-3 | 5030 | ٣ حقّ لهم، واجب علينا (مسرحيّة) | ٨٤–١٠١ | الأحرف المشبّهة بالفعل (l2)، العلامات (l2b) · مواطن الحذف: ها التنبيه، ابن وابنة · الحوار، ترتيب الفقرة; the wheel | l1 l2 l2b l3 l4 lt |
| u5-x | 5900 | تقويم الوحدة الخامسة | ١٠٢–١٠٤ | the verses of الرصافي and شوقي · the unit's rules · cumulative review | xl1 xl2 xlr |
| u6-2 | 6020 | ٢ وشوشات الساقية (شعر) | ١١٠–١٢٣ | الصفة والموصوف · تعزيز الحذف والزيادة · عناصر القصة القصيرة; the word grid | l1 l2 l3 l4 lt |
| u6-3 | 6030 | ٣ رحلة بحرية (نثر) | ١٢٤–١٣٧ | العطف · التاء المربوطة والمبسوطة; the turtle's life cycle | l1 l2 l3 lt |
| u6-4 | 6040 | ٤ تجدّد الحياة (شعر) | ١٣٨–١٤٩ | العدد المفرد ومعدوده (l2)، المطابقة والمخالفة (l2b) · تدريبات إملائية عامّة; the crossing-out game | l1 l2 l2b l3 lt |
| u6-x | 6900 | تقويم الوحدة السادسة · ١ لماذا نرى من زاوية واحدة؟ (استماع) | ١٠٦–١٠٩، ١٥٠–١٥٥ | the verses of أبو ماضي, the verse story of شوقي · the unit's rules · cumulative review of the term | xl1 xl2 xlr |

12 Hudhud units, 52 lessons. The lesson column is the plan: a lesson under 9 independent questions is merged into its neighbour, one over 13 is split, and the report says so. No unit: cover and contents (1–2), objectives pages (3, 57, 105: coverage lines of the revision units), projects (156–158), home Ruqaa practice (159–160).

**Course header** from the first term-2 unit on (only `source` changes):

```json
{"id": "arabic-g6", "subject": "arabic", "grade": 6, "title": "العربية لغتي", "source": "كتاب العربية لغتي، الصف السادس الأساسي (٢٠٢٥–٢٠٢٦): الفصل الأول، الوحدات ١–٣، والفصل الثاني، الوحدات ٤–٦."}
```

**Question reference:** the two books both start at page 1, so a term-2 reference carries the term: `@src الفصل ٢، ص ١٤، القواعد: التقويم ١`. Item ids keep their page form; they are read inside their own unit.

**The listening lessons:** story questions are excluded. Kept from «اخترت لكم»: مفرد «مهامّ», جمع «مكسب», and the matching of Ibn al-Muqaffa's two printed sayings with their meanings (p. 5). Kept from «لماذا نرى من زاوية واحدة؟»: the printed card on الدكتور صلاح الأحمد (p. 108) as a short reading text; the comparison with زها حديد is excluded.

## Term 2: patterns

P25–P35 serve. Three additions:

**P36, words that enter the nominal sentence (كان وأخواتها pp. 76–79, إنّ وأخواتها pp. 92–95):** one frame for both, so the child sees the mirror. `tell` with two rows (الاسم، الخبر) and the sign of each; `show` from the «مثال معرب»; then `match` sentence before ⇔ after; `fill` of the ending or of the letters (مبدعون / مبدعين / مبدعان); `wbank` of the changed sentence with the unchanged form as the distractor; `sort` اسم / خبر, or by sign (الضمّة / الألف / الواو); `err` on the noun that should have changed; i'rab by P31. **Always fully vowelled**, since only the ending carries the answer. Meanings of إنّ وأخواتها (p. 92) → `match`.

**P37, number and counted noun (pp. 142–145):** numbers are asked in words, never as digits to type. `tell`: ١–٢ agree, ٣–١٠ oppose, the counted noun of ٣–١٠ is a plural in jarr. `show` finds the singular first (قصص ← قصّة، مؤنّث ← ثلاثُ). Then `fill` (ثلاث / ثلاثة / ثالث), `sort` of nouns «ثلاثة… / ثلاث…», `wbank`, `err`, and p. 145's paragraph with the number given in digits in the question (the book leaves it open, so the digit fixes one answer).

**P38, a prose play (pp. 85–87):** one reading card per scene, the speaker before each line, stage directions marked as description. Questions: who says it → `mc` or `match`; order of events → `order`; المهن والأدوات → `sort`; حقّ / واجب / رأي / خيال (p. 90) → `match` (four kinds do not fit a `sort` on the phone). The three scenes take more than one reading card each if a card passes six rows.

Recurring in the texts: a word in several senses (العذب p. 40, تلتهم p. 89, الدفء p. 112, تراقصت and تشقّ p. 127, دمع p. 141) → `match` sentence ⇔ meaning; idea ⇔ verse (pp. 10, 40, 113) → `match`; خيال / رأي / حقيقة / نصيحة (pp. 61, 113, 128) → `sort` or `match`.

**Games kept:** the number puzzle (p. 83: ال، عم، لمع → «العمل») → `letters`; the wheel (p. 101) → two `wbank`: «إِنَّ اللَّاعِبِينَ مُدَرَّبُونَ تَدْرِيبًا مُتْقَنًا»، «كَانَ اللَّاعِبُونَ مُدَرَّبِينَ تَدْرِيبًا مُتْقَنًا»; the grid (p. 123) → the adjective of each described picture (مُلَوَّنَة، كَبِير، بَارِد) by `letters`, the shared letters taken from the grid; the crossing-out game (p. 149) → rows 1, 3, 4 (الفصول، تجدّد، الحياة); row 2 is printed empty, so it is excluded.

## Term 2: traps (each gets an independent question)

- **أسماء الإشارة:** هؤلاء for both genders; اللحظات takes هذه (not هؤلاء); هاتان keeps its alif in writing while هذا، هذه، هذان، هؤلاء drop it (p. 96).
- **الموصولة:** اللذانِ / اللذَيْنِ and اللتانِ / اللتَيْنِ by position; الذينَ (plural) vs اللذَيْنِ (dual); after changing the noun to the dual its verb changes too (p. 30).
- **الأسماء الخمسة:** the letter is the sign (أخوك / أخاك / أخيك), but with ياء المتكلّم the vowel is hidden (أخي); the noun must be مضاف.
- **تثنية المهموز:** nouns on alif → مدّة (مبدآن، ملجآن، نبآن); after a joining sukun → نبرة (عبئان، دفئان، شيئان); after a non-joining sukun → the line (جزءان، ضوءان، هدوءان); after a vowel → like the middle hamza (شاطئان، تلكّؤان); **verbs keep the hamza and add an alif (قرأا، ملأا), unlike nouns.**
- **المبتدأ والخبر:** the predicate follows in number, and its sign is a letter in the dual and the sound masculine plural; جمع التكسير takes the ḍamma (الشبابُ).
- **كان vs إنّ:** كان raises then puts in naṣb, إنّ the opposite; «ذو» → كان: ذا as khabar, إنّ: ذا as ism; جمع المؤنّث السالم takes the kasra in naṣb (the book's own footnotes, pp. 78, 93).
- **ألف التفريق:** رسموا، ذهبوا have it; تعلو، يغفو، يشدو (root و) and معلّمو، متسلّقو، مهندسو (plural in iḍāfa) do not.
- **ابن / بن:** dropped only between two names, the second the father of the first; kept in «ابن المقفّع», «ابن الوليد», «ابنة عمّي»; «قيس بن الملوّح» (p. 155).
- **الصفة:** agrees in four things at once; a plural of things takes a feminine singular adjective (السهول المزيّنة، الظواهر الطبيعيّة); an adjective after an iḍāfa may describe the first noun (أسراب الطيور الشادية: read the sentence).
- **العطف:** the coupled noun copies the ending; «فـ» and «ثمّ» differ in delay, so a blank is asked only when the sentence decides.
- **التاء:** أوقات، بيوت (singular ends in ت) vs قضاة، بناة، حماة، رعاة (it does not); أصواتنا → أصوات, مدرستي → مدرسة.
- **العدد:** the gender is the **singular's** (ثلاثة أقلام ← قلم); ٨–١٠ like ٣; one and two come after their noun.

## Term 2: rules practised but not printed in this book

| Rule | Where | Card taken from |
|---|---|---|
| همزة القطع والوصل | pp. 66–67, 146 | the term-1 card (u1-3) |
| الهمزة المتوسّطة وحالاتها الخاصّة | pp. 67–68, 146 | grade 6 term 1 (u2-1، u2-3) |
| الهمزة المتطرّفة | pp. 67, 146 | grade 5 term 2 («القاعدة») |
| الألف الليّنة (بناها، دعانا مجرَّدتين) | p. 146 | grade 5 term 2 (as in term 1) |
| الفاعل المستتر | p. 71 | the term-1 card (u1-4) |

## Term 2: book errors

- **Corrected in the card and reported:** p. 143 «وتِسعُ مُعلِّمينَ» → «وتِسعةُ» (it breaks the lesson's own rule; also a good `err`); p. 134 the verse with its halves swapped (→ as on p. 73); p. 144 «شجرات» → «ثمرات»; p. 77 «خبر اسم صار» → «خبر صار»; p. 9 «ماأجمل»; p. 85 «حياتُكَ»; p. 95 «بالتحدّيات»; p. 125 «الحَيْد» and «سفينة الرِّحلات»; p. 132 «حَلَمْتُ» (the book has both vowels; the dream verb takes fatḥa); the small vowel and spacing slips of the book file's list.
- **Not taught as a fact and not asked (approved):** pp. 125, 128 «القرش لا ينتمي إلى البيئة البحرية السورية» labelled «حقيقة». Sharks are recorded off the Syrian coast (Alkusairy and Saad 2018, by-catch sharks from the Syrian coast). The line stays in the story card, because it is the text; the «حقيقة» item uses another sentence of the text. Likewise «انعدام الأوكسجين» in the deep (p. 125) is not asked.
- **p. 47, the dual of the present verb (approved):** the printed rule (p. 31) gives «يقرأان، يبدأان», while «يقرآن، يبدآن» is common in other books. The card follows this book's rule; «يقرآن» is never offered as a wrong option.

## Term 2: excluded, with reasons (added to term 1's list)

- Blanks with several right answers: the conjunction road (p. 137), synonyms offered as a free choice in the farmer paragraph (p. 91: only its order is asked).
- The die cube (p. 37; its six pictures become `match` relative noun ⇔ whom it stands for), the postman (p. 21), story from pictures (p. 51), the lists of the worker's rights that the text does not state (p. 75).
- «أكتب أكبر عدد من الكلمات» (pp. 55, 152): open.
- The two listening stories (pp. 4–7, 106–109) are not printed in the pupil's book: only what the page itself states is asked.
- The crossing-out row 2 (p. 149): its boxes are empty in the book.
- i'rab of a kind no transcribed book teaches (فعل الأمر «احفروا», p. 153).
- The seminar box (p. 142): already built from the fuller lesson of term 1 (u3-3); one or two recall questions only.
- The projects (pp. 156–158) and الخط, as in term 1.

## Term 2: building notes and results

| Unit | Lessons | Questions | Production | Inventory | Excluded |
|---|---|---|---|---|---|
| u4-2 | 4 | 51 | 45% | 87 | 10 |
| u4-3 | 4 | 51 | 45% | 81 | 11 |
| u4-4 | 5 | 61 | 48% | 77 | 10 |
| u4-x | 3 | 36 | 47% | 35 | 9 |
| u5-1 | 5 | 62 | 45% | 87 | 10 |
| u5-2 | 5 | 62 | 45% | 75 | 11 |
| u5-3 | 6 | 72 | 49% | 115 | 11 |
| u5-x | 3 | 35 | 51% | 36 | 5 |
| u6-2 | 5 | 62 | 48% | 91 | 12 |
| u6-3 | 4 | 52 | 50% | 115 | 13 |
| u6-4 | 5 | 62 | 48% | 88 | 10 |
| u6-x | 3 | 37 | 51% | 59 | 13 |
| **Term 2** | **52** | **643** | | **946** | **125** |

- **A blank with several right answers** can still be asked when only one option belongs to the kind asked: the two conjunction blanks of p. 130 offer one conjunction beside «عن، لم» and «لن، من».
- **A free «write three sentences» task on one word** («تردّد», p. 152) becomes a `match` of three sentences with three meanings.
- **A rule card's examples are never the words asked beside it.** This was missed in the first draft of unit 6 (numbers, the two tā's, conjunctions) and corrected before the course file was final: check it for each lesson.
- **Numbers (p. 145):** any number fits the blank, so the options are one number in three forms (أَرْبَعَ، أَرْبَعَةَ، أَرْبَعَةُ).
- **Changing a sentence to the feminine** (p. 145, 2): the prompt names the replacement nouns (طالبات، قصائد), so there is one answer.
- **Stories in pictures** (pp. 121–122) are given as a `scene` card, one row a picture; the time is asked only where the page prints it.
- **Letters games** (pp. 123, 149): each word is a `letters` question; the crossed-out words are named in the prompt.
- **The last `xlr`** reviews the whole term with cards copied from the revision units of units 4 and 5.
- **Inferred answers** (the book prints no key): the ideas of the verses (pp. 140, 150), the general idea of each text, the meanings of coloured words (pp. 112, 127, 141), the moral of the stories (pp. 121, 122, 153).

## Change log

- **2.1** (25 Dec 2026): term 2 complete: results table and building notes; the two conjunction blanks (p. 130) and «تردّد» (p. 152) are asked, not excluded; two more misprints listed.

- **2.0** (24 Dec 2026): term 2 (units 4–6) from its whole text (method «أ», pp. 1–160): 12 units, new patterns P36 (كان and إنّ), P37 (numbers), P38 (a prose play), traps, rules not printed in the book, book errors, exclusions; term 1 untouched.
- **1.2** (24 Dec 2026): term 1 complete; results table and building notes of u1-3 to u3-x (production, i'rab chunks, three-bin sorts, copied verses, revision units, rules excluded).
- **1.1** (24 Dec 2026): building notes from u1-2 (two grammar lessons, punctuation tiles, passages of several lines, لام الأمر excluded).
- **1.0** (24 Dec 2026): first version, from the whole term-1 text (method «أ», pp. 1–160) and its map: 12 units, the `arabic-g5` lesson shape and item ids, new patterns P33 (general grammar drills), P34 (punctuation) and P35 (the morphological scale), rules not printed in this book, book errors, traps, exclusions.
