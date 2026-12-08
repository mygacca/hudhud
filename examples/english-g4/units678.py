# الوحدات ٦–٨ (المراجعة الأولى، Where I Live، Hobbies and Interests): الدفعة الثانية من المرحلة الرابعة
# تُنفَّذ داخل english_g4.py بعد units345.py. الأسئلة المنشورة سابقًا تُؤخذ كما هي عبر old678().

OLD678 = {l['id']: l for u in (u6, u7, u8) for l in u['lessons']}

def old678(lid, eid, **extra):
    src = next(e for e in OLD678[lid]['exercises'] if e['id'] == eid)
    ex = json.loads(json.dumps(src, ensure_ascii=False))
    ex.update(extra)
    return ex

# ====================== المراجعة الأولى (ص 24–26) ======================
INV6 = [
    inv('p24.1.s1', 'Hello! I am Bill.'), inv('p24.1.s2', 'I am 11 years old.'),
    inv('p24.1.s3', 'I live in Italy with my family in a big house.'), inv('p24.1.s4', 'I have two brothers, John and Carlos.'),
    inv('p24.1.s5', 'They are tall and thin.'), inv('p24.1.s6', 'I usually get up early to go to my school.'),
    inv('p24.1.s7', 'I like maths but I love geography.'),
    inv('p24.1.1', 'His name is Bill / John.'), inv('p24.1.2', 'He lives in Syria / Italy.'),
    inv('p24.1.3', 'He lives in a big house / flat.'), inv('p24.1.4', 'He has a brother and a sister / two brothers.'),
    inv('p24.2.1', 'There is two beds and a wardrobe in my bedroom.'), inv('p24.2.2', 'I like history but my friend like English.'),
    inv('p24.2.3', "Lily always wake up at 7:00 o'clock in the morning."), inv('p24.2.4', 'Dana are 12 years old.'),
    inv('p24.2.5', 'Sally is brown eyes.'),
    inv('p24.3.1', '(sit Hoyr) History is interesting.'), inv('p24.3.2', '(cAabri) I am good at Arabic.'),
    inv('p24.3.3', '(eemt) Nice to meet you Luna.'), inv('p24.3.4', "(eeys) She's got blue eyes."),
    inv('p24.3.5', "(coockl) I usually have breakfast at 7 o'clock in the morning."),
    inv('p25.4.a', 'I am ten years old.'), inv('p25.4.b', 'There are two floors in my house.'),
    inv('p25.4.c', 'I have breakfast early in the morning.'), inv('p25.4.d', "I've got two brothers."),
    inv('p25.4.e', 'I am good at maths.'),
    inv('p25.5.1', "What does he look like? He's got brown hair with blue eyes."),
    inv('p25.5.2', "Are there sofas in your bedroom? No, there aren't. There are two beds."),
    inv('p25.5.3', "What's your name? I am Lily."), inv('p25.5.4', "What's your favourite subject? I like history."),
    inv('p25.5.5', "What time is it? It's half past six."),
    inv('p26.P.1', 'Project 1: Time is important! Let\'s make a nice clock.',
        excluded='مَشْرُوعٌ يَدَوِيٌّ لِصُنْعِ سَاعَةٍ؛ قِرَاءَةُ السَّاعَةِ نَفْسُهَا مُمَارَسَةٌ فِي الْوَحْدَةِ الثَّالِثَةِ.'),
    inv('p26.P.2', 'Project 2: Let\'s make our identity card (Name, Eye Colour, Hair Colour ...).'),
]

u6_l1 = lesson('u6l1', 'Revision (1)', [
    tell('t1', 'مُرَاجَعَةُ الْوَحَدَاتِ مِنَ الْأُولَى إِلَى الْخَامِسَةِ', 'نَتَذَكَّرُ أَهَمَّ مَا تَعَلَّمْنَاهُ، ثُمَّ نَقْرَأُ عَنْ بِيل.',
         table=[['I am · he is · they are', 'am وَ is وَ are'], ['He has got brown eyes.', 'has got لِمَا لِلشَّخْصِ'],
                ['She wakes up at 7.', 's مَعَ he وَ she'], ['There are two beds.', 'There is وَ There are'],
                ['I am good at maths.', 'good at']]),
    old678('u6l1', 'e1', guided=True, hint='[[ابْحَثْ|ابْحَثِي]] عَنْ I live in فِي النَّصِّ.', covers=['p24.1.2', 'p24.1.s3']),
    mc('His name is:', ['Bill', 'John', 'Carlos'], 'Hello! I am Bill. أَمَّا John وَ Carlos فَأَخَوَاهُ.', id='n1', passage=BILL,
       instruction=READ_CHOOSE, bridge='مَنْ يَقُولُ I am فِي أَوَّلِ النَّصِّ؟', covers=['p24.1.1', 'p24.1.s1']),
    old678('u6l1', 'e2', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ big فِي النَّصِّ.', covers=['p24.1.3', 'p24.1.s3']),
    old678('u6l1', 'e3', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ brothers فِي النَّصِّ.', covers=['p24.1.4', 'p24.1.s4']),
    mc('How old is Bill?', ['11', '12', '10'], 'I am 11 years old.', id='n2', passage=BILL, instruction=READ_CHOOSE,
       bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ years old.', covers=['p24.1.s2']),
    tf("Bill's brothers are tall and thin.", True, 'They are tall and thin.', id='n3', passage=BILL, instruction=READ_TF,
       bridge='They فِي النَّصِّ تَعُودُ عَلَى أَخَوَيْهِ.', covers=['p24.1.s5']),
    tf('Bill usually gets up late.', False, 'I usually get up early = أَسْتَيْقِظُ عَادَةً بَاكِرًا.', id='n4', passage=BILL,
       instruction=READ_TF, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ get up فِي النَّصِّ.', covers=['p24.1.s6']),
    mc('Which subject does Bill love?', ['geography', 'maths', 'history'], 'I like maths but I love geography.', id='n5', passage=BILL,
       instruction=READ_CHOOSE, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ love فِي آخِرِ النَّصِّ.', covers=['p24.1.s7']),
    old678('u6l1', 'e4', instruction=MATCH_QA, covers=['p25.5.1', 'p25.5.2', 'p25.5.3', 'p25.5.4', 'p25.5.5']),
    old678('u6l1', 'e5', bridge='الْكَلِمَةُ مَادَّةٌ دِرَاسِيَّةٌ، أَوَّلُ حَرْفٍ فِيهَا كَبِيرٌ.', covers=['p24.3.1']),
    old678('u6l1', 'e6', bridge='الْكَلِمَةُ اسْمُ لُغَةٍ، أَوَّلُ حَرْفٍ فِيهَا كَبِيرٌ.', covers=['p24.3.2']),
])
with_src(u6_l1, 'ص 24، تمرين 1', {'e4': 'ص 25، تمرين 5', 'e5': 'ص 24، تمرين 3', 'e6': 'ص 24، تمرين 3'})

u6_l2 = lesson('u6l2', 'Revision (2)', [
    tell('t1', 'نُصَحِّحُ الْخَطَأَ',
         'فِي كُلِّ جُمْلَةٍ كَلِمَةٌ خَاطِئَةٌ. [[ابْحَثْ|ابْحَثِي]] عَنِ الْفَاعِلِ أَوَّلًا: مُفْرَدٌ أَمْ جَمْعٌ؟ ثُمَّ [[انْظُرْ|انْظُرِي]] إِلَى الْفِعْلِ.'),
    show('s1', 'نُصَحِّحُ جُمْلَةً خُطْوَةً خُطْوَةً', [
        ['My sister are ten.', 'نَبْحَثُ عَنِ الْفَاعِلِ: my sister.'],
        ['my sister = she', 'أُخْتِي وَاحِدَةٌ، فَهِيَ she.'],
        ['she → is', 'وَمَعَ she نَسْتَعْمِلُ is، لَا are.'],
        ['My sister **is** ten.', 'هَذِهِ هِيَ الْجُمْلَةُ الصَّحِيحَةُ.']],
        warn=warn('My sister is ten.', 'My sister are ten.')),
    old678('u6l2', 'e1', guided=True, hint='two beds جَمْعٌ.', bridge='two beds جَمْعٌ.', covers=['p24.2.1']),
    old678('u6l2', 'e2', bridge='my friend شَخْصٌ وَاحِدٌ: he أَوْ she.', covers=['p24.2.2']),
    old678('u6l2', 'e3', bridge='Lily = she.', covers=['p24.2.3']),
    old678('u6l2', 'e4', bridge='Dana = she.', covers=['p24.2.4']),
    old678('u6l2', 'e5', bridge='الْعُيُونُ شَيْءٌ لَهَا، لَا صِفَةٌ لِجِسْمِهَا.', covers=['p24.2.5']),
    old678('u6l2', 'e6', bridge='الْكَلِمَةُ جُزْءٌ مِنَ الْوَجْهِ نَرَى بِهِ.', covers=['p24.3.4']),
    order(['m', 'e', 'e', 't'], 'Nice to meet you, Luna.', id='n1', joiner='', prompt='Nice to ___ you, Luna.',
          instruction=ORDER_LETTERS, bridge='[[تَذَكَّرْ|تَذَكَّرِي]] عِبَارَةَ التَّعَارُفِ: Nice to … you.',
          covers=['p24.3.3']),
    order(["o'", 'c', 'l', 'o', 'c', 'k'], "I usually have breakfast at 7 o'clock.", id='n2', joiner='',
          prompt='I usually have breakfast at 7 ___ in the morning.', instruction=ORDER_LETTERS,
          bridge="الْكَلِمَةُ الَّتِي تَأْتِي بَعْدَ الرَّقْمِ حِينَ تَكُونُ السَّاعَةُ تَمَامًا.", covers=['p24.3.5']),
])
with_src(u6_l2, 'ص 24، تمرين 2', {'e6': 'ص 24، تمرين 3', 'n1': 'ص 24، تمرين 3', 'n2': 'ص 24، تمرين 3'})

u6_l3 = lesson('u6l3', 'Revision (3)', [
    tell('t1', 'نَبْنِي جُمَلًا وَبِطَاقَةَ هُوِيَّتِي',
         'فِي الْمُرَاجَعَةِ نَبْنِي جُمَلًا تَعَلَّمْنَاهَا، ثُمَّ نَصْنَعُ بِطَاقَةَ هُوِيَّةٍ بِجُمَلٍ عَنْ أَنْفُسِنَا.',
         warn=warn("I'm ten years old.", 'I have ten years old.')),
    wbank(['I', 'am', 'ten', 'years', 'old.'], ['have'], "لِلْعُمُرِ نَقُولُ I am … years old.", id='n3',
          bridge='لِلْعُمُرِ لَا نَسْتَعْمِلُ have.', covers=['p25.4.a']),
    wbank(['There', 'are', 'two', 'floors', 'in', 'my', 'house.'], ['is'], 'two floors جَمْعٌ، فَنَقُولُ There are.', id='n4',
          bridge='two floors جَمْعٌ.', covers=['p25.4.b']),
    wbank(['I', 'have', 'breakfast', 'early', 'in', 'the', 'morning.'], ['has'], 'مَعَ I نَقُولُ have.', id='n5',
          bridge='مَعَ I لَا نَقُولُ has.', covers=['p25.4.c']),
    wbank(["I've", 'got', 'two', 'brothers.'], ['has'], "I've got = I have got.", id='n6',
          bridge="I've = I have، فَلَا نَحْتَاجُ has.", covers=['p25.4.d']),
    wbank(['I', 'am', 'good', 'at', 'maths.'], ['in'], 'نَقُولُ good at.', id='n7', bridge='بَعْدَ good نَقُولُ at.', covers=['p25.4.e']),
    wbank(['My', 'name', 'is', '{name}.'], ['am'], 'my name = اسْمِي، وَهُوَ مُفْرَدٌ ← is.', id='n8', personal=True, given=2,
          bridge='my name مُفْرَدٌ: is.', covers=['p26.P.2']),
    wbank(["I've", 'got', ['brown eyes.', 'blue eyes.', 'green eyes.']], ['is'], "لِلْعُيُونِ نَقُولُ I've got.", id='n9',
          personal=True, given=1, bridge="الْعُيُونُ شَيْءٌ لَنَا: I've got.", covers=['p26.P.2']),
    wbank(["I've", 'got', ['black hair.', 'brown hair.', 'blond hair.']], ['is'], "لِلشَّعْرِ نَقُولُ I've got.", id='n10',
          personal=True, given=1, bridge="الشَّعْرُ شَيْءٌ لَنَا: I've got.", covers=['p26.P.2']),
])
with_src(u6_l3, 'ص 25، تمرين 4', {'n8': 'ص 26، المشروع 2', 'n9': 'ص 26، المشروع 2', 'n10': 'ص 26، المشروع 2'})

u6 = dict(u6, inventory=INV6, lessons=[u6_l1, u6_l2, u6_l3])

# ====================== الوحدة السادسة: Where I Live (ص 27–29) ======================
INV7 = [
    inv('p27.1', 'Listen and number (places).'), inv('p27.2.1', 'village'), inv('p27.2.2', 'sea'), inv('p27.2.3', 'country'),
    inv('p27.2.4', 'city'), inv('p27.3.1', 'Where do you live? I live in the country.'),
    inv('p27.3.2', "Do you like your house? Yes, I do / No, I don't."),
    inv('p28.4', 'Where is the house? It is on a farm.'),
    inv('p28.5', 'Before you read, guess: What are the people talking about?',
        excluded='تَوَقُّعٌ قَبْلَ الْقِرَاءَةِ مِنْ صُوَرٍ غَيْرِ مُتَوَفِّرَةٍ، لَا جَوَابَ صَحِيحًا لَهُ.'),
    inv('p28.6.s1', 'Sami: My house is in the country. It is on a hill.'), inv('p28.6.s2', "Louma: My house is in Damascus. It's small."),
    inv('p28.6.s3', 'Samer and Reem: Our house is in a village. It is by the river.'), inv('p28.6.s4', 'Jad: I live on a farm.'),
    inv('p28.6.a.1', 'Sami lives in the: country'), inv('p28.6.a.2', "Louma's house is in: Damascus"),
    inv('p28.6.a.3', 'Samer lives in a house by the: river'), inv('p28.6.a.4', 'Jad lives (on) a farm'),
    inv('p28.6.b.1', "Sami's house is on a (hill)."), inv('p28.6.b.2', 'Louma lives in a small (house).'),
    inv('p28.6.b.3', 'Samer and Reem live in a (village).'), inv('p28.6.b.4', 'Jad lives on a (farm).'),
    inv('p29.L.1', 'In: In Damascus · In the country · In the mountains'), inv('p29.L.2', 'On: On a farm'),
    inv('p29.L.3', 'By: By the sea · By the river'),
    inv('p29.7.b', 'I live (in) Aleppo but my friend lives (by) the sea.'), inv('p29.7.c', 'My father works (on) a farm.'),
    inv('p29.7.d', 'We walk (by) the river.'),
    inv('p29.8.a', 'lives / on / uncle / a / My / farm'), inv('p29.8.b', 'house / in / is / Our / country / the'),
    inv('p29.9.a', 'I live ...'), inv('p29.9.b', 'My house ...'),
    inv('p29.P.1', 'half'), inv('p29.P.2', 'talk'), inv('p29.P.3', 'island'), inv('p29.P.4', 'aisle'),
]

u7_l1 = lesson('u7l1', 'Places to Live', [
    tell('t1', 'أَيْنَ نَسْكُنُ؟', 'نَتَعَلَّمُ أَسْمَاءَ الْأَمَاكِنِ الَّتِي نَسْكُنُ فِيهَا.',
         table=[['city', 'مَدِينَةٌ'], ['village', 'قَرْيَةٌ'], ['country', 'الرِّيفُ'], ['farm', 'مَزْرَعَةٌ'], ['hill', 'تَلَّةٌ'],
                ['mountains', 'جِبَالٌ'], ['sea', 'بَحْرٌ'], ['river', 'نَهْرٌ']],
         covers=['p27.1', 'p27.2.1', 'p27.2.2', 'p27.2.3', 'p27.2.4']),
    old678('u7l1', 'e1', covers=['p27.1', 'p27.2.1', 'p27.2.2', 'p27.2.3', 'p27.2.4']),
    old678('u7l1', 'e2', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى إِلَى بِدَايَةِ الْكَلِمَةِ.', covers=['p27.2.1']),
    tell('t2', 'الْقَاعِدَةُ: in وَ on وَ by', 'نَسْتَعْمِلُ in لِلْمُدُنِ وَالرِّيفِ وَالْجِبَالِ، وَ on لِلْمَزْرَعَةِ وَالتَّلَّةِ، وَ by لِمَا بِجَانِبِ الْمَاءِ.',
         table=[['in Damascus · in the country · in the mountains', 'فِي'], ['on a farm · on a hill', 'عَلَى'],
                ['by the sea · by the river', 'بِجَانِبِ']],
         warn=warn('on a farm', 'in a farm', 'بِالْعَرَبِيَّةِ نَقُولُ «فِي مَزْرَعَةٍ»، أَمَّا بِالْإِنْكِلِيزِيَّةِ فَنَقُولُ on a farm.'),
         covers=['p29.L.1', 'p29.L.2', 'p29.L.3']),
    show('s1', 'نَخْتَارُ الْحَرْفَ خُطْوَةً خُطْوَةً', [
        ['My grandfather lives ___ a hill.', 'نَنْظُرُ إِلَى الْمَكَانِ: a hill.'],
        ['a hill', 'تَلَّةٌ: نَسْكُنُ فَوْقَهَا، مِثْلَ الْمَزْرَعَةِ.'],
        ['on', 'وَمَعَ hill وَ farm نَقُولُ on.'],
        ['My grandfather lives **on** a hill.', 'هَذِهِ هِيَ الْجُمْلَةُ الصَّحِيحَةُ.']],
        warn=warn('on a hill', 'in a hill')),
    old678('u7l1', 'e3', guided=True, hint='Aleppo مَدِينَةٌ.', bridge='Aleppo مَدِينَةٌ.', covers=['p29.7.b']),
    old678('u7l1', 'e4', bridge='farm مِثْلُ hill: نَسْكُنُ عَلَيْهَا.', covers=['p29.7.c']),
    old678('u7l1', 'e5', bridge='نَمْشِي بِجَانِبِ النَّهْرِ، لَا فِيهِ.', covers=['p29.7.d']),
    old678('u7l1', 'e6', bridge='الْبَيْتُ بِجَانِبِ الْبَحْرِ، لَا فِيهِ.', covers=['p29.7.b']),
    sortx(['in', 'on', 'by'], [('Damascus', 'in'), ('the country', 'in'), ('the mountains', 'in'), ('a farm', 'on'),
                               ('a hill', 'on'), ('the sea', 'by'), ('the river', 'by')],
          'in لِلْمُدُنِ وَالرِّيفِ وَالْجِبَالِ، وَ on لِلْمَزْرَعَةِ وَالتَّلَّةِ، وَ by لِلْبَحْرِ وَالنَّهْرِ.', id='n1',
          bridge='مَدِينَةٌ أَوْ رِيفٌ؟ أَمْ شَيْءٌ نَسْكُنُ فَوْقَهُ؟ أَمْ مَاءٌ نَسْكُنُ بِجَانِبِهِ؟', covers=['p29.L.1', 'p29.L.2', 'p29.L.3']),
    old678('u7l1', 'e7', bridge='Where سُؤَالٌ عَنِ الْمَكَانِ.', covers=['p27.3.1']),
    mc('Do you like your house?', ['Yes, I do.', 'Yes, I am.', 'Yes, it is.'], 'السُّؤَالُ بِـ Do، فَالْجَوَابُ: Yes, I do. / No, I don\'t.',
       id='n2', instruction=REPLY, bridge='السُّؤَالُ يَبْدَأُ بِـ Do، فَنُجِيبُ بِـ do.', covers=['p27.3.2']),
    tell('t3', 'حُرُوفٌ لَا تُلْفَظُ', 'فِي هَذِهِ الْكَلِمَاتِ حَرْفٌ يُكْتَبُ وَلَا يُلْفَظُ.',
         table=[['half', 'لَا نَلْفِظُ l: هَاف'], ['talk', 'لَا نَلْفِظُ l: تُوك'], ['island', 'لَا نَلْفِظُ s: آيْلَنْد'], ['aisle', 'لَا نَلْفِظُ s: آيْل']],
         covers=['p29.P.1', 'p29.P.2', 'p29.P.3', 'p29.P.4']),
    old678('u7l1', 'e8', covers=['p29.P.1']),
    mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ island؟', ['s', 'l', 'd'], 'نَلْفِظُهَا آيْلَنْد، بِلَا صَوْتِ s.', id='n3',
       bridge='[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْكَلِمَةِ فِي بِطَاقَةِ الْقَاعِدَةِ.', covers=['p29.P.3']),
    mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ talk؟', ['l', 't', 'k'], 'نَلْفِظُهَا تُوك، بِلَا صَوْتِ l.', id='n4',
       bridge='[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْكَلِمَةِ فِي بِطَاقَةِ الْقَاعِدَةِ.', covers=['p29.P.2']),
])
with_src(u7_l1, 'ص 27، تمرينا 1 و2', {'t2': "ص 29، LET'S LEARN", 'e3': 'ص 29، تمرين 7', 'e4': 'ص 29، تمرين 7', 'e5': 'ص 29، تمرين 7',
                                      'e6': 'ص 29، تمرين 7', 'n1': "ص 29، LET'S LEARN", 'e7': 'ص 27، تمرين 3', 'n2': 'ص 27، تمرين 3',
                                      't3': 'ص 29، Pronunciation', 'e8': 'ص 29، Pronunciation', 'n3': 'ص 29، Pronunciation',
                                      'n4': 'ص 29، Pronunciation'})

u7_l2 = lesson('u7l2', 'Where Do They Live?', [
    tell('t1', 'أَيْنَ يَسْكُنُونَ؟',
         'أَرْبَعَةُ أَطْفَالٍ يَصِفُونَ بُيُوتَهُمْ. [[ابْحَثْ|ابْحَثِي]] عَنِ اسْمِ الشَّخْصِ فِي النَّصِّ، ثُمَّ [[اقْرَأْ|اقْرَئِي]] مَا بَعْدَهُ.'),
    old678('u7l2', 'e1', guided=True, hint='[[ابْحَثْ|ابْحَثِي]] عَنْ Sami فِي النَّصِّ.', covers=['p28.6.a.1', 'p28.6.s1']),
    old678('u7l2', 'e2', bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ Louma.', covers=['p28.6.a.2', 'p28.6.s2']),
    old678('u7l2', 'e3', bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ Samer and Reem.', covers=['p28.6.a.3', 'p28.6.s3']),
    old678('u7l2', 'e4', bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ Jad.', covers=['p28.6.a.4', 'p28.6.s4']),
    old678('u7l2', 'e5', bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ Sami: It is on a …', covers=['p28.6.b.1']),
    fill('Louma lives in a small ___.', ['house', 'farm', 'village'], "My house is in Damascus. It's small.", id='n5', passage=PLACES,
         instruction=READ_FILL, bridge="[[اقْرَأِ|اقْرَئِي]] سَطْرَ Louma: مَا الَّذِي هُوَ small؟", covers=['p28.6.b.2']),
    old678('u7l2', 'e6', bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ Samer and Reem.', covers=['p28.6.b.3']),
    fill('Jad lives on a ___.', ['farm', 'hill', 'village'], 'I live on a farm.', id='n6', passage=PLACES, instruction=READ_FILL,
         bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ Jad.', covers=['p28.6.b.4']),
    mc("Where is Jad's house?", ["It's on a farm.", "It's by the river.", "It's in Damascus."], 'Jad: I live on a farm.', id='n7',
       passage=PLACES, instruction=READ_CHOOSE, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ Jad.', covers=['p28.4']),
    old678('u7l2', 'e7', bridge='تَبْدَأُ الْجُمْلَةُ بِـ My uncle.', covers=['p29.8.a']),
    old678('u7l2', 'e8', bridge='تَبْدَأُ الْجُمْلَةُ بِـ Our house.', covers=['p29.8.b']),
])
with_src(u7_l2, 'ص 28، تمرين 6', {'n7': 'ص 28، تمرين 4', 'e7': 'ص 29، تمرين 8', 'e8': 'ص 29، تمرين 8'})

u7_l3 = lesson('u7l3', 'My Home', [
    tell('t1', 'أَكْتُبُ عَنْ بَيْتِي', 'نُكْمِلُ جُمْلَتَيْنِ عَنِ الْمَكَانِ الَّذِي نَسْكُنُ فِيهِ.',
         examples=[['I live **in** the city.', 'أَسْكُنُ فِي الْمَدِينَةِ.'], ['My house is **by** the river.', 'بَيْتِي بِجَانِبِ النَّهْرِ.']]),
    wbank(['I', 'live', ['in the city.', 'in a village.', 'in the country.', 'by the sea.', 'on a farm.']], ['lives'],
          'مَعَ I نَقُولُ live بِلَا s.', id='n8', personal=True, given=1, bridge='مَعَ I لَا نُضِيفُ s.', covers=['p29.9.a']),
    wbank(['My', 'house', 'is', ['big.', 'small.', 'in Damascus.', 'by the river.']], ['are'], 'house مُفْرَدٌ ← is.', id='n9',
          personal=True, given=2, bridge='house مُفْرَدٌ.', covers=['p29.9.b']),
    wbank(['We', 'live', 'in', 'the', 'mountains.'], ['on'], 'مَعَ الْجِبَالِ نَقُولُ in.', id='n10',
          bridge='الْجِبَالُ مِثْلُ الْمَدِينَةِ وَالرِّيفِ.', covers=['p29.L.1']),
    wbank(['Our', 'house', 'is', 'by', 'the', 'sea.'], ['on'], 'بِجَانِبِ الْبَحْرِ = by the sea.', id='n11',
          bridge='الْبَيْتُ بِجَانِبِ الْبَحْرِ.', covers=['p29.L.3']),
])
with_src(u7_l3, 'ص 29، تمرين 9', {'n10': "ص 29، LET'S LEARN", 'n11': "ص 29، LET'S LEARN"})

u7 = dict(u7, inventory=INV7, lessons=[u7_l1, u7_l2, u7_l3])

# ====================== الوحدة السابعة: Hobbies and Interests (ص 30–32) ======================
INV8 = [
    inv('p30.1.a', 'She loves dancing.'), inv('p30.1.b', 'She practises the piano every day.'),
    inv('p30.1.c', 'He plays football with his brothers.'), inv('p30.1.d', 'She loves playing chess.'),
    inv('p30.1.e', 'She likes farming.'), inv('p30.1.f', 'She is not good at painting.'),
    inv('p30.2', 'Listen to music · play the piano · watch TV · play football · read books · go swimming'),
    inv('p30.3', 'drawing · playing football · swimming · watching TV · reading · listening to music'),
    inv('p31.4.1', 'What is your favourite hobby? My favourite hobby is swimming.'),
    inv('p31.4.2', 'How often do you swim? I swim once a week.'),
    inv('p31.4.3', 'Do you do something else? Yes, I sometimes play football.'),
    inv('p31.5.a', 'Do you enjoy running?'), inv('p31.5.b', 'Do you like reading?'),
    inv('p31.6.s1', 'Maher loves running.'), inv('p31.6.s2', 'He usually runs in the morning.'),
    inv('p31.6.s3', 'He runs about 2 kilometers every day.'), inv('p31.6.s4', 'Running makes him strong and fit.'),
    inv('p31.6.s5', 'Sally likes reading.'), inv('p31.6.s6', 'She always reads in the evening.'),
    inv('p31.6.s7', 'She reads in her free time.'), inv('p31.6.s8', 'She often reads adventure books.'),
    inv('p31.6.a.1', 'Maher loves: running'), inv('p31.6.a.2', 'He usually runs in the: morning'),
    inv('p31.6.a.3', 'Sally reads in: her free time'), inv('p31.6.a.4', 'Sally likes reading (adventure) books'),
    inv('p31.6.b.1', 'Running makes him → strong and fit.'), inv('p31.6.b.2', 'Sally always reads → in the evening.'),
    inv('p31.6.b.3', 'Maher runs → 2 kilometres every day.'),
    inv('p32.L.1', 'He always goes swimming in summer.'), inv('p32.L.2', 'She usually listens to music in the morning.'),
    inv('p32.L.3', 'We often run every day.'), inv('p32.L.4', 'They sometimes watch TV in the evening.'),
    inv('p32.L.5', 'I never play the piano at night.'),
    inv('p32.7.1', 'often / tennis / I / time / play / free / in / my / .'), inv('p32.7.2', 'evening / usually / Rana / the / paints / in .'),
    inv('p32.7.3', 'swimming / at / We / sometimes / weekend / go / the .'),
    inv('p32.8.0', 'My sister usually reads short stories.'), inv('p32.8.1', 'I often ...'), inv('p32.8.2', 'He ...'),
    inv('p32.8.3', 'They ...'),
    inv('p32.P.1', 'rhino'), inv('p32.P.2', 'rhombus'), inv('p32.P.3', 'castle'), inv('p32.P.4', 'whistle'),
]

u8_l1 = lesson('u8l1', 'My Hobbies', [
    tell('t1', 'الْهِوَايَاتُ', 'نَتَعَلَّمُ أَسْمَاءَ الْهِوَايَاتِ وَمَا نَفْعَلُهُ فِي وَقْتِ الْفَرَاغِ.',
         table=[['listen to music', 'الِاسْتِمَاعُ إِلَى الْمُوسِيقَا'], ['play the piano', 'الْعَزْفُ عَلَى الْبِيَانُو'], ['watch TV', 'مُشَاهَدَةُ التِّلْفَازِ'],
                ['play football', 'لَعِبُ كُرَةِ الْقَدَمِ'], ['read books', 'قِرَاءَةُ الْكُتُبِ'], ['go swimming', 'السِّبَاحَةُ'],
                ['drawing', 'الرَّسْمُ'], ['dancing', 'الرَّقْصُ'], ['chess', 'الشِّطْرَنْجُ']],
         covers=['p30.2', 'p30.3']),
    old678('u8l1', 'e1', covers=['p30.2', 'p30.3']),
    old678('u8l1', 'e2', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى إِلَى الْكَلِمَةِ الْأَخِيرَةِ.', covers=['p30.2']),
    match([['رَقْصٌ', 'dancing'], ['شِطْرَنْجٌ', 'chess'], ['زِرَاعَةٌ', 'farming'], ['تَلْوِينٌ', 'painting'], ['جَرْيٌ', 'running'],
           ['رَسْمٌ', 'drawing']], id='n1', covers=['p30.1.a', 'p30.1.d', 'p30.1.e', 'p30.1.f', 'p30.3']),
    listen('She practises the piano every day.', ['the piano', 'football', 'chess'], 'She practises the piano = تَتَمَرَّنُ عَلَى الْبِيَانُو.',
           id='n2', question='What does she practise?', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْكَلِمَةِ الَّتِي بَعْدَ practises.',
           covers=['p30.1.b']),
    listen('He plays football with his brothers.', ['football', 'chess', 'the piano'], 'He plays football = يَلْعَبُ كُرَةَ الْقَدَمِ.',
           id='n3', question='What does he play?', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْكَلِمَةِ الَّتِي بَعْدَ plays.',
           covers=['p30.1.c']),
    old678('u8l1', 'e3', bridge='السُّؤَالُ عَنِ الْهِوَايَةِ الْمُفَضَّلَةِ.', covers=['p31.4.1']),
    old678('u8l1', 'e4', bridge='How often سُؤَالٌ عَنْ عَدَدِ الْمَرَّاتِ.', covers=['p31.4.2']),
    seq([('A', 'What is your favourite hobby?'), ('B', 'My favourite hobby is swimming.'), ('A', 'How often do you swim?'),
         ('B', 'I swim once a week.'), ('A', 'Do you do something else?'), ('B', 'Yes, I sometimes play football.')],
        given=1, id='n4', explain='كُلُّ سُؤَالٍ يَلِيهِ جَوَابُهُ: الْهِوَايَةُ، ثُمَّ كَمْ مَرَّةً، ثُمَّ هِوَايَةٌ أُخْرَى.',
        bridge='بَعْدَ كُلِّ سُؤَالٍ مِنْ A يَأْتِي جَوَابُهُ مِنْ B.', covers=['p31.4.1', 'p31.4.2', 'p31.4.3']),
    tell('t3', 'كَمْ مَرَّةً؟', 'هَذِهِ الْكَلِمَاتُ تُخْبِرُ كَمْ مَرَّةً نَفْعَلُ الشَّيْءَ، وَنَضَعُهَا قَبْلَ الْفِعْلِ.',
         table=[['always', 'دَائِمًا'], ['usually', 'عَادَةً'], ['often', 'غَالِبًا'], ['sometimes', 'أَحْيَانًا'], ['never', 'أَبَدًا']],
         examples=[['She **usually** listens to music in the morning.', 'تَسْتَمِعُ عَادَةً إِلَى الْمُوسِيقَا صَبَاحًا.'],
                   ['They **sometimes** watch TV in the evening.', 'يُشَاهِدُونَ التِّلْفَازَ أَحْيَانًا مَسَاءً.']],
         warn=warn('She usually listens to music.', 'She usually listen to music.', 'مَعَ she تَبْقَى s فِي الْفِعْلِ.'),
         covers=['p32.L.2', 'p32.L.4']),
    show('s1', 'أَيْنَ نَضَعُ always؟', [
        ['He goes swimming.', 'جُمْلَةٌ عَنْ عَادَةٍ.'],
        ['He **always** goes swimming.', 'نَضَعُ كَلِمَةَ التَّكْرَارِ قَبْلَ الْفِعْلِ.'],
        ['He always goes swimming **in summer**.', 'وَالْوَقْتُ فِي آخِرِ الْجُمْلَةِ.']],
        warn=warn('He always goes swimming.', 'He goes always swimming.'), covers=['p32.L.1']),
    old678('u8l1', 'e5', guided=True, hint='مِنْ «دَائِمًا» إِلَى «أَبَدًا».', covers=['p32.L.1', 'p32.L.2', 'p32.L.3', 'p32.L.4', 'p32.L.5']),
    old678('u8l1', 'e6', bridge='she ← نُضِيفُ s.', covers=['p32.L.2']),
    tell('t2', 'حُرُوفٌ لَا تُلْفَظُ', 'فِي هَذِهِ الْكَلِمَاتِ حَرْفٌ يُكْتَبُ وَلَا يُلْفَظُ.',
         table=[['rhino', 'لَا نَلْفِظُ h: رَايْنُو'], ['rhombus', 'لَا نَلْفِظُ h: رُومْبَس'], ['castle', 'لَا نَلْفِظُ t: كَاسِل'],
                ['whistle', 'لَا نَلْفِظُ t: وِيسِل']],
         covers=['p32.P.1', 'p32.P.2', 'p32.P.3', 'p32.P.4']),
    old678('u8l1', 'e7', covers=['p32.P.3']),
    mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ rhino؟', ['h', 'r', 'n'], 'نَلْفِظُهَا رَايْنُو، بِلَا صَوْتِ h.', id='n5',
       bridge='[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْكَلِمَةِ فِي بِطَاقَةِ الْقَاعِدَةِ.', covers=['p32.P.1']),
])
with_src(u8_l1, 'ص 30، تمرينا 1 و2', {'e3': 'ص 31، تمرين 4', 'e4': 'ص 31، تمرين 4', 'n4': 'ص 31، تمرين 4',
                                      't3': "ص 32، LET'S LEARN", 's1': "ص 32، LET'S LEARN", 'e5': "ص 32، LET'S LEARN",
                                      'e6': "ص 32، LET'S LEARN", 't2': 'ص 32، Pronunciation', 'e7': 'ص 32، Pronunciation',
                                      'n5': 'ص 32، Pronunciation'})

u8_l2 = lesson('u8l2', 'Maher and Sally', [
    tell('t1', 'مَاهِرٌ وَسَالِي', 'نَقْرَأُ عَنْ هِوَايَتَيْ مَاهِرٍ وَسَالِي. [[ابْحَثْ|ابْحَثِي]] عَنِ الِاسْمِ أَوَّلًا، ثُمَّ [[اقْرَأْ|اقْرَئِي]] مَا بَعْدَهُ.',
         table=[['strong and fit', 'قَوِيٌّ وَنَشِيطٌ'], ['free time', 'وَقْتُ الْفَرَاغِ'], ['adventure books', 'كُتُبُ الْمُغَامَرَاتِ']]),
    old678('u8l2', 'e1', guided=True, hint='[[اقْرَأِ|اقْرَئِي]] أَوَّلَ جُمْلَةٍ عَنْ Maher.', covers=['p31.6.a.1', 'p31.6.s1']),
    old678('u8l2', 'e2', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ usually runs.', covers=['p31.6.a.2', 'p31.6.s2']),
    old678('u8l2', 'e3', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ She reads in.', covers=['p31.6.a.3', 'p31.6.s7']),
    old678('u8l2', 'e4', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ books فِي آخِرِ النَّصِّ.', covers=['p31.6.a.4', 'p31.6.s5', 'p31.6.s8']),
    old678('u8l2', 'e5', covers=['p31.6.b.1', 'p31.6.b.2', 'p31.6.b.3', 'p31.6.s3', 'p31.6.s4', 'p31.6.s6']),
    old678('u8l2', 'e6', bridge='تَبْدَأُ بِـ I، ثُمَّ كَلِمَةُ التَّكْرَارِ، ثُمَّ الْفِعْلُ.', covers=['p32.7.1']),
    old678('u8l2', 'e7', bridge='تَبْدَأُ بِـ Rana، ثُمَّ كَلِمَةُ التَّكْرَارِ، ثُمَّ الْفِعْلُ.', covers=['p32.7.2']),
    old678('u8l2', 'e8', bridge='تَبْدَأُ بِـ We، ثُمَّ كَلِمَةُ التَّكْرَارِ، ثُمَّ الْفِعْلُ.', covers=['p32.7.3']),
])
with_src(u8_l2, 'ص 31، تمرين 6', {'e6': 'ص 32، تمرين 7', 'e7': 'ص 32، تمرين 7', 'e8': 'ص 32، تمرين 7'})

u8_l3 = lesson('u8l3', 'How Often?', [
    tell('t1', 'أَكْتُبُ عَنِ الْهِوَايَاتِ',
         'نَضَعُ كَلِمَةَ التَّكْرَارِ قَبْلَ الْفِعْلِ، وَمَعَ he وَ she نُضِيفُ s إِلَى الْفِعْلِ.',
         examples=[['My sister **usually reads** short stories.', 'تَقْرَأُ أُخْتِي عَادَةً قِصَصًا قَصِيرَةً.']], covers=['p32.8.0']),
    wbank(['He', 'always', 'goes', 'swimming', 'in', 'summer.'], ['go'], 'مَعَ he نَقُولُ goes.', id='n6',
          guided=True, hint='he ← goes.', bridge='he ← نُضِيفُ es إِلَى go.', covers=['p32.L.1']),
    wbank(['We', 'often', 'run', 'every', 'day.'], ['runs'], 'مَعَ we لَا نُضِيفُ s.', id='n7', bridge='we جَمْعٌ.', covers=['p32.L.3']),
    fill('They sometimes ___ TV in the evening.', ['watch', 'watches'], 'مَعَ they لَا نُضِيفُ es.', id='n8',
         bridge='they جَمْعٌ.', covers=['p32.L.4']),
    fill('I ___ play the piano at night.', ['never', 'always', 'usually'], 'never = أَبَدًا.', id='n9',
         passage='لَا أَعْزِفُ عَلَى الْبِيَانُو لَيْلًا أَبَدًا.', instruction=READ_FILL,
         bridge='[[اقْرَأِ|اقْرَئِي]] الْمَعْنَى: أَيُّ كَلِمَةٍ تَعْنِي «أَبَدًا»؟', covers=['p32.L.5']),
    wbank(['I', 'often', ['read books.', 'watch TV.', 'play football.', 'go swimming.']], ['reads'], 'مَعَ I لَا نُضِيفُ s.', id='n10',
          personal=True, given=2, bridge='مَعَ I لَا نُضِيفُ s.', covers=['p32.8.1']),
    wbank(['He', ['usually', 'often', 'sometimes'], 'plays', 'football.'], ['play'], 'مَعَ he نَقُولُ plays.', id='n11',
          personal=True, given=1, bridge='he ← نُضِيفُ s.', covers=['p32.8.2']),
    wbank(['They', ['often', 'sometimes', 'always'], 'watch', 'TV.'], ['watches'], 'مَعَ they نَقُولُ watch.', id='n12',
          personal=True, given=1, bridge='they جَمْعٌ: بِلَا es.', covers=['p32.8.3']),
    wbank(['I', ['like', "don't like"], 'reading.'], None, "I like reading. / I don't like reading.", id='n13',
          personal=True, given=1, bridge='like أَوْ don\'t like، ثُمَّ reading.', covers=['p31.5.b']),
    wbank(['I', ['enjoy', "don't enjoy"], 'running.'], None, "I enjoy running. / I don't enjoy running.", id='n14',
          personal=True, given=1, bridge='enjoy أَوْ don\'t enjoy، ثُمَّ running.', covers=['p31.5.a']),
])
with_src(u8_l3, 'ص 32، تمرين 8', {'n6': "ص 32، LET'S LEARN", 'n7': "ص 32، LET'S LEARN", 'n8': "ص 32، LET'S LEARN",
                                  'n9': "ص 32، LET'S LEARN", 'n13': 'ص 31، تمرين 5', 'n14': 'ص 31، تمرين 5'})

u8 = dict(u8, inventory=INV8, lessons=[u8_l1, u8_l2, u8_l3])
