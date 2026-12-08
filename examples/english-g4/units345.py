# الوحدات ٣–٥ وفق «دليل بناء الوحدة التعليمية» (الدفعة الأولى من المرحلة الرابعة)
# تُنفَّذ داخل english_g4.py بعد units12.py. الأسئلة المنشورة سابقًا لا تُعاد كتابتها:
# old() تأخذ نسخة من السؤال كما هو، وتضيف إليه حقول الجرد والجسر والمرجع فقط.

OLD345 = {l['id']: l for u in (u3, u4, u5) for l in u['lessons']}

def old(lid, eid, **extra):
    src = next(e for e in OLD345[lid]['exercises'] if e['id'] == eid)
    ex = json.loads(json.dumps(src, ensure_ascii=False))
    ex.update(extra)
    return ex

# ====================== الوحدة ٣: Daily Routine (ص 15–17) ======================
LILY = ("Hello, I'm Lily. I usually wake up at half past six. I wash my face and brush my teeth before I have breakfast "
        "at quarter past seven.\nMy mum usually wakes up at half past six too. She washes her face and makes breakfast "
        "before she brushes her teeth. She always goes to work at quarter past eight.")
DAN_FULL = ("Dan is an English boy. He lives in London. He is eleven years old. He lives with his family.\n"
            "He usually wakes up at half past six, brushes his teeth and gets dressed. At seven o'clock, he goes to school.\n"
            "At three o'clock in the afternoon, he comes back home. He usually has lunch at half past three then he does his homework.\n"
            "In the evening, he sometimes watches TV before he goes to bed at nine o'clock.")

INV3 = [
    inv('p15.1.1', 'wake up'), inv('p15.1.2', 'wash face'), inv('p15.1.3', 'brush teeth'), inv('p15.1.4', 'make breakfast'),
    inv('p15.1.5', 'go to work'), inv('p15.1.L', 'Lily / Mum: who does what? (listen and tick)'),
    inv('p15.2.1', 'I usually (wake up) at half past six.'),
    inv('p15.2.2', 'I (wash) my face and (brush) my teeth before I have breakfast at quarter past seven.'),
    inv('p15.2.3', 'My mum usually (wakes up) at half past six too.'),
    inv('p15.2.4', 'She (washes) her face and (makes) breakfast before she (brushes) her teeth.'),
    inv('p15.2.5', 'She always (goes) to work at quarter past eight.'),
    inv('p15.3.1', 'What do you usually do in the morning? I usually brush my teeth and wash my face.'),
    inv('p15.3.2', 'What does your friend do every morning? He washes his face and gets dressed.'),
    inv('p16.4.1', "It's five o'clock."), inv('p16.4.2', "It's quarter past five."), inv('p16.4.3', "It's half past one."),
    inv('p16.4.4', "It's quarter to four."), inv('p16.5', 'Look and say what time it is (clocks).'),
    inv('p16.6', 'Before you read, guess what time Dan wakes up, goes to school and watches TV.',
        excluded='تَوَقُّعٌ قَبْلَ الْقِرَاءَةِ لَا جَوَابَ صَحِيحًا لَهُ؛ الْأَوْقَاتُ نَفْسُهَا مُمَارَسَةٌ بَعْدَ قِرَاءَةِ النَّصِّ.'),
    inv('p16.7.s1', 'Dan is an English boy.'), inv('p16.7.s2', 'He lives in London.'), inv('p16.7.s3', 'He is eleven years old.'),
    inv('p16.7.s4', 'He lives with his family.'),
    inv('p16.7.s5', 'He usually wakes up at half past six, brushes his teeth and gets dressed.'),
    inv('p16.7.s6', "At seven o'clock, he leaves to school."), inv('p16.7.s7', "At three o'clock in the afternoon, he comes back home."),
    inv('p16.7.s8', 'He usually has lunch at half past three then he does his homework.'),
    inv('p16.7.s9', "In the evening, he sometimes watches TV before he goes to bed at nine o'clock."),
    inv('p16.7.a.0', 'Dan lives in Syria. ✗'), inv('p16.7.a.1', 'He is ten years old.'), inv('p16.7.a.2', "He wakes up at 7 o'clock."),
    inv('p16.7.a.3', 'He has lunch at home.'),
    inv('p16.7.a.4', 'He goes early to bed.',
        excluded='الْحُكْمُ عَلَى «مُبَكِّرًا» يَحْتَمِلُ رَأْيَيْنِ؛ وَقْتُ نَوْمِهِ (9:00) مُمَارَسٌ فِي سُؤَالٍ آخَرَ.'),
    inv('p16.7.b.1', 'Dan wakes up at: 6:30'), inv('p16.7.b.2', 'He goes to school at: 7:00'), inv('p16.7.b.3', 'He comes back home at: 3:00'),
    inv('p17.L.1', "What time is it? It's seven o'clock."), inv('p17.L.2', 'I / we / they / you get up, make the bed.'),
    inv('p17.L.3', 'he / she / it gets up, makes the bed.'),
    inv('p17.8.1', "I (wake) up at six o'clock."), inv('p17.8.2', 'My mum (wakes) up at quarter to six.'),
    inv('p17.8.3', 'I (watch) TV at quarter past seven.'), inv('p17.8.4', 'My mum (watches) TV at half past nine.'),
    inv('p17.9.0', "Good morning! Good morning! It's time to get up. There's such a lot to do! (song)"),
    inv('p17.9.1', 'I (wash) my face.'), inv('p17.9.2', 'I (brush) my hair.'), inv('p17.9.3', 'I (get) dressed.'),
    inv('p17.9.4', "It's time to wake up, I have to (get up)."), inv('p17.9.5', 'I (have) my breakfast.'),
    inv('p17.9.6', 'I (brush) my teeth.'),
    inv('p17.10.1', 'I wake up at ... in the morning.'), inv('p17.10.2', 'I ... my face then I ...'),
    inv('p17.10.3', 'In the afternoon, I ...'),
]

u3_l1 = lesson('u3l1', 'My Morning', [
    tell('t1', 'أَعْمَالُ الصَّبَاحِ', 'نَتَعَلَّمُ أَسْمَاءَ مَا نَفْعَلُهُ كُلَّ صَبَاحٍ.',
         table=[['wake up', 'أَسْتَيْقِظُ'], ['wash my face', 'أَغْسِلُ وَجْهِي'], ['brush my teeth', 'أُنَظِّفُ أَسْنَانِي'],
                ['get dressed', 'أَرْتَدِي مَلَابِسِي'], ['make breakfast', 'أُحَضِّرُ الْفَطُورَ'], ['have breakfast', 'أَتَنَاوَلُ الْفَطُورَ'],
                ['go to work', 'أَذْهَبُ إِلَى الْعَمَلِ']],
         covers=['p15.1.1', 'p15.1.2', 'p15.1.3', 'p15.1.4', 'p15.1.5']),
    old('u3l1', 'e1', covers=['p15.1.1', 'p15.1.2', 'p15.1.3', 'p15.1.5']),
    old('u3l1', 'e2', covers=['p15.1.3'], bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى إِلَى الْفِعْلِ الْأَوَّلِ جَيِّدًا.'),
    old('u3l1', 'e3', covers=['p17.9.1', 'p15.2.2'], bridge='مَاذَا نَفْعَلُ بِالْوَجْهِ صَبَاحًا؟'),
    tell('t2', 'الْقَاعِدَةُ: مَعَ he وَ she وَ it نُضِيفُ s',
         'عِنْدَمَا نَتَحَدَّثُ عَنْ عَادَةِ شَخْصٍ وَاحِدٍ غَيْرِنَا (هُوَ أَوْ هِيَ)، نُضِيفُ s أَوْ es إِلَى الْفِعْلِ، كَمَا فِي الْجَدْوَلِ.',
         table=[['I / you / we / they → get up', 'بِلَا s'], ['he / she / it → gets up', 'نُضِيفُ s'],
                ['wash → washes · brush → brushes', 'es بَعْدَ sh'], ['watch → watches · go → goes', 'es بَعْدَ ch وَ o']],
         examples=[['I **make** the bed.', 'أُرَتِّبُ السَّرِيرَ.'], ['She **makes** the bed.', 'هِيَ تُرَتِّبُ السَّرِيرَ.']],
         warn=warn('She goes to work.', 'She go to work.'), covers=['p17.L.2', 'p17.L.3']),
    show('s1', 'نُضِيفُ es خُطْوَةً خُطْوَةً', [
        ['Dan ___ his teeth.', 'مَنِ الْفَاعِلُ؟ إِنَّهُ Dan.'],
        ['Dan = he', 'دَانْ شَخْصٌ وَاحِدٌ، فَهُوَ he.'],
        ['he → brush**es**', 'مَعَ he نُضِيفُ es، لِأَنَّ brush تَنْتَهِي بِـ sh.'],
        ['Dan **brushes** his teeth.', 'هَذِهِ هِيَ الْجُمْلَةُ الصَّحِيحَةُ.']],
        warn=warn('Dan brushes his teeth.', 'Dan brush his teeth.'), covers=['p16.7.s5']),
    fill('My mum usually ___ at half past six too.', ['wakes up', 'wake up'], 'my mum = she، فَنَقُولُ wakes up.', id='n1',
         guided=True, hint='my mum = she.', bridge='my mum = she.', covers=['p15.2.3']),
    old('u3l1', 'e4', covers=['p15.2.4'], bridge='my mum = she، وَنَحْتَاجُ فِعْلًا يُنَاسِبُ breakfast.'),
    fill('She ___ her face.', ['washes', 'wash'], 'مَعَ she نُضِيفُ es لِأَنَّ wash تَنْتَهِي بِـ sh.', id='n2',
         bridge='wash تَنْتَهِي بِـ sh.', covers=['p15.2.4']),
    fill('She always ___ to work at quarter past eight.', ['goes', 'go'], 'مَعَ she نَقُولُ goes.', id='n3',
         bridge='she ← نُضِيفُ es إِلَى go.', covers=['p15.2.5']),
    fill('I usually ___ at half past six.', ['wake up', 'wakes up'], 'مَعَ I لَا نُضِيفُ s.', id='n4',
         bridge='الْفَاعِلُ I.', covers=['p15.2.1']),
    sortx(['wake up', 'wakes up'], [('I', 'wake up'), ('you', 'wake up'), ('we', 'wake up'), ('they', 'wake up'),
                                    ('he', 'wakes up'), ('she', 'wakes up'), ('my mum', 'wakes up'), ('Dan', 'wakes up')],
          'I وَ you وَ we وَ they بِلَا s، وَ he وَ she وَ my mum وَ Dan مَعَ s.', id='n5',
          bridge='هَلِ الْفَاعِلُ شَخْصٌ وَاحِدٌ غَيْرَ I وَ you؟', covers=['p17.L.2', 'p17.L.3']),
    old('u3l1', 'e5', covers=['p17.9.3'], bridge='أَيُّ فِعْلٍ يَأْتِي مَعَ dressed؟'),
    old('u3l1', 'e6', covers=['p17.9.5'], bridge='أَيُّ فِعْلٍ يَأْتِي مَعَ breakfast؟'),
    old('u3l1', 'e7', covers=['p15.3.1'], bridge='السُّؤَالُ عَمَّا [[تَفْعَلُهُ|تَفْعَلِينَهُ]] صَبَاحًا، لَا عَنِ الْوَقْتِ.'),
    mc('What does your friend do every morning?', ['He washes his face and gets dressed.', 'He wash his face and get dressed.',
                                                    'I wash my face.'],
       'your friend = he، فَنَقُولُ washes وَ gets.', id='n6', instruction=REPLY,
       bridge='your friend = he: [[انْتَبِهْ|انْتَبِهِي]] إِلَى آخِرِ الْأَفْعَالِ.', covers=['p15.3.2']),
])
with_src(u3_l1, 'ص 15، تمرينا 1 و2', {'t2': "ص 17، LET'S LEARN", 'n5': "ص 17، LET'S LEARN", 'e3': 'ص 17، تمرين 9',
                                      'e5': 'ص 17، تمرين 9', 'e6': 'ص 17، تمرين 9', 'e7': 'ص 15، تمرين 3', 'n6': 'ص 15، تمرين 3'})

CLOCK_T = [["It's five o'clock.", '5:00 · الطَّوِيلُ عِنْدَ 12'], ["It's quarter past five.", '5:15 · الطَّوِيلُ عِنْدَ 3'],
           ["It's half past one.", '1:30 · الطَّوِيلُ عِنْدَ 6'], ["It's quarter to four.", '3:45 · الطَّوِيلُ عِنْدَ 9']]
u3_l2 = lesson('u3l2', 'What Time Is It?', [
    tell('t1', 'قِرَاءَةُ السَّاعَةِ',
         "الْعَقْرَبُ الْقَصِيرُ يَدُلُّ عَلَى السَّاعَةِ، وَالطَّوِيلُ عَلَى الدَّقَائِقِ. نَسْأَلُ What time is it? وَنُجِيبُ بِـ It's.",
         table=CLOCK_T,
         warn=warn("It's quarter to four.", "It's quarter to three.", 'مَعَ to نَذْكُرُ السَّاعَةَ الْقَادِمَةَ: 3:45 هِيَ الرَّابِعَةُ إِلَّا رُبْعًا.'),
         covers=['p16.4.1', 'p16.4.2', 'p16.4.3', 'p16.4.4', 'p17.L.1']),
    show('s1', 'نَقْرَأُ 3:45 خُطْوَةً خُطْوَةً', [
        ['3:45', 'نَنْظُرُ أَوَّلًا إِلَى الْعَقْرَبِ الطَّوِيلِ: إِنَّهُ عِنْدَ 9.'],
        ['quarter to', 'عِنْدَ 9 يَعْنِي quarter to: رُبْعُ سَاعَةٍ قَبْلَ السَّاعَةِ الْقَادِمَةِ.'],
        ['four', 'الْقَصِيرُ بَيْنَ 3 وَ 4، فَالسَّاعَةُ الْقَادِمَةُ 4.'],
        ["It's **quarter to four**.", 'الرَّابِعَةُ إِلَّا رُبْعًا.']],
        warn=warn('3:45 = quarter to four', '3:45 = quarter to three'), covers=['p16.4.4']),
    old('u3l2', 'e1', guided=True, hint='الْعَقْرَبُ الطَّوِيلُ عِنْدَ 12.', bridge='أَيْنَ الْعَقْرَبُ الطَّوِيلُ؟', covers=['p16.4.1', 'p16.5']),
    old('u3l2', 'e2', bridge='الطَّوِيلُ عِنْدَ 3: past أَمْ to؟', covers=['p16.4.2', 'p16.5']),
    old('u3l2', 'e3', bridge='أَيْنَ الْعَقْرَبُ الطَّوِيلُ؟ وَأَيْنَ الْقَصِيرُ؟', covers=['p16.4.3', 'p16.5']),
    old('u3l2', 'e4', bridge='مَعَ to نَذْكُرُ السَّاعَةَ الْقَادِمَةَ.', covers=['p16.4.4', 'p16.5']),
    old('u3l2', 'e5', bridge='الطَّوِيلُ عِنْدَ 6، وَالْقَصِيرُ بَعْدَ 6.', covers=['p16.5']),
    old('u3l2', 'e6', covers=['p16.4.1', 'p16.4.2', 'p16.4.3', 'p16.4.4']),
    old('u3l2', 'e7', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى: past أَمْ to؟ وَأَيُّ سَاعَةٍ؟', covers=['p16.4.4']),
    mc('What time is it?', ["It's seven o'clock.", "It's quarter past seven.", "It's half past seven."], clock='7:00', id='n7',
       bridge='أَيْنَ الْعَقْرَبُ الطَّوِيلُ؟', covers=['p17.L.1', 'p16.5']),
    mc('What time is it?', ["It's quarter past eight.", "It's quarter to eight.", "It's half past eight."], clock='8:15', id='n8',
       bridge='الطَّوِيلُ عِنْدَ 3.', covers=['p16.5']),
    mc('What time is it?', ["It's quarter to six.", "It's quarter to five.", "It's quarter past five."], clock='5:45', id='n9',
       explain='الطَّوِيلُ عِنْدَ 9 وَالْقَصِيرُ قُرْبَ 6: السَّادِسَةُ إِلَّا رُبْعًا.',
       bridge='مَعَ to نَذْكُرُ السَّاعَةَ الْقَادِمَةَ.', covers=['p16.5']),
    mc('What time is it?', ["It's nine o'clock.", "It's half past nine.", "It's quarter to nine."], clock='9:00', id='n10',
       bridge='أَيْنَ الْعَقْرَبُ الطَّوِيلُ؟', covers=['p16.5']),
])
with_src(u3_l2, 'ص 16، تمرينا 4 و5', {'n7': "ص 17، LET'S LEARN"})

u3_l3 = lesson('u3l3', "Dan's Day", [
    tell('t1', 'الْوَقْتُ فِي النَّصِّ', 'فِي نَصِّ دَانْ أَوْقَاتٌ مَكْتُوبَةٌ بِالْكَلِمَاتِ، وَفِي الْأَسْئِلَةِ بِالْأَرْقَامِ.',
         table=[['half past six', '6:30'], ["seven o'clock", '7:00'], ["three o'clock", '3:00'], ['half past three', '3:30'],
                ["nine o'clock", '9:00']]),
    mc('Where does Dan live?', ['in London', 'in Syria', 'in Lattakia'], 'He lives in London.', id='n11',
       passage=DAN_FULL, instruction=READ_CHOOSE, guided=True, hint='[[ابْحَثْ|ابْحَثِي]] فِي النَّصِّ عَنْ lives in.',
       bridge='مَا الْكَلِمَةُ بَعْدَ He lives in؟', covers=['p16.7.a.0', 'p16.7.s1', 'p16.7.s2']),
    old('u3l3', 'e1', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ years old فِي النَّصِّ.', covers=['p16.7.a.1', 'p16.7.s3']),
    old('u3l3', 'e2', bridge='half past six = ؟', covers=['p16.7.b.1', 'p16.7.a.2', 'p16.7.s5']),
    old('u3l3', 'e3', bridge="seven o'clock = ؟", covers=['p16.7.b.2', 'p16.7.s6']),
    old('u3l3', 'e4', bridge="three o'clock = ؟", covers=['p16.7.b.3', 'p16.7.s7']),
    old('u3l3', 'e5', bridge='مَتَى يَعُودُ إِلَى الْبَيْتِ؟ وَمَتَى يَتَغَدَّى؟', covers=['p16.7.a.3', 'p16.7.s8']),
    mc('What time does Dan go to bed?', ['9:00', '8:00', '10:00'], "he goes to bed at nine o'clock = 9:00", id='n12',
       passage=DAN_FULL, instruction=READ_CHOOSE, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ goes to bed فِي آخِرِ النَّصِّ.', covers=['p16.7.s9']),
    tf('Dan sometimes watches TV in the evening.', True, 'In the evening, he sometimes watches TV.', id='n13',
       passage=DAN_FULL, instruction=READ_TF, bridge='[[اقْرَأِ|اقْرَئِي]] السَّطْرَ الْأَخِيرَ.', covers=['p16.7.s9']),
    tf('Dan lives with his family.', True, 'He lives with his family.', id='n14', passage=DAN_FULL, instruction=READ_TF,
       bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ family فِي النَّصِّ.', covers=['p16.7.s4']),
    old('u3l3', 'e6', bridge='مَعَ I لَا نُضِيفُ s.', covers=['p17.8.1']),
    old('u3l3', 'e7', bridge='my mum = she، وَ watch تَنْتَهِي بِـ ch.', covers=['p17.8.4']),
    old('u3l3', 'e8', bridge='she ← نُضِيفُ es إِلَى go.', covers=['p15.2.5']),
])
with_src(u3_l3, 'ص 16، تمرين 7', {'e6': 'ص 17، تمرين 8', 'e7': 'ص 17، تمرين 8', 'e8': 'ص 15، تمرين 2'})

u3_l4 = lesson('u3l4', 'My Day', [
    tell('t1', 'أُغْنِيَةُ الصَّبَاحِ',
         'فِي الْكِتَابِ أُغْنِيَةٌ عَنْ أَعْمَالِ الصَّبَاحِ. [[اضْغَطْ|اضْغَطِي]] عَلَى كُلِّ سَطْرٍ [[لِتَسْمَعَهُ|لِتَسْمَعِيهِ]]، ثُمَّ [[أَكْمِلْ|أَكْمِلِي]] الْأُغْنِيَةَ.',
         examples=[['Good morning! Good morning!', 'صَبَاحُ الْخَيْرِ!'], ["It's time to get up.", 'حَانَ وَقْتُ النُّهُوضِ.'],
                   ["There's such a lot to do!", 'عِنْدِي أَشْيَاءُ كَثِيرَةٌ لِأَفْعَلَهَا!']], covers=['p17.9.0']),
    fill('I ___ my hair.', ['brush', 'get', 'have'], 'I brush my hair = أُسَرِّحُ شَعْرِي بِالْفُرْشَاةِ.', id='n17',
         bridge='مَاذَا نَفْعَلُ لِلشَّعْرِ بِالْفُرْشَاةِ؟', covers=['p17.9.2']),
    fill("It's time to wake up, I have to ___.", ['get up', 'go to bed', 'watch TV'], 'get up = أَنْهَضُ مِنَ السَّرِيرِ.', id='n18',
         bridge='حَانَ وَقْتُ الِاسْتِيقَاظِ: مَاذَا نَفْعَلُ بَعْدَهُ مُبَاشَرَةً؟', covers=['p17.9.4']),
    fill('I ___ my teeth.', ['brush', 'get', 'have'], 'I brush my teeth = أُنَظِّفُ أَسْنَانِي بِالْفُرْشَاةِ.', id='n19',
         bridge='بِأَيِّ شَيْءٍ نُنَظِّفُ الْأَسْنَانَ؟', covers=['p17.9.6']),
    fill('My mum ___ up at quarter to six.', ['wakes', 'wake'], 'my mum = she، فَنَقُولُ wakes.', id='n15',
         bridge='my mum = she.', covers=['p17.8.2']),
    fill('I ___ TV at quarter past seven.', ['watch', 'watches'], 'مَعَ I لَا نُضِيفُ es.', id='n16',
         bridge='الْفَاعِلُ I.', covers=['p17.8.3']),
    sortx(['Lily', 'Mum', 'Both'], [('wakes up at half past six', 'Both'), ('washes her face', 'Both'),
                                    ('brushes her teeth', 'Both'), ('makes breakfast', 'Mum'),
                                    ('has breakfast at quarter past seven', 'Lily'), ('goes to work', 'Mum')],
          'كِلْتَاهُمَا تَسْتَيْقِظُ 6:30 وَتَغْسِلُ وَجْهَهَا وَتُنَظِّفُ أَسْنَانَهَا. الْأُمُّ تُحَضِّرُ الْفَطُورَ وَتَذْهَبُ إِلَى الْعَمَلِ.',
          id='n20', passage=LILY, instruction='[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[ضَعْ|ضَعِي]] كُلَّ عَمَلٍ فِي صُنْدُوقِ صَاحِبِهِ',
          bridge='لِيلِي تَتَكَلَّمُ عَنْ نَفْسِهَا بِـ I، وَعَنْ أُمِّهَا بِـ My mum وَ She.',
          covers=['p15.1.L', 'p15.1.4', 'p15.2.2']),
    wbank(['I', 'wake', 'up', 'at', ["six o'clock.", 'half past six.', "seven o'clock."]], ['wakes'], 'مَعَ I نَقُولُ wake بِلَا s.',
          id='n21', personal=True, given=1, bridge='مَعَ I لَا نُضِيفُ s.', covers=['p17.10.1']),
    wbank(['I', 'wash', 'my', 'face', 'then', 'I', ['brush my teeth.', 'get dressed.', 'have breakfast.']], ['washes'],
          'مَعَ I نَقُولُ wash بِلَا es.', id='n22', personal=True, given=1, bridge='مَعَ I لَا نُضِيفُ es.', covers=['p17.10.2']),
    wbank(['In', 'the', 'afternoon,', 'I', ['do my homework.', 'watch TV.', 'have lunch.']], None,
          'In the afternoon = بَعْدَ الظُّهْرِ.', id='n23', personal=True, given=3, bridge='[[اخْتَرْ|اخْتَارِي]] مَا [[تَفْعَلُهُ|تَفْعَلِينَهُ]] بَعْدَ الظُّهْرِ.',
          covers=['p17.10.3']),
])
with_src(u3_l4, 'ص 17، تمرين 9', {'n15': 'ص 17، تمرين 8', 'n16': 'ص 17، تمرين 8', 'n20': 'ص 15، تمرينا 1 و2',
                                  'n21': 'ص 17، تمرين 10', 'n22': 'ص 17، تمرين 10', 'n23': 'ص 17، تمرين 10'})

u3 = dict(u3, inventory=INV3, lessons=[u3_l1, u3_l2, u3_l3, u3_l4])

# ====================== الوحدة ٤: My House (ص 18–20) ======================
SAMI_HOUSE = ("This is Sami's house.\nThere are two floors.\n"
              "There is a kitchen and a living room downstairs. There is a window in the living room.\n"
              "There are three bedrooms and a bathroom upstairs.\nThere isn't a garden.")

INV4 = [
    inv('p18.2.1', 'house'), inv('p18.2.2', 'apartment'), inv('p18.2.3', 'small kitchen'), inv('p18.2.4', '3 bedrooms'),
    inv('p18.2.5', 'big kitchen'), inv('p18.2.6', '2 bathrooms'), inv('p18.2.7', 'garden'),
    inv('p18.2.T', 'Lily / Alan: tick what each house has (listen and tick)',
        excluded='الْجَدْوَلُ يُمْلَأُ مِنْ تَسْجِيلٍ صَوْتِيٍّ غَيْرِ مُتَوَفِّرٍ؛ الْكَلِمَاتُ نَفْسُهَا مُمَارَسَةٌ.'),
    inv('p18.3.1', 'There are two floors.'), inv('p18.3.2', 'There is a window in the living room.'),
    inv('p18.3.3', "There isn't a garden."),
    inv('p19.4.1', 'Where do you live? I live in a big house.'), inv('p19.4.2', 'Is there a garden? Yes, there is.'),
    inv('p19.5.1', 'dishes'), inv('p19.5.2', 'refrigerator'), inv('p19.5.3', 'sofa'), inv('p19.5.4', 'sink'),
    inv('p19.5.5', 'soap'), inv('p19.5.6', 'bed'),
    inv('p19.6.a', 'What would your dream house be like?'), inv('p19.6.b', 'How many rooms are there?'),
    inv('p19.7.s1', 'My dream house is very big.'), inv('p19.7.s2', 'It has many rooms.'),
    inv('p19.7.s3', 'There is a huge living room with sofas and a big TV screen on the wall for my family and I to enjoy watching films.'),
    inv('p19.7.s4', 'My bedroom is blue with a library to put my books in.'),
    inv('p19.7.s5', 'There is a brand new computer, a sound system and a telescope because I love to watch the stars.'),
    inv('p19.7.s6', 'My bed is special.'), inv('p19.7.s7', 'It is under the roof window.'), inv('p19.7.s8', 'I can see the stars at night.'),
    inv('p19.7.a.1', 'Linda dreams of having a house with: lots of rooms'),
    inv('p19.7.a.2', 'She wants to spend time with her family: watching TV'),
    inv('p19.7.a.3', 'The computer, sound system and the telescope are in: the bedroom'),
    inv('p19.7.b.1', 'new - huge - book - special'), inv('p19.7.b.2', 'house - bedroom - living room - sound system'),
    inv('p19.7.b.3', 'library - computer - TV screen - telescope',
        excluded='الْجَوَابُ يَحْتَمِلُ رَأْيَيْنِ: library لَيْسَتْ جِهَازًا، وَ telescope لَيْسَ جِهَازًا كَهْرَبَائِيًّا كَالْبَاقِي.'),
    inv('p20.L.1', 'There is a bathroom upstairs.'), inv('p20.L.2', "There isn't a garden."),
    inv('p20.L.3', 'Is there a garage in your house?'), inv('p20.L.4', 'There are three bedrooms in my house.'),
    inv('p20.L.5', "There aren't trees in the street."), inv('p20.L.6', 'Are there sofas in the living room?'),
    inv('p20.8.a', 'There is a living room.'), inv('p20.8.b', 'There (are) two bedrooms.'), inv('p20.8.c', '(Is) there a kitchen?'),
    inv('p20.8.d', '(Are) there trees?'), inv('p20.8.e', "There (isn't) a garden."),
    inv('p20.9.a', 'lives / a house / She / in.'), inv('p20.9.b', 'there / a garage / Is?'),
    inv('p20.10.1', 'My dream house is ...'), inv('p20.10.2', 'It has ...'),
    inv('p20.P.1', 'hour'), inv('p20.P.2', 'white'), inv('p20.P.3', 'vegetable'), inv('p20.P.4', 'bridge'),
]

u4_l1 = lesson('u4l1', 'In My House', [
    tell('t1', 'الْبَيْتُ وَغُرَفُهُ', 'نَتَعَلَّمُ أَسْمَاءَ الْبُيُوتِ وَغُرَفِهَا.',
         table=[['house', 'بَيْتٌ'], ['apartment', 'شَقَّةٌ'], ['kitchen', 'مَطْبَخٌ'], ['bedroom', 'غُرْفَةُ نَوْمٍ'], ['bathroom', 'حَمَّامٌ'],
                ['living room', 'غُرْفَةُ الْجُلُوسِ'], ['garden', 'حَدِيقَةٌ'], ['small · big', 'صَغِيرٌ · كَبِيرٌ']],
         covers=['p18.2.1', 'p18.2.2', 'p18.2.3', 'p18.2.4', 'p18.2.5', 'p18.2.6', 'p18.2.7']),
    match([['بَيْتٌ', 'house'], ['شَقَّةٌ', 'apartment'], ['مَطْبَخٌ', 'kitchen'], ['غُرْفَةُ نَوْمٍ', 'bedroom'], ['حَمَّامٌ', 'bathroom'],
           ['حَدِيقَةٌ', 'garden']], id='n1', covers=['p18.2.1', 'p18.2.2', 'p18.2.3', 'p18.2.4', 'p18.2.5', 'p18.2.6', 'p18.2.7']),
    listen('apartment', ['apartment', 'bathroom', 'garden'], id='n2',
           bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى إِلَى بِدَايَةِ الْكَلِمَةِ.', covers=['p18.2.2']),
    old('u4l1', 'e1', covers=['p19.5.1', 'p19.5.2', 'p19.5.3', 'p19.5.4', 'p19.5.5', 'p19.5.6']),
    old('u4l1', 'e2', guided=True, hint='أَيْنَ نَنَامُ؟', bridge='أَيْنَ نَنَامُ؟', covers=['p19.5.6']),
    old('u4l1', 'e3', bridge='أَيْنَ نَحْفَظُ الطَّعَامَ بَارِدًا؟', covers=['p19.5.2']),
    old('u4l1', 'e4', bridge='أَيْنَ تَجْلِسُ الْعَائِلَةُ وَتُشَاهِدُ التِّلْفَازَ؟', covers=['p19.5.3']),
    old('u4l1', 'e5', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى: كَمْ مَقْطَعًا فِي الْكَلِمَةِ؟', covers=['p19.5.2']),
    tell('t2', 'حُرُوفٌ لَا تُلْفَظُ', 'فِي بَعْضِ الْكَلِمَاتِ حَرْفٌ يُكْتَبُ وَلَا يُلْفَظُ.',
         table=[['hour', 'لَا نَلْفِظُ h: آوَر'], ['white', 'لَا نَلْفِظُ h: وَايْت'], ['vegetable', 'لَا نَلْفِظُ e الثَّانِيَةَ: فِجْتَبِل'],
                ['bridge', 'لَا نَلْفِظُ e الْأَخِيرَةَ: بْرِدْج']],
         covers=['p20.P.1', 'p20.P.2', 'p20.P.3', 'p20.P.4']),
    old('u4l1', 'e6', covers=['p20.P.1']),
    old('u4l1', 'e7', covers=['p20.P.2']),
    mc('أَيُّ حَرْفٍ لَا يُلْفَظُ فِي آخِرِ كَلِمَةِ bridge؟', ['e', 'g', 'b'], 'نَلْفِظُهَا بْرِدْج، بِلَا صَوْتِ e فِي آخِرِهَا.', id='n3',
       bridge='[[انْظُرْ|انْظُرِي]] إِلَى الْحَرْفِ الْأَخِيرِ.', covers=['p20.P.4']),
])
with_src(u4_l1, 'ص 19، تمرين 5', {'t1': 'ص 18، تمرين 2', 'n1': 'ص 18، تمرين 2', 'n2': 'ص 18، تمرين 2', 't2': 'ص 20، Pronunciation',
                                  'e6': 'ص 20، Pronunciation', 'e7': 'ص 20، Pronunciation', 'n3': 'ص 20، Pronunciation'})

u4_l2 = lesson('u4l2', 'There is – There are', [
    tell('t1', 'الْقَاعِدَةُ: There is وَ There are',
         'كِلْتَاهُمَا تَعْنِي «يُوجَدُ»: There is مَعَ الْمُفْرَدِ، وَ There are مَعَ الْجَمْعِ.',
         table=[["There is · There isn't · Is there …?", 'مَعَ الْمُفْرَدِ'], ["There are · There aren't · Are there …?", 'مَعَ الْجَمْعِ']],
         examples=[['There **is** a living room.', 'تُوجَدُ غُرْفَةُ جُلُوسٍ.'], ['There **are** three bedrooms in my house.', 'فِي بَيْتِي ثَلَاثُ غُرَفِ نَوْمٍ.'],
                   ["There **isn't** a garden.", 'لَا تُوجَدُ حَدِيقَةٌ.'], ['**Is there** a garage in your house?', 'هَلْ يُوجَدُ مِرْآبٌ فِي بَيْتِك؟']],
         warn=warn('There are two beds.', 'There is two beds.'),
         covers=['p20.L.1', 'p20.L.2', 'p20.L.3', 'p20.L.4', 'p20.L.5', 'p20.L.6', 'p20.8.a']),
    show('s1', 'نَخْتَارُ is أَوْ are خُطْوَةً خُطْوَةً', [
        ['There ___ sofas in the living room.', 'نَنْظُرُ إِلَى مَا بَعْدَ الْفَرَاغِ.'],
        ['sofas', 'أَرَائِكُ: أَكْثَرُ مِنْ وَاحِدَةٍ، أَيْ جَمْعٌ.'],
        ['There are', 'وَمَعَ الْجَمْعِ نَقُولُ There are.'],
        ['There **are** sofas in the living room.', 'هَذِهِ هِيَ الْجُمْلَةُ الصَّحِيحَةُ.']],
        warn=warn('There are sofas.', 'There is sofas.')),
    old('u4l2', 'e1', guided=True, hint='two bedrooms: أَكْثَرُ مِنْ غُرْفَةٍ.', bridge='كَمْ غُرْفَةً؟', covers=['p20.8.b']),
    old('u4l2', 'e2', bridge='a kitchen: مَطْبَخٌ وَاحِدٌ.', covers=['p20.8.c']),
    old('u4l2', 'e3', bridge='trees: أَشْجَارٌ، جَمْعٌ.', covers=['p20.8.d']),
    old('u4l2', 'e4', bridge='a bathroom: حَمَّامٌ وَاحِدٌ.', covers=['p20.L.1']),
    fill('There ___ trees in the street.', ["aren't", "isn't"], "trees جَمْعٌ، فَنَقُولُ There aren't.", id='n4',
         bridge='trees جَمْعٌ.', covers=['p20.L.5']),
    sortx(['There is', 'There are'], [('a garden', 'There is'), ('two floors', 'There are'), ('a window', 'There is'),
                                      ('three bedrooms', 'There are'), ('a bathroom', 'There is'), ('sofas', 'There are')],
          'مَعَ شَيْءٍ وَاحِدٍ (a) نَقُولُ There is، وَمَعَ الْجَمْعِ There are.', id='n5',
          bridge='هَلْ فِي الْبِطَاقَةِ شَيْءٌ وَاحِدٌ (a) أَمْ أَكْثَرُ؟', covers=['p20.L.1', 'p20.L.4']),
    old('u4l2', 'e5', covers=['p20.L.4']),
    old('u4l2', 'e6'),
    old('u4l2', 'e7', bridge='تَبْدَأُ الْجُمْلَةُ بِـ She.', covers=['p20.9.a']),
    old('u4l2', 'e8', bridge='السُّؤَالُ يَبْدَأُ بِـ Is.', covers=['p20.9.b', 'p20.L.3']),
    wbank(['Are', 'there', 'sofas', 'in', 'the', 'living room?'], ['Is'], 'sofas جَمْعٌ، فَنَسْأَلُ Are there …?', id='n6',
          bridge='sofas جَمْعٌ.', covers=['p20.L.6']),
    mc('Is there a garden?', ['Yes, there is.', 'Yes, there are.', 'Yes, it is.'], 'نُجِيبُ بِـ there is لِأَنَّ السُّؤَالَ Is there.', id='n7',
       instruction=REPLY, bridge='نُجِيبُ بِالْكَلِمَتَيْنِ اللَّتَيْنِ فِي السُّؤَالِ نَفْسِهِ.', covers=['p19.4.2']),
    mc('Where do you live?', ['I live in a big house.', 'Yes, there is.', 'There are two floors.'], id='n8', instruction=REPLY,
       bridge='Where سُؤَالٌ عَنِ الْمَكَانِ.', covers=['p19.4.1']),
])
with_src(u4_l2, "ص 20، LET'S LEARN", {'e1': 'ص 20، تمرين 8', 'e2': 'ص 20، تمرين 8', 'e3': 'ص 20، تمرين 8',
                                      'e7': 'ص 20، تمرين 9', 'e8': 'ص 20، تمرين 9', 'n7': 'ص 19، تمرين 4', 'n8': 'ص 19، تمرين 4'})

u4_l4 = lesson('u4l4', "Sami's House", [
    tell('t1', 'بَيْتُ سَامِي',
         'صُورَةُ الْبَيْتِ فِي الْكِتَابِ لَيْسَتْ هُنَا، فَكَتَبْنَا وَصْفًا لِبَيْتٍ فِيهِ جُمَلُ الْكِتَابِ نَفْسُهَا. [[اقْرَأْهُ|اقْرَئِيهِ]] فِي كُلِّ سُؤَالٍ.',
         examples=[['There **are** two floors.', 'فِي الْبَيْتِ طَابَقَانِ.'], ["There **isn't** a garden.", 'لَا تُوجَدُ حَدِيقَةٌ.']]),
    mc('How many floors are there?', ['two', 'three', 'one'], 'There are two floors.', id='n9', passage=SAMI_HOUSE,
       instruction=READ_CHOOSE, guided=True, hint='[[ابْحَثْ|ابْحَثِي]] عَنْ floors فِي الْوَصْفِ.', covers=['p18.3.1']),
    tf('There is a window in the living room.', True, id='n10', passage=SAMI_HOUSE, instruction=READ_TF,
       bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ window فِي الْوَصْفِ.', covers=['p18.3.2']),
    fill('There ___ a garden.', ["isn't", 'is', 'are'], "There isn't a garden = لَا تُوجَدُ حَدِيقَةٌ.", id='n11', passage=SAMI_HOUSE,
         instruction=READ_FILL, bridge='[[اقْرَأِ|اقْرَئِي]] آخِرَ سَطْرٍ فِي الْوَصْفِ.', covers=['p18.3.3', 'p20.8.e']),
    mc('Where are the bedrooms?', ['upstairs', 'downstairs'], 'There are three bedrooms and a bathroom upstairs.', id='n12',
       passage=SAMI_HOUSE, instruction=READ_CHOOSE, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ bedrooms فِي الْوَصْفِ.', covers=['p20.L.1']),
    wbank(['There', 'are', 'two', 'floors.'], ['is'], 'two floors جَمْعٌ، فَنَقُولُ There are.', id='n13', passage=SAMI_HOUSE,
          bridge='two floors جَمْعٌ.', covers=['p18.3.1']),
    fill("___ there a garage in Sami's house?", ['Is', 'Are'], 'a garage مُفْرَدٌ، فَنَسْأَلُ Is there …?', id='n14',
         bridge='a garage مُفْرَدٌ.', covers=['p20.L.3']),
])
with_src(u4_l4, 'ص 18، تمرين 3', {'n11': 'ص 20، تمرين 8', 'n14': "ص 20، LET'S LEARN"})

u4_l3 = lesson('u4l3', 'My Dream House', [
    tell('t1', 'بَيْتُ أَحْلَامِ لِينْدَا',
         'تَصِفُ لِينْدَا بَيْتَ أَحْلَامِهَا. [[اقْرَأِ|اقْرَئِي]] الْجُمَلَ فَوْقَ كُلِّ سُؤَالٍ، [[وَابْحَثْ|وَابْحَثِي]] فِيهَا عَنْ كَلِمَاتِ السُّؤَالِ.',
         table=[['huge', 'ضَخْمٌ، كَبِيرٌ جِدًّا'], ['brand new', 'جَدِيدٌ تَمَامًا'], ['telescope', 'مِنْظَارٌ نَرَى بِهِ النُّجُومَ'],
                ['roof window', 'نَافِذَةٌ فِي السَّقْفِ']]),
    old('u4l3', 'e1', guided=True, hint='[[ابْحَثْ|ابْحَثِي]] عَنْ rooms فِي الْجُمْلَةِ.', covers=['p19.7.a.1', 'p19.7.s1', 'p19.7.s2']),
    old('u4l3', 'e2', bridge='مَاذَا تَفْعَلُ الْعَائِلَةُ فِي غُرْفَةِ الْجُلُوسِ؟', covers=['p19.7.a.2', 'p19.7.s3']),
    old('u4l3', 'e3', bridge='جُمْلَةُ telescope تَأْتِي بَعْدَ كَلَامِهَا عَنْ أَيِّ غُرْفَةٍ؟', covers=['p19.7.a.3', 'p19.7.s5']),
    old('u4l3', 'e4', covers=['p19.7.s6', 'p19.7.s7', 'p19.7.s8']),
    mc("What colour is Linda's bedroom?", ['blue', 'green', 'white'], 'My bedroom is blue.', id='n15', passage=LINDA3,
       instruction=READ_CHOOSE, bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ My bedroom is.', covers=['p19.7.s4']),
    old('u4l3', 'e5', bridge='ثَلَاثٌ مِنْهَا تَصِفُ الْأَشْيَاءَ، وَوَاحِدَةٌ اسْمُ شَيْءٍ.', covers=['p19.7.b.1']),
    old('u4l3', 'e6', bridge='ثَلَاثٌ مِنْهَا أَمَاكِنُ نَسْكُنُهَا.', covers=['p19.7.b.2']),
    wbank(['My', 'dream', 'house', 'is', ['very big.', 'small.', 'blue.']], ['are'], 'house مُفْرَدٌ، فَنَقُولُ is.', id='n16',
          personal=True, given=2, bridge='house مُفْرَدٌ.', covers=['p20.10.1', 'p19.6.a']),
    wbank(['It', 'has', ['many rooms.', 'a big garden.', 'a big kitchen.']], ['have'], 'it مُفْرَدٌ، فَنَقُولُ It has.', id='n17',
          personal=True, given=1, bridge='it مُفْرَدٌ: has لَا have.', covers=['p20.10.2']),
    wbank(['There', 'are', ['three', 'four', 'five', 'six'], 'rooms', 'in', 'my', 'house.'], ['is'],
          'rooms جَمْعٌ، فَنَقُولُ There are.', id='n18', personal=True, given=2, bridge='rooms جَمْعٌ.', covers=['p19.6.b']),
])
with_src(u4_l3, 'ص 19، تمرين 7', {'n16': 'ص 20، تمرين 10', 'n17': 'ص 20، تمرين 10', 'n18': 'ص 19، تمرين 6'})

u4 = dict(u4, inventory=INV4, lessons=[u4_l1, u4_l2, u4_l4, u4_l3])

# ====================== الوحدة ٥: School Subjects (ص 21–23) ======================
INV5 = [
    inv('p21.1', 'Listen and number (school subjects).'), inv('p21.2', 'Listen again and repeat.'),
    inv('p21.3.1', 'What is your favourite subject?'), inv('p21.3.2', 'My favourite subject is English.'),
    inv('p21.3.3', 'My favourite subject is ...'), inv('p21.3.4', 'I am good at art.'), inv('p21.3.5', 'I love history.'),
    inv('p21.3.6', 'I like Maths.'),
    inv('p22.4.1', 'History is great.'), inv('p22.4.2', 'English is easy.'), inv('p22.4.3', "Maths isn't difficult."),
    inv('p22.4.4', "Arabic isn't boring."), inv('p22.4.5', 'Art is interesting.'),
    inv('p22.5.1', 'boring = not interesting in any way'), inv('p22.5.2', 'useful = helping you to do what you want'),
    inv('p22.5.3', "great = having an effect on people's lives",
        excluded='تَعْرِيفُ الْكِتَابِ لِـ great غَيْرُ دَقِيقٍ (great تَعْنِي رَائِعًا)، فَلَا نُعَلِّمُهُ؛ وَ great مُمَارَسَةٌ بِمَعْنَاهَا الصَّحِيحِ.'),
    inv('p22.5.4', 'difficult = not easy to do'),
    inv('p22.6.s1', "Hello, I'm Ali."), inv('p22.6.s2', "I'm going to tell you about my school subjects."),
    inv('p22.6.s3', 'I like English and Arabic very much, they are very easy.'),
    inv('p22.6.s4', 'But my favourite subject is geography, it is quite useful.'),
    inv('p22.6.s5', 'Science is very interesting for me.'), inv('p22.6.s6', "I also love history, it's great and important."),
    inv('p22.6.s7', "Maths isn't difficult and I like it."), inv('p22.6.s8', 'Music class and sports are fun but I am not good at art.'),
    inv('p22.6.a.0', "English isn't difficult for Ali. ✓"), inv('p22.6.a.1', 'He is not good at art.'),
    inv('p22.6.a.2', "Ali's favourite subject is Science."), inv('p22.6.a.3', 'Music class is boring for Ali.'),
    inv('p22.6.a.4', "He doesn't like Maths."), inv('p22.6.b', 'Read and match: Fun | Easy | Interesting | Useful'),
    inv('p23.L.1', "What's your favourite subject?"), inv('p23.L.2', 'My favourite subject is art'), inv('p23.L.3', 'I love Arabic'),
    inv('p23.L.4', 'I like history'), inv('p23.L.5', 'I am good at maths'), inv('p23.L.6', 'Geography is interesting'),
    inv('p23.L.7', 'Sports is fun',
        excluded='الْكِتَابُ يَكْتُبُ Sports is fun، وَفِي نَصِّ عَلِيٍّ sports are fun؛ فَلَا نَبْنِي سُؤَالًا يَرْفُضُ إِحْدَاهُمَا.'),
    inv('p23.L.8', 'Science is useful'),
    inv('p23.7.1', 'is / geography / favourite / subject / My.'), inv('p23.7.2', 'good / am / English / at / I.'),
    inv('p23.7.3', 'is / useful / science.'),
    inv('p23.8.1', 'I like ...'), inv('p23.8.2', 'My favourite subject is ...'), inv('p23.8.3', '... is interesting.'),
    inv('p23.8.4', '... is difficult.'), inv('p23.8.5', 'I love ...'), inv('p23.8.6', 'I am good at ...'),
]

u5_l1 = lesson('u5l1', 'My Subjects', [
    tell('t1', 'الْمَوَادُّ الدِّرَاسِيَّةُ', 'نَتَعَلَّمُ أَسْمَاءَ الْمَوَادِّ الَّتِي نَدْرُسُهَا.',
         table=[['Arabic', 'الْعَرَبِيَّةُ'], ['English', 'الْإِنْكِلِيزِيَّةُ'], ['Maths', 'الرِّيَاضِيَّاتُ'], ['Science', 'الْعُلُومُ'],
                ['History', 'التَّارِيخُ'], ['Geography', 'الْجُغْرَافِيَةُ'], ['Art', 'الرَّسْمُ'], ['Music', 'الْمُوسِيقَا'], ['Sports', 'الرِّيَاضَةُ']],
         covers=['p21.1', 'p21.2']),
    old('u5l1', 'e1', covers=['p21.1', 'p21.2']),
    old('u5l1', 'e2', bridge='[[اسْتَمِعْ|اسْتَمِعِي]] مَرَّةً أُخْرَى إِلَى بِدَايَةِ الْكَلِمَةِ.', covers=['p21.2']),
    tell('t2', 'نَتَحَدَّثُ عَنْ مَوَادِّنَا', 'نَسْأَلُ عَنِ الْمَادَّةِ الْمُفَضَّلَةِ، وَنَقُولُ مَا نُحِبُّ وَمَا نُتْقِنُ.',
         examples=[["What's your **favourite** subject?", 'مَا مَادَّتُك الْمُفَضَّلَة؟'], ['My favourite subject **is** art.', 'مَادَّتِي الْمُفَضَّلَةُ الرَّسْمُ.'],
                   ['I **love** Arabic.', 'أُحِبُّ الْعَرَبِيَّةَ كَثِيرًا.'], ['I **like** history.', 'أُحِبُّ التَّارِيخَ.'],
                   ['I am good **at** maths.', '[[أَنَا مَاهِرٌ|أَنَا مَاهِرَةٌ]] فِي الرِّيَاضِيَّاتِ.']],
         warn=warn('I am good at art.', 'I am good in art.'), covers=['p23.L.1', 'p23.L.2', 'p23.L.3', 'p23.L.4', 'p23.L.5']),
    show('s1', 'نَبْنِي الْجُمْلَةَ خُطْوَةً خُطْوَةً', [
        ['subject', 'مَادَّةٌ.'],
        ['**favourite** subject', 'مَادَّةٌ مُفَضَّلَةٌ: الصِّفَةُ قَبْلَ الِاسْمِ.'],
        ['**My** favourite subject', 'مَادَّتِي الْمُفَضَّلَةُ.'],
        ['My favourite subject **is** Science.', 'ثُمَّ is، ثُمَّ اسْمُ الْمَادَّةِ.']],
        warn=warn('My favourite subject is Science.', 'My favourite subject Science.')),
    old('u5l1', 'e3', guided=True, hint='الْكَلِمَةُ النَّاقِصَةُ مَعْنَاهَا «مَادَّةٌ».', covers=['p21.3.2']),
    old('u5l1', 'e4', bridge='بَعْدَ good يَأْتِي حَرْفٌ صَغِيرٌ.', covers=['p21.3.4', 'p23.L.5']),
    old('u5l1', 'e5', bridge='السُّؤَالُ عَنِ الْمَادَّةِ الْمُفَضَّلَةِ.', covers=['p21.3.1', 'p23.L.1', 'p23.L.2']),
    wbank(['I', 'love', 'history.'], ['loves'], 'مَعَ I لَا نُضِيفُ s: I love.', id='n1', bridge='مَعَ I لَا نُضِيفُ s.', covers=['p21.3.5']),
    wbank(['I', 'like', 'Maths.'], ['likes'], 'مَعَ I لَا نُضِيفُ s: I like.', id='n2', bridge='مَعَ I لَا نُضِيفُ s.', covers=['p21.3.6']),
    old('u5l1', 'e6', covers=['p22.5.1', 'p22.5.2', 'p22.5.4']),
    old('u5l1', 'e7', bridge='English مَادَّةٌ وَاحِدَةٌ.', covers=['p22.4.2']),
])
with_src(u5_l1, 'ص 21، تمرين 3', {'t1': 'ص 21، تمرينا 1 و2', 'e1': 'ص 21، تمرينا 1 و2', 'e2': 'ص 21، تمرينا 1 و2',
                                  't2': "ص 23، LET'S LEARN", 'e6': 'ص 22، تمرين 5', 'e7': 'ص 22، تمرين 4'})

u5_l3 = lesson('u5l3', "It's Easy!", [
    tell('t1', 'نَصِفُ الْمَوَادَّ', "نَصِفُ الْمَادَّةَ بِـ is، وَلِلنَّفْيِ isn't. وَاسْمُ الْمَادَّةِ مُفْرَدٌ.",
         table=[['easy ≠ difficult', 'سَهْلٌ ≠ صَعْبٌ'], ['interesting ≠ boring', 'مُشَوِّقٌ ≠ مُمِلٌّ'], ['useful', 'مُفِيدٌ'],
                ['fun', 'مُمْتِعٌ'], ['great', 'رَائِعٌ']],
         examples=[['History **is** great.', 'التَّارِيخُ رَائِعٌ.'], ["Maths **isn't** difficult.", 'الرِّيَاضِيَّاتُ لَيْسَتْ صَعْبَةً.'],
                   ['Science **is** useful.', 'الْعُلُومُ مُفِيدَةٌ.']],
         warn=warn('English is easy.', 'English are easy.'), covers=['p22.4.1', 'p22.4.3', 'p23.L.8']),
    fill('History ___ great.', ['is', 'are', 'am'], 'History مَادَّةٌ وَاحِدَةٌ، فَنَقُولُ is.', id='n3',
         guided=True, hint='History مَادَّةٌ وَاحِدَةٌ.', bridge='مَادَّةٌ وَاحِدَةٌ أَمْ أَكْثَرُ؟', covers=['p22.4.1']),
    fill('Maths ___ difficult.', ["isn't", 'is'], "Maths isn't difficult = الرِّيَاضِيَّاتُ لَيْسَتْ صَعْبَةً.", id='n4',
         passage='الرِّيَاضِيَّاتُ لَيْسَتْ صَعْبَةً.', instruction=READ_FILL, bridge='[[اقْرَأِ|اقْرَئِي]] الْمَعْنَى فَوْقَ الْجُمْلَةِ.',
         covers=['p22.4.3']),
    wbank(['Arabic', "isn't", 'boring.'], ["aren't"], "Arabic مَادَّةٌ وَاحِدَةٌ، فَنَقُولُ isn't.", id='n5',
          passage='الْعَرَبِيَّةُ لَيْسَتْ مُمِلَّةً.', bridge='Arabic مَادَّةٌ وَاحِدَةٌ.', covers=['p22.4.4']),
    fill('Art ___ interesting.', ['is', 'are', 'am'], 'Art مَادَّةٌ وَاحِدَةٌ، فَنَقُولُ is.', id='n6',
         bridge='Art مَادَّةٌ وَاحِدَةٌ.', covers=['p22.4.5']),
    sortx(['is', 'are'], [('English', 'is'), ('Maths', 'is'), ('Science', 'is'), ('History', 'is'),
                          ('English and Arabic', 'are'), ('Music and sports', 'are')],
          'الْمَادَّةُ الْوَاحِدَةُ مَعَ is، وَالْمَادَّتَانِ مَعَ are.', id='n7', bridge='مَادَّةٌ وَاحِدَةٌ أَمْ مَادَّتَانِ؟',
          covers=['p22.4.2']),
    mc('What is the opposite of easy?', ['difficult', 'boring', 'useful'], 'difficult = not easy to do.', id='n8',
       bridge='[[فَكِّرْ|فَكِّرِي]]: مَا عَكْسُ «سَهْلٍ»؟', covers=['p22.5.4']),
    order(['Science', 'is', 'useful.'], instruction=ORDER_SENT, id='n9', bridge='تَبْدَأُ بِاسْمِ الْمَادَّةِ.', covers=['p23.7.3', 'p23.L.8']),
    wbank(['Geography', 'is', 'interesting.'], ['are'], 'Geography مَادَّةٌ وَاحِدَةٌ.', id='n10',
          bridge='Geography مَادَّةٌ وَاحِدَةٌ.', covers=['p23.L.6']),
])
with_src(u5_l3, 'ص 22، تمرين 4', {'n8': 'ص 22، تمرين 5', 'n9': 'ص 23، تمرين 7', 'n10': "ص 23، LET'S LEARN"})

u5_l2 = lesson('u5l2', "Ali's Subjects", [
    tell('t1', 'نَصُّ عَلِيٍّ',
         'يُخْبِرُنَا عَلِيٌّ عَنْ مَوَادِّهِ، وَيَصِفُ كُلَّ مَادَّةٍ بِصِفَةٍ. [[ابْحَثْ|ابْحَثِي]] فِي النَّصِّ عَنِ اسْمِ الْمَادَّةِ، فَالصِّفَةُ قَرِيبَةٌ مِنْهُ.',
         examples=[["Hello, I'm Ali.", 'مَرْحَبًا، أَنَا عَلِيٌّ.'], ["I'm going to tell you about my school subjects.", 'سَأُخْبِرُكُمْ عَنْ مَوَادِّي الدِّرَاسِيَّةِ.']],
         covers=['p22.6.s1', 'p22.6.s2']),
    old('u5l2', 'e1', guided=True, hint='[[ابْحَثْ|ابْحَثِي]] عَنْ English فِي النَّصِّ.', covers=['p22.6.a.0', 'p22.6.s3']),
    old('u5l2', 'e2', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ art فِي آخِرِ النَّصِّ.', covers=['p22.6.a.1', 'p22.6.s8']),
    old('u5l2', 'e3', bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ favourite فِي النَّصِّ.', covers=['p22.6.a.2', 'p22.6.s4']),
    old('u5l2', 'e4', bridge='مَاذَا يَقُولُ عَنْ Music class؟', covers=['p22.6.a.3']),
    old('u5l2', 'e5', bridge='[[اقْرَأِ|اقْرَئِي]] الْجُمْلَةَ الَّتِي فِيهَا Maths.', covers=['p22.6.a.4', 'p22.6.s7']),
    old('u5l2', 'e6', covers=['p22.6.b', 'p22.6.s5']),
    mc('What does Ali say about history?', ["It's great and important.", "It's boring.", "It isn't useful."],
       "I also love history, it's great and important.", id='n11', passage=ALI, instruction=READ_CHOOSE,
       bridge='[[ابْحَثْ|ابْحَثِي]] عَنْ history فِي النَّصِّ.', covers=['p22.6.s6']),
    old('u5l2', 'e7', bridge='تَبْدَأُ بِـ My favourite.', covers=['p23.7.1']),
    old('u5l2', 'e8', bridge='تَبْدَأُ بِـ I am.', covers=['p23.7.2']),
])
with_src(u5_l2, 'ص 22، تمرين 6', {'e7': 'ص 23، تمرين 7', 'e8': 'ص 23، تمرين 7'})

u5_l4 = lesson('u5l4', 'My Subjects and Me', [
    tell('t1', 'أَكْتُبُ عَنْ مَوَادِّي', 'نَكْتُبُ جُمَلًا قَصِيرَةً عَنِ الْمَوَادِّ الَّتِي نُحِبُّهَا.',
         examples=[['I like **Science**.', 'أُحِبُّ الْعُلُومَ.'], ['My favourite subject is **Arabic**.', 'مَادَّتِي الْمُفَضَّلَةُ الْعَرَبِيَّةُ.'],
                   ['**Maths** is interesting.', 'الرِّيَاضِيَّاتُ مُشَوِّقَةٌ.']]),
    wbank(['I', 'like', ['Arabic.', 'English.', 'Maths.', 'Science.', 'Art.']], ['likes'], 'مَعَ I نَقُولُ like.', id='n12',
          personal=True, given=1, bridge='مَعَ I لَا نُضِيفُ s.', covers=['p23.8.1']),
    wbank(['My', 'favourite', 'subject', 'is', ['Arabic.', 'English.', 'Maths.', 'Science.', 'History.']], None,
          'My favourite subject is + اسْمُ الْمَادَّةِ.', id='n13', personal=True, given=3,
          bridge='بَعْدَ subject تَأْتِي is.', covers=['p23.8.2', 'p21.3.3']),
    wbank([['Science', 'Art', 'History', 'Geography'], 'is', 'interesting.'], ['are'], 'الْمَادَّةُ الْوَاحِدَةُ مَعَ is.', id='n14',
          personal=True, bridge='[[اخْتَرْ|اخْتَارِي]] مَادَّةً وَاحِدَةً، ثُمَّ is.', covers=['p23.8.3']),
    wbank([['Maths', 'English', 'Geography'], 'is', 'difficult.'], ['are'], 'الْمَادَّةُ الْوَاحِدَةُ مَعَ is.', id='n15',
          personal=True, bridge='[[اخْتَرْ|اخْتَارِي]] مَادَّةً وَاحِدَةً، ثُمَّ is.', covers=['p23.8.4']),
    wbank(['I', 'love', ['Arabic.', 'Music.', 'Sports.', 'Art.']], ['loves'], 'مَعَ I نَقُولُ love.', id='n16',
          personal=True, given=1, bridge='مَعَ I لَا نُضِيفُ s.', covers=['p23.8.5']),
    wbank(['I', 'am', 'good', 'at', ['maths.', 'art.', 'English.', 'Arabic.']], ['in'], 'نَقُولُ good at.', id='n17',
          personal=True, given=2, bridge='بَعْدَ good نَقُولُ at.', covers=['p23.8.6']),
])
with_src(u5_l4, 'ص 23، تمرين 8')

u5 = dict(u5, inventory=INV5, lessons=[u5_l1, u5_l3, u5_l2, u5_l4])
