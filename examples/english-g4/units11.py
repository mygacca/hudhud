# الوحدة العاشرة: My Computer (ص 39–41) وفق «دليل بناء الوحدة التعليمية»
# تُنفَّذ داخل english_g4.py بعد units678.py. الأسئلة المنشورة سابقًا تُؤخذ كما هي عبر old11().

OLD11 = {l['id']: l for l in u11['lessons']}

def old11(lid, eid, **extra):
    src = next(e for e in OLD11[lid]['exercises'] if e['id'] == eid)
    ex = json.loads(json.dumps(src, ensure_ascii=False))
    ex.update(extra)
    return ex

# مشهد جديد بدل صورتي «Look and describe» (ص 40، تمرين 4) و«Complete using these verbs» (ص 41، تمرين 9)،
# وأفعاله هي أفعال الكتاب نفسها: send an email · watch a film · play · read · surf
COMPUTER_ROOM = ("Look at the computer room!\n"
                 "Rami and Hala are sending an email.\n"
                 "Hind is watching a film.\n"
                 "Bader is playing computer games.\n"
                 "Laila is reading a book.\n"
                 "We are surfing the Net.")

INV11 = [
    inv('p39.1', 'Listen and number (computer parts).'),
    inv('p39.2.1', 'screen'), inv('p39.2.2', 'printer'), inv('p39.2.3', 'case'), inv('p39.2.4', 'mouse'), inv('p39.2.5', 'keyboard'),
    inv('p39.3', 'What are they doing? Maha is sending an email.'),
    inv('p40.4.0', 'What are they doing? (send an email - surf the Internet - play games - watch a film)'),
    inv('p40.4.1', 'Rami and Hala ...'), inv('p40.4.2', 'Hind ...'),
    inv('p40.5', 'What are you doing now? studying? learning? talking? listening?'),
    inv('p40.6.s1', 'This weekend, we are staying at home.'), inv('p40.6.s2', "It's very hot."), inv('p40.6.s3', "We can't go out."),
    inv('p40.6.s4', 'My mother is in the kitchen.'), inv('p40.6.s5', 'She is cooking.'), inv('p40.6.s6', 'My father is surfing the Net.'),
    inv('p40.6.s7', 'My little brother is watching a film on the computer,'),
    inv('p40.6.s8', 'and my little sister is playing with her doll.'), inv('p40.6.s9', 'I like staying at home with my family.'),
    inv('p40.6.a.1', 'Read and tick: watching a film'), inv('p40.6.a.2', 'Read and tick: cooking'),
    inv('p40.6.a.3', 'Read and tick: using a computer'), inv('p40.6.a.4', 'Read and tick: playing with a doll'),
    inv('p40.6.b.1', 'My mother is: cooking'), inv('p40.6.b.2', 'My little sister is playing with her: doll'),
    inv('p40.6.b.3', 'We are staying: at home'),
    inv('p41.L.1', "What are you doing? I'm reading a book."), inv('p41.L.2', "Where is she going? She's going to the library."),
    inv('p41.L.3', "Are you surfing the Net? Yes, I am / No, I'm not."), inv('p41.L.4', "Is he sending an email? Yes, he is / No, he isn't."),
    inv('p41.7.1', 'What (is he) doing?'), inv('p41.7.2', 'We are (doing) homework online.'),
    inv('p41.7.3', 'The teacher is (surfing) the Net now.'), inv('p41.7.4', 'I (am not) playing computer games today.'),
    inv('p41.8.1', 'reading / Sami / a / is / book .'), inv('p41.8.2', 'Are / the / surfing / they / Net ?'),
    inv('p41.8.3', 'homework / We / doing / are / our .'),
    inv('p41.9.1', 'Bader ... (play)'), inv('p41.9.2', 'Laila is ... (read)'), inv('p41.9.3', 'We are ... (surf)'),
    inv('p41.P.1', 'Wednesday'), inv('p41.P.2', 'sandwich'), inv('p41.P.3', 'listen'), inv('p41.P.4', 'butcher'),
]

NOW_TABLE = [['I → am + ing', "I'm reading."], ['he / she / it → is + ing', 'She is cooking.'],
             ['we / you / they → are + ing', 'We are staying at home.']]

u11_l1 = lesson('u11l1', 'My Computer', [
    tell('t1', 'الْحَاسُوبُ', 'نَتَعَلَّمُ أَسْمَاءَ أَجْزَاءِ الْحَاسُوبِ وَمَا نَفْعَلُهُ بِهِ.',
         table=[['screen', 'شَاشَةٌ'], ['keyboard', 'لَوْحَةُ الْمَفَاتِيحِ'], ['mouse', 'فَأْرَةٌ'], ['printer', 'طَابِعَةٌ'],
                ['case', 'صُنْدُوقُ الْحَاسُوبِ'], ['send an email', 'يُرْسِلُ بَرِيدًا إِلِكْتُرُونِيًّا'], ['surf the Internet', 'يَتَصَفَّحُ الْإِنْتَرْنِتَ'],
                ['play games', 'يَلْعَبُ أَلْعَابًا'], ['watch a film', 'يُشَاهِدُ فِيلْمًا']],
         covers=['p39.1', 'p39.2.1', 'p39.2.2', 'p39.2.3', 'p39.2.4', 'p39.2.5', 'p40.4.0']),
    old11('u11l1', 'e1', covers=['p39.1', 'p39.2.1', 'p39.2.2', 'p39.2.3', 'p39.2.4', 'p39.2.5']),
    old11('u11l1', 'e2', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى إِلَى بِدَايَةِ الْكَلِمَةِ.', covers=['p39.2.5']),
    old11('u11l1', 'e3', covers=['p40.4.0']),
    tell('t2', 'الْقَاعِدَةُ: مَا يَحْدُثُ الْآنَ',
         'لِنَقُولَ مَا يَحْدُثُ فِي هَذِهِ اللَّحْظَةِ نَسْتَعْمِلُ am أَوْ is أَوْ are، ثُمَّ الْفِعْلَ وَقَدْ أَضَفْنَا إِلَيْهِ ing.',
         table=NOW_TABLE, examples=[["I'm **reading** a book.", 'أَقْرَأُ كِتَابًا الْآنَ.'], ['Maha is **sending** an email.', 'مَهَا تُرْسِلُ بَرِيدًا الْآنَ.']],
         warn=warn('We are doing homework.', 'We doing homework.', 'لَا نَنْسَى am أَوْ is أَوْ are قَبْلَ الْفِعْلِ.'),
         covers=['p41.L.1', 'p41.L.2', 'p41.L.3', 'p41.L.4']),
    show('s1', 'نَبْنِي الْجُمْلَةَ خُطْوَةً خُطْوَةً', [
        ['My sister ___ a book. (read)', 'مَنِ الْفَاعِلُ؟ my sister.'],
        ['my sister = she → is', 'أُخْتِي وَاحِدَةٌ، فَنَسْتَعْمِلُ is.'],
        ['read → reading', 'نُضِيفُ ing إِلَى الْفِعْلِ.'],
        ['My sister **is reading** a book.', 'هَذِهِ هِيَ الْجُمْلَةُ الصَّحِيحَةُ.']],
        warn=warn('My sister is reading a book.', 'My sister reading a book.')),
    old11('u11l1', 'e4', guided=True, hint='is ثُمَّ الْفِعْلُ مَعَ ing.', bridge='بَعْدَ is يَأْتِي الْفِعْلُ مَعَ ing.', covers=['p39.3']),
    old11('u11l1', 'e5', bridge='What are you doing? سُؤَالٌ عَمَّا يَحْدُثُ الْآنَ.', covers=['p41.L.1']),
    old11('u11l1', 'e6', bridge='Are you …? ← Yes, I am.', covers=['p41.L.3']),
    old11('u11l1', 'e7', bridge='Is he …? ← نُجِيبُ عَنْ he.', covers=['p41.L.4']),
    mc('Where is she going?', ["She's going to the library.", 'She goes to the library every day.', 'Yes, she is.'],
       'Where is she going? سُؤَالٌ عَمَّا يَحْدُثُ الْآنَ، فَالْجَوَابُ بِـ is going.', id='n1', instruction=REPLY,
       bridge='Where سُؤَالٌ عَنِ الْمَكَانِ، وَ is going لِمَا يَحْدُثُ الْآنَ.', covers=['p41.L.2']),
    tell('t3', 'حُرُوفٌ لَا تُلْفَظُ', 'فِي هَذِهِ الْكَلِمَاتِ حَرْفٌ يُكْتَبُ وَلَا يُلْفَظُ.',
         table=[['Wednesday', 'لَا نَلْفِظُ d: وِنْزْدَاي'], ['sandwich', 'لَا نَلْفِظُ d: سَانْوِيتْش'], ['listen', 'لَا نَلْفِظُ t: لِسِن'],
                ['butcher', 'لَا نَلْفِظُ t: بُوتْشَر']],
         covers=['p41.P.1', 'p41.P.2', 'p41.P.3', 'p41.P.4']),
    old11('u11l1', 'e8', covers=['p41.P.3']),
    mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ Wednesday؟', ['d', 'n', 's'], 'نَلْفِظُهَا وِنْزْدَاي، بِلَا صَوْتِ d.', id='n2',
       bridge='[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْكَلِمَةِ فِي بِطَاقَةِ الْقَاعِدَةِ.', covers=['p41.P.1']),
    mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي كَلِمَةِ butcher؟', ['t', 'b', 'r'], 'نَلْفِظُهَا بُوتْشَر، بِلَا صَوْتِ t.', id='n3',
       bridge='[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْكَلِمَةِ فِي بِطَاقَةِ الْقَاعِدَةِ.', covers=['p41.P.4']),
])
with_src(u11_l1, 'ص 39، تمرينا 1 و2', {'e3': 'ص 40، تمرين 4', 'e4': 'ص 39، تمرين 3', 't2': "ص 41، LET'S LEARN",
                                       'e5': "ص 41، LET'S LEARN", 'e6': "ص 41، LET'S LEARN", 'e7': "ص 41، LET'S LEARN",
                                       'n1': "ص 41، LET'S LEARN", 't3': 'ص 41، Pronunciation', 'e8': 'ص 41، Pronunciation',
                                       'n2': 'ص 41، Pronunciation', 'n3': 'ص 41، Pronunciation'})

u11_l2 = lesson('u11l2', 'At Home This Weekend', [
    tell('t1', 'عُطْلَةٌ فِي الْبَيْتِ',
         'فِي النَّصِّ يَصِفُ الْكَاتِبُ مَا يَفْعَلُهُ كُلُّ فَرْدٍ مِنْ عَائِلَتِهِ الْآنَ. [[ابْحَثْ|ابْحَثِي]] عَنِ الشَّخْصِ أَوَّلًا، ثُمَّ عَنْ فِعْلِهِ مَعَ ing.',
         table=[['This weekend', 'فِي عُطْلَةِ نِهَايَةِ الْأُسْبُوعِ'], ["We can't go out.", 'لَا نَسْتَطِيعُ الْخُرُوجَ.'], ['doll', 'دُمْيَةٌ']]),
    old11('u11l2', 'e1', guided=True, hint='[[ابْحَثْ|ابْحَثِي]] عَنْ My mother فِي النَّصِّ.',
          covers=['p40.6.b.1', 'p40.6.s4', 'p40.6.s5', 'p40.6.a.2']),
    old11('u11l2', 'e2', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ my little sister.', covers=['p40.6.b.2', 'p40.6.s8', 'p40.6.a.4']),
    old11('u11l2', 'e3', bridge='[[اقْرَأِ|اقْرَئِي]] الْجُمْلَةَ الْأُولَى.', covers=['p40.6.b.3', 'p40.6.s1']),
    old11('u11l2', 'e4', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ watching a film.', covers=['p40.6.a.1', 'p40.6.s7']),
    old11('u11l2', 'e5', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ surfing.', covers=['p40.6.s6']),
    mc('Who is using a computer?', ['the father and the little brother', 'the mother', 'the little sister'],
       'الْأَبُ يَتَصَفَّحُ الْإِنْتَرْنِتَ، وَالْأَخُ الصَّغِيرُ يُشَاهِدُ فِيلْمًا عَلَى الْحَاسُوبِ.', id='n4', passage=WEEKEND,
       instruction=READ_CHOOSE, bridge='شَخْصَانِ يَسْتَعْمِلَانِ الْحَاسُوبَ: [[ابْحَثْ|ابْحَثِي]] عَنْ the Net وَ the computer.',
       covers=['p40.6.a.3']),
    tf("They can't go out because it's very hot.", True, "It's very hot. We can't go out.", id='n5', passage=WEEKEND,
       instruction=READ_TF, bridge='[[اقْرَأِ|اقْرَئِي]] الْجُمْلَتَيْنِ الثَّانِيَةَ وَالثَّالِثَةَ.', covers=['p40.6.s2', 'p40.6.s3']),
    tf('The writer likes staying at home with the family.', True, 'I like staying at home with my family.', id='n6', passage=WEEKEND,
       instruction=READ_TF, bridge='[[اقْرَأِ|اقْرَئِي]] الْجُمْلَةَ الْأَخِيرَةَ.', covers=['p40.6.s9']),
])
with_src(u11_l2, 'ص 40، تمرين 6')

u11_l3 = lesson('u11l3', 'What Are You Doing?', [
    tell('t1', 'السُّؤَالُ عَمَّا يَحْدُثُ الْآنَ',
         'فِي السُّؤَالِ نُقَدِّمُ am أَوْ is أَوْ are عَلَى الْفَاعِلِ، وَفِي الْجَوَابِ الْقَصِيرِ نُكَرِّرُهَا.',
         examples=[['What **is he** doing?', 'مَاذَا يَفْعَلُ الْآنَ؟'], ['**Are you** surfing the Net? Yes, I am.', 'هَلْ [[تَتَصَفَّحُ|تَتَصَفَّحِينَ]] الْإِنْتَرْنِتَ؟ نَعَمْ.'],
                   ["**Is he** sending an email? No, he isn't.", 'هَلْ يُرْسِلُ بَرِيدًا؟ لَا.']],
         warn=warn('What is he doing?', 'What he is doing?')),
    old11('u11l3', 'e1', guided=True, hint='فِي السُّؤَالِ يَأْتِي is قَبْلَ he.', covers=['p41.7.1']),
    old11('u11l3', 'e2', bridge='بَعْدَ are يَأْتِي الْفِعْلُ مَعَ ing.', covers=['p41.7.2']),
    old11('u11l3', 'e3', bridge='is ثُمَّ الْفِعْلُ مَعَ ing، وَ now تَعْنِي الْآنَ.', covers=['p41.7.3']),
    old11('u11l3', 'e4', bridge='الْفَاعِلُ I.', covers=['p41.7.4']),
    old11('u11l3', 'e5', bridge='تَبْدَأُ بِـ Sami، ثُمَّ is.', covers=['p41.8.1']),
    old11('u11l3', 'e6', bridge='السُّؤَالُ يَبْدَأُ بِـ Are.', covers=['p41.8.2']),
    old11('u11l3', 'e7', bridge='تَبْدَأُ بِـ We، ثُمَّ are.', covers=['p41.8.3']),
    wbank(["I'm", ['studying.', 'learning.', 'listening.', 'reading.']], ['am'], "I'm = I am، فَلَا نُضِيفُ am.", id='n7',
          personal=True, given=1, bridge="I'm فِيهَا am.", covers=['p40.5']),
])
with_src(u11_l3, 'ص 41، تمرين 7', {'e5': 'ص 41، تمرين 8', 'e6': 'ص 41، تمرين 8', 'e7': 'ص 41، تمرين 8', 'n7': 'ص 40، تمرين 5'})

u11_l4 = lesson('u11l4', 'In the Computer Room', [
    tell('t1', 'غُرْفَةُ الْحَاسُوبِ',
         'صُوَرُ هَذَيْنِ التَّمْرِينَيْنِ فِي الْكِتَابِ لَيْسَتْ هُنَا، فَكَتَبْنَا مَشْهَدًا بِأَفْعَالِ الْكِتَابِ نَفْسِهَا. [[اقْرَأْهُ|اقْرَئِيهِ]] فِي كُلِّ سُؤَالٍ.',
         examples=[['Hind **is watching** a film.', 'هِنْدٌ تُشَاهِدُ فِيلْمًا.'], ['We **are surfing** the Net.', 'نَتَصَفَّحُ الْإِنْتَرْنِتَ.']]),
    fill('Rami and Hala ___ sending an email.', ['are', 'is', 'am'], 'Rami and Hala = they، فَنَقُولُ are.', id='n8',
         passage=COMPUTER_ROOM, instruction=READ_FILL, guided=True, hint='Rami and Hala شَخْصَانِ.',
         bridge='Rami and Hala شَخْصَانِ.', covers=['p40.4.1']),
    fill('Hind is ___ a film.', ['watching', 'watch', 'watches'], 'بَعْدَ is يَأْتِي الْفِعْلُ مَعَ ing.', id='n9',
         passage=COMPUTER_ROOM, instruction=READ_FILL, bridge='بَعْدَ is يَأْتِي الْفِعْلُ مَعَ ing.', covers=['p40.4.2']),
    wbank(['Bader', 'is', 'playing', 'computer', 'games.'], ['plays'], 'مَا يَحْدُثُ الْآنَ: is playing.', id='n10',
          passage=COMPUTER_ROOM, bridge='is ثُمَّ الْفِعْلُ مَعَ ing.', covers=['p41.9.1']),
    fill('Laila is ___ a book.', ['reading', 'read', 'reads'], 'بَعْدَ is يَأْتِي الْفِعْلُ مَعَ ing.', id='n11',
         passage=COMPUTER_ROOM, instruction=READ_FILL, bridge='بَعْدَ is يَأْتِي الْفِعْلُ مَعَ ing.', covers=['p41.9.2']),
    wbank(['We', 'are', 'surfing', 'the', 'Net.'], ['is'], 'مَعَ we نَقُولُ are.', id='n12', passage=COMPUTER_ROOM,
          bridge='we جَمْعٌ.', covers=['p41.9.3']),
])
with_src(u11_l4, 'ص 40، تمرين 4', {'n10': 'ص 41، تمرين 9', 'n11': 'ص 41، تمرين 9', 'n12': 'ص 41، تمرين 9'})

u11 = dict(u11, inventory=INV11, lessons=[u11_l1, u11_l2, u11_l3, u11_l4])

# SECOND_HALF بُنيت قبل تنفيذ هذا الملف، فنستبدل فيها الوحدة القديمة بالجديدة
SECOND_HALF[[x['id'] for x in SECOND_HALF].index('u11')] = u11
