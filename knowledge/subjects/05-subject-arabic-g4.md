# Subject style: Arabic language «العربية لغتي», grade 4 (`arabic-g4`)

> أسلوب مادة العربية لغتي للصف الرابع (الفصل الأول) وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر نصٌّ مكتوب للفصل كله بلا فواصل صفحات وبلا وصف للصور ولا نصوص استماع؛ فالصفحة من الفهرس، ونشاط الصورة والخط والاستماع يُستبعد، والقصيدة كاملةٌ في بطاقة.

**Version 1.2** · 4 Nov 2026 · v1.0 approved by the user the same day («اكمل»); 1.1 adds what `u1-1` showed; 1.2 adds what the other eleven units showed (change log)

This file is for this subject only. General rules: `01`, `03`, `04`. The closest precedents: `islamic-g4` and `social-g4` (same grade, same kind of source text, reading cards, `sort` / `err` / `order` patterns, unit test), and `english-g4/g5` for the reading-text pattern P03 and the grammar pattern P02, here in Arabic.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "arabic-g4", "subject": "arabic", "grade": 4, "title": "العربية لغتي", "source": "كتاب العربية لغتي، الصف الرابع الأساسي، الفصل الأول (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الوحدات ١–٣ (ص ٤–٧٦)."}
```

- No `digits` field: Eastern digits are the default for a non-English course.
- Lesson source `arabic-g4-<unit>.hud`; delivered `deliver/arabic-g4-<unit>.hudhud.json`.
- Semester 2 (a later book) continues the same course id with units `u4-…` onward.

## Lesson map **(ask: grouping and order)**

The book: three units of three «مهارات اللغة» lessons (7 pages each, a poem or a prose text, each with its own reading, comprehension, spelling, handwriting, grammar, writing and a game), units 1 and 2 add a listening lesson (2 pages, its text not in the pupil's book), each unit closes with «أختبر معلوماتي». Unlike `social-g4`, **one book lesson is already a full Hudhud unit**: it holds three concepts (the text, a grammar rule, a spelling rule) and gives three Hudhud lessons plus a unit test. Each «أختبر معلوماتي» is a revision unit ending with a cumulative review (P20); a listening lesson joins its unit's revision (below).

- Unit id `u<book unit>-<lesson>`; revision `u<book unit>-x`. Lesson ids `u1-1l1` (القراءة والفهم), `u1-1l2` (القاعدة), `u1-1l3` (الإملاء والتعبير), `u1-1lt`; `u1-xl1`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × lesson; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسُ الْأَوَّلُ»; revision «الْوَحْدَةُ الْأُولَى: أَخْتَبِرُ مَعْلُومَاتِي». `title` = the lesson's name as printed (عَادَ الرَّبِيعُ).

| Unit id | order | Book lesson (as printed) | Pages | Hudhud lessons |
|---|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى (البيئة) ١ عاد الربيع | ٤–١٠ | text (poem) · أحرف الجر · التضعيف + replacing words · test |
| u1-2 | 1020 | ٢ البحر ينادينا | ١١–١٧ | text (poem) · الأحرف الناصبة · التاء المربوطة والمبسوطة + replacing words · test |
| u1-3 | 1030 | ٣ رئة الأرض | ١٨–٢٤ | text (prose) · الماضي والمضارع والأمر · dictation words + replacing words · test |
| u1-x | 1900 | ٤ الطبيعة معلّم دائم (استماع) · أختبر معلوماتي | ٢٥–٢٩ | book test items (+ listening items) · cumulative review |
| u2-1 | 2010 | الوحدة الثانية (الصحة والتوعية) ١ كرة القدم | ٣٠–٣٦ | text (poem) · اسم الفاعل واسم المفعول · التضعيف + replacing phrases · test |
| u2-2 | 2020 | ٢ سوف أبدو وردة | ٣٧–٤٣ | text (poem) · أحرف العطف · همزة القطع وهمزة الوصل + replacing phrases · test |
| u2-3 | 2030 | ٣ أطفال بين الواقع والخيال | ٤٤–٥٠ | text (prose) · الجملة الاسمية · the printed dialogue, dictation words · test |
| u2-x | 2900 | ٤ خيبة أمل المكروبات (استماع) · أختبر معلوماتي | ٥١–٥٤ | book test items (+ listening items) · cumulative review |
| u3-1 | 3010 | الوحدة الثالثة (دنيا العلوم) ١ مملكة النحل | ٥٥–٦١ | text (poem) · الجموع · التاء + striking extra words · test |
| u3-2 | 3020 | ٢ الباخرة | ٦٢–٦٨ | text (poem) · أدوات الاستفهام · الهمزة المتوسطة + striking extra words · test |
| u3-3 | 3030 | ٣ الساعة البيولوجية | ٦٩–٧٥ | text (prose) · الاستفهام والتعجب · striking extra words, opposites · test |
| u3-x | 3900 | أختبر معلوماتي | ٧٦ | book test items · cumulative review |

12 Hudhud units, about 46 lessons. Alternative considered: two book lessons per Hudhud unit (as in `social-g4`): rejected, a lesson's three concepts already fill three Hudhud lessons. The projects (pp. 77–79) and the reading-interest scale (p. 80) have no unit.

**The listening lessons (ask):** their texts are not in the pupil's book, so every question on the story is excluded. Kept, in the unit's revision lesson `u<n>-xl1`, only the items whose answer does not need the story and has one answer: the singular of أحضان، نفوس، ثمار (p. 25); style and punctuation of the two printed sentences «هل حاولت التسلل…» / «يا لهم من مزعجين» (p. 51), each taught on a card first. Their synonyms and opposites (هزيلاً، التسلل، الرحيل) accept several answers: a `mc` with one clearly right option and two clearly wrong ones, or excluded if no such set is clean.

## Source and inventory

- **The text (ask: where it lives):** the tutor skill's `arabic-s1.md` (`ls /mnt/skills/*/student-tutor/references/grade-4/arabic-s1.md`), read in place, as for `islamic-g4`; the map `texts/arabic-g4/00-map.txt` gives each lesson's pages and line range. Proposed: not copied into the project (105 KB) while space is short; if the tutor skill is not enabled in a later conversation, ask the user to enable it or to allow copying it to `texts/arabic-g4/book.md`. `arabic-s1-notes.md` beside it is the tutor's answer sheet: it double-checks a key, never decides one.
- **No page breaks, no picture descriptions, no listening texts:** a lesson's pages are its range in the contents table.
- **Layout noise** in the file is dropped when copying: `$\leftarrow$` = «←», `$\neq$` = «≠», kashida (ونــــســائم = ونسائم).
- **What an item is:** the unit opener's definition (البيئة، العلوم…); each verse (two hemistichs) or each sentence of a prose text; each word of «معجم الكلمات»; each item of each activity (الفهم القرائي، الإملاء، أُنمي لغتي، أعبر كتابياً، ألعب وأتعلم); each line of a rule box («أتعلم / أتذكر / ألاحظ وأتعلم»); each item of «أختبر معلوماتي».
- **Item id** `<lesson's first page>.<box><n>.<item>` (the converter adds `p`):
  `U` unit opener · `0` أتأمل وأتحدث · `L` أستمع وأناقش · `R` the text (`R.3` = verse or sentence 3; prose `R2.1` = paragraph 2, sentence 1) · `M` معجم الكلمات · `C` الفهم القرائي (`C3.2` = activity 3, item 2) · `O` أتواصل شفوياً · `D` إملاء (`D0` its rule box or text) · `K` الخط · `G` أُنمي لغتي (`G0.1` its rule box) · `E` أعبر كتابياً · `P` ألعب وأتعلم · `F` أنا وأسرتي · `S` a listening lesson (first page 25 or 51) · `T` أختبر معلوماتي (first page 27, 53, 76).
  Examples: `4.R.3` (والحقل بالقمح اكتسى…), `4.C1.2` (عكس البخل), `11.G0.1` (أن – لن – كي), `55.G3.4` (فلاحون), `27.T2.3`.
- **Question reference:** `@src ص ٤–١٠، الفهم القرائي ٢` · `@src ص ١١–١٧، أُنمي لغتي ٢` · `@src ص ٢٧، أختبر معلوماتي ١` (short: a long one pushes the options off the phone screen).
- **Keys the book does not print** (most comprehension answers): a key is used only when the lesson's own text decides it and no grade-4 teacher could argue it; the card or the passage shows that text. Open answers («تعلمت من…»، «أعطي جملة من عندي») are excluded or become a `mc` whose right option is the text's own words and whose wrong options are plainly wrong.

## Usual unit structure

A book lesson: أتأمل وأتحدث → أستمع وأناقش → أقرأ (the text, sometimes «معجم الكلمات») → الفهم القرائي → أتواصل شفوياً → إملاء → الخط → أُنمي لغتي (a rule box and 2–4 exercises) → أعبر كتابياً → ألعب وأتعلم → أنا وأسرتي.

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», a two-line summary of the text in Arabic words of our own (not the text), the grammar rule and the spelling rule with an example each, and the tip «[[اقْرَأِ|اقْرَئِي]] الْقَصِيدَةَ بِصَوْتٍ مَسْمُوعٍ مَعَ أَهْلِكَ».
2. **Lesson 1, the text (P25):** words card, the whole text card(s), comprehension questions in the book's order, then a question for each verse or sentence the book's activities leave uncovered, and one or two verse `order` questions (the book's «أحفظ مقطعاً»).
3. **Lesson 2, the grammar rule (P26):** the four stages (`tell`, `show` on a sentence not asked, guided, independent), the book's exercises, «ألعب وأتعلم» when it practises the rule.
4. **Lesson 3, spelling and writing (P27, P28):** the spelling rule in four stages with the dictation's own words; then «أعبر كتابياً» (replace or strike words) and any game left. A short spelling rule (the dictation words of u1-3, u2-3) is enriched with the text's other words of the same kind, never padded.
5. **Unit test** `<uid>lt` (P19 adapted): reminder cards `k1…`, 9–11 questions, ~45% production.

**New patterns** (proposed for `03` with the first unit that uses them):
- **P25 Arabic reading text (poem or prose):** P03 in Arabic. `t1 tell: كَلِمَاتُ النَّصِّ | kind: words` with `row: word => meaning` (the «معجم» words, plus words the questions ask about); `tx tell: <title> | kind: reading` with the text line naming the poet and «سَتَجِدُ النَّصَّ فِي زِرِّ «ذَكِّرْنِي» مَعَ كُلِّ سُؤَالٍ», one verse per `eg:` line with its hemistichs joined by « … », at most 6 lines a card (a longer poem takes `tx2`); every comprehension question `rc: tx` (or `tx2`). Book activities: antonym / singular / synonym → `fill` or `mc` with the verse in `pas:`; «أرتب الفكر» → `order` of the idea chunks with `joiner: " ← "`; «أختار حالة كل مما يأتي» → `match` (النَّهْرُ ⇔ ضَاحِكٌ); cause ⇔ result → `match`; «رأي / حقيقة / خيال» → `sort` into the book's bins; «رقم البيت» → `mc` «أَيُّ بَيْتٍ يَدُلُّ عَلَى…؟» with hemistichs as options; «أستبعد…» → `mc` «أَيُّهَا لَا يَنْتَمِي…؟» (odd word written first); memorising → `order` of one verse in 4–7 word chunks (production).
- **P26 Arabic grammar rule:** P02 in Arabic. `tell` with the book's rule box in its words (at most two sentences), `row:` of the forms (حرف الجر ← الاسم المجرور مكسور), two `eg:` from the text with the key word in bold and fully vowelled, `ok:` / `no:` with the vowel error a child makes (ok «فِي حِضْنِ السَّمَاءِ» / no «فِي حِضْنُ السَّمَاءِ»). Questions: `fill` with vowel options (الشَّبَابَةِ / الشَّبَابَةُ / الشَّبَابَةَ), `sort` (حَرْفُ جَرٍّ / لَيْسَ حَرْفَ جَرٍّ; ماضٍ / مضارعٌ / أمرٌ; the three plurals), `match` (فعل ⇔ اسم الفاعل), `err` with the wrong vowel or tool starred, `order` of chunks of a short sentence when its order is forced, and the book's paragraph with blanks as successive `fill` questions.
- **P27 Arabic spelling (إملاء):** `tell` from the book's «أتذكر» box (or, where the book has none, from its dictation title, with the text's words as the rows); `show` on a word not asked; `sort` (تَاءٌ مَرْبُوطَةٌ / تَاءٌ مَبْسُوطَةٌ; هَمْزَةُ قَطْعٍ / هَمْزَةُ وَصْلٍ); `mc` «أَيُّ كِتَابَةٍ صَحِيحَةٌ؟» with the child's real error forms (دَجَاجَة / دَجَاجَت / دَجَاجَه); `mc` «فَوْقَ أَيِّ حَرْفٍ نَضَعُ الشَّدَّةَ…؟»; `letters` with the right ending tile among the letters; **heard spelling:** `listen: <word> | lang: ar` with three spellings as options (the engine shows the word written where the device has no Arabic voice, so at most one or two a lesson).
- **P28 Better wording («أعبر كتابياً»):** «أستبدل» → `match` plain word ⇔ the book's nicer word (the book's own bank, so the pairs are printed), then the book's paragraph as `fill` with the bank as options; «أشطب الزائد» → `mc` «مَا الْعِبَارَةُ الْأَجْمَلُ بَعْدَ شَطْبِ الزَّائِدِ؟» whose key is one trimmed form and whose wrong options are the untrimmed form and a form that drops a needed word; **the other valid trimmed form never appears as an option**. «أكتب أربعة أسطر» is excluded.
- **P29 Language game («ألعب وأتعلم»):** letter puzzles → `letters` or `mc` (أسود، روان، الاستفهام); «غير» sentences → `fill`; letter-built words → `sort` «كَلِمَةٌ مِنْ حُرُوفِ حَاسُوبٍ / لَيْسَتْ مِنْهَا»; opposites → `match`.
- **Printed dialogue** (u2-3, الجوال والكتاب, 9 lines): P06, two `seq` of four lines with `given: 1`, speakers as printed.
- **Arabic unit test** (P19 adapted, no English listening): two `err` (a wrong vowel or a wrong tool: «نُحَافِظُ عَلَى *الْغَابَاتُ* …» → الْغَابَاتِ), a `sort`, a verse `order`, a `match` of meanings or opposites, two `tf` on traps asked as «هَلْ هَذِهِ الْجُمْلَةُ صَحِيحَةٌ لُغَوِيًّا؟» (`$GRAMMAR_TF`), a `letters`, one heard spelling, the rest `fill` / `mc`.

## Language and display **(ask when in doubt)**

- Everything in Arabic, addressing the child with `[[masc|fem]]`; the book's first-person lines («أنا تلميذ مجتهد») stay first person.
- **Diacritics:** grade 4, only where ambiguous, **except** (a) the tested word and every option of a vowel question carry their full final vowel, (b) each term the first time a card shows it (حَرْفُ الْجَرِّ، الِاسْمُ الْمَجْرُورُ، الْأَحْرُفُ النَّاصِبَةُ، اسْمُ الْفَاعِلِ، اسْمُ الْمَفْعُولِ، الْمُبْتَدَأُ، الْخَبَرُ، جَمْعُ التَّكْسِيرِ، هَمْزَةُ الْوَصْلِ، التَّضْعِيفُ).
- **The text card (ask):** each text copied as printed in the file, with its own (partial) diacritics; kashida removed; obvious copying slips corrected and reported (عاد الربيع «هيّابنا» = «هيّا بنا», as the book's own dictation prints it). Proposed: no added diacritics on the poems (the book's reading activity is the child's own vowelling).
- Terms exactly as in the book (الفكر الرئيسة، الفكرة العامة، رأي – حقيقة – خيال، همزة أولية، التاء المبسوطة، أدوات الاستفهام).
- Numbers in words and Eastern digits; an Arabic line ends with an Arabic word (or «؟» «!» after one).
- Two-option book items get a third, plainly wrong option, never a second valid one.
- Pictures are rare: the text needs none; a picture only where it carries evidence (the smiling and sad faces of «رئة الأرض» C6, drawn as two simple faces). Sticker pictures from the library.

## Traps specific to this subject (each gets an independent question when its unit comes, in the book's wording)

- **الاسم المجرور** takes the kasra: «على الغاباتِ» (not الغاباتُ / الغاباتَ); the attached prepositions بـ، كـ، لـ hide inside a word (بالألوان، كشموخ، لزيارة); «هو، أو» are not prepositions.
- **الأحرف الناصبة** أن، لن، كي enter the present verb and give it the fatha (يحافظَ، تكونَ، نهتمَّ); «كي» is not «إلى»; «إلى، أو» are not أحرف نصب.
- **The three tenses:** past (رسمَ) / present (يرسمُ) / imperative (ارسمْ, request, ends in sukun: ادرسْ، اعملْ); «النضارة» is a noun, not a verb.
- **اسم الفاعل vs اسم المفعول:** who did it (كاتب، زارع، قارئ) vs what it was done to (مكتوب، مزروع، مقروء); «قراءة» is neither.
- **أحرف العطف** و / ثم / أو: «ثم» for a later step, «أو» for a choice («إما مطراً أو ثلجاً»).
- **الجملة الاسمية:** المبتدأ and الخبر both with the damma; the khabar follows the mubtada in gender (الرياضةُ ممتعةٌ، الكتبُ مرتّبةٌ، العلمُ مفيدٌ, not ممتعٌ).
- **الجموع:** مؤنث سالم ـات / مذكر سالم ـون، ـين / تكسير changes the word (أطباء، ورود، أقلام); one word may have both (شجرة: شجرات، أشجار; عامل: عاملون، عمّال).
- **أدوات الاستفهام:** مَن person, كم number, أين place, متى time, ماذا thing or action; «هذا، أو، أنا» are not tools.
- **استفهام vs تعجب:** both may start with «ما» (ما فوائد الرياضة؟ / ما أعظم العلم!); the mark decides.
- **التاء:** مربوطة at the end of a noun (دجاجة، مدة، تسعة); مبسوطة in a verb (ضاعت، بحثت) **and** in a plural ending ـات (النحلات، الزهرات).
- **همزة القطع vs الوصل:** written and said (أغسل، إلى، أرض) vs said only at the start and written as a bare alif (انظر، اغتسل، استحمت، ارتوى).
- **التضعيف:** the shadda sits on the letter after a silent lam (الصّرف → الصاد; الرّياضة), and inside words (صحّة، قوّة، محبّة).
- **Synonym vs opposite:** (السخاء – العطاء) and (رابح – فائز) are synonyms; the opposite of الحر is البرد, not الدفء.
- **Fact / opinion / imagination:** «العسل حلو» fact vs «العسل لذيذ» opinion; «جمال البحر أخاذ» opinion; a thing that speaks or dances (البحر يرجونا، ترقص الهواتف) imagination.
- **Similes:** the ball is like a sparrow (not a dove or an eagle); the ship is an island, a playground, a village (not a city, p. 62 L2).
- **A word in two senses:** «تعانق» for a mother (hugs) and for trees (rise towards the sky).

## Fixed people and scenes

None registered and none planned: the texts are taught in words. The dialogue speakers (الجوال، الكتاب، الشجرة، الحطاب) stay names in `seq`, not drawings.

## Excluded, with reasons (starting set)

- **«أتأمل وأتحدث»:** pictures not described; opinion questions.
- **«أستمع وأناقش» and the listening lessons' story questions:** the listening text is not in the pupil's book; only the items listed under the lesson map are kept.
- **Reading aloud, reciting, memorising before classmates** («أقرأ قراءة جهرية»، «أردد»، «أحفظ مقطعاً لأنشده»): the engine cannot hear the child; memorising becomes verse `order`, the guide tip sends the child to read aloud with family.
- **«أتواصل شفوياً»:** oral role-play, seminars, completing a dialogue freely; only the fully printed dialogue (u2-3) is kept, as `seq`.
- **Writing the dictation text, «أُصوِّب أغلاطي», the teacher's unseen dictation:** manual; the rule and the listed words become spelling questions.
- **«الخط»:** Ruqaa handwriting is manual, and «الكلمة المكتوبة بخط مختلف» rests on printed fonts we cannot see; the letter-shape ✓/✗ items of «أختبر معلوماتي» (الراء، الميم) rest on the drawn shapes too.
- **«أكتب أربعة أسطر»، «أضع في جمل من إنشائي»، «أكتب ثلاث جمل»، «أعطي جملتين من عندي»، «أضيف صفة لم تذكر»:** open writing; the rule they practise is kept in other questions.
- **Opinion and feeling** («أي الفصول أحب إليك»، «أختار جملة أعجبتني»، «أبدي رأيي في البطاقة»، «بعد دراستي تعلمت من…»): no single key.
- **«أنا وأسرتي»، المشروعات، أقوّم مشروعي، مقياس الميول:** family research, manual projects, self-assessment.
- **Book items with two readings or a missing part** (from the tutor notes, checked against the text): «حاول» in the clapping game (حاوَلَ past or حاوِلْ imperative); «عكس الراحة» in the third paragraph of «الساعة البيولوجية» (no opposite in the paragraph); the last two words of the u1-1 game («مرعى»، «عسل») spell no preposition; «الصفة التي لم يستعملها الشاعر» is asked in «أستمع وأناقش» on a heard text but is answerable from the printed poem, so it is **kept** as a poem question.

## Engine features needed

Told to the user with this proposal; engine changes happen outside this project.

1. **No handwriting:** no Ruqaa display and no drawing by the child. Substitute: «الخط» excluded.
2. **No speech input:** reading aloud and reciting cannot be checked. Substitute: verse `order`, and the guide tip.
3. **No Arabic typing (dictation):** substitute: heard spelling (`listen` with `lang: ar`), `sort`, `mc` of spellings, `letters`.
4. **Tap-to-hear on cards works for Arabic too** (the engine picks the voice by text direction; without an Arabic voice the text shows plain), and `listen` needs an Arabic voice on the device; without one the word is shown written and a heard-spelling question turns into copying. Kept to one a lesson. (Relaxed in 1.1.)
5. **Vowel options:** options that differ only in the final vowel (ـِ ـُ ـَ) or in the place of the shadda are readable at 390 px (checked on u1-1 screenshots). Closed in 1.1.

## Built units (conventions found while building)

- **Poem card (P25, confirmed on u1-1):** one `tx` card holds all ten verses, one `row:` per verse: `<hemistich 1> … <hemistich 2> => <verse number in Eastern digits>`. The first cell of a row shows on the left with a speaker button that reads the whole verse (the engine picks the voice by text direction, so Arabic cards speak when the device has an Arabic voice); the second cell (the number) shows at the right edge. Two-cell hemistich rows (one hemistich in each cell) come out reversed: never use them. Copies of the card (`r1` inside a lesson that has no poem card of its own, `k4` in the unit test) are made from `tx`. Printing slips corrected and reported: «هيّابنا» → «هيّا بنا», «و دروسه» → «ودروسه».
- **Lists:** `x:` (word-bank distractors), options and items use ` / `, never «،» (a «،» merged two distractors into one tile).
- **No `note:` without `ok:` and `no:`**; a trailing full stop is never written in an Arabic sentence (the lint wants an Arabic word last); an `err` sentence may end with the starred word when there is no full stop.
- **Word bank in Arabic:** a vowel-only distractor (الشَّبَابَةُ / الشَّبَابَةَ) is readable at phone size; never add the sentence's own preposition or the original word as a distractor when it builds a second valid sentence.
- **Vowel and shadda options** (الرَّبِيعِ / الرَّبِيعُ / الرَّبِيعَ; السَّخَاءُ / السَخَّاءُ / السَّخَّاءُ) are readable at 390 px (checked on screenshots). Heard spelling (`listen` `lang: ar`) works in the preview with an Arabic voice stub; on a device without an Arabic voice the word shows written.
- **Letter games** («ألعب وأتعلم» of u1-1): `letters` with two tiles and a prompt that ends with ___; the three-word item and the one-word items spell no preposition and are excluded with the reason.
- **Unit shape u1-1:** 4 lessons, 50 steps and questions, 11 + 12 + 12 + 10 independent questions, production 42–50%, unit file 60 KB (a whole subject of 12 units ≈ 0.7 MB).
- **Concept cover:** the book's guide for the unit opener (البيئة, p. 3) is not in a lesson of u1-1; it goes to the revision unit u1-x.

## Built units, v1.2 (conventions found while building all 12 units)

- **Result:** all 12 units delivered and saved in `courses/arabic-g4/`: u1-1, u1-2, u1-3, u1-x, u2-1, u2-2, u2-3, u2-x, u3-1, u3-2, u3-3, u3-x. A lesson unit has 4 lessons (text · rule · spelling and writing · test) and 49–58 questions; a revision unit has 3 lessons (`xl1` values and words · `xl2` rules · `xlr` cumulative review) and 34–38 questions.
- **Production share is counted over all questions of a lesson, guided ones included** (wbank / order / sort / letters count; err, mc, fill, listen, match, tf, seq do not). Reaching 40% needs a `sort` or `wbank` in place of a `mc` wherever the content allows; verse `order` / `wbank` questions («ابْنِ الْبَيْتَ الَّذِي يَدُلُّ عَلَى…») serve both the «رقم البيت» item and production.
- **Lesson shape:** each concept goes tell → `show` → guided (`g`, `hint:`, with its own `cv:` so the checker does not warn) → independent (`q`, `br:`, `rc:`, `cv:`). Revision units use independent questions only, with the rule cards copied in (`cards2.py file.hud src=new=title=cv`, which keeps `kind:` and rewrites the id, title and `cv`).
- **A `rc:` must name a card of the same lesson**: copying a card into the unit test (`k1…`) means the test questions use `k`, not the original `t`.
- **Reading cards:** at most 6 rows a card; a poem's number is the stanza (u3-2) or the verse (u3-1, u2-1 uses stanzas); a prose text's number is the paragraph when the book asks for paragraph ideas (u3-3) or the sentence when it asks for sentences (u2-3). The mixed card of verses from two poems (u3-x `tv`) uses the poem's name after `=>`.
- **`seq`:** at most 3 short lines (5 long ones overflow the screen).
- **`sort`:** short items only (long sentences overflow); two or three bins with two or three items each; the converter accepts 5 + 3 items.
- **Wording with a `___`:** a question ending in «___» after Arabic text passes the lint; a question that must end with a mark takes it inside quotes before `___` («هَلْ تَغْسِلُ يَدَيْكَ ___»).
- **Interrogative tools** are always asked with the answer printed after the blank («___ تَعُودُ الْبَاخِرَةُ؟ تَعُودُ مَسَاءً.») so that only one tool fits; an answer that fits two tools (the book's «ذهبت الباخرة في رحلة طويلة») is a `mc` whose options hold only one fitting tool.
- **Opposites and synonyms that accept several answers** (هزيل، الرحيل, u2-x; سقيم، كسول, u3-1) are `sort` or `mc` over the book's own accepted answers, never an open fill.
- **Hamza in the middle (u3-2):** the book gives no rule; the cards show the written forms (نبرة / ألف / واو) and the questions ask only for what the printed word shows (`sort`, `err`, `mc`, `letters` with ئ, `listen`).
- **Striking extra words (u3-1/2/3):** `mc` «أَيُّ كَلِمَةٍ نَشْطُبُهَا؟» offers the key plus two words that are plainly needed; never the other member of the pair; then an `order` / `wbank` of the shortened phrase (no distractor that rebuilds the long form).
- **«غير» opposites (u3-1):** options never repeat the original word or its synonym (غَيْرُ مُجْتَهِدٍ / غَيْرُ نَشِيطٍ are wrong; غَيْرُ كَسُولٍ is the key).
- **Stickers used:** bee, fish, clock, book, apple (and earlier ones); the library has no ship.
- **Helpers kept in the working directory:** `cards2.py` (above), `hud_contents.py` (contents file from the unit json), `poem.py` (poem rows). They are not part of the skill.
- **Gaps and flags carried to the user:** «عكس الراحة» (u3-3 C1.2) excluded; the lessons' listening questions excluded in all units; `u3-x` T4/T5 open items excluded.

## Change log

- **1.2** (4 Nov 2026): after the 12 units were built (u1-1 … u3-x): production counted over all questions, lesson shape and rc rule, reading-card numbering, `seq` / `sort` limits, interrogative-tool and hamza conventions, striking-words and «غير» option rules, stickers, helpers, flags.
- **1.1** (4 Nov 2026): from u1-1 (pp. 4–10): poem card format, list separators, `note:` rule, tap-to-hear works for Arabic cards (engine feature 4 relaxed), vowel and shadda options readable (feature 5 closed), unit size, unit-opener item moved to u1-x.

- **1.0** (4 Nov 2026): first version, from the whole semester-1 text (tutor skill `arabic-s1.md`) and its contents table: 12 units (one book lesson per unit, listening items in the revisions), patterns P25–P29 proposed, display rules, traps, exclusions, engine needs.
