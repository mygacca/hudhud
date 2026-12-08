"""يولّد حزمة: الإنكليزية، الصف الرابع (كتاب الطالب: الوحدات ١–٩ والمراجعة ١).
الإجابة الصحيحة تُكتب أولًا دائمًا (answer = 0 أو options[0])، والمحرّك يخلط الخيارات عند العرض.
"""
import json, os

# ---------- تعليمات مخصّصة (بصيغة [[مذكر|مؤنث]]) ----------
READ_CHOOSE = '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الْإِجَابَةَ'
READ_TF = '[[اقْرَأْ|اقْرَئِي]]: هَلِ الْجُمْلَةُ صَحِيحَةٌ؟'
READ_FILL = '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[أَكْمِلِ|أَكْمِلِي]] الْفَرَاغَ'
READ_MATCH = '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[صِلْ|صِلِي]] بِدَايَةَ كُلِّ جُمْلَةٍ بِنِهَايَتِهَا'
REPLY = '[[اخْتَرِ|اخْتَارِي]] الرَّدَّ الْمُنَاسِبَ'
ORDER_SENT = '[[رَتِّبِ|رَتِّبِي]] الْكَلِمَاتِ لِتَكْوِينِ جُمْلَةٍ'
ORDER_LETTERS = '[[رَتِّبِ|رَتِّبِي]] الْحُرُوفَ لِتَكْوِينِ كَلِمَةٍ'
MATCH_MEANING = '[[صِلْ|صِلِي]] كُلَّ كَلِمَةٍ بِمَعْنَاهَا'
MATCH_QA = '[[صِلْ|صِلِي]] كُلَّ سُؤَالٍ بِجَوَابِهِ'
MATCH_SHORT = '[[صِلْ|صِلِي]] كُلَّ اخْتِصَارٍ بِأَصْلِهِ'
MATCH_TIME = '[[صِلْ|صِلِي]] كُلَّ جُمْلَةٍ بِالْوَقْتِ الْمُنَاسِبِ'
ODD = '[[اخْتَرِ|اخْتَارِي]] الْكَلِمَةَ الْمُخْتَلِفَةَ'
WHERE_HOME = 'أَيْنَ [[تَجِدُ|تَجِدِينَ]] هَذَا فِي الْبَيْتِ؟'
FREQ = '[[رَتِّبْ|رَتِّبِي]] مِنَ الْأَكْثَرِ إِلَى الْأَقَلِّ'
GRAMMAR_TF = 'هَلْ هَذِهِ الْجُمْلَةُ صَحِيحَةٌ لُغَوِيًّا؟'


def mc(q, options, explain=None, **kw):
    ex = {'type': 'multiple_choice', 'question': q, 'options': options, 'answer': 0}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def tf(statement, answer, explain=None, **kw):
    ex = {'type': 'true_false', 'statement': statement, 'answer': answer}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def fill(sentence, options, explain=None, **kw):
    ex = {'type': 'fill_blank', 'sentence': sentence, 'options': options, 'answer': options[0]}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def match(pairs, explain=None, **kw):
    ex = {'type': 'matching', 'pairs': pairs}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def order(items, explain=None, **kw):
    ex = {'type': 'order', 'items': items}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def listen(say, options, explain=None, **kw):
    ex = {'type': 'listen_choice', 'say': say, 'lang': 'en', 'options': options, 'answer': 0}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def classify(item, categories, answer, explain=None, **kw):
    ex = {'type': 'classify', 'item': item, 'categories': categories, 'answer': answer}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def find_error(words, idx, correction, explain=None, **kw):
    ex = {'type': 'find_error', 'words': words, 'errorIndex': idx, 'correction': correction}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

STEP_TYPES = ('tell', 'show')

def lesson(lid, title, exercises):
    # الأسئلة بلا معرّف تُرقَّم e1، e2… بترتيبها؛ خطوات التعليم والبنود الجديدة لها معرّفات صريحة،
    # فلا تتغيّر أرقام الأسئلة القديمة عند إدراج خطوات بينها (التقدّم محفوظ بها).
    n = 0
    for i, ex in enumerate(exercises):
        if ex['type'] in STEP_TYPES:
            assert 'id' in ex, 'خطوة تعليم بلا معرّف في ' + lid
        elif 'id' not in ex:
            n += 1
            ex['id'] = 'e%d' % n
        exercises[i] = dict([('id', ex.pop('id')), ('type', ex.pop('type'))] + list(ex.items()))
    return {'id': lid, 'title': title, 'exercises': exercises}

def tell(sid, title, text=None, table=None, examples=None, warn=None, **kw):
    st = {'id': sid, 'type': 'tell', 'title': title}
    if text: st['text'] = text
    if table: st['table'] = table
    if examples: st['examples'] = examples
    if warn: st['warn'] = warn
    st.update(kw)
    return st

def show(sid, title, steps, warn=None, **kw):
    st = {'id': sid, 'type': 'show', 'title': title, 'steps': steps}
    if warn: st['warn'] = warn
    st.update(kw)
    return st

def inv(iid, text, present=None, excluded=None):
    it = {'id': iid, 'text': text}
    if present: it['present'] = present
    if excluded: it['excluded'] = excluded
    return it

def wbank(answer, extra=None, explain=None, **kw):
    ex = {'type': 'word_bank', 'answer': answer}
    if extra: ex['extra'] = extra
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def seq(lines, given=None, explain=None, **kw):
    ex = {'type': 'sequence', 'lines': [{'speaker': sp, 'text': tx} for sp, tx in lines]}
    if given: ex['given'] = given
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def sortx(bins, items, explain=None, **kw):
    ex = {'type': 'sort', 'bins': bins, 'items': [{'text': tx, 'bin': b} for tx, b in items]}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def with_src(les, src, per_item=None):
    # مرجع الكتاب: للدرس كله، ولبنود بعينها إن اختلف
    les['src'] = src
    for ex in les['exercises']:
        if per_item and ex['id'] in per_item:
            ex['src'] = per_item[ex['id']]
    return les

def warn(right, wrong, note=None):
    w = {'right': right, 'wrong': wrong}
    if note: w['note'] = note
    return w


# ====================== الوحدة ١: Nice to Meet You ======================
AHMED = ("I'm Ahmed. I'm ten years old, and I'm in grade 4.\n"
         "I'm from Lebanon, but I live in Syria.")
# الوحدة ١: تُبنى في work/units12.py

# ====================== الوحدة ٢: My Family ======================
SANAA = ("Hi, I am Sanaa from Lattakia. I'm thirty-five years old. I've got two children, a son and a daughter.\n"
         "My son Dani is ten years old. He's got brown hair and green eyes.\n"
         "My daughter Tina is eight years old. She's got blond hair and big blue eyes.")
# الوحدة ٢: تُبنى في work/units12.py

# ====================== الوحدة ٣: Daily Routine ======================
DAN = ("Dan is an English boy. He lives in London. He is eleven years old.\n"
       "He usually wakes up at half past six, brushes his teeth and gets dressed. At seven o'clock, he goes to school.\n"
       "At three o'clock in the afternoon, he comes back home. He usually has lunch at half past three then he does his homework.")
u3 = {
    'id': 'u3', 'label': 'الوحدة الثالثة', 'title': 'Daily Routine',
    'guide': [
        'wake up · wash my face · brush my teeth · get dressed · have breakfast · go to school',
        'I / you / we / they wake up — he / she / it wakes up',
        "It's five o'clock (5:00) · It's quarter past five (5:15)",
        "It's half past one (1:30) · It's quarter to four (3:45)",
    ],
    'sticker': {'title': '[[سيّد|سيّدة]] الوقت', 'pic': 'clock'},
    'lessons': [
        lesson('u3l1', 'My Morning', [
            match([['الِاسْتِيقَاظُ', 'wake up'], ['غَسْلُ الْوَجْهِ', 'wash my face'], ['تَنْظِيفُ الْأَسْنَانِ', 'brush my teeth'],
                   ['ارْتِدَاءُ الْمَلَابِسِ', 'get dressed'], ['تَنَاوُلُ الْفَطُورِ', 'have breakfast'], ['الذَّهَابُ إِلَى الْعَمَلِ', 'go to work']]),
            listen('brush my teeth', ['brush my teeth', 'wash my face', 'get dressed']),
            fill('I ___ my face and brush my teeth.', ['wash', 'make', 'go']),
            fill('My mum ___ breakfast.', ['makes', 'make', 'wakes'], 'مَعَ she (my mum) نُضِيفُ s: she makes.'),
            fill('I ___ dressed.', ['get', 'have', 'wash'], 'get dressed = أَرْتَدِي مَلَابِسِي.'),
            fill('I ___ my breakfast.', ['have', 'brush', 'wash'], 'have breakfast = أَتَنَاوَلُ الْفَطُورَ.'),
            mc('What do you usually do in the morning?',
               ['I usually brush my teeth and wash my face.', "It's half past six.", 'Yes, there is.'], instruction=REPLY),
        ]),
        lesson('u3l2', 'What Time Is It?', [
            mc('What time is it?', ["It's five o'clock.", "It's half past five.", "It's quarter to five."],
               "o'clock = السَّاعَةُ تَمَامًا: الْعَقْرَبُ الطَّوِيلُ عِنْدَ 12.", clock='5:00'),
            mc('What time is it?', ["It's quarter past five.", "It's quarter to five.", "It's half past five."],
               'quarter past = وَرُبْعٌ: الْعَقْرَبُ الطَّوِيلُ عِنْدَ 3.', clock='5:15'),
            mc('What time is it?', ["It's half past one.", "It's one o'clock.", "It's quarter past one."],
               'half past = وَنِصْفٌ: الْعَقْرَبُ الطَّوِيلُ عِنْدَ 6.', clock='1:30'),
            mc('What time is it?', ["It's quarter to four.", "It's quarter past three.", "It's quarter to three."],
               'quarter to four = الرَّابِعَةُ إِلَّا رُبْعًا: الْعَقْرَبُ الطَّوِيلُ عِنْدَ 9.', clock='3:45'),
            mc('What time is it?', ["It's half past six.", "It's six o'clock.", "It's half past seven."], clock='6:30'),
            match([["It's five o'clock.", '5:00'], ["It's quarter past five.", '5:15'],
                   ["It's half past one.", '1:30'], ["It's quarter to four.", '3:45']], instruction=MATCH_TIME),
            listen("It's quarter to four.", ['3:45', '4:15', '3:15']),
        ]),
        lesson('u3l3', "Dan's Day", [
            tf('Dan is ten years old.', False, 'He is eleven years old = عُمُرُهُ إِحْدَى عَشْرَةَ سَنَةً.',
               passage='Dan is an English boy. He lives in London. He is eleven years old.', instruction=READ_TF),
            mc('Dan wakes up at:', ['6:30', '7:00', '7:30'], 'half past six = 6:30',
               passage=DAN, instruction=READ_CHOOSE),
            mc('He goes to school at:', ['7:00', '7:15', '7:30'], "seven o'clock = 7:00",
               passage=DAN, instruction=READ_CHOOSE),
            mc('He comes back home at:', ['3:00', '2:00', '1:00'], "three o'clock = 3:00",
               passage=DAN, instruction=READ_CHOOSE),
            tf('Dan has lunch at home.', True, 'يَعُودُ إِلَى الْبَيْتِ السَّاعَةَ 3:00، ثُمَّ يَتَغَدَّى السَّاعَةَ 3:30.',
               passage=DAN, instruction=READ_TF),
            fill('I ___ up at six o\'clock.', ['wake', 'wakes'], 'مَعَ I لَا نُضِيفُ s: I wake up.'),
            fill('My mum ___ TV at half past nine.', ['watches', 'watch'], 'مَعَ she (my mum) نُضِيفُ es: she watches.'),
            tf('She go to work at quarter past eight.', False, 'الصَّوَابُ: She goes to work.', instruction=GRAMMAR_TF),
        ]),
    ],
}

# ====================== الوحدة ٤: My House ======================
LINDA1 = 'Linda: My dream house is very big. It has many rooms.'
LINDA2 = ('Linda: There is a huge living room with sofas and a big TV screen on the wall. '
          'My family and I enjoy watching films there.')
LINDA3 = ('Linda: My bedroom is blue with a library to put my books in. There is a brand new computer, '
          'a sound system and a telescope because I love to watch the stars.')
LINDA4 = 'Linda: My bed is special. It is under the roof window. I can see the stars at night.'
u4 = {
    'id': 'u4', 'label': 'الوحدة الرابعة', 'title': 'My House',
    'guide': [
        'kitchen مَطْبَخ · bedroom غُرْفَةُ نَوْمٍ · bathroom حَمَّام · living room غُرْفَةُ الْجُلُوسِ · garden حَدِيقَة',
        "There is a bathroom upstairs. · There isn't a garden. · Is there a garage?",
        "There are three bedrooms. · There aren't trees. · Are there sofas?",
        'Silent h: hour · white',
    ],
    'sticker': {'title': '[[مهندس|مهندسة]] البيت', 'pic': 'house'},
    'lessons': [
        lesson('u4l1', 'In My House', [
            match([['أَطْبَاقٌ', 'dishes'], ['بَرَّادٌ', 'refrigerator'], ['أَرِيكَةٌ', 'sofa'],
                   ['مَغْسَلَةٌ', 'sink'], ['صَابُونٌ', 'soap'], ['سَرِيرٌ', 'bed']]),
            classify('bed', ['bedroom', 'kitchen', 'bathroom', 'living room'], 'bedroom', instruction=WHERE_HOME),
            classify('refrigerator', ['bedroom', 'kitchen', 'bathroom', 'living room'], 'kitchen', instruction=WHERE_HOME),
            classify('sofa', ['bedroom', 'kitchen', 'bathroom', 'living room'], 'living room', instruction=WHERE_HOME),
            listen('refrigerator', ['refrigerator', 'sofa', 'sink']),
            mc('فِي أَيِّ كَلِمَةٍ لَا يُلْفَظُ حَرْفُ h؟', ['hour', 'house', 'hair'],
               'نَلْفِظُ hour مِثْلَ our، بِلَا صَوْتِ h.'),
            mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ white؟', ['h', 'w', 't'], 'نَلْفِظُ white: وَايْت، بِلَا صَوْتِ h.'),
        ]),
        lesson('u4l2', 'There is – There are', [
            fill('There ___ two bedrooms.', ['are', 'is'], 'مَعَ الْجَمْعِ (two bedrooms) نَقُولُ There are.'),
            fill('___ there a kitchen?', ['Is', 'Are'], 'مَعَ الْمُفْرَدِ (a kitchen) نَسْأَلُ: Is there…?'),
            fill('___ there trees?', ['Are', 'Is'], 'مَعَ الْجَمْعِ (trees) نَسْأَلُ: Are there…?'),
            fill('There ___ a bathroom upstairs.', ['is', 'are'], 'مَعَ الْمُفْرَدِ (a bathroom) نَقُولُ There is.'),
            tf('There are three bedrooms in my house.', True, 'مَعَ الْجَمْعِ (three bedrooms) نَقُولُ There are.', instruction=GRAMMAR_TF),
            tf('There is two beds in my bedroom.', False, 'الصَّوَابُ: There are two beds in my bedroom.', instruction=GRAMMAR_TF),
            order(['She', 'lives', 'in', 'a house.'], instruction=ORDER_SENT),
            order(['Is', 'there', 'a garage?'], instruction=ORDER_SENT),
        ]),
        lesson('u4l3', 'My Dream House', [
            mc('Linda dreams of having a house with:', ['lots of rooms', 'three rooms', 'small rooms'],
               'It has many rooms = فِيهِ غُرَفٌ كَثِيرَةٌ.', passage=LINDA1, instruction=READ_CHOOSE),
            mc('She wants to spend time with her family:', ['watching TV', 'doing sport', 'playing computer games'],
               passage=LINDA2, instruction=READ_CHOOSE),
            mc('The computer, sound system and the telescope are in:', ['the bedroom', 'the living room', 'the kitchen'],
               passage=LINDA3, instruction=READ_CHOOSE),
            tf('Linda can see the stars from her bed.', True, 'سَرِيرُهَا تَحْتَ نَافِذَةِ السَّقْفِ، فَتَرَى النُّجُومَ لَيْلًا.',
               passage=LINDA4, instruction=READ_TF),
            mc('new - huge - book - special', ['book', 'new', 'huge', 'special'],
               'book اسْمٌ (كِتَابٌ)، أَمَّا new وَ huge وَ special فَصِفَاتٌ.', instruction=ODD),
            mc('house - bedroom - living room - sound system', ['sound system', 'house', 'bedroom', 'living room'],
               'sound system جِهَازُ صَوْتٍ، وَالْبَاقِي أَمَاكِنُ.', instruction=ODD),
        ]),
    ],
}

# ====================== الوحدة ٥: School Subjects ======================
ALI = ("Hello, I'm Ali. I like English and Arabic very much, they are very easy. "
       "But my favourite subject is geography, it is quite useful. Science is very interesting for me. "
       "I also love history, it's great and important. Maths isn't difficult and I like it. "
       "Music class and sports are fun but I am not good at art.")
u5 = {
    'id': 'u5', 'label': 'الوحدة الخامسة', 'title': 'School Subjects',
    'guide': [
        'Arabic · English · Maths · Science · History · Geography · Art · Music',
        "What's your favourite subject? → My favourite subject is art.",
        'I love Arabic. · I like history. · I am good at maths.',
        'easy ≠ difficult · interesting ≠ boring · useful · fun · great',
    ],
    'sticker': {'title': '[[الطالب|الطالبة]] [[المجتهد|المجتهدة]]', 'pic': 'book'},
    'lessons': [
        lesson('u5l1', 'My Subjects', [
            match([['التَّارِيخُ', 'History'], ['الْجُغْرَافِيَةُ', 'Geography'], ['الْعُلُومُ', 'Science'],
                   ['الرِّيَاضِيَّاتُ', 'Maths'], ['الرَّسْمُ', 'Art'], ['الْمُوسِيقَا', 'Music']]),
            listen('Geography', ['Geography', 'History', 'Science']),
            fill('My favourite ___ is English.', ['subject', 'teacher', 'friend'], 'favourite subject = الْمَادَّةُ الْمُفَضَّلَةُ.'),
            fill('I am good ___ art.', ['at', 'in', 'on'], 'نَقُولُ: good at = مَاهِرٌ فِي.'),
            mc("What's your favourite subject?", ['My favourite subject is art.', 'I am ten years old.', "It's half past six."],
               instruction=REPLY),
            match([['boring', 'not interesting in any way'], ['difficult', 'not easy to do'],
                   ['useful', 'helping you to do what you want']], instruction=MATCH_MEANING),
            tf('English are easy.', False, 'الصَّوَابُ: English is easy.', instruction=GRAMMAR_TF),
        ]),
        lesson('u5l2', "Ali's Subjects", [
            tf("English isn't difficult for Ali.", True, 'they are very easy = إِنَّهَا سَهْلَةٌ جِدًّا.',
               passage=ALI, instruction=READ_TF),
            tf('Ali is not good at art.', True, 'I am not good at art.', passage=ALI, instruction=READ_TF),
            mc("What is Ali's favourite subject?", ['Geography', 'Science', 'History'],
               'my favourite subject is geography.', passage=ALI, instruction=READ_CHOOSE),
            tf('Music class is boring for Ali.', False, 'Music class and sports are fun = مُمْتِعَةٌ.',
               passage=ALI, instruction=READ_TF),
            tf("Ali doesn't like Maths.", False, "Maths isn't difficult and I like it.", passage=ALI, instruction=READ_TF),
            match([['English and Arabic', 'easy'], ['Geography', 'useful'], ['Science', 'interesting'],
                   ['Music and sports', 'fun']], passage=ALI,
                  instruction='[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[صِلْ|صِلِي]] كُلَّ مَادَّةٍ بِوَصْفِهَا'),
            order(['My', 'favourite', 'subject', 'is', 'geography.'], instruction=ORDER_SENT),
            order(['I', 'am', 'good', 'at', 'English.'], instruction=ORDER_SENT),
        ]),
    ],
}

# ====================== المراجعة ١ ======================
BILL = ('Hello! I am Bill. I am 11 years old. I live in Italy with my family in a big house. '
        'I have two brothers, John and Carlos. They are tall and thin. I usually get up early to go to my school. '
        'I like maths but I love geography.')
u6 = {
    'id': 'u6', 'label': 'المراجعة الأولى', 'title': 'Revision 1',
    'guide': [
        'مُرَاجَعَةُ الْوَحَدَاتِ مِنَ الْأُولَى إِلَى الْخَامِسَةِ.',
        'I am · he / she / it is · we / you / they are',
        'He has got brown eyes. · There are two beds. · She wakes up at 7.',
    ],
    'sticker': {'title': '[[بطل|بطلة]] المراجعة'},
    'lessons': [
        lesson('u6l1', 'Revision (1)', [
            mc('Where does Bill live?', ['Italy', 'Syria'], 'I live in Italy.', passage=BILL, instruction=READ_CHOOSE),
            fill('He lives in a big ___.', ['house', 'flat'], 'in a big house.', passage=BILL, instruction=READ_FILL),
            mc('Bill has got:', ['two brothers', 'a brother and a sister'], 'I have two brothers, John and Carlos.',
               passage=BILL, instruction=READ_CHOOSE),
            match([["What's your name?", 'I am Lily.'], ['What time is it?', "It's half past six."],
                   ['What does he look like?', "He's got brown hair."], ['Are there sofas in your bedroom?', "No, there aren't."],
                   ["What's your favourite subject?", 'I like history.']], instruction=MATCH_QA),
            order(['H', 'i', 's', 't', 'o', 'r', 'y'], 'History is interesting.', joiner='', prompt='___ is interesting.',
                  instruction=ORDER_LETTERS),
            order(['A', 'r', 'a', 'b', 'i', 'c'], 'I am good at Arabic.', joiner='', prompt='I am good at ___.',
                  instruction=ORDER_LETTERS),
        ]),
        lesson('u6l2', 'Revision (2)', [
            find_error(['There', 'is', 'two', 'beds', 'and', 'a', 'wardrobe', 'in', 'my', 'bedroom.'], 1, 'are',
                       'مَعَ الْجَمْعِ (two beds) نَقُولُ There are.'),
            find_error(['I', 'like', 'history', 'but', 'my', 'friend', 'like', 'English.'], 6, 'likes',
                       'my friend = he / she، فَنُضِيفُ s: my friend likes.'),
            find_error(['Lily', 'always', 'wake', 'up', 'at', 'seven', "o'clock."], 2, 'wakes',
                       'Lily = she، فَنَقُولُ: Lily always wakes up.'),
            find_error(['Dana', 'are', '12', 'years', 'old.'], 1, 'is', 'Dana = she، فَنَقُولُ: Dana is 12 years old.'),
            find_error(['Sally', 'is', 'brown', 'eyes.'], 1, 'has got', 'لِلْعُيُونِ وَالشَّعْرِ نَقُولُ: Sally has got brown eyes.'),
            order(['e', 'y', 'e', 's'], "She's got blue eyes.", joiner='', prompt="She's got blue ___.",
                  instruction=ORDER_LETTERS),
        ]),
    ],
}

# ====================== الوحدة ٦: Where I Live ======================
PLACES = ("Sami: My house is in the country. It is on a hill.\n"
          "Louma: My house is in Damascus. It's small.\n"
          "Samer and Reem: Our house is in a village. It is by the river.\n"
          "Jad: I live on a farm.")
u7 = {
    'id': 'u7', 'label': 'الوحدة السادسة', 'title': 'Where I Live',
    'guide': [
        'village قَرْيَة · city مَدِينَة · country رِيف · sea بَحْر · river نَهْر · farm مَزْرَعَة · hill تَلَّة',
        'in: in Damascus · in the country · in the mountains',
        'on: on a farm · by: by the sea · by the river',
        'Silent l: half · talk — Silent s: island · aisle',
    ],
    'sticker': {'title': '[[مستكشف|مستكشفة]] الأماكن'},
    'lessons': [
        lesson('u7l1', 'Places to Live', [
            match([['قَرْيَةٌ', 'village'], ['مَدِينَةٌ', 'city'], ['رِيفٌ', 'country'], ['بَحْرٌ', 'sea'],
                   ['نَهْرٌ', 'river'], ['مَزْرَعَةٌ', 'farm']]),
            listen('village', ['village', 'city', 'country']),
            fill('I live ___ Aleppo.', ['in', 'on', 'by'], 'مَعَ الْمُدُنِ نَقُولُ in: in Aleppo, in Damascus.'),
            fill('My father works ___ a farm.', ['on', 'in', 'by'], 'نَقُولُ: on a farm.'),
            fill('We walk ___ the river.', ['by', 'on', 'in'], 'by the river = بِجَانِبِ النَّهْرِ.'),
            fill('My friend lives ___ the sea.', ['by', 'on', 'in'], 'by the sea = بِجَانِبِ الْبَحْرِ.'),
            mc('Where do you live?', ['I live in the country.', 'Yes, I do.', "It's small."], instruction=REPLY),
            mc('فِي أَيِّ كَلِمَةٍ لَا يُلْفَظُ حَرْفُ l؟', ['half', 'long', 'live'], 'نَلْفِظُ half: هَاف، بِلَا صَوْتِ l.'),
        ]),
        lesson('u7l2', 'Where Do They Live?', [
            mc('Sami lives in the:', ['country', 'city', 'town'], passage=PLACES, instruction=READ_CHOOSE),
            mc("Louma's house is in:", ['Damascus', 'Tartous', 'Aleppo'], passage=PLACES, instruction=READ_CHOOSE),
            mc("Samer and Reem's house is by the:", ['river', 'sea', 'lake'], passage=PLACES, instruction=READ_CHOOSE),
            fill('Jad lives ___ a farm.', ['on', 'in', 'by'], 'I live on a farm.', passage=PLACES, instruction=READ_FILL),
            fill("Sami's house is on a ___.", ['hill', 'farm', 'village'], passage=PLACES, instruction=READ_FILL),
            fill('Samer and Reem live in a ___.', ['village', 'farm', 'hill'], passage=PLACES, instruction=READ_FILL),
            order(['My', 'uncle', 'lives', 'on', 'a', 'farm.'], instruction=ORDER_SENT),
            order(['Our', 'house', 'is', 'in', 'the', 'country.'], instruction=ORDER_SENT),
        ]),
    ],
}

# ====================== الوحدة ٧: Hobbies and Interests ======================
MAHER_SALLY = ("Maher loves running. He usually runs in the morning. He runs about 2 kilometres every day. "
               "Running makes him strong and fit.\n"
               "Sally likes reading. She always reads in the evening. She reads in her free time. "
               "She often reads adventure books.")
u8 = {
    'id': 'u8', 'label': 'الوحدة السابعة', 'title': 'Hobbies and Interests',
    'guide': [
        'listen to music · play the piano · watch TV · play football · read books · go swimming',
        'always → usually → often → sometimes → never',
        'He always goes swimming in summer. · I never play the piano at night.',
        'Silent h: rhino · rhombus — Silent t: castle · whistle',
    ],
    'sticker': {'title': '[[صاحب|صاحبة]] الهوايات'},
    'lessons': [
        lesson('u8l1', 'My Hobbies', [
            match([['الِاسْتِمَاعُ إِلَى الْمُوسِيقَا', 'listen to music'], ['الْعَزْفُ عَلَى الْبِيَانُو', 'play the piano'],
                   ['مُشَاهَدَةُ التِّلْفَازِ', 'watch TV'], ['لَعِبُ كُرَةِ الْقَدَمِ', 'play football'],
                   ['قِرَاءَةُ الْكُتُبِ', 'read books'], ['السِّبَاحَةُ', 'go swimming']]),
            listen('play the piano', ['play the piano', 'play football', 'watch TV']),
            mc('What is your favourite hobby?', ['My favourite hobby is swimming.', 'I swim once a week.', "I'm from Lebanon."],
               instruction=REPLY),
            mc('How often do you swim?', ['I swim once a week.', 'My favourite hobby is swimming.', "It's quarter to four."],
               'How often? = كَمْ مَرَّةً؟', instruction=REPLY),
            order(['always', 'usually', 'often', 'sometimes', 'never'],
                  'always دَائِمًا، usually عَادَةً، often غَالِبًا، sometimes أَحْيَانًا، never أَبَدًا.',
                  joiner=', ', instruction=FREQ),
            fill('She usually ___ to music in the morning.', ['listens', 'listen', 'listening'],
                 'مَعَ she نُضِيفُ s: she listens.'),
            mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ castle؟', ['t', 'c', 's'], 'نَلْفِظُ castle: كَاسِل، بِلَا صَوْتِ t.'),
        ]),
        lesson('u8l2', 'Maher and Sally', [
            mc('Maher loves:', ['running', 'reading', 'painting'], passage=MAHER_SALLY, instruction=READ_CHOOSE),
            mc('He usually runs in the:', ['morning', 'evening', 'afternoon'], passage=MAHER_SALLY, instruction=READ_CHOOSE),
            mc('Sally reads in:', ['her free time', 'the morning', 'the afternoon'], passage=MAHER_SALLY, instruction=READ_CHOOSE),
            fill('Sally likes reading ___ books.', ['adventure', 'history', 'science'],
                 'She often reads adventure books.', passage=MAHER_SALLY, instruction=READ_FILL),
            match([['Running makes him', 'strong and fit.'], ['Sally always reads', 'in the evening.'],
                   ['Maher runs', '2 kilometres every day.']], passage=MAHER_SALLY, instruction=READ_MATCH),
            order(['I', 'often', 'play', 'tennis', 'in', 'my', 'free', 'time.'], instruction=ORDER_SENT),
            order(['Rana', 'usually', 'paints', 'in', 'the', 'evening.'], instruction=ORDER_SENT),
            order(['We', 'sometimes', 'go', 'swimming', 'at', 'the', 'weekend.'], instruction=ORDER_SENT),
        ]),
    ],
}

# ====================== الوحدة ٨: Places in My Town ======================
u9 = {
    'id': 'u9', 'label': 'الوحدة الثامنة', 'title': 'Places in My Town',
    'guide': [
        'bank مَصْرِف · hospital مَشْفَى · bakery مَخْبَز · library مَكْتَبَة · police station مَخْفَرُ الشُّرْطَةِ · fire station مَرْكَزُ الْإِطْفَاءِ · museum مَتْحَف',
        'in front of أَمَامَ · behind خَلْفَ · between بَيْنَ · next to بِجَانِبِ · opposite مُقَابِلَ',
        'North شَمَال · South جَنُوب · East شَرْق · West غَرْب',
    ],
    'sticker': {'title': '[[مرشد|مرشدة]] المدينة'},
    'lessons': [
        lesson('u9l1', 'Places', [
            match([['مَصْرِفٌ', 'bank'], ['مَشْفَى', 'hospital'], ['مَخْبَزٌ', 'bakery'], ['مَكْتَبَةٌ', 'library'],
                   ['مَخْفَرُ الشُّرْطَةِ', 'police station'], ['مَرْكَزُ الْإِطْفَاءِ', 'fire station']]),
            listen('bakery', ['bakery', 'bank', 'library']),
            mc('Where am I?', ['in the museum', 'in the bakery', 'in the bank'],
               'فِي الْمَتْحَفِ (museum) نَرَى الْأَشْيَاءَ الْقَدِيمَةَ.',
               passage='Guess! Where am I?\nI am here to see old things.', instruction=READ_CHOOSE),
            mc('Why do you go to school?', ['I go to school to learn new things.', "I go to school at seven o'clock.", 'Yes, I do.'],
               instruction=REPLY),
            match([['شَمَالٌ', 'North'], ['جَنُوبٌ', 'South'], ['شَرْقٌ', 'East'], ['غَرْبٌ', 'West']]),
            match([['أَمَامَ', 'in front of'], ['خَلْفَ', 'behind'], ['بَيْنَ', 'between'], ['بِجَانِبِ', 'next to'],
                   ['مُقَابِلَ', 'opposite']]),
        ]),
        lesson('u9l2', 'My Town', [
            tf('The writer lives in a big city.', False, 'I live in a small town = أَعِيشُ فِي بَلْدَةٍ صَغِيرَةٍ.',
               passage='I live in a small town in the south of Britain. I go to a school next to my house.', instruction=READ_TF),
            tf('The museum is in the north of the town.', True,
               passage='In the north, there is a museum where you can find old things.', instruction=READ_TF),
            tf('The park is behind the library.', False, 'الْعَكْسُ: The library is behind the park.',
               passage='The town has a beautiful park where people can walk and relax. There is a library behind the park.',
               instruction=READ_TF),
            mc('To buy presents, people go to the:', ['market', 'museum', 'park'],
               passage='We usually go to the market in the east to buy food and presents.', instruction=READ_CHOOSE),
            mc('The cinema is:', ['between the museum and the post office', 'behind the park', 'next to his house'],
               passage='Between the museum and the post office there is a cinema where you can see new films.',
               instruction=READ_CHOOSE),
            tf('The people of the town are kind.', True, 'the people are friendly = النَّاسُ لُطَفَاءُ.',
               passage='I like living here because it is very calm and the people are friendly.', instruction=READ_TF),
            fill('I go to a school ___ my house.', ['next to', 'behind', 'opposite'], 'next to = بِجَانِبِ.',
                 passage='I live in a small town in the south of Britain. I go to a school next to my house.',
                 instruction=READ_FILL),
        ]),
    ],
}

# ====================== الوحدة ٩: Giving Directions ======================
SIGNS = [{'pic': 'arrow_left', 'label': 'turn left'}, {'pic': 'arrow_right', 'label': 'turn right'},
         {'pic': 'arrow_up', 'label': 'go straight on'}]
SAMA1 = ('Dear Ola,\nNext Tuesday I am having a party for my birthday at my house. Would you like to come? '
         'I am inviting family and friends. Mum is preparing the food. Dad will buy a big cake. It will be fun.')
SAMA2 = ('My house is in the east of the city, next to the post office. When you get to our school, turn right. '
         "Don't turn left. Go straight on. Go past the park. It is the green house on the left.\nSama")
u10 = {
    'id': 'u10', 'label': 'الوحدة التاسعة', 'title': 'Giving Directions',
    'guide': [
        'turn left · turn right · go straight on · go past · cross',
        'Excuse me! How can I get to the hospital? → Go straight on. Turn left. It is on the right.',
        'Could you tell me how to get there, please? · Thank you.',
    ],
    'sticker': {'title': '[[خبير|خبيرة]] الطرقات', 'pic': 'arrow_up'},
    'lessons': [
        lesson('u10l1', 'Directions', [
            {'type': 'picture_choice', 'say': 'turn left', 'lang': 'en', 'hideLabels': True, 'options': SIGNS, 'answer': 0},
            {'type': 'picture_choice', 'say': 'go straight on', 'lang': 'en', 'hideLabels': True, 'options': SIGNS, 'answer': 2},
            {'type': 'picture_choice', 'question': 'Which sign means turn right?', 'hideLabels': True, 'options': SIGNS, 'answer': 1},
            match([['الِانْعِطَافُ يَمِينًا', 'turn right'], ['الِانْعِطَافُ يَسَارًا', 'turn left'],
                   ['السَّيْرُ إِلَى الْأَمَامِ', 'go straight on'], ['عُبُورُ الشَّارِعِ', 'cross the street']]),
            fill('___ straight on.', ['Go', 'Turn', 'Be']),
            fill('___ left.', ['Turn', 'Go past', 'Be']),
            fill('___ careful when you cross the road.', ['Be', 'Go', 'Turn'], 'Be careful = انْتَبِهْ.'),
            fill('___ the supermarket.', ['Go past', 'Turn', 'Be'], 'go past = تَجَاوَزْ (امْشِ بِجَانِبِهِ وَتَابِعْ).'),
        ]),
        lesson('u10l2', 'Excuse Me!', [
            fill("___! Where's the museum?", ['Excuse me', 'Thank you', 'Could'], 'Excuse me = عُذْرًا، نَقُولُهَا قَبْلَ السُّؤَالِ.'),
            fill('___ you tell me how to get there, please?', ['Could', 'Excuse me', 'Thank you'],
                 'Could you…? = هَلْ يُمْكِنُكَ…؟ لِلسُّؤَالِ بِأَدَبٍ.'),
            mc('Sama is having a party because:', ["It's her birthday.", 'She passed her exams.'],
               'a party for my birthday = حَفْلَةٌ لِعِيدِ مِيلَادِي.', passage=SAMA1, instruction=READ_CHOOSE),
            mc('Her mum will:', ['prepare the food.', 'make a big cake.'], 'Mum is preparing the food. Dad will buy a big cake.',
               passage=SAMA1, instruction=READ_CHOOSE),
            tf('Sama is having the party at her school.', False, 'at my house = فِي بَيْتِي.', passage=SAMA1, instruction=READ_TF),
            mc('Where does Sama live?', ['in the east of the city', 'behind the post office'],
               'in the east of the city, next to the post office.', passage=SAMA2, instruction=READ_CHOOSE),
            tf('The house is opposite the park.', False, 'نَمُرُّ بِالْحَدِيقَةِ (Go past the park)، وَالْبَيْتُ الْأَخْضَرُ عَلَى الْيَسَارِ.',
               passage=SAMA2, instruction=READ_TF),
            order(['It', 'is', 'the', 'green', 'house', 'on', 'the', 'left.'], instruction=ORDER_SENT),
        ]),
    ],
}

# ======================================================================
# النصف الثاني: الوحدات ١٠–٢٠، المراجعات ٢–٤، والقصة (u11 فما بعد)
# ======================================================================
CLS_HEALTH = 'هَلْ هَذِهِ عَادَةٌ صِحِّيَّةٌ أَمْ غَيْرُ صِحِّيَّةٍ؟'
CLS_VERB = '[[صَنِّفِ|صَنِّفِي]] الْفِعْلَ الْمَاضِيَ: Regular أَمْ Irregular؟'
CLS_ANIMAL = 'هَلْ هَذَا الْحَيَوَانُ أَلِيفٌ أَمْ بَرِّيٌّ؟'
CLS_MENU = 'فِي أَيِّ قِسْمٍ مِنْ قَائِمَةِ الطَّعَامِ يَكُونُ؟'
CLS_LIST = '[[اقْرَأْ|اقْرَئِي]]: هَلْ يَشْتَرِيهِ أَحْمَدُ أَمْ هُوَ فِي الْبَيْتِ؟'
MATCH_ADVICE = '[[صِلْ|صِلِي]] كُلَّ مُشْكِلَةٍ بِالنَّصِيحَةِ الْمُنَاسِبَةِ'
MATCH_PAST = '[[صِلْ|صِلِي]] كُلَّ فِعْلٍ بِصِيغَةِ الْمَاضِي'
MATCH_COMP = '[[صِلْ|صِلِي]] كُلَّ صِفَةٍ بِصِيغَةِ الْمُقَارَنَةِ'
MATCH_SUP = '[[صِلْ|صِلِي]] كُلَّ صِفَةٍ بِصِيغَةِ التَّفْضِيلِ'
ORDER_DIALOGUE = '[[رَتِّبِ|رَتِّبِي]] الْحِوَارَ'
ORDER_CYCLE = '[[رَتِّبْ|رَتِّبِي]] مَرَاحِلَ حَيَاةِ الْفَرَاشَةِ'
MORAL = '[[اخْتَرِ|اخْتَارِي]] الْعِبْرَةَ مِنَ الْقِصَّةِ'

def pc(options, answer, say=None, question=None):
    ex = {'type': 'picture_choice', 'options': [{'pic': o, 'label': o} for o in options], 'answer': answer, 'hideLabels': True}
    if say: ex['say'] = say; ex['lang'] = 'en'
    if question: ex['question'] = question
    return ex

# ---------------- الوحدة ١٠: My Computer ----------------
WEEKEND = ("This weekend, we are staying at home. It's very hot. We can't go out. My mother is in the kitchen. "
           "She is cooking. My father is surfing the Net. My little brother is watching a film on the computer, "
           "and my little sister is playing with her doll. I like staying at home with my family.")
u11 = {
    'id': 'u11', 'label': 'الوحدة العاشرة', 'title': 'My Computer',
    'guide': [
        'screen شَاشَة · printer طَابِعَة · mouse فَأْرَة · keyboard لَوْحَةُ مَفَاتِيحَ · case صُنْدُوقُ الْحَاسُوبِ',
        'send an email · surf the Internet · play games · watch a film',
        "What are you doing? → I'm reading a book.",
        "Are you surfing the Net? → Yes, I am. / No, I'm not.",
        "Is he sending an email? → Yes, he is. / No, he isn't.",
    ],
    'sticker': {'title': '[[خبير|خبيرة]] الحاسوب'},
    'lessons': [
        lesson('u11l1', 'My Computer', [
            match([['شَاشَةٌ', 'screen'], ['طَابِعَةٌ', 'printer'], ['صُنْدُوقُ الْحَاسُوبِ', 'case'],
                   ['فَأْرَةٌ', 'mouse'], ['لَوْحَةُ الْمَفَاتِيحِ', 'keyboard']]),
            listen('keyboard', ['keyboard', 'printer', 'screen']),
            match([['إِرْسَالُ بَرِيدٍ إِلِكْتُرُونِيٍّ', 'send an email'], ['تَصَفُّحُ الْإِنْتَرْنِتِ', 'surf the Internet'],
                   ['لَعِبُ الْأَلْعَابِ', 'play games'], ['مُشَاهَدَةُ فِيلْمٍ', 'watch a film']]),
            fill('Maha is ___ an email.', ['sending', 'send', 'sends'], 'لِمَا يَحْدُثُ الْآنَ: is + ing ← is sending.'),
            mc('What are you doing?', ["I'm reading a book.", 'I read books every day.', 'Yes, I am.'],
               'What are you doing? = مَاذَا تَفْعَلُ الْآنَ؟ فَنُجِيبُ بِـ ing.', instruction=REPLY),
            mc('Are you surfing the Net?', ['Yes, I am.', 'Yes, I do.', 'Yes, he is.'], 'Are you…? ← Yes, I am.', instruction=REPLY),
            mc('Is he sending an email?', ["No, he isn't.", "No, I'm not.", "No, he doesn't."], "Is he…? ← No, he isn't.", instruction=REPLY),
            mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ listen؟', ['t', 'l', 's'], 'نَلْفِظُ listen: لِسِن، بِلَا صَوْتِ t.'),
        ]),
        lesson('u11l2', 'At Home This Weekend', [
            mc('My mother is:', ['cooking', 'washing', 'reading'], 'My mother is in the kitchen. She is cooking.',
               passage=WEEKEND, instruction=READ_CHOOSE),
            mc('My little sister is playing with her:', ['doll', 'mother', 'friend'], passage=WEEKEND, instruction=READ_CHOOSE),
            mc('We are staying:', ['at home', 'in a hotel', 'in a restaurant'], passage=WEEKEND, instruction=READ_CHOOSE),
            mc('Who is watching a film?', ['the little brother', 'the father', 'the mother'],
               'My little brother is watching a film on the computer.', passage=WEEKEND, instruction=READ_CHOOSE),
            mc('Who is surfing the Net?', ['the father', 'the mother', 'the little sister'],
               'My father is surfing the Net.', passage=WEEKEND, instruction=READ_CHOOSE),
        ]),
        lesson('u11l3', 'What Are You Doing?', [
            fill('What ___ doing?', ['is he', 'he is'], 'فِي السُّؤَالِ يَأْتِي is قَبْلَ he: What is he doing?'),
            fill('We are ___ homework online.', ['doing', 'do'], 'we are + ing ← we are doing.'),
            fill('The teacher is ___ the Net now.', ['surfing', 'surfs'], 'is + ing ← is surfing.'),
            fill('I ___ playing computer games today.', ['am not', 'is not'], "مَعَ I نَسْتَعْمِلُ am: I am not playing."),
            order(['Sami', 'is', 'reading', 'a', 'book.'], instruction=ORDER_SENT),
            order(['Are', 'they', 'surfing', 'the', 'Net?'], instruction=ORDER_SENT),
            order(['We', 'are', 'doing', 'our', 'homework.'], instruction=ORDER_SENT),
        ]),
    ],
}

# ---------------- المراجعة ٢ ----------------
u12 = {
    'id': 'u12', 'label': 'المراجعة الثانية', 'title': 'Revision 2',
    'guide': [
        'مُرَاجَعَةُ الْوَحَدَاتِ مِنَ السَّادِسَةِ إِلَى الْعَاشِرَةِ.',
        'Jad lives in the country. · My brother is playing a computer game.',
        'Where do you live? → I live by the sea.',
    ],
    'sticker': {'title': '[[بطل|بطلة]] المراجعة الثانية'},
    'lessons': [
        lesson('u12l1', 'Revision 2 (1)', [
            fill('Jad ___ in the country.', ['lives', 'live'], 'Jad = he، فَنُضِيفُ s: Jad lives.'),
            fill('My brother is ___ a computer game.', ['playing', 'play'], 'is + ing ← is playing.'),
            fill('Maher loves ___ adventure stories.', ['reading', 'read'], 'بَعْدَ loves نَقُولُ: loves reading.'),
            fill('___ left. It is next to the supermarket.', ['Turn', 'Turns'], 'فِعْلُ الْأَمْرِ بِلَا s: Turn left.'),
            fill('They ___ running four times a week.', ['go', 'goes'], 'مَعَ they لَا نُضِيفُ s: they go.'),
            match([['What do you usually do on Sunday?', 'I usually go to school on Sunday.'],
                   ['What are you doing now?', 'I am surfing the Net.'],
                   ['Where do you live?', 'I live by the sea.'],
                   ['Why do you go to school?', 'I go to school to learn new things.'],
                   ['Where are you?', 'I am in the museum.']], instruction=MATCH_QA),
        ]),
        lesson('u12l2', 'Revision 2 (2)', [
            order(['My', 'house', 'has', 'a', 'garden.'], instruction=ORDER_SENT),
            order(['They', 'watch TV', 'in', 'the', 'living room.'], instruction=ORDER_SENT),
            order(['My father', 'is', 'surfing', 'the Net.'], instruction=ORDER_SENT),
            fill('I ___ in Syria.', ['live', 'lives'], 'مَعَ I لَا نُضِيفُ s: I live.'),
            fill('Syria is a country ___ Asia.', ['in', 'next to'], 'سُورِيَّةُ بَلَدٌ فِي قَارَّةِ آسْيَا.'),
            fill('The capital city Damascus is in the ___.', ['south', 'north'], 'دِمَشْقُ فِي جَنُوبِ سُورِيَّةَ.'),
            fill('There ___ mountains in the west.', ['are', 'is'], 'مَعَ الْجَمْعِ (mountains) نَقُولُ There are.'),
            fill('In the northeast is the Euphrates ___.', ['River', 'Sea'], 'الْفُرَاتُ نَهْرٌ = the Euphrates River.'),
        ]),
    ],
}

# ---------------- الوحدة ١١: Illnesses ----------------
COLD = ("It's bad to have a cold. You get a high temperature and a headache. Usually, you sneeze and cough. "
        "Don't forget to use tissues. You also feel very tired in your whole body, so it is better to stay at home "
        "and sleep well. You should also take hot drinks or orange juice because it has vitamin C.")
u13 = {
    'id': 'u13', 'label': 'الوحدة الحادية عشرة', 'title': 'Illnesses',
    'guide': [
        'a headache · a toothache · a stomachache · an earache · a sore throat · feel sick · feel dizzy',
        "What's the matter? → I've got a stomachache.",
        "You should see a doctor. · You shouldn't eat a lot.",
        'I / You / We / They have — He / She / It has',
        'Silent k: knife · knee — Silent w: write · wrong',
    ],
    'sticker': {'title': '[[الطبيب|الطبيبة]] [[الصغير|الصغيرة]]'},
    'lessons': [
        lesson('u13l1', "What's the Matter?", [
            match([['صُدَاعٌ', 'a headache'], ['أَلَمُ أَسْنَانٍ', 'a toothache'], ['أَلَمُ مَعِدَةٍ', 'a stomachache'],
                   ['أَلَمُ أُذُنٍ', 'an earache'], ['الْتِهَابُ الْحَلْقِ', 'a sore throat'], ['دُوَارٌ', 'feel dizzy']]),
            listen('a sore throat', ['a sore throat', 'a toothache', 'an earache']),
            mc("What's the matter?", ["I've got a stomachache.", "I'm ten years old.", 'I go to school.'],
               "What's the matter? = مَا بِك؟", instruction=REPLY),
            fill('Robin has ___ earache.', ['an', 'a'], 'قَبْلَ صَوْتٍ مُتَحَرِّكٍ (e) نَقُولُ an: an earache.'),
            fill('She ___ ill.', ['is', 'has'], 'نَقُولُ: She is ill = هِيَ مَرِيضَةٌ.'),
            fill('I ___ a temperature.', ['have', 'has'], 'مَعَ I نَقُولُ have.'),
            fill('Tia and Sue ___ a cold.', ['have', 'has'], 'Tia and Sue = they، فَنَقُولُ have.'),
            mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ knife؟', ['k', 'n', 'f'], 'نَلْفِظُ knife: نَايْف، بِلَا صَوْتِ k.'),
        ]),
        lesson('u13l2', 'Having a Cold', [
            fill("It's ___ to have a cold.", ['terrible', 'good'], "It's bad to have a cold.", passage=COLD, instruction=READ_FILL),
            fill('You usually have ___ and a high temperature.', ['a headache', 'an earache'],
                 passage=COLD, instruction=READ_FILL),
            fill('When you have a cold, you ___ use tissues.', ['should', "shouldn't"], "Don't forget to use tissues.",
                 passage=COLD, instruction=READ_FILL),
            fill('___ has vitamin C.', ['Orange juice', 'Water'], passage=COLD, instruction=READ_FILL),
            mc("I've got a high temperature. What should I do?",
               ['You should see a doctor.', 'You should eat a lot.', 'You should go swimming.'], instruction=REPLY),
            fill('I want to be better, so I ___ take a medicine and stay home.', ['should', "shouldn't"]),
            fill('I ___ ill today.', ['feel', 'have'], 'نَقُولُ: I feel ill = أَشْعُرُ بِالْمَرَضِ.'),
            tf('He have a temperature.', False, 'الصَّوَابُ: He has a temperature.', instruction=GRAMMAR_TF),
        ]),
    ],
}

# ---------------- الوحدة ١٢: Jobs ----------------
JOBS = ("Teacher: I work in a school and help my students learn things like maths and English.\n"
        "Doctor: I help when you are sick. I can give you medicine. I work in a hospital or a clinic.\n"
        "Fireman: You call me if you need help or if there is a fire. I save people's lives.")
u14 = {
    'id': 'u14', 'label': 'الوحدة الثانية عشرة', 'title': 'Jobs',
    'guide': [
        'a doctor · a teacher · a nurse · a policeman · a fireman · a footballer · a housewife · an artist',
        "What is your job? → I'm a teacher.",
        "What is his job? → He's a doctor. · What is her job? → She's a nurse.",
        'a doctor · a footballer — an artist · an egg · an umbrella',
    ],
    'sticker': {'title': '[[صاحب|صاحبة]] المهن'},
    'lessons': [
        lesson('u14l1', 'Jobs', [
            match([['طَبِيبٌ', 'doctor'], ['مُعَلِّمٌ', 'teacher'], ['مُمَرِّضَةٌ', 'nurse'],
                   ['شُرْطِيٌّ', 'policeman'], ['إِطْفَائِيٌّ', 'fireman'], ['رَسَّامٌ', 'artist']]),
            listen('footballer', ['footballer', 'fireman', 'policeman']),
            fill('Rana takes care of sick people. She is ___.', ['a nurse', 'a fireman', 'a teacher']),
            fill('Hani puts out fires. He is ___.', ['a fireman', 'a doctor', 'an artist']),
            fill('Sami teaches English. He is ___.', ['a teacher', 'a policeman', 'a footballer']),
            mc('I see a thief. Who do I call?', ['the policeman', 'the teacher', 'the doctor'],
               'I see a thief → I call the policeman.'),
            mc('What is her job?', ["She's a nurse.", "He's a doctor.", "I'm a teacher."],
               'her = هِيَ، فَنُجِيبُ: She\'s…', instruction=REPLY),
        ]),
        lesson('u14l2', 'Who Helps Us?', [
            fill('Doctors work in ___.', ['a hospital or a clinic', 'a school', 'a fire station'],
                 'I work in a hospital or a clinic.', passage=JOBS, instruction=READ_FILL),
            fill('Teachers work in ___.', ['a school', 'a hospital', 'a clinic'], passage=JOBS, instruction=READ_FILL),
            fill('You call a ___ if there is a fire.', ['fireman', 'policeman'], passage=JOBS, instruction=READ_FILL),
            mc('Who can give you medicine?', ['the doctor', 'the teacher', 'the fireman'], passage=JOBS, instruction=READ_CHOOSE),
            fill('He usually eats ___ egg in the morning.', ['an', 'a'], 'egg يَبْدَأُ بِصَوْتٍ مُتَحَرِّكٍ، فَنَقُولُ an egg.'),
            fill('They met ___ policeman yesterday.', ['a', 'an'], 'policeman يَبْدَأُ بِحَرْفٍ سَاكِنٍ، فَنَقُولُ a.'),
            fill('His cousin is ___ footballer.', ['a', 'an']),
            fill('She goes shopping to buy ___ umbrella.', ['an', 'a'], 'umbrella يَبْدَأُ بِصَوْتٍ مُتَحَرِّكٍ، فَنَقُولُ an.'),
        ]),
    ],
}

# ---------------- الوحدة ١٣: Healthy Habits ----------------
TONY_RITA = ("Tony goes to bed early and wakes up at 6:00 a.m. He drinks milk for breakfast. He eats fresh fruit and "
             "vegetables. Tony walks in the park with his family every day.\n"
             "Rita wakes up late. She doesn't have breakfast. She eats lots of sweets and chocolate. "
             "Rita plays computer games for five hours every day.")
HC = ['healthy', 'unhealthy']
u15 = {
    'id': 'u15', 'label': 'الوحدة الثالثة عشرة', 'title': 'Healthy Habits',
    'guide': [
        'eat fresh fruit and vegetables · sleep well · wash your hands · exercise every day · drink lots of water',
        "You should sleep well. · They shouldn't eat many sweets. It's unhealthy.",
        'Silent b: debt · doubt — Silent h: ghost · ghee',
    ],
    'sticker': {'title': '[[بطل|بطلة]] الصحة', 'pic': 'apple'},
    'lessons': [
        lesson('u15l1', 'Healthy or Unhealthy?', [
            classify('I watch TV all day.', HC, 'unhealthy', instruction=CLS_HEALTH),
            classify('He eats lots of sweets.', HC, 'unhealthy', instruction=CLS_HEALTH),
            classify('We walk in the park.', HC, 'healthy', instruction=CLS_HEALTH),
            classify('They do sport every day.', HC, 'healthy', instruction=CLS_HEALTH),
            classify('She eats fruit and vegetables.', HC, 'healthy', instruction=CLS_HEALTH),
            match([["I'm thirsty.", 'You should drink some water.'], ['Mary is sick.', 'She should see the doctor.'],
                   ['I have got a test.', 'You should study.'], ['Jack wakes up late.', 'He should go to bed early.']],
                  instruction=MATCH_ADVICE),
            mc('What do you say?', ["It's unhealthy. You should go to bed earlier.", "It's healthy. Well done!",
                                    'You should watch TV.'],
               passage='Q: What time do you go to bed?\nA: I go to bed at 11:00.', instruction=REPLY),
        ]),
        lesson('u15l2', 'Tony and Rita', [
            mc('Who has healthy habits?', ['Tony', 'Rita'], passage=TONY_RITA, instruction=READ_CHOOSE),
            tf('Rita eats healthy food.', False, 'She eats lots of sweets and chocolate = حَلْوَى كَثِيرَةٌ.',
               passage=TONY_RITA, instruction=READ_TF),
            tf('Tony goes to bed early.', True, passage=TONY_RITA, instruction=READ_TF),
            mc('Rita should:', ['eat fruit and vegetables', 'eat lots of sweets', 'play computer games all day'],
               passage=TONY_RITA, instruction=READ_CHOOSE),
            mc("Rita shouldn't:", ['eat lots of sweets', 'have breakfast', 'go to bed early'],
               passage=TONY_RITA, instruction=READ_CHOOSE),
            order(['It', 'is', 'healthy', 'to', 'swim.'], instruction=ORDER_SENT),
            order(['They', 'should', 'do', 'sport', 'every', 'day.'], instruction=ORDER_SENT),
            mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ doubt؟', ['b', 'd', 't'], 'نَلْفِظُ doubt: دَاوْت، بِلَا صَوْتِ b.'),
        ]),
    ],
}

# ---------------- الوحدة ١٤: Sports ----------------
MATCH_TXT = ("The football match started at five o'clock yesterday. The Stars Team and the Tigers Team played. "
             "First, Danni kicked the ball to Sami. Sami passed it to Tim. Tim wanted to score but the goalkeeper "
             "stopped him and saved the ball. There was no score for half an hour. The players worked hard to score "
             "and finally the Stars won. The score was 2-1. Danni and Tim scored the goals. Well done, the Stars Team!")
u16 = {
    'id': 'u16', 'label': 'الوحدة الرابعة عشرة', 'title': 'Sports',
    'guide': [
        'play → played · jump → jumped · race → raced · kick → kicked · score → scored · dive → dived',
        'They played tennis last month. · She jumped rope last week. · I raced with my friend yesterday.',
        'What did you do yesterday? → I played basketball.',
    ],
    'sticker': {'title': '[[نجم|نجمة]] الملعب'},
    'lessons': [
        lesson('u16l1', 'What Did You Do?', [
            match([['play', 'played'], ['jump', 'jumped'], ['kick', 'kicked'], ['score', 'scored'], ['dive', 'dived']],
                  'لِلْمَاضِي نُضِيفُ ed (أَوْ d إِنِ انْتَهَى الْفِعْلُ بِـ e).', instruction=MATCH_PAST),
            fill('She ___ basketball yesterday.', ['played', 'dived', 'jumped']),
            fill('We ___ high.', ['jumped', 'played', 'kicked']),
            fill('He ___ in the sea.', ['dived', 'kicked', 'scored']),
            mc('What did you do yesterday?', ['I played basketball.', 'I play basketball every day.', "I'm playing basketball."],
               'yesterday = أَمْسِ، فَنُجِيبُ بِالْمَاضِي: played.', instruction=REPLY),
            order(['They', 'played', 'tennis', 'yesterday.'], instruction=ORDER_SENT),
            order(['She', 'jumped', 'rope', 'last', 'week.'], instruction=ORDER_SENT),
        ]),
        lesson('u16l2', 'The Football Match', [
            tf("The match started at five o'clock.", True, passage=MATCH_TXT, instruction=READ_TF),
            tf('The goalkeeper scored a goal.', False, 'the goalkeeper stopped him and saved the ball = حَارِسُ الْمَرْمَى أَنْقَذَ الْكُرَةَ.',
               passage=MATCH_TXT, instruction=READ_TF),
            tf('The Stars scored two goals.', True, 'The score was 2-1, and the Stars won.', passage=MATCH_TXT, instruction=READ_TF),
            tf('Danni scored the two goals.', False, 'Danni and Tim scored the goals.', passage=MATCH_TXT, instruction=READ_TF),
            mc('Who won the match?', ['the Stars', 'the Tigers'], passage=MATCH_TXT, instruction=READ_CHOOSE),
            mc('An hour is:', ['60 minutes', '30 minutes'], 'an hour = 60 minutes · half an hour = 30 minutes'),
            mc('Half an hour is:', ['30 minutes', '60 minutes']),
        ]),
    ],
}

# ---------------- الوحدة ١٥: A Trip ----------------
LONDON = ("Last year, we went to London. We drove through the streets. A guide took us on a tour around the city. "
          "We saw The London Eye, it was very high. We had a look at Big Ben and we took some photos. "
          "On the last day of our trip, we were all tired but really happy.")
u17 = {
    'id': 'u17', 'label': 'الوحدة الخامسة عشرة', 'title': 'A Trip',
    'guide': [
        'go → went · see → saw · take → took · drive → drove · build → built · eat → ate · drink → drank · read → read',
        "Last week, they went to the museum. · She didn't see the elephants at the zoo.",
        "Did he go to the Flower Fair? → Yes, he did. / No, he didn't.",
        'Silent b: lamb · comb — Silent n: autumn · column',
    ],
    'sticker': {'title': '[[المسافر|المسافرة]] [[الصغير|الصغيرة]]'},
    'lessons': [
        lesson('u17l1', 'Where Did You Go?', [
            match([['go', 'went'], ['see', 'saw'], ['take', 'took'], ['drive', 'drove'], ['build', 'built'], ['eat', 'ate']],
                  'هَذِهِ أَفْعَالٌ شَاذَّةٌ (Irregular): مَاضِيهَا لَا يَنْتَهِي بِـ ed.', instruction=MATCH_PAST),
            mc('Where did you go last week?', ['I went to the park.', 'I go to the park every day.', 'Yes, I did.'],
               instruction=REPLY),
            mc('Did you enjoy it?', ['Yes, I did.', 'Yes, I do.', 'Yes, I am.'], 'Did you…? ← Yes, I did. / No, I didn\'t.',
               instruction=REPLY),
            fill('Grandma ___ an interesting book last week.', ['read', 'ate', 'drank']),
            fill('We ___ ice cream at the beach.', ['ate', 'read', 'drank']),
            fill('___ you visit your cousins last Tuesday?', ['Did', 'Ate', 'Read'], 'لِلسُّؤَالِ عَنِ الْمَاضِي: Did you…?'),
            fill("She didn't ___ the trip.", ['enjoy', 'enjoyed'], "بَعْدَ didn't يَأْتِي الْفِعْلُ بِلَا ed: didn't enjoy."),
            mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ lamb؟', ['b', 'm', 'l'], 'نَلْفِظُ lamb: لَام، بِلَا صَوْتِ b.'),
        ]),
        lesson('u17l2', 'A Trip to London', [
            tf('They went through the streets by car.', True, 'We drove through the streets = قُدْنَا السَّيَّارَةَ فِي الشَّوَارِعِ.',
               passage=LONDON, instruction=READ_TF),
            tf('The London Eye was very high.', True, passage=LONDON, instruction=READ_TF),
            fill('They went to London last ___.', ['year', 'week'], passage=LONDON, instruction=READ_FILL),
            fill('A ___ showed them the city.', ['guide', 'friend'], 'A guide took us on a tour around the city.',
                 passage=LONDON, instruction=READ_FILL),
            fill('At the end of the trip, they felt ___.', ['happy', 'sad'], 'we were all tired but really happy.',
                 passage=LONDON, instruction=READ_FILL),
            order(['We', 'sat', 'in', 'the', 'park.'], instruction=ORDER_SENT),
            order(['He', "didn't", 'swim', 'with', 'his', 'friends.'], instruction=ORDER_SENT),
            order(['Did', 'you', 'go', 'to', 'the', 'park?'], instruction=ORDER_SENT),
        ]),
    ],
}

# ---------------- المراجعة ٣ ----------------
VC = ['Regular', 'Irregular']
HEALTHY_TXT = ("I am healthy\nI eat a good breakfast, lunch and dinner for a healthy body. I go to school for a healthy mind. "
               "I exercise for a healthy heart. I get a lot of sleep at night for a healthy body, mind and heart!")
u18 = {
    'id': 'u18', 'label': 'المراجعة الثالثة', 'title': 'Revision 3',
    'guide': [
        'مُرَاجَعَةُ الْوَحَدَاتِ مِنَ الْحَادِيَةَ عَشْرَةَ إِلَى الْخَامِسَةَ عَشْرَةَ.',
        'Regular: played · jumped · kicked · scored · dived',
        'Irregular: went · saw · drank · wrote · read · ran · brought',
    ],
    'sticker': {'title': '[[بطل|بطلة]] المراجعة الثالثة'},
    'lessons': [
        lesson('u18l1', 'Revision 3 (1)', [
            classify('went', VC, 'Irregular', 'go → went: لَا يَنْتَهِي بِـ ed.', instruction=CLS_VERB),
            classify('played', VC, 'Regular', 'play → played: نُضِيفُ ed.', instruction=CLS_VERB),
            classify('brought', VC, 'Irregular', 'bring → brought', instruction=CLS_VERB),
            classify('kicked', VC, 'Regular', 'kick → kicked', instruction=CLS_VERB),
            classify('drank', VC, 'Irregular', 'drink → drank', instruction=CLS_VERB),
            classify('jumped', VC, 'Regular', 'jump → jumped', instruction=CLS_VERB),
        ]),
        lesson('u18l2', 'Revision 3 (2)', [
            match([['Max is sick.', "He shouldn't eat much food."], ['You are sleepy.', 'You should go to bed.'],
                   ['Emma is not well.', 'She should see a doctor.'], ["It's really cold here.", 'We should put on jackets.'],
                   ['This soup is still hot.', "You shouldn't eat it."]], instruction=MATCH_ADVICE),
            mc('What does the writer do for a healthy heart?', ['exercise', 'go to school', 'eat breakfast'],
               'I exercise for a healthy heart.', passage=HEALTHY_TXT, instruction=READ_CHOOSE),
            mc('Why does the writer go to school?', ['for a healthy mind', 'for a healthy heart', 'to eat lunch'],
               passage=HEALTHY_TXT, instruction=READ_CHOOSE),
            fill('To be healthy, you should get a lot of ___ at night.', ['sleep', 'sweets', 'TV'],
                 passage=HEALTHY_TXT, instruction=READ_FILL),
            listen('cough', ['cough', 'cold', 'sneeze']),
            fill('A ___ helps sick people in a hospital.', ['doctor', 'fireman', 'footballer']),
        ]),
    ],
}

# ---------------- الوحدة ١٦: Food ----------------
MAJED = ("My name is Majed. On Sundays, my family and I usually have dinner together. Sometimes we have dinner at a "
         "restaurant but we often cook our dinner at home together. When we go to a restaurant, I always order chicken "
         "with French fries and I ask for some juice, we like drinking fresh juice. Before we leave we eat ice cream. "
         "My favourite flavour is chocolate.")
MENU = ['Starters', 'Main course', 'Drinks']
u19 = {
    'id': 'u19', 'label': 'الوحدة السادسة عشرة', 'title': 'Food',
    'guide': [
        'watermelon بِطِّيخ · tomato بَنَدُورَة · fish سَمَك · chicken دَجَاج · cucumber خِيَار · cherries كَرَز',
        'some: There is some sugar in the cup. · I want some apples, please.',
        "any: Is there any milk in the cup? · There aren't any tomatoes in the fridge.",
        "What would you like to order? → I'd like soup for a starter, please.",
    ],
    'sticker': {'title': '[[الطاهي|الطاهية]] [[الماهر|الماهرة]]'},
    'lessons': [
        lesson('u19l1', 'Food', [
            match([['بِطِّيخٌ', 'watermelon'], ['بَنَدُورَةٌ', 'tomato'], ['سَمَكٌ', 'fish'], ['دَجَاجٌ', 'chicken'],
                   ['خِيَارٌ', 'cucumber'], ['كَرَزٌ', 'cherries']]),
            listen('cucumber', ['cucumber', 'cherries', 'chicken']),
            classify('Soup', MENU, 'Starters', instruction=CLS_MENU),
            classify('Grilled Fish', MENU, 'Main course', instruction=CLS_MENU),
            classify('Fresh Juice', MENU, 'Drinks', instruction=CLS_MENU),
            mc('What would you like for your main course?', ["I'd like grilled chicken, please.", "I'd like tea.", 'Yes, I do.'],
               'main course = الطَّبَقُ الرَّئِيسِيُّ.', instruction=REPLY),
        ]),
        lesson('u19l2', "Let's Make a Cake", [
            fill("Mum: Well, there isn't ___ flour.", ['any', 'some'], 'مَعَ النَّفْيِ نَسْتَعْمِلُ any.'),
            fill("Mary: We'll need ___ butter too.", ['some', 'any'], 'فِي الْجُمْلَةِ الْمُثْبَتَةِ نَسْتَعْمِلُ some.'),
            fill('Mary: Are there ___ eggs left?', ['any', 'some'], 'فِي السُّؤَالِ نَسْتَعْمِلُ any.'),
            fill("Mary: OK, I'll buy ___ sugar, flour and butter.", ['some', 'any']),
            fill("No, I don't want ___ tea.", ['any', 'some'], 'مَعَ النَّفْيِ نَسْتَعْمِلُ any.'),
            order(['There', 'is', 'some', 'water', 'in', 'the', 'bottle.'], instruction=ORDER_SENT),
            order(['There', "aren't", 'any', 'bananas.'], instruction=ORDER_SENT),
            order(['Is', 'there', 'any', 'olive', 'oil?'], instruction=ORDER_SENT),
        ]),
        lesson('u19l3', "Majed's Day Out", [
            tf('Majed usually has lunch with his family on Fridays.', False,
               'On Sundays, my family and I usually have dinner together.', passage=MAJED, instruction=READ_TF),
            tf('Majed has dinner out alone.', False, 'يَتَعَشَّى مَعَ عَائِلَتِهِ: my family and I.', passage=MAJED, instruction=READ_TF),
            tf('Majed and his family do not like juice.', False, 'we like drinking fresh juice.', passage=MAJED, instruction=READ_TF),
            mc('What does Majed always order at a restaurant?', ['chicken with French fries', 'pizza', 'grilled fish'],
               passage=MAJED, instruction=READ_CHOOSE),
            mc("What is Majed's favourite ice cream flavour?", ['chocolate', 'strawberry', 'vanilla'],
               passage=MAJED, instruction=READ_CHOOSE),
            mc('Where does the family often cook dinner?', ['at home', 'at a restaurant'],
               'we often cook our dinner at home together.', passage=MAJED, instruction=READ_CHOOSE),
        ]),
    ],
}

# ---------------- الوحدة ١٧: Shopping ----------------
PEN = ("Sally: Hello.\nJohn: Hello, may I help you?\nSally: Yes, please. Do you have any pens?\n"
       "John: Do you want red or blue?\nSally: Red, please. How much is it?\nJohn: Umm. It's 40 pounds.\n"
       "Sally: 40 pounds! That's expensive! How about 30 pounds?\nJohn: OK, here you are.")
HIBA = ("Hello Ahmad,\nI need some things to make salad. We've got some tomatoes, but we haven't got any green peppers, "
        "carrots or cucumbers. Can you get some? There's some cheese in the fridge but there isn't any chicken. "
        "Can you get some olives, too, please? Thanks\nHiba")
LIST = ['on the shopping list', 'already at home']
u20 = {
    'id': 'u20', 'label': 'الوحدة السابعة عشرة', 'title': 'Shopping',
    'guide': [
        "a toy shop · a clothes shop · a supermarket · a baker's · a bookshop · a florist's",
        'Hello, may I help you? → Yes, please.',
        "How much is it? → It's 700 pounds. · How much are they? → They're 1000 pounds.",
    ],
    'sticker': {'title': '[[المتسوّق|المتسوّقة]] [[الذكي|الذكية]]'},
    'lessons': [
        lesson('u20l1', 'Shops', [
            match([['مَحَلُّ أَلْعَابٍ', 'a toy shop'], ['مَحَلُّ مَلَابِسَ', 'a clothes shop'], ['مَخْبَزٌ', "a baker's"],
                   ['مَكْتَبَةٌ', 'a bookshop'], ['مَحَلُّ زُهُورٍ', "a florist's"], ['مَتْجَرٌ كَبِيرٌ', 'a supermarket']]),
            listen('a bookshop', ['a bookshop', 'a toy shop', 'a clothes shop']),
            fill('I can buy bread at the ___.', ["baker's", "florist's", 'bookshop']),
            fill('I can buy flowers at the ___.', ["florist's", "baker's", 'toy shop']),
            mc('Hello, may I help you?', ['Yes, please.', 'Here you are.', "You're welcome."], instruction=REPLY),
            mc('How much is the bread?', ["It's fifty Syrian pounds.", "They're fifty pounds.", 'Yes, please.'],
               'the bread مُفْرَدٌ، فَنُجِيبُ: It\'s…', instruction=REPLY),
            mc('Do you have a train toy?', ["No, sorry. I don't.", 'Yes, please.', "It's 40 pounds."], instruction=REPLY),
        ]),
        lesson('u20l2', 'How Much Is It?', [
            fill('May I ___ you?', ['help', 'go', 'do'], passage=PEN, instruction=READ_FILL),
            fill('Yes, ___.', ['please', 'thank', 'can'], passage=PEN, instruction=READ_FILL),
            fill('How ___ is the red pen?', ['much', 'many', 'more'], passage=PEN, instruction=READ_FILL),
            fill("It's ___ pounds.", ['40', '60', '80'], "John: It's 40 pounds.", passage=PEN, instruction=READ_FILL),
            fill('How much ___ the blue dress?', ['is', 'are'], 'the blue dress مُفْرَدٌ: How much is…?'),
            fill('How much ___ these pens?', ['are', 'is'], 'these pens جَمْعٌ: How much are…?'),
            fill('These pens? They ___ 200 pounds.', ['are', 'is'], 'لِلْجَمْعِ: They are 200 pounds.'),
            fill('The blue dress? It ___ 3000 pounds.', ['is', 'are'], 'لِلْمُفْرَدِ: It is 3000 pounds.'),
        ]),
        lesson('u20l3', "Hiba's Shopping List", [
            classify('tomatoes', LIST, 'already at home', "We've got some tomatoes.", passage=HIBA, instruction=CLS_LIST),
            classify('carrots', LIST, 'on the shopping list', "we haven't got any… carrots", passage=HIBA, instruction=CLS_LIST),
            classify('cheese', LIST, 'already at home', "There's some cheese in the fridge.", passage=HIBA, instruction=CLS_LIST),
            classify('chicken', LIST, 'on the shopping list', "there isn't any chicken.", passage=HIBA, instruction=CLS_LIST),
            classify('olives', LIST, 'on the shopping list', 'Can you get some olives, too?', passage=HIBA, instruction=CLS_LIST),
            fill("We've got some tomatoes, but we haven't got ___ green peppers.", ['any', 'some'],
                 'مَعَ النَّفْيِ نَسْتَعْمِلُ any.'),
        ]),
    ],
}

# ---------------- الوحدة ١٨: The Weather ----------------
SEASONS = ['spring', 'summer', 'autumn', 'winter']
u21 = {
    'id': 'u21', 'label': 'الوحدة الثامنة عشرة', 'title': 'The Weather',
    'guide': [
        'sunny · cloudy · rainy · snowy · windy · stormy · foggy · hot · cold',
        'What is the weather like today? → Today, it is sunny.',
        'What will the weather be like tomorrow? → Tomorrow, it will be cloudy.',
        'spring رَبِيع · summer صَيْف · autumn خَرِيف · winter شِتَاء',
        'Silent gh: night · height · eight · daughter',
    ],
    'sticker': {'title': '[[خبير|خبيرة]] الطقس', 'pic': 'sunny'},
    'lessons': [
        lesson('u21l1', "What's the Weather Like?", [
            pc(['sunny', 'rainy', 'snowy', 'cloudy'], 0, say='sunny'),
            pc(['rainy', 'windy', 'sunny', 'foggy'], 0, say='rainy'),
            pc(['snowy', 'stormy', 'cloudy', 'sunny'], 0, say='snowy'),
            pc(['windy', 'foggy', 'rainy'], 0, question='Which picture is windy?'),
            pc(['stormy', 'cloudy', 'snowy'], 0, question='Which picture is stormy?'),
            mc('What is the weather like today, Sally?', ['It is sunny and hot.', 'Yes, I do.', 'I will swim.'],
               instruction=REPLY),
            mc('أَيُّ حَرْفَيْنِ لَا يُلْفَظَانِ فِي كَلِمَةِ night؟', ['gh', 'ni', 'ht'], 'نَلْفِظُ night: نَايْت، بِلَا صَوْتِ gh.'),
        ]),
        lesson('u21l2', 'The Four Seasons', [
            fill('It is ___. It will be warm and sunny. Trees and plants will start to grow.', SEASONS[:]),
            fill('It is ___. It will be hot. Fruit will grow on trees. People will go to the beach.',
                 ['summer', 'spring', 'autumn', 'winter']),
            fill('It is ___. It will be cool, windy and cloudy. Trees will change colour. Children will go back to school.',
                 ['autumn', 'spring', 'summer', 'winter']),
            fill('It is ___. It will be cold and rainy or snowy. Children will make a snowman.',
                 ['winter', 'spring', 'summer', 'autumn']),
            fill('There are ___ seasons in the year.', ['four', 'three', 'five']),
            fill('In spring, it is ___ and sunny.', ['warm', 'hot', 'cold']),
            fill('In autumn, the weather is ___.', ['cool', 'cold', 'warm']),
        ]),
        lesson('u21l3', 'Tomorrow It Will Be…', [
            fill('What ___ the weather like today?', ['is', 'will', 'be'], 'لِلْيَوْمِ: What is the weather like today?'),
            fill('The weather will ___ cold tomorrow.', ['be', 'is', 'will'], 'بَعْدَ will يَأْتِي be: will be.'),
            fill('It ___ be sunny.', ['will', 'is', 'be'], 'لِلْمُسْتَقْبَلِ: It will be sunny.'),
            order(['I', 'like', 'going', 'on', 'a', 'picnic', 'in', 'spring.'], instruction=ORDER_SENT),
            order(['The', 'weather', 'will', 'be', 'cloudy', 'today.'], instruction=ORDER_SENT),
            mc('Do you like hot weather?', ['Yes, I do.', 'Yes, it is.', 'I will swim.'], instruction=REPLY),
        ]),
    ],
}

# ---------------- الوحدة ١٩: Animals ----------------
TIGER = ("Tigers are the biggest members of the cat family and are closely related to the domestic cats. "
         "Tigers are wild animals. They live in the jungle. They are about two meters long. "
         "A tiger is faster and stronger than the domestic cat. It looks like a cat but the cat is much smaller "
         "and softer. It can live with people inside their houses.")
AC = ['Domestic', 'Wild']
u22 = {
    'id': 'u22', 'label': 'الوحدة التاسعة عشرة', 'title': 'Animals',
    'guide': [
        'Domestic أَلِيف: sheep · dog · cat — Wild بَرِّيّ: lion · tiger · wolf · bear',
        'long → longer · fast → faster · tall → taller · small → smaller · big → bigger',
        'The snake is longer than the lizard. · Elephants are bigger than cats.',
    ],
    'sticker': {'title': '[[حارس|حارسة]] الغابة', 'pic': 'paw'},
    'lessons': [
        lesson('u22l1', 'Wild or Domestic?', [
            classify('sheep', AC, 'Domestic', instruction=CLS_ANIMAL),
            classify('lion', AC, 'Wild', instruction=CLS_ANIMAL),
            classify('dog', AC, 'Domestic', instruction=CLS_ANIMAL),
            classify('wolf', AC, 'Wild', instruction=CLS_ANIMAL),
            classify('bear', AC, 'Wild', instruction=CLS_ANIMAL),
            match([['long', 'longer'], ['fast', 'faster'], ['tall', 'taller'], ['small', 'smaller'], ['big', 'bigger']],
                  'لِلْمُقَارَنَةِ نُضِيفُ er، وَنُضَاعِفُ الْحَرْفَ الْأَخِيرَ فِي big ← bigger.', instruction=MATCH_COMP),
            fill('The rabbit is ___ than the tortoise.', ['faster', 'fast', 'fastest']),
        ]),
        lesson('u22l2', 'Bigger or Smaller?', [
            fill('Elephants are ___ than cats.', ['bigger', 'big', 'biggest']),
            fill('A crocodile is ___ than a chameleon.', ['longer', 'long', 'longest']),
            order(['Sharks', 'are', 'faster', 'than', 'fish.'], instruction=ORDER_SENT),
            order(['Tigers', 'are', 'stronger', 'than', 'dogs.'], instruction=ORDER_SENT),
            order(['Cats', 'are', 'shorter', 'than', 'donkeys.'], instruction=ORDER_SENT),
            tf('Giraffes are more tall than horses.', False, 'الصَّوَابُ: Giraffes are taller than horses.', instruction=GRAMMAR_TF),
            mc('Which is longer, a crocodile or a chameleon?',
               ['A crocodile is longer than a chameleon.', 'A chameleon is longer than a crocodile.'], instruction=REPLY),
        ]),
        lesson('u22l3', 'Tigers and Cats', [
            fill('A tiger is a ___ animal.', ['wild', 'domestic', 'soft'], passage=TIGER, instruction=READ_FILL),
            fill('A tiger lives ___.', ['in jungles', 'with people', 'in the sea'], passage=TIGER, instruction=READ_FILL),
            fill('The domestic cat is ___ than the tiger.', ['smaller and softer', 'faster and stronger', 'bigger and wilder'],
                 passage=TIGER, instruction=READ_FILL),
            tf('The domestic cats are the biggest cats in the world.', False,
               'Tigers are the biggest members of the cat family.', passage=TIGER, instruction=READ_TF),
            tf('Tigers and cats are in the same family.', True, passage=TIGER, instruction=READ_TF),
            tf('The tiger is about two meters tall.', False, 'about two meters long = طُولُهُ مِتْرَانِ، لَا ارْتِفَاعُهُ.',
               passage=TIGER, instruction=READ_TF),
        ]),
    ],
}

# ---------------- الوحدة ٢٠: Transportation ----------------
HOLIDAY = ("Sara: Hello Leen and Hani, where do you go on holiday?\nHani: I go to the mountains.\nLeen: I go to the beach.\n"
           "Sara: How do you go there?\nHani: I go by bus.\nLeen: I go by car. The car is fast.\n"
           "Hani: The bus is bigger than the car and it has more seats. What about you Sara?\n"
           "Sara: I go to the village by train. It moves on a track. The train is the fastest and the longest.")
u23 = {
    'id': 'u23', 'label': 'الوحدة العشرون', 'title': 'Transportation',
    'guide': [
        'fast → faster → the fastest · long → longer → the longest · big → bigger → the biggest',
        'The bike is fast. · The car is faster than the bike. · The train is the fastest.',
        'Which is the fastest? → The plane is the fastest.',
    ],
    'sticker': {'title': '[[السائق|السائقة]] [[الماهر|الماهرة]]'},
    'lessons': [
        lesson('u23l1', 'The Fastest', [
            fill('The train is the ___.', ['fastest', 'faster', 'fast'], 'the + est: the fastest = الْأَسْرَعُ.'),
            fill('The car is ___ than the bike.', ['faster', 'fastest', 'fast'], 'er + than: faster than = أَسْرَعُ مِنْ.'),
            match([['short', 'the shortest'], ['big', 'the biggest'], ['fast', 'the fastest'], ['long', 'the longest'],
                   ['old', 'the oldest']], instruction=MATCH_SUP),
            mc('Which is the fastest?', ['The plane is the fastest.', 'The plane is faster.', 'The plane is fast.'],
               instruction=REPLY),
            fill('The green bus is the ___.', ['longest', 'longer', 'long']),
            order(['The', 'train', 'is', 'the', 'fastest.'], instruction=ORDER_SENT),
        ]),
        lesson('u23l2', 'Going on Holiday', [
            mc('Sara usually goes to the village by:', ['train', 'bus'], passage=HOLIDAY, instruction=READ_CHOOSE),
            mc('Who goes to the beach on holiday?', ['Leen', 'Sara', 'Hani'], passage=HOLIDAY, instruction=READ_CHOOSE),
            mc('On holiday, Hani goes to the:', ['mountains', 'beach'], passage=HOLIDAY, instruction=READ_CHOOSE),
            mc('The train moves on:', ['a track', 'the street'], passage=HOLIDAY, instruction=READ_CHOOSE),
            fill('The train is ___ than the bus.', ['longer', 'fastest', 'more'], passage=HOLIDAY, instruction=READ_FILL),
            fill('The bus has ___ seats than the car.', ['more', 'longer', 'fastest'], passage=HOLIDAY, instruction=READ_FILL),
            fill('The car is ___.', ['fast', 'fastest', 'more'], 'Leen: The car is fast.', passage=HOLIDAY, instruction=READ_FILL),
        ]),
    ],
}

# ---------------- المراجعة ٤ ----------------
BUTTERFLY = ("A butterfly begins its life as an egg. Then the egg hatches and gives a caterpillar. "
             "Next, a caterpillar builds a pupa around itself. After few weeks, a beautiful butterfly comes out.")
u24 = {
    'id': 'u24', 'label': 'المراجعة الرابعة', 'title': 'Revision 4',
    'guide': [
        'مُرَاجَعَةُ الْوَحَدَاتِ مِنَ السَّادِسَةَ عَشْرَةَ إِلَى الْعِشْرِينَ.',
        "some · any · How much is it? · bigger than · the biggest",
    ],
    'sticker': {'title': '[[بطل|بطلة]] المراجعة الرابعة'},
    'lessons': [
        lesson('u24l1', 'Revision 4 (1)', [
            mc('airballoon - plane - taxi - helicopter', ['taxi', 'airballoon', 'plane', 'helicopter'],
               'taxi يَسِيرُ عَلَى الْأَرْضِ، وَالْبَاقِي يَطِيرُ.', instruction=ODD),
            mc('dress - shoes - shirt - paper', ['paper', 'dress', 'shoes', 'shirt'], 'paper لَيْسَ مِنَ الْمَلَابِسِ.', instruction=ODD),
            mc('cake - cherry - watermelon - orange', ['cake', 'cherry', 'watermelon', 'orange'],
               'cake لَيْسَ فَاكِهَةً.', instruction=ODD),
            pc(['windy', 'cloudy', 'sunny', 'rainy'], 0, say="Today it's windy"),
            match([["What's the matter?", 'I have a sore throat.'], ['What would you like for lunch?', "I'd like chicken and rice."],
                   ['Do you have any cheese?', "No, I don't."], ['What is the biggest animal?', 'The elephant.']],
                  instruction=MATCH_QA),
            order(['Hello, may I help you?', 'Hello, yes please.', 'How much is the dark chocolate?', "It's 500 pounds."],
                  joiner=' → ', instruction=ORDER_DIALOGUE),
        ]),
        lesson('u24l2', 'Revision 4 (2)', [
            order(['Which', 'is', 'the', 'highest', 'mountain?'], instruction=ORDER_SENT),
            order(['Buses', 'are', 'bigger', 'than', 'vans.'], instruction=ORDER_SENT),
            order(['What', 'would', 'you', 'like', 'to', 'drink?'], instruction=ORDER_SENT),
            order(['There', "aren't", 'any', 'trains', 'in', 'the', 'station.'], instruction=ORDER_SENT),
            order(['egg', 'caterpillar', 'pupa', 'butterfly'], 'egg → caterpillar → pupa → butterfly',
                  joiner=' → ', passage=BUTTERFLY, instruction=ORDER_CYCLE),
            mc('What comes out of the egg?', ['a caterpillar', 'a butterfly', 'a pupa'],
               'the egg hatches and gives a caterpillar = تَفْقِسُ الْبَيْضَةُ فَتَخْرُجُ يَرَقَةٌ.',
               passage=BUTTERFLY, instruction=READ_CHOOSE),
        ]),
    ],
}

# ---------------- القصة: The Boulder on the Road ----------------
B1 = ("A long time ago, a king put a boulder on a main road in his kingdom. Then he asked his servants to hide and "
      "watch to see if anyone would remove the huge rock.")
B2 = ("Some of the king's men and rich people came by and simply walked around it. Many people loudly blamed the king "
      "for not keeping the roads clear, but no one did anything to get the big stone out of the way.")
B3 = ("A week later, a peasant came along carrying bags full of vegetables. On approaching the boulder, the peasant put "
      "his bags on the ground and tried to move the stone to the side of the road. After trying for a long time, "
      "he finally succeeded.")
B4 = ("As the peasant picked up his bags of vegetables, he saw a purse lying on the road under the rock. In the purse, "
      "he found many gold coins and a note from the king saying that the gold was for the person who removed "
      "the boulder from the roadway.")
u25 = {
    'id': 'u25', 'label': 'قصة', 'title': 'The Boulder on the Road',
    'guide': [
        'boulder صَخْرَةٌ كَبِيرَةٌ · peasant فَلَّاح · kingdom مَمْلَكَة · servants خَدَم · purse مِحْفَظَة · gold coins نُقُودٌ ذَهَبِيَّةٌ',
    ],
    'sticker': {'title': '[[صاحب|صاحبة]] المبادرة'},
    'lessons': [
        lesson('u25l1', 'The Boulder on the Road', [
            mc('Who put the boulder on the road?', ['the king', 'a peasant', 'the servants'], passage=B1, instruction=READ_CHOOSE),
            mc('What did the rich people do?', ['They walked around it.', 'They moved it.', 'They sat on it.'],
               passage=B2, instruction=READ_CHOOSE),
            tf('Many people blamed the king.', True, passage=B2, instruction=READ_TF),
            mc('What was the peasant carrying?', ['bags full of vegetables', 'gold coins', 'a big stone'],
               passage=B3, instruction=READ_CHOOSE),
            tf('The peasant moved the stone quickly.', False, 'After trying for a long time, he finally succeeded.',
               passage=B3, instruction=READ_TF),
            mc('What did the peasant find under the rock?', ['a purse with gold coins', 'a bag of vegetables', 'a new road'],
               passage=B4, instruction=READ_CHOOSE),
            mc('What is the moral lesson of the story?',
               ["Don't only complain. Try to solve the problem.", 'Always walk around a problem.', 'Rich people never help.'],
               'بَدَلَ أَنْ نَلُومَ غَيْرَنَا، نُحَاوِلُ أَنْ نَحُلَّ الْمُشْكِلَةَ بِأَنْفُسِنَا.', instruction=MORAL),
        ]),
    ],
}
SECOND_HALF = [u11, u12, u13, u14, u15, u16, u17, u18, u19, u20, u21, u22, u23, u24, u25]

# الوحدتان ١ و٢ وفق دليل بناء الوحدة: جرد الكتاب، تعليم داخل الدرس، أنواع إنتاجية
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'units12.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'units345.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'units678.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'units11.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'units910.py'), encoding='utf-8').read())

pack = {
    'format': 1,
    'id': 'english-g4',
    'subject': 'english',
    'grade': 4,
    'title': 'الإنكليزية',
    'source': 'كتاب الطالب، اللغة الإنكليزية، الصف الرابع: الوحدات ١–٢٠ والمراجعات ١–٤ وقصة The Boulder on the Road (ص ٩–٨١).',
    'units': [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10] + SECOND_HALF,
}

# دليل كل وحدة: شرح بالعربية لمحتواها (work/guides_g4.py)
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides_g4 import GUIDES
for _u in pack['units']:
    _u['guide'] = GUIDES[_u['id']]

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'packs', 'english-g4.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(pack, f, ensure_ascii=False, indent=1)
n_l = sum(len(u['lessons']) for u in pack['units'])
n_e = sum(len(l['exercises']) for u in pack['units'] for l in u['lessons'])
print('wrote', out, len(pack['units']), 'units,', n_l, 'lessons,', n_e, 'exercises')
