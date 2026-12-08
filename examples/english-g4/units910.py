# الوحدتان ٨–٩ (Places in My Town، Giving Directions) وفق «دليل بناء الوحدة التعليمية»، من نص الصفحات 33–38 الأصلي
# تُنفَّذ داخل english_g4.py بعد units11.py. الأسئلة المنشورة سابقًا تُؤخذ كما هي عبر old910().

OLD910 = {l['id']: l for u in (u9, u10) for l in u['lessons']}

def old910(lid, eid, **extra):
    src = next(e for e in OLD910[lid]['exercises'] if e['id'] == eid)
    ex = json.loads(json.dumps(src, ensure_ascii=False))
    ex.update(extra)
    return ex

# ====================== الوحدة الثامنة: Places in My Town (ص 33–35) ======================
TOWN_FULL = ("I live in a small town in the south of Britain. I go to a school next to my house. There are many places to go in the town.\n"
             "In the north, there is a museum where you can find old things. Between the museum and the post office there is a cinema "
             "where you can see new films. We usually go to the market in the east to buy food and presents.\n"
             "The town has a beautiful park where people can walk and relax. There is a library behind the park. I usually borrow a book "
             "and sit in the park to read. I like living here because it is very calm and the people are friendly.")
# خريطة الكتاب (ص 35، تمرين 7) غير متوفرة؛ وصفناها بالعربية، ويكتب الطفل حرف المكان الإنجليزي المناسب
TOWN_MAP_AR = ('خَرِيطَةُ مَدِينَتِنَا:\nالْمَطْعَمُ بَيْنَ الْحَدِيقَةِ وَالْمَتْحَفِ.\nالْمَدْرَسَةُ مُقَابِلَ السِّينَمَا.\n'
               'مَخْفَرُ الشُّرْطَةِ بِجَانِبِ الْمَشْفَى.\nالْمَتْحَفُ خَلْفَ الْمَشْفَى.\nالْمَصْرِفُ أَمَامَ مَرْكَزِ الْإِطْفَاءِ.')

INV9 = [
    inv('p33.1.1', 'Bank'), inv('p33.1.2', 'Fire Station'), inv('p33.1.3', 'Hospital'), inv('p33.1.4', 'Supermarket'),
    inv('p33.1.5', 'Library'), inv('p33.1.6', 'Bakery'), inv('p33.1.7', 'Police Station'),
    inv('p33.2', 'Listen, point and repeat: Supermarket · Bakery · Hospital · Police Station · Bank'),
    inv('p33.3', 'Why do you go to school? I go to school to learn new things.'),
    inv('p34.4.1', 'Guess! Where am I?'), inv('p34.4.2', 'Mmm. Why are you there?'), inv('p34.4.3', 'I am here to see old things.'),
    inv('p34.4.4', 'Are you in the museum?'), inv('p34.4.5', 'Yes, I am.'), inv('p34.4.D', 'North - South - East - West'),
    inv('p34.5.a', 'Where do you go in your town?'), inv('p34.5.b', 'Why do you go there?'),
    inv('p34.6.s1', 'I live in a small town in the south of Britain.'), inv('p34.6.s2', 'I go to a school next to my house.'),
    inv('p34.6.s3', 'There are many places to go in the town.'),
    inv('p34.6.s4', 'In the north, there is a museum where you can find old things.'),
    inv('p34.6.s5', 'Between the museum and the post office there is a cinema where you can see new films.'),
    inv('p34.6.s6', 'We usually go to the market in the east to buy food and presents.'),
    inv('p34.6.s7', 'The town has a beautiful park where people can walk and relax.'),
    inv('p34.6.s8', 'There is a library behind the park.'), inv('p34.6.s9', 'I usually borrow a book and sit in the park to read.'),
    inv('p34.6.s10', 'I like living here because it is very calm and the people are friendly.'),
    inv('p34.6.a.1', 'I live in a big city.'), inv('p34.6.a.2', 'The museum is in the north of the town.'),
    inv('p34.6.a.3', 'The park is behind the library.'), inv('p34.6.a.4', 'The people of the town are kind.'),
    inv('p34.6.b.3', 'To buy presents, people go to the: market'),
    inv('p34.6.b.4', 'The cinema is: between the museum and the post office'),
    inv('p35.L.1', 'in front of'), inv('p35.L.2', 'between'), inv('p35.L.3', 'behind'), inv('p35.L.4', 'opposite'), inv('p35.L.5', 'next to'),
    inv('p35.7.a.1', 'The restaurant is (between) the park and the museum.'), inv('p35.7.a.2', 'The school is ... the cinema.'),
    inv('p35.7.a.3', 'The police station is ... the hospital.'), inv('p35.7.a.4', 'The museum is ... the hospital.'),
    inv('p35.7.a.5', 'The bank is ... the fire station.'), inv('p35.7.b', 'Look and complete: The hospital is ...'),
]

PREP_TABLE = [['in front of', 'أَمَامَ'], ['behind', 'خَلْفَ'], ['between … and …', 'بَيْنَ … وَ …'], ['next to', 'بِجَانِبِ'], ['opposite', 'مُقَابِلَ']]

u9_l1 = lesson('u9l1', 'Places', [
    tell('t1', 'أَمَاكِنُ فِي الْمَدِينَةِ', 'نَتَعَلَّمُ أَسْمَاءَ الْأَمَاكِنِ الَّتِي نَذْهَبُ إِلَيْهَا فِي الْمَدِينَةِ.',
         table=[['bank', 'مَصْرِفٌ'], ['hospital', 'مَشْفًى'], ['bakery', 'مَخْبَزٌ'], ['library', 'مَكْتَبَةٌ'], ['supermarket', 'مَتْجَرٌ كَبِيرٌ'],
                ['police station', 'مَخْفَرُ الشُّرْطَةِ'], ['fire station', 'مَرْكَزُ الْإِطْفَاءِ'], ['museum', 'مَتْحَفٌ'], ['cinema', 'سِينَمَا']],
         covers=['p33.1.1', 'p33.1.2', 'p33.1.3', 'p33.1.4', 'p33.1.5', 'p33.1.6', 'p33.1.7', 'p33.2']),
    old910('u9l1', 'e1', covers=['p33.1.1', 'p33.1.2', 'p33.1.3', 'p33.1.5', 'p33.1.6', 'p33.1.7']),
    old910('u9l1', 'e2', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى إِلَى بِدَايَةِ الْكَلِمَةِ.', covers=['p33.2', 'p33.1.6']),
    listen('supermarket', ['supermarket', 'bakery', 'police station'], id='n1',
           bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى: الْكَلِمَةُ طَوِيلَةٌ وَتَبْدَأُ بِـ su.', covers=['p33.1.4', 'p33.2']),
    old910('u9l1', 'e3', guided=True, hint='فِي أَيِّ مَكَانٍ نَرَى أَشْيَاءَ قَدِيمَةً؟', covers=['p34.4.1', 'p34.4.3', 'p34.4.4']),
    seq([('A', 'Guess! Where am I?'), ('B', 'Mmm. Why are you there?'), ('A', 'I am here to see old things.'),
         ('B', 'Are you in the museum?'), ('A', 'Yes, I am.')], given=1, id='n2',
        explain='سُؤَالٌ، ثُمَّ سَبَبٌ يُسَاعِدُ عَلَى التَّخْمِينِ، ثُمَّ التَّخْمِينُ وَجَوَابُهُ.',
        bridge='يَسْأَلُ B عَنِ السَّبَبِ قَبْلَ أَنْ يُخَمِّنَ.',
        covers=['p34.4.1', 'p34.4.2', 'p34.4.3', 'p34.4.4', 'p34.4.5']),
    old910('u9l1', 'e4', bridge='Why سُؤَالٌ عَنِ السَّبَبِ، وَالْجَوَابُ فِيهِ to.', covers=['p33.3']),
    old910('u9l1', 'e5', covers=['p34.4.D']),
    old910('u9l1', 'e6', covers=['p35.L.1', 'p35.L.2', 'p35.L.3', 'p35.L.4', 'p35.L.5']),
])
with_src(u9_l1, 'ص 33، تمرينا 1 و2', {'e3': 'ص 34، تمرين 4', 'n2': 'ص 34، تمرين 4', 'e4': 'ص 33، تمرين 3',
                                      'e5': 'ص 34، تمرين 4', 'e6': "ص 35، LET'S LEARN"})

u9_l2 = lesson('u9l2', 'My Town', [
    tell('t1', 'بَلْدَتِي', 'يَصِفُ الْكَاتِبُ بَلْدَتَهُ: أَيْنَ تَقَعُ، وَمَا فِيهَا مِنْ أَمَاكِنَ، وَلِمَاذَا يُحِبُّهَا.',
         table=[['town', 'بَلْدَةٌ'], ['presents', 'هَدَايَا'], ['borrow a book', 'يَسْتَعِيرُ كِتَابًا'], ['calm', 'هَادِئٌ'],
                ['friendly = kind', 'لَطِيفٌ، وَدُودٌ']]),
    old910('u9l2', 'e1', guided=True, hint='[[ابْحَثْ|ابْحَثِي]] عَنْ small فِي أَوَّلِ جُمْلَةٍ.', covers=['p34.6.a.1', 'p34.6.s1']),
    old910('u9l2', 'e2', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ In the north.', covers=['p34.6.a.2', 'p34.6.s4']),
    old910('u9l2', 'e3', bridge='[[اقْرَأِ|اقْرَئِي]] الْجُمْلَةَ الَّتِي فِيهَا behind: مَا الَّذِي خَلْفَ مَاذَا؟', covers=['p34.6.a.3', 'p34.6.s7', 'p34.6.s8']),
    old910('u9l2', 'e4', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ presents.', covers=['p34.6.b.3', 'p34.6.s6']),
    old910('u9l2', 'e5', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ cinema.', covers=['p34.6.b.4', 'p34.6.s5']),
    old910('u9l2', 'e6', bridge='kind وَ friendly مَعْنَاهُمَا قَرِيبٌ.', covers=['p34.6.a.4', 'p34.6.s10']),
    old910('u9l2', 'e7', bridge='[[اقْرَأِ|اقْرَئِي]] الْجُمْلَةَ الثَّانِيَةَ.', covers=['p34.6.s2']),
    tf('There are only a few places to go in the town.', False, 'There are many places to go in the town.', id='n3',
       passage=TOWN_FULL, instruction=READ_TF, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ places فِي النَّصِّ.', covers=['p34.6.s3']),
    mc('Where does the writer read the book?', ['in the park', 'in the library', 'in the cinema'],
       'I usually borrow a book and sit in the park to read.', id='n4', passage=TOWN_FULL, instruction=READ_CHOOSE,
       bridge='يَسْتَعِيرُ الْكِتَابَ مِنْ مَكَانٍ، وَيَقْرَؤُهُ فِي مَكَانٍ آخَرَ.', covers=['p34.6.s9']),
])
with_src(u9_l2, 'ص 34، تمرين 6')

u9_l3 = lesson('u9l3', 'Where Is It?', [
    tell('t1', 'أَيْنَ يَقَعُ الْمَكَانُ؟', 'هَذِهِ الْكَلِمَاتُ تَصِفُ مَكَانَ الشَّيْءِ. between تَعْنِي «فِي الْوَسَطِ بَيْنَ مَكَانَيْنِ»، وَنَذْكُرُ الْمَكَانَيْنِ وَبَيْنَهُمَا and.',
         table=PREP_TABLE, examples=[['The cinema is **between** the museum and the post office.', 'السِّينَمَا بَيْنَ الْمَتْحَفِ وَمَكْتَبِ الْبَرِيدِ.'],
                                     ['There is a library **behind** the park.', 'تُوجَدُ مَكْتَبَةٌ خَلْفَ الْحَدِيقَةِ.']],
         warn=warn('between the bank and the school', 'between the bank'), covers=['p35.L.1', 'p35.L.2', 'p35.L.3', 'p35.L.4', 'p35.L.5']),
    show('s1', 'نَخْتَارُ الْكَلِمَةَ خُطْوَةً خُطْوَةً', [
        ['The shop is ___ the bank and the school.', 'الْمَتْجَرُ فِي الْوَسَطِ: الْمَصْرِفُ فِي جِهَةٍ، وَالْمَدْرَسَةُ فِي الْجِهَةِ الْأُخْرَى.'],
        ['between … and …', 'فِي الْوَسَطِ بَيْنَ مَكَانَيْنِ = between، وَنَضَعُ بَيْنَ الْمَكَانَيْنِ and.'],
        ['The shop is **between** the bank and the school.', 'هَذِهِ هِيَ الْجُمْلَةُ الصَّحِيحَةُ.']],
        warn=warn('between the bank and the school', 'between the bank', 'مَعَ between نَذْكُرُ الْمَكَانَيْنِ كِلَيْهِمَا.')),
    fill('The restaurant is ___ the park and the museum.', ['between', 'behind', 'opposite'], 'بَيْنَ = between: الْمَطْعَمُ فِي الْوَسَطِ.',
         id='n5', passage=TOWN_MAP_AR, instruction=READ_FILL, guided=True, hint='[[اقْرَأِ|اقْرَئِي]] سَطْرَ الْمَطْعَمِ فِي الْخَرِيطَةِ.',
         bridge='الْمَطْعَمُ فِي الْوَسَطِ بَيْنَ مَكَانَيْنِ.', covers=['p35.7.a.1']),
    fill('The school is ___ the cinema.', ['opposite', 'behind', 'next to'], 'مُقَابِلَ = opposite.', id='n6', passage=TOWN_MAP_AR,
         instruction=READ_FILL, bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ الْمَدْرَسَةِ فِي الْخَرِيطَةِ.', covers=['p35.7.a.2']),
    fill('The police station is ___ the hospital.', ['next to', 'behind', 'opposite'], 'بِجَانِبِ = next to.', id='n7', passage=TOWN_MAP_AR,
         instruction=READ_FILL, bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ مَخْفَرِ الشُّرْطَةِ.', covers=['p35.7.a.3']),
    fill('The museum is ___ the hospital.', ['behind', 'in front of', 'next to'], 'خَلْفَ = behind.', id='n8', passage=TOWN_MAP_AR,
         instruction=READ_FILL, bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ الْمَتْحَفِ.', covers=['p35.7.a.4']),
    fill('The bank is ___ the fire station.', ['in front of', 'behind', 'opposite'], 'أَمَامَ = in front of.', id='n9', passage=TOWN_MAP_AR,
         instruction=READ_FILL, bridge='[[اقْرَأِ|اقْرَئِي]] سَطْرَ الْمَصْرِفِ.', covers=['p35.7.a.5']),
    wbank(['The', 'hospital', 'is', 'next', 'to', 'the', 'police', 'station.'], ['between'], 'مَخْفَرُ الشُّرْطَةِ بِجَانِبِ الْمَشْفَى، فَالْمَشْفَى بِجَانِبِهِ أَيْضًا.',
          id='n10', passage=TOWN_MAP_AR, bridge='بِجَانِبِ = next to.', covers=['p35.7.b']),
    wbank(['I', 'go', 'to', 'the', ['park', 'library', 'market', 'museum'], 'to', ['play.', 'read.', 'buy food.', 'see old things.']], None,
          'I go to the … to … = أَذْهَبُ إِلَى … لِكَيْ ….', id='n11', personal=True, given=4,
          bridge='مِثْلَ: I go to school to learn new things.', covers=['p34.5.a', 'p34.5.b']),
])
with_src(u9_l3, 'ص 35، تمرين 7', {'t1': "ص 35، LET'S LEARN", 'n11': 'ص 34، تمرين 5'})

u9 = dict(u9, inventory=INV9, lessons=[u9_l1, u9_l2, u9_l3])

# ====================== الوحدة التاسعة: Giving Directions (ص 36–38) ======================
SAMA_ALL = SAMA1 + '\n' + SAMA2
ROUTE_AR = 'لِلْوُصُولِ إِلَى السِّينَمَا: [[امْشِ|امْشِي]] إِلَى الْأَمَامِ، ثُمَّ [[انْعَطِفْ|انْعَطِفِي]] يَسَارًا، فَتَجِدُ السِّينَمَا عَلَى الْيَمِينِ.'

INV10 = [
    inv('p36.1.1', 'turn left'), inv('p36.1.2', 'turn right'), inv('p36.1.3', 'Go straight on'), inv('p36.1.4', 'Go past..'),
    inv('p36.2', 'Listen, point and repeat: Go straight on · turn left · turn right · Go past.. · Cross'),
    inv('p36.3', 'Excuse me! How can I get to the hospital? Go straight on. Turn left. It is on the right.'),
    inv('p37.4', "Help your friend find the way: How can I get to... help! I'm lost.",
        excluded='نَشَاطٌ شَفَهِيٌّ عَلَى خَرِيطَةٍ غَيْرِ مُتَوَفِّرَةٍ؛ إِعْطَاءُ الِاتِّجَاهَاتِ مُمَارَسٌ فِي حِوَارَيِ الْوَحْدَةِ وَفِي نَصِّ سَمَا.'),
    inv('p37.5.1', 'Ola: (Excuse me) Where\'s the museum?'), inv('p37.5.S', "Shaza: It's on Main Street. / Sure. Go straight on. Turn right. It is on the left."),
    inv('p37.5.2', 'Ola: (Could) you tell me how to get there,'), inv('p37.5.3', '(please)?'), inv('p37.5.4', 'Ola: (Thank you)'),
    inv('p37.6.s1', 'Next Tuesday I am having a party for my birthday at my house.'), inv('p37.6.s2', 'Would you like to come?'),
    inv('p37.6.s3', 'I am inviting family and friends.'), inv('p37.6.s4', 'Mum is preparing the food.'), inv('p37.6.s5', 'Dad will buy a big cake.'),
    inv('p37.6.s6', 'It will be fun.', present='جُمْلَةٌ وَصْفِيَّةٌ فِي الرِّسَالَةِ، تُعْرَضُ فِي نَصِّ الْأَسْئِلَةِ.'),
    inv('p37.6.s7', 'My house is in the east of the city, next to the post office.'), inv('p37.6.s8', 'When you get to our school, turn right.'),
    inv('p37.6.s9', "Don't turn left."), inv('p37.6.s10', 'Go straight on.'), inv('p37.6.s11', 'Go past the park.'),
    inv('p37.6.s12', 'It is the green house on the left.'), inv('p37.6.s13', 'Hope you can come.'),
    inv('p37.6.a.1', "Sama is having a party because: It's her birthday."), inv('p37.6.a.2', 'Her mum will: prepare the food.'),
    inv('p37.6.a.3', 'Sama lives: in the east of the city.'),
    inv('p37.6.b.1', 'Sama is having the party at their school.'), inv('p37.6.b.2', 'Her friends and family are coming on Tuesday.'),
    inv('p37.6.b.3', 'The house is opposite the park.'),
    inv('p38.L.1', 'Go straight on.'), inv('p38.L.2', 'Cross the street.'), inv('p38.L.3', 'Turn left / right.'), inv('p38.L.4', 'Go past the .....'),
    inv('p38.7.a', '(Go) straight on.'), inv('p38.7.b', '(Turn) left.'), inv('p38.7.c', '(Be) careful when you cross the road.'),
    inv('p38.7.d', '(Go past) the supermarket.'),
    inv('p38.8.1', 'Man: (Excuse me)! How can I get to the hospital,'), inv('p38.8.2', '(please)?'),
    inv('p38.8.3', "Police Officer: Turn left. Go (straight) on. When you get to the park, turn right. It's on the left."),
    inv('p38.8.4', 'Man: (Thank you)'),
    inv('p38.9', 'Look at the picture and write about how to get to the cinema.'),
]

u10_l1 = lesson('u10l1', 'Directions', [
    tell('t1', 'الِاتِّجَاهَاتُ', 'نَتَعَلَّمُ كَيْفَ نَدُلُّ غَيْرَنَا عَلَى الطَّرِيقِ.',
         table=[['Go straight on.', '[[امْشِ|امْشِي]] إِلَى الْأَمَامِ.'], ['Turn left.', '[[انْعَطِفْ|انْعَطِفِي]] يَسَارًا.'],
                ['Turn right.', '[[انْعَطِفْ|انْعَطِفِي]] يَمِينًا.'], ['Go past the park.', '[[تَجَاوَزِ|تَجَاوَزِي]] الْحَدِيقَةَ.'],
                ['Cross the street.', '[[اعْبُرِ|اعْبُرِي]] الشَّارِعَ.'], ['It is on the left.', 'إِنَّهُ عَلَى الْيَسَارِ.']],
         covers=['p36.1.1', 'p36.1.2', 'p36.1.3', 'p36.1.4', 'p36.2']),
    old910('u10l1', 'e1', guided=True, hint='[[انْظُرْ|انْظُرِي]] إِلَى اتِّجَاهِ السَّهْمِ.', covers=['p36.1.1']),
    old910('u10l1', 'e2', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى: straight تَعْنِي إِلَى الْأَمَامِ.', covers=['p36.1.3']),
    old910('u10l1', 'e3', bridge='right تَعْنِي يَمِينًا.', covers=['p36.1.2']),
    old910('u10l1', 'e4', covers=['p36.2', 'p36.1.1', 'p36.1.2', 'p36.1.3']),
    tell('t2', 'الْقَاعِدَةُ: فِعْلُ الْأَمْرِ', "لِنَطْلُبَ مِنْ أَحَدٍ أَنْ يَفْعَلَ شَيْئًا نَبْدَأُ بِالْفِعْلِ نَفْسِهِ، بِلَا فَاعِلٍ وَبِلَا s. وَلِلنَّهْيِ نَضَعُ Don't قَبْلَهُ.",
         examples=[['**Go** straight on.', '[[امْشِ|امْشِي]] إِلَى الْأَمَامِ.'], ['**Cross** the street.', '[[اعْبُرِ|اعْبُرِي]] الشَّارِعَ.'],
                   ["**Don't** turn left.", 'لَا [[تَنْعَطِفْ|تَنْعَطِفِي]] يَسَارًا.']],
         warn=warn('Turn left.', 'Turns left.'), covers=['p38.L.1', 'p38.L.2', 'p38.L.3', 'p38.L.4']),
    show('s1', 'نَبْنِي فِعْلَ الْأَمْرِ خُطْوَةً خُطْوَةً', [
        ['You turn left.', 'جُمْلَةٌ عَادِيَّةٌ فِيهَا الْفَاعِلُ you.'],
        ['Turn left.', 'فِي الْأَمْرِ نَحْذِفُ you، وَنَبْدَأُ بِالْفِعْلِ.'],
        ["**Don't** turn left.", "وَلِلنَّهْيِ نَضَعُ Don't قَبْلَ الْفِعْلِ."]],
        warn=warn("Don't turn left.", "Don't turns left.")),
    old910('u10l1', 'e5', bridge='أَيُّ فِعْلٍ يَأْتِي مَعَ straight on؟', covers=['p38.7.a', 'p38.L.1']),
    old910('u10l1', 'e6', bridge='أَيُّ فِعْلٍ يَأْتِي مَعَ left؟', covers=['p38.7.b', 'p38.L.3']),
    old910('u10l1', 'e7', bridge='أَيُّ فِعْلٍ يَأْتِي مَعَ careful؟', covers=['p38.7.c']),
    old910('u10l1', 'e8', bridge='نَمُرُّ بِجَانِبِ الْمَتْجَرِ وَنُتَابِعُ.', covers=['p38.7.d', 'p38.L.4', 'p36.1.4']),
    fill('___ the street.', ['Cross', 'Turn', 'Be'], 'Cross the street = [[اعْبُرِ|اعْبُرِي]] الشَّارِعَ.', id='n1',
         bridge='أَيُّ فِعْلٍ نَفْعَلُهُ بِالشَّارِعِ مِنْ جِهَةٍ إِلَى أُخْرَى؟', covers=['p38.L.2']),
    mc('Excuse me! How can I get to the hospital?', ['Go straight on. Turn left. It is on the right.', 'It is a big hospital.', 'Yes, I can.'],
       'How can I get to …? سُؤَالٌ عَنِ الطَّرِيقِ، فَالْجَوَابُ اتِّجَاهَاتٌ.', id='n2', instruction=REPLY,
       bridge='السُّؤَالُ عَنِ الطَّرِيقِ: [[ابْحَثْ|ابْحَثِي]] عَنِ الْجَوَابِ الَّذِي فِيهِ اتِّجَاهَاتٌ.', covers=['p36.3']),
])
with_src(u10_l1, 'ص 36، تمرينا 1 و2', {'t2': "ص 38، LET'S LEARN", 'e5': 'ص 38، تمرين 7', 'e6': 'ص 38، تمرين 7', 'e7': 'ص 38، تمرين 7',
                                       'e8': 'ص 38، تمرين 7', 'n1': "ص 38، LET'S LEARN", 'n2': 'ص 36، تمرين 3'})

u10_l2 = lesson('u10l2', 'Excuse Me!', [
    tell('t1', 'نَسْأَلُ بِأَدَبٍ', 'نَبْدَأُ السُّؤَالَ بِـ Excuse me، وَنَطْلُبُ بِـ Could you … please?، وَنَخْتِمُ بِـ Thank you.',
         table=[['Excuse me!', 'عُذْرًا!'], ['Could you tell me how to get there, please?', 'هَلْ يُمْكِنُك أَنْ تَدُلَّنِي عَلَى الطَّرِيقِ، مِنْ فَضْلِك؟'],
                ['Thank you.', 'شُكْرًا لَك.']]),
    old910('u10l2', 'e1', guided=True, hint='نَبْدَأُ بِهَا حِينَ نَسْأَلُ شَخْصًا لَا نَعْرِفُهُ.', covers=['p37.5.1', 'p38.8.1']),
    old910('u10l2', 'e2', bridge='طَلَبٌ مُهَذَّبٌ يَبْدَأُ بِـ … you tell me.', covers=['p37.5.2']),
    old910('u10l2', 'e3', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ party فِي أَوَّلِ الرِّسَالَةِ.', covers=['p37.6.a.1', 'p37.6.s1']),
    old910('u10l2', 'e4', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ Mum فِي الرِّسَالَةِ.', covers=['p37.6.a.2', 'p37.6.s4', 'p37.6.s5']),
    old910('u10l2', 'e5', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ at my house.', covers=['p37.6.b.1', 'p37.6.s1']),
    tf('Her friends and family are coming on Tuesday.', True, 'Next Tuesday … I am inviting family and friends.', id='n3',
       passage=SAMA1, instruction=READ_TF, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ Tuesday وَ inviting.', covers=['p37.6.b.2', 'p37.6.s3']),
    mc('Why is Sama writing to Ola?', ['to invite her to her birthday party', 'to tell her about her exams', 'to ask her for a cake'],
       'Would you like to come? … Hope you can come.', id='n4', passage=SAMA1, instruction=READ_CHOOSE,
       bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ Would you like to come؟', covers=['p37.6.s2', 'p37.6.s13']),
    old910('u10l2', 'e6', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ My house is in.', covers=['p37.6.a.3', 'p37.6.s7']),
    old910('u10l2', 'e7', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ park فِي الرِّسَالَةِ.', covers=['p37.6.b.3', 'p37.6.s11']),
    fill("When you get to our school, turn right. ___ turn left.", ["Don't", 'Do'], "Don't turn left = لَا [[تَنْعَطِفْ|تَنْعَطِفِي]] يَسَارًا.",
         id='n5', passage=SAMA2, instruction=READ_FILL, bridge='انْعَطِفْ يَمِينًا… ثُمَّ نَهْيٌ عَنِ الْيَسَارِ.', covers=['p37.6.s9']),
    order(['When you get to our school, turn right.', 'Go straight on.', 'Go past the park.', 'It is the green house on the left.'],
          'الطَّرِيقُ بِالتَّرْتِيبِ كَمَا فِي رِسَالَةِ سَمَا.', id='n6', joiner=' → ', passage=SAMA2,
          instruction='[[رَتِّبِ|رَتِّبِي]] الطَّرِيقَ إِلَى بَيْتِ سَمَا', bridge='[[اتَّبِعِ|اتَّبِعِي]] الرِّسَالَةَ مِنْ عِنْدِ الْمَدْرَسَةِ.',
          covers=['p37.6.s8', 'p37.6.s10', 'p37.6.s11', 'p37.6.s12']),
    old910('u10l2', 'e8', bridge='تَبْدَأُ بِـ It is the.', covers=['p37.6.s12']),
])
with_src(u10_l2, 'ص 37، تمرين 6', {'e1': 'ص 37، تمرين 5', 'e2': 'ص 37، تمرين 5'})

u10_l3 = lesson('u10l3', 'How Can I Get There?', [
    tell('t1', 'حِوَارٌ عَنِ الطَّرِيقِ', 'نَسْأَلُ بِأَدَبٍ، ثُمَّ نَسْمَعُ الِاتِّجَاهَاتِ، ثُمَّ نَشْكُرُ.',
         examples=[['Excuse me! Where\'s the museum?', 'عُذْرًا! أَيْنَ الْمَتْحَفُ؟'], ['Go straight on. Turn right. It is on the left.',
                                                                                     '[[امْشِ|امْشِي]] إِلَى الْأَمَامِ، [[انْعَطِفْ|انْعَطِفِي]] يَمِينًا، إِنَّهُ عَلَى الْيَسَارِ.']],
         covers=['p37.5.S']),
    fill('Could you tell me how to get there, ___?', ['please', 'Thank you', 'Could'], 'please = مِنْ فَضْلِك.', id='n7',
         guided=True, hint='كَلِمَةٌ مُهَذَّبَةٌ فِي آخِرِ الطَّلَبِ.', covers=['p37.5.3', 'p38.8.2']),
    seq([('Ola', "Excuse me! Where's the museum?"), ('Shaza', "It's on Main Street."),
         ('Ola', 'Could you tell me how to get there, please?'), ('Shaza', 'Sure. Go straight on. Turn right. It is on the left.'),
         ('Ola', 'Thank you.')], given=1, id='n8',
        explain='سُؤَالٌ عَنِ الْمَكَانِ، ثُمَّ طَلَبُ الطَّرِيقِ، ثُمَّ الِاتِّجَاهَاتُ، ثُمَّ الشُّكْرُ.',
        bridge='Thank you تَأْتِي فِي النِّهَايَةِ بَعْدَ الِاتِّجَاهَاتِ.', covers=['p37.5.1', 'p37.5.S', 'p37.5.2', 'p37.5.3', 'p37.5.4']),
    seq([('Man', 'Excuse me! How can I get to the hospital, please?'), ('Police Officer', 'Turn left. Go straight on.'),
         ('Police Officer', "When you get to the park, turn right. It's on the left."), ('Man', 'Thank you.')], given=1, id='n9',
        explain='الرَّجُلُ يَسْأَلُ، وَالشُّرْطِيُّ يَدُلُّهُ خُطْوَةً خُطْوَةً، ثُمَّ يَشْكُرُهُ الرَّجُلُ.',
        bridge='الشُّرْطِيُّ يَبْدَأُ بِأَوَّلِ اتِّجَاهٍ، وَالْحَدِيقَةُ تَأْتِي بَعْدَهُ.', covers=['p38.8.1', 'p38.8.2', 'p38.8.3', 'p38.8.4']),
    fill('Turn left. Go ___ on.', ['straight', 'past', 'careful'], 'Go straight on = [[امْشِ|امْشِي]] إِلَى الْأَمَامِ.', id='n10',
         bridge='إِلَى الْأَمَامِ = straight.', covers=['p38.8.3']),
    order(['Go straight on.', 'Turn left.', 'It is on the right.'], 'اتِّجَاهَاتٌ إِلَى السِّينَمَا بِالتَّرْتِيبِ.', id='n11', joiner=' → ',
          passage=ROUTE_AR, instruction='[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[رَتِّبِ|رَتِّبِي]] الطَّرِيقَ إِلَى السِّينَمَا بِالْإِنْكِلِيزِيَّةِ',
          bridge='[[اتَّبِعِ|اتَّبِعِي]] الْجُمْلَةَ الْعَرَبِيَّةَ مِنْ أَوَّلِهَا.', covers=['p38.9']),
])
with_src(u10_l3, 'ص 37، تمرين 5', {'n9': 'ص 38، تمرين 8', 'n10': 'ص 38، تمرين 8', 'n11': 'ص 38، تمرين 9'})

u10 = dict(u10, inventory=INV10, lessons=[u10_l1, u10_l2, u10_l3])
