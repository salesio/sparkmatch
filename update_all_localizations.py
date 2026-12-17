# -*- coding: utf-8 -*-
import sys, os, re

sys.stdout.reconfigure(encoding='utf-8')

# Read build_full_translations.py for base translations
with open('build_full_translations.py', 'r', encoding='utf-8') as f:
    code = f.read()

languages = ['en', 'pt', 'fr', 'es', 'zu', 'xh', 'af', 'sn', 'sw', 'zh']
data = {lang: {} for lang in languages}

# Parse base language blocks
for lang in languages:
    pattern = rf"'{lang}':\s*\{{([\s\S]*?)\n\s*\}},"
    matches = re.findall(pattern, code)
    for block in matches:
        lines = block.splitlines()
        current_key = None
        current_val_lines = []
        for line in lines:
            m = re.match(r"^\s*\'([a-zA-Z0-9_]+)\':\s*(.*)$", line)
            if m:
                if current_key:
                    raw = "\n".join(current_val_lines).strip()
                    if raw.endswith(','):
                        raw = raw[:-1].strip()
                    if (raw.startswith("'") and raw.endswith("'")) or (raw.startswith('"') and raw.endswith('"')):
                        raw = raw[1:-1]
                    raw = re.sub(r"['\",\s]+$", "", raw) if raw.endswith("',") or raw.endswith('",') else raw
                    raw = raw.replace(r"\'", "'").replace(r'\"', '"')
                    data[lang][current_key] = raw.strip()
                current_key = m.group(1)
                current_val_lines = [m.group(2)]
            elif current_key is not None:
                if line.strip():
                    current_val_lines.append(line)
        if current_key:
            raw = "\n".join(current_val_lines).strip()
            if raw.endswith(','):
                raw = raw[:-1].strip()
            if (raw.startswith("'") and raw.endswith("'")) or (raw.startswith('"') and raw.endswith('"')):
                raw = raw[1:-1]
            raw = re.sub(r"['\",\s]+$", "", raw) if raw.endswith("',") or raw.endswith('",') else raw
            raw = raw.replace(r"\'", "'").replace(r'\"', '"')
            data[lang][current_key] = raw.strip()

# Import notification keys if available
try:
    import apply_notification_localization
    for k, v_map in apply_notification_localization.notification_keys_data.items():
        for lang in languages:
            data[lang][k] = v_map.get(lang, v_map['en'])
except Exception as e:
    print(f"Notice: {e}")

# Extended Domain Dictionaries for all 10 Languages
domain_keys = {
    # 1. Welcome Screen
    'welcome_slide1_badge': {
        'en': '💖 Authentic Dating & Real Connections',
        'pt': '💖 Encontros Autênticos & Conexões Reais',
        'fr': '💖 Rencontres authentiques & vraies connexions',
        'es': '💖 Citas auténticas y conexiones reales',
        'zu': '💖 Ukuphola Kwangempela & Ukuxhumana Kwangempela',
        'xh': '💖 Ukuthandana Kokwenyani & Unxibelelwano Lokwenyani',
        'af': '💖 Outentieke Afsprake & Werklike Verbindings',
        'sn': '💖 Kufambidzana Kwechokwadi & Kubatana chaiko',
        'sw': '💖 Miadi ya Kweli & Miunganisho ya Dhati',
        'zh': '💖 真诚交友与真实心动',
    },
    'welcome_slide1_title': {
        'en': 'Ignite Genuine Sparks ✨',
        'pt': 'Acende Faíscas Autênticas ✨',
        'fr': 'Allumez de vraies étincelles ✨',
        'es': 'Enciende chispas auténticas ✨',
        'zu': 'Basa Izinhlansi Zangempela ✨',
        'xh': 'Layita Iintlantsi Zokwenyani ✨',
        'af': 'Ontbrand Outentieke Vonke ✨',
        'sn': 'Batidza Kupenya Kwechokwadi ✨',
        'sw': 'Washa Cheche za Kweli ✨',
        'zh': '点燃真挚的心动火花 ✨',
    },
    'welcome_slide1_sub': {
        'en': 'Connect with real, verified singles looking for authentic romance, deep conversations, and memorable moments.',
        'pt': 'Conecta-te com solteiros reais e verificados à procura de romance autêntico, conversas profundas e momentos inesquecíveis.',
        'fr': 'Connectez-vous avec des célibataires vérifiés à la recherche d’un amour authentique, de conversations enrichissantes et de moments inoubliables.',
        'es': 'Conéctate con solteros verificados que buscan romance auténtico, conversaciones profundas y momentos inolvidables.',
        'zu': 'Xhumana nabangashadile bangempela abafuna uthando lwangempela, izingxoxo ezijulile nezikhathi ezingenakulibaleka.',
        'xh': 'Qhagamshela nabantu abangatshatanga bokwenyani abafuna uthando lokwenyani, iincoko ezinzulu namaxesha angalibalekiyo.',
        'af': 'Verbind met regte, geverifieerde enkellopendes wat soek na outentieke romanse, diep gesprekke en onvergeetlike oomblikke.',
        'sn': 'Batana nevasina kuroora vechokwadi vari kutsvaga rudo rwechokwadi, nhaurirano dzakadzama nenguva dzisingakanganwiki.',
        'sw': 'Ungana na waseja halisi waliothibitishwa wanaotafuta mapenzi ya kweli, mazungumzo ya kina na nyakati zisizosahaulika.',
        'zh': '与已通过认证的真实优质单身人士相遇，开启浪漫真挚的心灵对话与难忘时刻。',
    },
    'welcome_slide2_badge': {
        'en': '📍 Local Connections & Global Reach',
        'pt': '📍 Conexões Locais & Alcance Global',
        'fr': '📍 Connexions locales & portée mondiale',
        'es': '📍 Conexiones locales y alcance global',
        'zu': '📍 Ukuxhumana Kwendawo & Ukufinyelela Emhlabeni',
        'xh': '📍 Unxibelelwano Lwasekuhlaleni & Ukufikelela Kwihlabathi',
        'af': '📍 Plaaslike Verbindings & Wêreldwye Bereik',
        'sn': '📍 Kubatana Kwezvemunyika & Kusvika Pasi Rose',
        'sw': '📍 Miunganisho ya Ndani & Ufikiaji wa Kimataifa',
        'zh': '📍 同城相遇与跨国连结',
    },
    'welcome_slide2_title': {
        'en': 'Global Dating & Meaningful Connections 🌍',
        'pt': 'Encontros Globais & Conexões com Significado 🌍',
        'fr': 'Rencontres mondiales & connexions enrichissantes 🌍',
        'es': 'Citas globales y conexiones significativas 🌍',
        'zu': 'Ukuphola Komhlaba & Ukuxhumana Okunenjongo 🌍',
        'xh': 'Ukuthandana Kwehlabathi & Unxibelelwano Olunentsingiselo 🌍',
        'af': 'Wêreldwye Afsprake & Betekenisvolle Verbindings 🌍',
        'sn': 'Kufambidzana Kwepasi Rose & Kubatana Kune Chirevo 🌍',
        'sw': 'Miadi ya Ulimwengu & Miunganisho Yenye Maana 🌍',
        'zh': '全球交友与深度灵魂共鸣 🌍',
    },
    'welcome_slide2_sub': {
        'en': 'Discover incredible singles in your city or connect with authentic people across the world.',
        'pt': 'Descobre solteiros incríveis na tua cidade ou conecta-te com pessoas autênticas por todo o mundo.',
        'fr': 'Découvrez des célibataires exceptionnels dans votre ville ou connectez-vous avec des personnes du monde entier.',
        'es': 'Descubre solteros increíbles en tu ciudad o conéctate con personas auténticas de todo el mundo.',
        'zu': 'Thola abangashadile abahle edolobheni lakho noma xhumana nabantu bangempela emhlabeni jikelele.',
        'xh': 'Fumana abantu abangatshatanga abamangalisayo kwisixeko sakho okanye qhagamshela nabantu bokwenyani kwihlabathi liphela.',
        'af': 'Ontdek wonderlike enkellopendes in jou stad of verbind met opregte mense regoor die wêreld.',
        'sn': 'Wana vasina kuroora vanoshamisa muguta mako kana kubatana nevanhu vechokwadi pasi rose.',
        'sw': 'Gundua waseja wa ajabu katika jiji lako au ungana na watu wa kweli kote ulimwenguni.',
        'zh': '在你的同城探寻心仪的 TA，或与跨越国界的有趣灵魂开启真挚连结。',
    },
    'welcome_slide3_badge': {
        'en': '✨ Over 10,000 Daily Sparks',
        'pt': '✨ Mais de 10.000 Conexões Diárias',
        'fr': '✨ Plus de 10 000 étincelles quotidiennes',
        'es': '✨ Más de 10.000 chispas diarias',
        'zu': '✨ Izinhlansi Ezingaphezu Kuka-10,000 Nsuku Zonke',
        'xh': '✨ Iintlantsi Ezingaphaya Kwe-10,000 Yonke Imihla',
        'af': '✨ Meer As 10 000 Daaglikse Vonke',
        'sn': '✨ Kupenya Kunopfuura 10,000 Zuva Nezuva',
        'sw': '✨ Zaidi ya Cheche 10,000 Kila Siku',
        'zh': '✨ 每日超过 10,000+ 次心动配对',
    },
    'welcome_slide3_title': {
        'en': 'Instant Spark & Real-Time Chats 🔥',
        'pt': 'Faísca Instantânea & Conversas em Tempo Real 🔥',
        'fr': 'Étincelle instantanée & discussions en direct 🔥',
        'es': 'Chispa instantánea y chats en tiempo real 🔥',
        'zu': 'Inhlansi Esheshayo Nezingxoxo Zesikhathi Sangempela 🔥',
        'xh': 'Intlantsi Ekhawulezileyo Neencoko Zexesha Lokwenyani 🔥',
        'af': 'Kitsvonk & Intydse Kletskamers 🔥',
        'sn': 'Kupenya Kwechimbichimbi & Nhaurirano Dzezvino 🔥',
        'sw': 'Cheche ya Papo Hapo & Gumzo za Moja kwa Moja 🔥',
        'zh': '即时心动与即时畅聊 🔥',
    },
    'welcome_slide3_sub': {
        'en': 'Send likes, spark conversations, and transform genuine interest into unforgettable relationships.',
        'pt': 'Envia gostos, inicia conversas e transforma o interesse mútuo em relacionamentos inesquecíveis.',
        'fr': 'Envoyez des likes, lancez des conversations et transformez un intérêt mutuel en relations inoubliables.',
        'es': 'Envía likes, inicia conversaciones y transforma el interés mutuo en relaciones inolvidables.',
        'zu': 'Thumela ukuthanda, qala izingxoxo futhi uguqule intshisekelo yangempela ibe ubudlelwano obungenakulibaleka.',
        'xh': 'Thumela ukuthanda, qalisa iincoko uze uguqule umdla wokwenyani ube lulwalamano olungalibalekiyo.',
        'af': 'Stuur laaiks, begin gesprekke en omskep opregte belangstelling in onvergeetlike verhoudings.',
        'sn': 'Tumira zvido, tanga nhaurirano uye shandura kufarira kwechokwadi kuva hukama husingakanganwiki.',
        'sw': 'Tuma likes, anzisha mazungumzo na ubadilishe nia ya kweli kuwa uhusiano usiosahaulika.',
        'zh': '发送点赞心动、开启热烈畅聊，将彼此的好感转化为难忘真切的甜蜜恋爱。',
    },
    'welcome_terms_notice': {
        'en': 'By continuing, you agree to SparkMatch Terms of Service & Privacy Policy 🛡️',
        'pt': 'Ao continuar, concordas com os Termos de Serviço e Política de Privacidade do Dá Match 🛡️',
        'fr': 'En continuant, vous acceptez les Conditions d’utilisation et la Politique de confidentialité de SparkMatch 🛡️',
        'es': 'Al continuar, aceptas los Términos de Servicio y la Política de Privacidad de SparkMatch 🛡️',
        'zu': 'Ngokuqhubeka, uvumelana Nemigomo Yesevisi Nenqubomgomo Yobumfihlo ye-SparkMatch 🛡️',
        'xh': 'Ngokuqhubeka, uyavumelana neMigaqo yeNkonzo kunye noMgaqo-nkqubo waBucala weSparkMatch 🛡️',
        'af': 'Deur voort te gaan, stem jy in tot SparkMatch se Diensbepalings & Privaatheidsbeleid 🛡️',
        'sn': 'Nekuenderera mberi, unobvuma Mirairo yeBasa neMutemo weChakavanzika weSparkMatch 🛡️',
        'sw': 'Kwa kuendelea, unakubaliana na Masharti ya Huduma na Sera ya Faragha ya SparkMatch 🛡️',
        'zh': '继续操作即表示您同意 SparkMatch 服务条款与隐私政策 🛡️',
    },

    # 2. Bios & Profiles (Occupations, Students, Seeder Bios)
    'bio_founder': {
        'en': 'Super Admin & Founder of SparkMatch 👑. Connecting authentic people across the global community!',
        'pt': 'Super Admin e Fundador do SparkMatch 👑. Conectando pessoas autênticas pela comunidade global!',
        'fr': 'Super Admin et Fondateur de SparkMatch 👑. Connecter des personnes authentiques à travers la communauté mondiale !',
        'es': '¡Super Admin y Fundador de SparkMatch 👑. Conectando personas auténticas en la comunidad global!',
        'zu': 'U-Super Admin Nomsubathi we-SparkMatch 👑. Ukuxhumanisa abantu bangempela emphakathini womhlaba!',
        'xh': 'Umlawuli Omkhulu Nomseki weSparkMatch 👑. Ukudibanisa abantu bokwenyani kuluntu lwehlabathi!',
        'af': 'Super Admin & Stigter van SparkMatch 👑. Verbind opregte mense oor die wêreldwye gemeenskap!',
        'sn': 'Super Admin & Muvambi weSparkMatch 👑. Kubatanidza vanhu vechokwadi munharaunda yepasi rose!',
        'sw': 'Msimamizi Mkuu na Mwanzilishi wa SparkMatch 👑. Kuunganisha watu wa kweli kupitia jumuiya ya kimataifa!',
        'zh': 'SparkMatch 超级管理员与创始人 👑。在连接全球真实而美好的心动！'
    },
    'bio_student': {
        'en': 'University Student 🎓',
        'pt': 'Estudante universitário 🎓',
        'fr': 'Étudiant universitaire 🎓',
        'es': 'Estudiante universitario 🎓',
        'zu': 'Umfundi wasenyuvesi 🎓',
        'xh': 'Umfundi weyunivesithi 🎓',
        'af': 'Universiteitstudent 🎓',
        'sn': 'Mudzidzi wekuYunivhesiti 🎓',
        'sw': 'Mwanafunzi wa Chuo Kikuu 🎓',
        'zh': '大学在读生 🎓',
    },
    'bio_student_med': {
        'en': 'Medical Student 🩺',
        'pt': 'Estudante de Medicina 🩺',
        'fr': 'Étudiant en médecine 🩺',
        'es': 'Estudiante de Medicina 🩺',
        'zu': 'Umfundi Wezokwelapha 🩺',
        'xh': 'Umfundi Wezamayeza 🩺',
        'af': 'Mediese Student 🩺',
        'sn': 'Mudzidzi weChiremba 🩺',
        'sw': 'Mwanafunzi wa Udaktari 🩺',
        'zh': '医科在读生 🩺',
    },
    'bio_student_law': {
        'en': 'Law Student ⚖️',
        'pt': 'Estudante de Direito ⚖️',
        'fr': 'Étudiant en droit ⚖️',
        'es': 'Estudiante de Derecho ⚖️',
        'zu': 'Umfundi Wezomthetho ⚖️',
        'xh': 'Umfundi Wezomthetho ⚖️',
        'af': 'Regstudent ⚖️',
        'sn': 'Mudzidzi weMutemo ⚖️',
        'sw': 'Mwanafunzi wa Sheria ⚖️',
        'zh': '法学在读生 ⚖️',
    },
    'bio_student_eng': {
        'en': 'Engineering Student 💻',
        'pt': 'Estudante de Engenharia 💻',
        'fr': 'Étudiant en ingénierie 💻',
        'es': 'Estudiante de Ingeniería 💻',
        'zu': 'Umfundi Wezobunjiniyela 💻',
        'xh': 'Umfundi Wezobunjineli 💻',
        'af': 'Ingenieurstudent 💻',
        'sn': 'Mudzidzi weUinjiniya 💻',
        'sw': 'Mwanafunzi wa Uhandisi 💻',
        'zh': '工科在读生 💻',
    },
    'bio_amina': {
        'en': 'Interior Architect 🎨. Loving Marrabenta energy, sunset Costa do Sol evenings with grilled prawns and authentic chats.',
        'pt': 'Arquiteta de Interiores 🎨. Amo a energia do Marrabenta, fins de tarde na Costa do Sol com camarão grelhado e boa conversa.',
        'fr': 'Architecte d’intérieur 🎨. J’aime l’énergie de la Marrabenta, les couchers de soleil à la Costa do Sol et les vraies conversations.',
        'es': 'Arquitecta de interiores 🎨. Me encanta la energía de la Marrabenta, los atardeceres en Costa do Sol y las buenas conversaciones.',
        'zu': 'Umakhi Wangaphakathi 🎨. Ngithanda amandla e-Marrabenta, ukushona kwelanga e-Costa do Sol nezingxoxo ezimnandi.',
        'xh': 'Umyili Wezangaphakathi 🎨. Ndithanda amandla e-Marrabenta, ukutshona kwelanga e-Costa do Sol neencoko ezimnandi.',
        'af': 'Binnenshuise Argitek 🎨. Lief vir Marrabenta-energie, sonsondergange by Costa do Sol en goeie geselsies.',
        'sn': 'Mugadziri weZvemukati 🎨. Ndinoda simba reMarrabenta, kuvira kwezuva kuCosta do Sol nenhaurirano dzechokwadi.',
        'sw': 'Mbunifu wa Ndani 🎨. Napenda nguvu ya Marrabenta, machweo ya Costa do Sol na mazungumzo ya kweli.',
        'zh': '室内建筑师 🎨。热爱马拉本塔音乐的活力、阳光海岸的日落烤虾以及真挚温暖的长谈。',
    },
    'bio_kiara': {
        'en': 'Fashion Designer 👗. Passionate about Semba and Kizomba on weekends, Luanda Island sunsets, and genuine connections.',
        'pt': 'Designer de Moda 👗. Apaixonada por Semba e Kizomba ao fim de semana, pôr do sol na Ilha de Luanda e encontros genuínos.',
        'fr': 'Créatrice de mode 👗. Passionnée par le Semba et la Kizomba le week-end, le coucher de soleil à l’Ilha de Luanda et les rencontres authentiques.',
        'es': 'Diseñadora de moda 👗. Apasionada por el Semba y la Kizomba los fines de semana, el atardecer en la Ilha de Luanda y los encuentros genuinos.',
        'zu': 'Umklami Wezemfashini 👗. Ngithanda i-Semba ne-Kizomba ngempelasonto, ukushona kwelanga e-Luanda Island nokuxhumana kwangempela.',
        'xh': 'Umyili Weefashoni 👗. Ndithanda i-Semba ne-Kizomba ngeempelaveki, ukutshona kwelanga e-Luanda Island kunye noqhagamshelwano lokwenyani.',
        'af': 'Mode-ontwerper 👗. Passievol oor Semba en Kizomba oor naweke, sonsondergange op Luanda-eiland en egte konneksies.',
        'sn': 'Mugadziri weMafashoni 👗. Ndinoda Semba neKizomba pakupera kwevhiki, kuvira kwezuva paLuanda Island nekubatana kwechokwadi.',
        'sw': 'Mbunifu wa Mitindo 👗. Mwenye shauku ya Semba na Kizomba wikendi, machweo ya Kisiwa cha Luanda na miunganisho ya dhati.',
        'zh': '时装设计师 👗。周末热爱森巴与奇松巴舞、罗安达岛的日落以及真诚的心灵契合。',
    },
    'bio_celma': {
        'en': 'Surgeon Doctor 🩺. Loving the sound of waves at Macuti Beach, morning jogs, and laughing till my stomach hurts.',
        'pt': 'Médica Cirurgiã 🩺. Amante do som do mar na Praia do Macuti, corrida matinal e rir até a barriga doer.',
        'fr': 'Médecin chirurgienne 🩺. Amoureuse du bruit des vagues à la plage de Macuti, du jogging matinal et de rire aux éclats.',
        'es': 'Médica cirujana 🩺. Amante del sonido del mar en la playa de Macuti, el footing matutino y reír hasta que duela la barriga.',
        'zu': 'Udokotela Ohlinzayo 🩺. Ngithanda umsindo wamagagasi e-Macuti Beach, ukugijima ekuseni nokuhleka kuze kube buhlungu isisu.',
        'xh': 'Ugqirha Otyhidayo 🩺. Ndithanda isandi samaza e-Macuti Beach, ukubaleka kusasa nokuhleka kakhulu.',
        'af': 'Chirurg-dokter 🩺. Lief vir die branders by Macuti-strand, oggenddraf en lag tot my maag pyn.',
        'sn': 'Chiremba Anovhiya 🩺. Ndinoda mutsindo wemafungu paMacuti Beach, kumhanya mangwanani nekuseka zvikuru.',
        'sw': 'Daktari wa Upasuaji 🩺. Mpenzi wa sauti ya mawimbi Ufukwe wa Macuti, kukimbia asubuhi na kucheka kwa furaha.',
        'zh': '外科医生 🩺。喜欢马库蒂海滩的涛声、清晨慢跑以及笑到肚子痛的开怀时刻。',
    },
    'bio_weza': {
        'en': 'Hospitality Entrepreneur 🍷. Loving Benguela calmness, grilled fish, and great Lusophone music.',
        'pt': 'Empresária no ramo da restauração 🍷. Adoro a calmaria de Benguela, peixe grelhado e boa música lusófona.',
        'fr': 'Entrepreneure dans la restauration 🍷. J’adore le calme de Benguela, le poisson grillé et la bonne musique lusophone.',
        'es': 'Empresaria de restauración 🍷. Adoro la calma de Benguela, el pescado a la parrilla y la buena música lusófona.',
        'zu': 'Usomabhizinisi wokudlela 🍷. Ngithanda ukuthula kwe-Benguela, inhlanzi eyosiwe nomculo omnandi.',
        'xh': 'Usomashishini wokutyela 🍷. Ndiyakuthanda ukuzola kweBenguela, intlanzi eyojiweyo nomculo omnandi.',
        'af': 'Gasvryheid-entrepreneur 🍷. Lief vir Benguela-kalmte, gebraaide vis en goeie musiek.',
        'sn': 'Muzvinabhizinesi wezvokudya 🍷. Ndinoda kudzikama kweBenguela, hove dzakagochwa nemimhanzi inonakidza.',
        'sw': 'Mjasiriamali wa Migahawa 🍷. Napenda utulivu wa Benguela, samaki wa kuchoma na muziki mzuri.',
        'zh': '餐饮界女企业家 🍷。钟爱本格拉的静谧时光、现烤鲜鱼与迷人的葡语乐韵。',
    },
    'bio_zeneida': {
        'en': 'Journalist & Presenter 🎙️. Big fan of Nacala beaches and the rich cultural heritage of Mozambique Islands.',
        'pt': 'Jornalista & Apresentadora 🎙️. Fã incondicional das praias de Nacala e da riqueza das Ilhas de Moçambique.',
        'fr': 'Journaliste & Présentatrice 🎙️. Grande fan des plages de Nacala et du patrimoine des îles du Mozambique.',
        'es': 'Periodista y presentadora 🎙️. Fan incondicional de las playas de Nacala y la riqueza cultural de las islas de Mozambique.',
        'zu': 'Intatheli Nomethuli 🎙️. Umlandeli omkhulu wamabhishi ase-Nacala namagugu e-Mozambique.',
        'xh': 'Intatheli Nomsasazi 🎙️. Umlandeli omkhulu weelwandle zaseNacala nelifa laseMozambique.',
        'af': 'Joernalis & Aanbieder 🎙️. Groot aanhanger van Nacala-strande en die rykdom van Mosambiek.',
        'sn': 'Mutori wenhau & Muratidzi 🎙️. Muteveri mukuru wemahombekombe eNacala nenhaka yeMozambique.',
        'sw': 'Mwandishi wa Habari & Mtangazaji 🎙️. Shabiki mkubwa wa fuo za Nacala na urithi wa visiwa vya Msumbiji.',
        'zh': '记者与主持人 🎙️。纳卡拉绝美海滩与莫桑比克岛屿深厚历史文化的忠实拥趸。',
    },
    'bio_euridice': {
        'en': 'Landscape Photographer 📸. Passionate about Serra da Leba peaks, mountain fresh air, and hot coffee.',
        'pt': 'Fotógrafa de paisagens 📸. Apaixonada pelas alturas da Leba, ar fresco das montanhas e café quente.',
        'fr': 'Photographe de paysages 📸. Passionnée par les sommets de la Serra da Leba, l’air frais et le café chaud.',
        'es': 'Fotógrafa de paisajes 📸. Apasionada por las cumbres de Serra da Leba, el aire fresco y el café caliente.',
        'zu': 'Umthwebuli Wezindawo 📸. Ngithanda iziqongo ze-Serra da Leba, umoya ohlanzekile nekhofi elishisayo.',
        'xh': 'Umfoti Weendawo 📸. Ndithanda iincopho zaseSerra da Leba, umoya omtsha nekofu eshushu.',
        'af': 'Landskapfotograaf 📸. Passievol oor Serra da Leba-pieke, vars berglug en warm koffie.',
        'sn': 'Mutori weMifananidzo 📸. Ndinoda makomo eSerra da Leba, mhepo yakachena nekofi inopisa.',
        'sw': 'Mpiga Picha wa Mandhari 📸. Mwenye shauku ya milima ya Serra da Leba, hewa safi na kahawa moto.',
        'zh': '风光摄影师 📸。沉醉于莱巴山脉的磅礴险峻、山间清新空气与醇热香浓的咖啡。',
    },
    'bio_catia': {
        'en': 'Cultural Producer 🎶. Morna in the soul, Kizomba on the feet, and ocean breeze.',
        'pt': 'Produtora Cultural 🎶. Morna na alma, Kizomba nos pés e brisa do mar no rosto.',
        'fr': 'Productrice culturelle 🎶. Morna dans l’âme, Kizomba aux pieds et brise marine.',
        'es': 'Productora cultural 🎶. Morna en el alma, Kizomba en los pies y brisa marina.',
        'zu': 'Umkhiqizi Wamasiko 🎶. Morna emphefumulweni, Kizomba ezinyaweni nomoya wolwandle.',
        'xh': 'Umvelisi Wenkcubeko 🎶. Morna emphefumlweni, Kizomba ezinyaweni nomoya wolwandle.',
        'af': 'Kultuurprodusent 🎶. Morna in die siel, Kizomba op die voete en seebriesie.',
        'sn': 'Mugadziri weTsika 🎶. Morna mumweya, Kizomba patsoka nemhepo yegungwa.',
        'sw': 'Mzalishaji wa Utamaduni 🎶. Morna rohoni, Kizomba miguuni na upepo wa bahari.',
        'zh': '文化策展人 🎶。灵魂流淌着莫尔纳情调，足尖跃动着奇松巴节拍，面迎海风拂面。',
    },
    'bio_ines': {
        'en': 'Veterinary Doctor 🐾. Passionate about Fado, Tagus sunsets, and traveling worldwide.',
        'pt': 'Médica veterinária 🐾. Apaixonada por fado, sunsets no Rio Tejo e viajar por todo o mundo.',
        'fr': 'Médecin vétérinaire 🐾. Passionnée par le fado, les couchers de soleil sur le Tage et les voyages.',
        'es': 'Médica veterinaria 🐾. Apasionada por el fado, los atardeceres en el Tajo y viajar por el mundo.',
        'zu': 'Udokotela Wezilwane 🐾. Ngithanda i-Fado, ukushona kwelanga e-Tagus nokuhamba umhlaba wonke.',
        'xh': 'Ugqirha Wezilwanyana 🐾. Ndithanda i-Fado, ukutshona kwelanga e-Tagus nokuhamba ihlabathi.',
        'af': 'Veearts 🐾. Passievol oor fado, sonsondergange oor die Tejo en wêreldreise.',
        'sn': 'Chiremba weMhuka 🐾. Ndinoda fado, kuvira kwezuva kuTagus nekufamba pasi rose.',
        'sw': 'Daktari wa Mifugo 🐾. Mpenzi wa fado, machweo ya Mto Tejo na kusafiri kote duniani.',
        'zh': '兽医医生 🐾。痴迷法朵乐韵、特茹河畔的壮丽落日与环球旅行探索。',
    },
    'bio_beatriz': {
        'en': 'Data Engineer & Beach Athlete 🏖️. High energy, Sunday beach trips, and pure positive vibes! 🚀',
        'pt': 'Engenheira de dados & atleta de praia 🏖️. Funk no talo, praia todo domingo e muita energia positiva! 🚀',
        'fr': 'Ingénieure de données & athlète de plage 🏖️. Musique au max, plage le dimanche et énergie positive ! 🚀',
        'es': 'Ingeniera de datos y atleta de playa 🏖️. Música a tope, playa cada domingo y mucha energía positiva! 🚀',
        'zu': 'Unjiniyela Wezedatha Nomsubathi 🏖️. Umculo omkhulu, ibhishi njalo ngeSonto namandla amahle! 🚀',
        'xh': 'Injineli Yedatha Nembaleki 🏖️. Umculo omnandi, ulwandle rhoqo ngeCawa namandla amakhulu! 🚀',
        'af': 'Data-ingenieur & strandatleet 🏖️. Harde musiek, strand elke Sondag en goeie energie! 🚀',
        'sn': 'Injiniya weData & Mutambi 🏖️. Mimhanzi inorira, gungwa Svondo yega yega nesimba rakanaka! 🚀',
        'sw': 'Mhandisi wa Data & Mwanariadha wa Pwani 🏖️. Muziki mzuri, pwani kila Jumapili na nguvu chanya! 🚀',
        'zh': '大数据工程师与沙滩运动达人 🏖️。劲爆乐声、每周日的阳光海滩与满满正能量！🚀',
    },
    'bio_nayla': {
        'en': 'Marine Biologist 📷. Serenity, green islands, pure coffee, and deep love for biodiversity.',
        'pt': 'Bióloga marinha 📷. Leveza, ilha verde, café puro e amor pela biodiversidade lusófona.',
        'fr': 'Biologiste marine 📷. Sérénité, île verdoyante, café pur et amour pour la biodiversité.',
        'es': 'Bióloga marina 📷. Serenidad, isla verde, café puro y amor por la biodiversidad.',
        'zu': 'Isazi Sezilwandle 📷. Ukuthula, isiqhingi esiluhlaza, ikhofi elihlanzekile nothando lwemvelo.',
        'xh': 'Inzululwazi Yaselwandle 📷. Ukuzola, isiqithi esiluhlaza, ikofu emsulwa nothando lwendalo.',
        'af': 'Mariene bioloog 📷. Kalmte, groen eiland, suiwer koffie en liefde vir biodiversiteit.',
        'sn': 'Nyanzvi yeZvegungwa 📷. Runyararo, chitsuwa chakasvibira, kofi chaiyo nerudo rwechisikigo.',
        'sw': 'Mwanabiolojia wa Bahari 📷. Utulivu, kisiwa cha kijani, kahawa safi na upendo wa bioanuwai.',
        'zh': '海洋生物学家 📷。追求从容宁静、苍翠海岛、纯正黑咖啡与对海洋生态的无限挚爱。',
    },
    'bio_yara': {
        'en': 'Lawyer & Activist 📚. Cultural richness, deep conversations, and sincere smiles.',
        'pt': 'Advogada & Ativista 📚. Riqueza cultural, conversas profundas e sorrisos sinceros.',
        'fr': 'Avocate & Militante 📚. Richesse culturelle, conversations profondes et sourires sincères.',
        'es': 'Abogada y activista 📚. Riqueza cultural, conversaciones profundas y sonrisas sinceras.',
        'zu': 'Ummeli Nesishoshovu 📚. Ingcebo yamasiko, izingxoxo ezijulile nokumamatheka okuqotho.',
        'xh': 'Igqwetha Nentshukumo 📚. Ubutyebi benkcubeko, iincoko ezinzulu noncumo olusulungekileyo.',
        'af': 'Prokureur & Aktivis 📚. Kulturele rykdom, diep gesprekke en opregte glimlagte.',
        'sn': 'Gweta & Murwiri wekodzero 📚. Upfumi hwetsika, nhaurirano dzakadzama nekunyemwerera kwechokwadi.',
        'sw': 'Wakili & Mwanaharakati 📚. Utajiri wa kitamaduni, mazungumzo ya kina na tabasamu za kweli.',
        'zh': '律师与公益倡导者 📚。热爱多元文化底蕴、触及心灵的深刻对话与真挚笑容。',
    },
    'bio_gabriel': {
        'en': 'Civil Engineer & Musician 🎵. Semba lover, great laughs, and globetrotting.',
        'pt': 'Engenheiro civil & músico 🎵. Amante de Semba, boas risadas e viagens pelo mundo.',
        'fr': 'Ingénieur civil & musicien 🎵. Amoureux de Semba, d’éclats de rire et de voyages à travers le monde.',
        'es': 'Ingeniero civil y músico 🎵. Amante del Semba, las buenas risas y los viajes por el mundo.',
        'zu': 'Unjiniyela Wezakhiwo Nomculi 🎵. Ngithanda i-Semba, ukuhleka nokuhamba umhlaba.',
        'xh': 'Injineli Yolwakhiwo Nomculi 🎵. Ndithanda i-Semba, ukuhleka nokuhamba ihlabathi.',
        'af': 'Siviele ingenieur & musikant 🎵. Semba-liefhebber, lekker lag en wêreldreise.',
        'sn': 'Injiniya & Muimbi 🎵. Anoda Semba, kuseka zvakanaka nekufamba pasi rose.',
        'sw': 'Mhandisi wa Ujenzi & Mwanamuziki 🎵. Mpenzi wa Semba, vicheko vizuri na safari za dunia.',
        'zh': '土木工程师与音乐人 🎵。森巴乐狂热爱好者、爽朗爱笑并热衷于环游世界。',
    },
    'bio_connecting': {
        'en': 'Connecting with amazing people! 🌍✨',
        'pt': 'Conectando com pessoas incríveis! 🌍✨',
        'fr': 'Connexion avec des personnes formidables ! 🌍✨',
        'es': '¡Conectando con personas increíbles! 🌍✨',
        'zu': 'Ukuxhuma nabantu abamangalisayo! 🌍✨',
        'xh': 'Ukudibanisa nabantu abamangalisayo! 🌍✨',
        'af': 'Verbind met wonderlike mense! 🌍✨',
        'sn': 'Kubatana nevanhu vanoshamisa! 🌍✨',
        'sw': 'Kuungana na watu wazuri ajabu! 🌍✨',
        'zh': '与优秀的人相识相伴！🌍✨',
    },
    'bio_preset_sparks': {
        'en': 'Looking for meaningful sparks and authentic connection ✨',
        'pt': 'À procura de faíscas especiais e conexões autênticas ✨',
        'fr': 'À la recherche d’étincelles spéciales et de connexions authentiques ✨',
        'es': 'Buscando chispas especiales y conexiones auténticas ✨',
        'zu': 'Ngifuna izinhlansi ezikhethekile nokuxhumana kwangempela ✨',
        'xh': 'Ndifuna iintlantsi ezizodwa noqhagamshelwano lokwenyani ✨',
        'af': 'Op soek na spesiale vonke en outentieke verbinding ✨',
        'sn': 'Kutsvaga kupenya kwakakosha nekubatana kwechokwadi ✨',
        'sw': 'Kutafuta cheche maalum na muunganisho wa kweli ✨',
        'zh': '寻找特别的心动火花与真挚连结 ✨',
    },
    'bio_match_interest': {
        'en': 'Showed interest in your profile on SparkMatch! ✨ Connect and start an authentic chat.',
        'pt': 'Demonstrou interesse no teu perfil no Dá Match! ✨ Conecta-te e começa uma conversa autêntica.',
        'fr': 'A montré de l’intérêt pour votre profil sur SparkMatch ! ✨ Connectez-vous et commencez une conversation authentique.',
        'es': '¡Ha mostrado interés en tu perfil en SparkMatch! ✨ Conéctate e inicia una conversación auténtica.',
        'zu': 'Ubonise intshisekelo kuphrofayili yakho ku-SparkMatch! ✨ Xhuma bese uqala ingxoxo yangempela.',
        'xh': 'Ubonise umdla kwiprofayili yakho kwiSparkMatch! ✨ Qhagamshela uze uqalise incoko yokwenyani.',
        'af': 'Het belangstelling getoon in jou profiel op SparkMatch! ✨ Verbind en begin ń outentieke gesprek.',
        'sn': 'Kuratidza kufarira purofayiri yako paSparkMatch! ✨ Batana uye tanga nhaurirano yechokwadi.',
        'sw': 'Ameonyesha nia katika wasifu wako kwenye SparkMatch! ✨ Ungana na uanze mazungumzo ya dhati.',
        'zh': '在 SparkMatch 上对你的资料表达了心动！✨ 立即连结，开启真诚对话。',
    },

    # Presets
    'bio_preset_travel': {
        'en': 'Passionate about travel, great music and genuine conversations. ✈️🎶',
        'pt': 'Apaixonado por viagens, boa música e conversas autênticas. ✈️🎶',
        'fr': 'Passionné par les voyages, la bonne musique et les conversations authentiques. ✈️🎶',
        'es': 'Apasionado por los viajes, la buena música y las conversaciones auténticas. ✈️🎶',
        'zu': 'Ngithanda ukuhamba, umculo omnandi nezingxoxo eziyiqiniso. ✈️🎶',
        'xh': 'Ndithanda ukuhamba, umculo omnandi neencoko zokwenyani. ✈️🎶',
        'af': 'Passievol oor reis, goeie musiek en opregte gesprekke. ✈️🎶',
        'sn': 'Ndinoda kufamba, mimhanzi yakanaka uye nhaurirano dzechokwadi. ✈️🎶',
        'sw': 'Mwenye shauku ya kusafiri, muziki mzuri na mazungumzo ya kweli. ✈️🎶',
        'zh': '热爱旅行、美妙音乐与真挚交流。✈️🎶'
    },
    'bio_preset_authentic': {
        'en': 'Looking for authentic connections and unforgettable moments. ✨',
        'pt': 'À procura de conexões autênticas e momentos inesquecíveis. ✨',
        'fr': 'À la recherche de connexions authentiques et de moments inoubliables. ✨',
        'es': 'Buscando conexiones auténticas y momentos inolvidables. ✨',
        'zu': 'Ngifuna ukuxhumana kwangempela nezikhathi ezingenakulibaleka. ✨',
        'xh': 'Ndifuna unxibelelwano lokwenyani namaxesha angalibalekiyo. ✨',
        'af': 'Op soek na outentieke verbindings en onvergeetlike oomblikke. ✨',
        'sn': 'Kutsvaga vadiwa vechokwadi nenguva dzisingakanganwiki. ✨',
        'sw': 'Natafuta miunganisho ya kweli na wakati usiosahaulika. ✨',
        'zh': '寻找真诚的连结与难忘的时刻。✨'
    },
    'bio_preset_music': {
        'en': 'Music, good vibes, coffee and great energy! ☕🎧',
        'pt': 'Música, boas vibrações, café e excelente energia! ☕🎧',
        'fr': 'Musique, bonnes ondes, café et énergie positive ! ☕🎧',
        'es': '¡Música, buenas vibras, café y excelente energía! ☕🎧',
        'zu': 'Umculo, imizwa emihle, ikhofi namandla amahle! ☕🎧',
        'xh': 'Umculo, imvakalelo entle, ikofu namandla amakhulu! ☕🎧',
        'af': 'Musiek, goeie vibes, koffie en wonderlike energie! ☕🎧',
        'sn': 'Mimhanzi, mufaro, kofi uye simba rakanaka! ☕🎧',
        'sw': 'Muziki, hisia nzuri, kahawa na nguvu chanya! ☕🎧',
        'zh': '音乐、美好心情、咖啡与正能量！☕🎧'
    },
    'bio_preset_friends': {
        'en': 'Here to meet great people and create new memories. 🌍🌟',
        'pt': 'Aqui para conhecer pessoas incríveis e criar novas memórias. 🌍🌟',
        'fr': 'Ici pour rencontrer des personnes formidables et créer des souvenirs. 🌍🌟',
        'es': 'Aquí para conocer gente increíble y crear nuevos recuerdos. 🌍🌟',
        'zu': 'Lapha ukuhlangana nabantu abahle nokwakha izinkumbulo ezintsha. 🌍🌟',
        'xh': 'Apha ukudibana nabantu abamangalisayo nokudala iinkumbulo ezintsha. 🌍🌟',
        'af': 'Hier om wonderlike mense te ontmoet en nuwe herinneringe te skep. 🌍🌟',
        'sn': 'Pano kusangana nevanhu vanofadza nekuumba ndangariro itsva. 🌍🌟',
        'sw': 'Hapa kukutana na watu wazuri na kuunda kumbukumbu mpya. 🌍🌟',
        'zh': '在此结识优秀朋友，创造美好回忆。🌍🌟'
    },

    # Standalone professions
    'prof_doctor': {
        'en': 'Doctor 🩺', 'pt': 'Médico(a) 🩺', 'fr': 'Médecin 🩺', 'es': 'Médico(a) 🩺',
        'zu': 'Udokotela 🩺', 'xh': 'Ugqirha 🩺', 'af': 'Dokter 🩺', 'sn': 'Chiremba 🩺',
        'sw': 'Daktari 🩺', 'zh': '医生 🩺'
    },
    'prof_engineer': {
        'en': 'Software / Systems Engineer 💻', 'pt': 'Engenheiro(a) 💻', 'fr': 'Ingénieur 💻', 'es': 'Ingeniero(a) 💻',
        'zu': 'Unjiniyela 💻', 'xh': 'Injineli 💻', 'af': 'Ingenieur 💻', 'sn': 'Injiniya 💻',
        'sw': 'Mhandisi 💻', 'zh': '工程师 💻'
    },
    'prof_architect': {
        'en': 'Architect 📐', 'pt': 'Arquiteto(a) 📐', 'fr': 'Architecte 📐', 'es': 'Arquitecto(a) 📐',
        'zu': 'Umakhi 📐', 'xh': 'Umyili wezakhiwo 📐', 'af': 'Argitek 📐', 'sn': 'Mugadziri weZvivakwa 📐',
        'sw': 'Mbunifu wa Majengo 📐', 'zh': '建筑师 📐'
    },
    'prof_designer': {
        'en': 'Designer 🎨', 'pt': 'Designer 🎨', 'fr': 'Designer 🎨', 'es': 'Diseñador(a) 🎨',
        'zu': 'Umklami 🎨', 'xh': 'Umyili 🎨', 'af': 'Ontwerper 🎨', 'sn': 'Mugadziri 🎨',
        'sw': 'Mbunifu 🎨', 'zh': '设计师 🎨'
    },
    'prof_lawyer': {
        'en': 'Lawyer ⚖️', 'pt': 'Advogado(a) ⚖️', 'fr': 'Avocat(e) ⚖️', 'es': 'Abogado(a) ⚖️',
        'zu': 'Ummeli ⚖️', 'xh': 'Igqwetha ⚖️', 'af': 'Prokureur ⚖️', 'sn': 'Gweta ⚖️',
        'sw': 'Wakili ⚖️', 'zh': '律师 ⚖️'
    },
    'prof_teacher': {
        'en': 'Teacher / Educator 📚', 'pt': 'Professor(a) 📚', 'fr': 'Professeur / Enseignant 📚', 'es': 'Profesor(a) 📚',
        'zu': 'Uthisha 📚', 'xh': 'Utitshala 📚', 'af': 'Onderwyser 📚', 'sn': 'Mudzidzisi 📚',
        'sw': 'Mwalimu 📚', 'zh': '教师 📚'
    },
    'prof_nurse': {
        'en': 'Nurse 🏥', 'pt': 'Enfermeiro(a) 🏥', 'fr': 'Infirmier(ère) 🏥', 'es': 'Enfermero(a) 🏥',
        'zu': 'Umhlengikazi 🏥', 'xh': 'Umongikazi 🏥', 'af': 'Verpleegster 🏥', 'sn': 'Nesi 🏥',
        'sw': 'Muuguzi 🏥', 'zh': '护士 🏥'
    },
    'prof_entrepreneur': {
        'en': 'Entrepreneur 💼', 'pt': 'Empreendedor(a) 💼', 'fr': 'Entrepreneur 💼', 'es': 'Emprendedor(a) 💼',
        'zu': 'Usomabhizinisi 💼', 'xh': 'Usomashishini 💼', 'af': 'Besigheidsman 💼', 'sn': 'Muzvinabhizinesi 💼',
        'sw': 'Mjasiriamali 💼', 'zh': '企业家 💼'
    },
    'prof_musician': {
        'en': 'Musician / Artist 🎵', 'pt': 'Músico(a) 🎵', 'fr': 'Musicien(ne) 🎵', 'es': 'Músico(a) 🎵',
        'zu': 'Umculi 🎵', 'xh': 'Umculi 🎵', 'af': 'Musikant 🎵', 'sn': 'Muimbi 🎵',
        'sw': 'Mwanamuziki 🎵', 'zh': '音乐人 🎵'
    },
    'prof_photographer': {
        'en': 'Photographer 📸', 'pt': 'Fotógrafo(a) 📸', 'fr': 'Photographe 📸', 'es': 'Fotógrafo(a) 📸',
        'zu': 'Umthwebuli 📸', 'xh': 'Umfoti 📸', 'af': 'Fotograaf 📸', 'sn': 'Mutori Wemifananidzo 📸',
        'sw': 'Mpiga Picha 📸', 'zh': '摄影师 📸'
    },
    'prof_journalist': {
        'en': 'Journalist 🎙️', 'pt': 'Jornalista 🎙️', 'fr': 'Journaliste 🎙️', 'es': 'Periodista 🎙️',
        'zu': 'Intatheli 🎙️', 'xh': 'Intatheli 🎙️', 'af': 'Joernalis 🎙️', 'sn': 'Mutori Wenhau 🎙️',
        'sw': 'Mwandishi wa Habari 🎙️', 'zh': '记者 🎙️'
    },

    # Additional Notification Keys
    'notif_title_visit': {
        'en': '👀 Someone visited your profile!',
        'pt': '👀 Alguém visitou o teu perfil!',
        'fr': '👀 Quelqu’un a visité votre profil !',
        'es': '👀 ¡Alguien visitó tu perfil!',
        'zu': '👀 Othile uvakashele iphrofayili yakho!',
        'xh': '👀 Umntu undwendwele iprofayili yakho!',
        'af': '👀 Iemand het jou profiel besoek!',
        'sn': '👀 Mumwe munhu ashanya purofayiri yako!',
        'sw': '👀 Mtu ametembelea wasifu wako!',
        'zh': '👀 有人查看了你的个人资料！',
    },
    'notif_title_like': {
        'en': '💖 Someone liked your profile!',
        'pt': '💖 Gostaram do teu perfil!',
        'fr': '💖 On a aimé votre profil !',
        'es': '💖 ¡Le gustaste a alguien!',
        'zu': '💖 Bathande iphrofayili yakho!',
        'xh': '💖 Bayithandile iprofayili yakho!',
        'af': '💖 Iemand hou van jou profiel!',
        'sn': '💖 Vafarira purofayiri yako!',
        'sw': '💖 Mtu amependa wasifu wako!',
        'zh': '💖 有人喜欢了你的个人资料！',
    },
    'notif_title_super_like': {
        'en': '⭐ You got a Super Like!',
        'pt': '⭐ Recebeste um Super Like!',
        'fr': '⭐ Vous avez reçu un Super Like !',
        'es': '⭐ ¡Has recibido un Super Like!',
        'zu': '⭐ Uthole i-Super Like!',
        'xh': '⭐ Ufumene i-Super Like!',
        'af': '⭐ Jy het ń Super Like gekry!',
        'sn': '⭐ Wawana Super Like!',
        'sw': '⭐ Umepata Super Like!',
        'zh': '⭐ 你收到了一个超级喜欢！',
    },
    'notif_title_affinity': {
        'en': '🔥 High Affinity Detected!',
        'pt': '🔥 Afinidade Alta Detectada!',
        'fr': '🔥 Forte affinité détectée !',
        'es': '🔥 ¡Alta afinidad detectada!',
        'zu': '🔥 Ukuhambisana Okukhulu Kutholakele!',
        'xh': '🔥 Ukuhambelana Okuphezulu Kufunyenwe!',
        'af': '🔥 Hoë Affiniteit Bespeur!',
        'sn': '🔥 Kufanana Kwakakura Kwawanikwa!',
        'sw': '🔥 Ulinganifu wa Juu Umegunduliwa!',
        'zh': '🔥 发现极高默契度！',
    },
    'notif_title_city_profiles': {
        'en': '📍 New Profiles in {loc}',
        'pt': '📍 Novos Perfis em {loc}',
        'fr': '📍 Nouveaux profils à {loc}',
        'es': '📍 Nuevos perfiles en {loc}',
        'zu': '📍 Amaphrofayili amasha e-{loc}',
        'xh': '📍 Iiprofayili ezintsha e-{loc}',
        'af': '📍 Nuwe Profiele in {loc}',
        'sn': '📍 Mapurofayiri matsva mu{loc}',
        'sw': '📍 Wasifu Mpya huko {loc}',
        'zh': '📍 {loc} 的新用户',
    },
    'notif_title_harmony': {
        'en': '🎵 Cultural Harmony Detected!',
        'pt': '🎵 Sintonia Detectada!',
        'fr': '🎵 Harmonie culturelle détectée !',
        'es': '🎵 ¡Sintonía cultural detectada!',
        'zu': '🎵 Ukuzwana Kutholakele!',
        'xh': '🎵 Uvumelwano Lufunyenwe!',
        'af': '🎵 Kulturele Harmonie Bespeur!',
        'sn': '🎵 Kuwirirana Kwawanikwa!',
        'sw': '🎵 Maelewano ya Kitamaduni Yamegunduliwa!',
        'zh': '🎵 发现灵魂共鸣！',
    },
    'notif_title_curiosity': {
        'en': '👀 Someone is looking at you...',
        'pt': '👀 Alguém está a olhar para ti...',
        'fr': '👀 Quelqu’un vous regarde...',
        'es': '👀 Alguien te está mirando...',
        'zu': '👀 Othile ukubhekile...',
        'xh': '👀 Umntu ukujongile...',
        'af': '👀 Iemand kyk na jou...',
        'sn': '👀 Mumwe munhu ari kukutarisa...',
        'sw': '👀 Mtu anakuangalia...',
        'zh': '👀 有人正在注视着你...',
    },
    'notif_title_antivacuo': {
        'en': '💬 Keep the Spark Alive!',
        'pt': '💬 Não deixes a conversa morrer!',
        'fr': '💬 Gardez la flamme allumée !',
        'es': '💬 ¡Mantén viva la conversación!',
        'zu': '💬 Gcina ingxoxo iphila!',
        'xh': '💬 Gcina incoko iphila!',
        'af': '💬 Hou die gesprek aan die gang!',
        'sn': '💬 Chengetedza nhaurirano ichifamba!',
        'sw': '💬 Washa moto wa mazungumzo!',
        'zh': '💬 别让热烈的对话冷却！',
    },
    'notif_title_radar': {
        'en': '📍 Connection Radar in {loc}',
        'pt': '📍 Radar de Conexões em {loc}',
        'fr': '📍 Radar de connexions à {loc}',
        'es': '📍 Radar de conexiones en {loc}',
        'zu': '📍 I-Radar Yokuxhumana e-{loc}',
        'xh': '📍 I-Radar Yoqhagamshelwano e-{loc}',
        'af': '📍 Verbindingsradar in {loc}',
        'sn': '📍 Radar reKubatana mu{loc}',
        'sw': '📍 Rada ya Miunganisho huko {loc}',
        'zh': '📍 {loc} 的心动雷达',
    },
    'notif_title_reward': {
        'en': '✨ SparkMatch Daily Bonus',
        'pt': '✨ Bónus Diário Dá Match',
        'fr': '✨ Bonus quotidien SparkMatch',
        'es': '✨ Bono diario SparkMatch',
        'zu': '✨ Ibhonasi Yansuku Zonke ye-SparkMatch',
        'xh': '✨ Ibhonasi Yemihla Ngemihla yeSparkMatch',
        'af': '✨ SparkMatch Daaglikse Bonus',
        'sn': '✨ SparkMatch Bhonasi yeZuva',
        'sw': '✨ Bonasi ya Kila Siku ya SparkMatch',
        'zh': '✨ SparkMatch 每日专属惊喜',
    },
    'notif_title_photo_tip': {
        'en': '📸 Get 3x More Likes!',
        'pt': '📸 Recebe 3x mais Likes!',
        'fr': '📸 Obtenez 3x plus de likes !',
        'es': '📸 ¡Consigue el triple de likes!',
        'zu': '📸 Thola ukuthandwa okuphindwe ka-3!',
        'xh': '📸 Fumana ukuthandwa okuphindwe ka-3!',
        'af': '📸 Kry 3x meer laaiks!',
        'sn': '📸 Wana zvido zvakapetwa ka3!',
        'sw': '📸 Pata likes mara 3 zaidi!',
        'zh': '📸 获取 3 倍点赞心动！',
    },
    'notif_title_retention': {
        'en': '🔥 Spark Match Today',
        'pt': '🔥 Dá Match Hoje',
        'fr': '🔥 Faites un Match aujourd’hui',
        'es': '🔥 Haz Match hoy',
        'zu': '🔥 Thola Umdlalo Namuhla',
        'xh': '🔥 Fumana Umdlalo Namhlanje',
        'af': '🔥 Pasmaat Vandag',
        'sn': '🔥 Wana Mumwe Nhasi',
        'sw': '🔥 Pata Mechi Leo',
        'zh': '🔥 今天来脱单',
    },
    'notif_body_match_with_name': {
        'en': 'You and {name} liked each other! Send a message now.',
        'pt': 'Tu e {name} gostaram um do outro! Envia uma mensagem agora.',
        'fr': 'Vous et {name} vous êtes plu ! Envoyez un message maintenant.',
        'es': '¡A ti y a {name} os gustáis! Envía un mensaje ahora.',
        'zu': 'Wena no-{name} nithandane! Thumela umyalezo manje.',
        'xh': 'Wena no-{name} nithandene! Thumela umyalezo ngoku.',
        'af': 'Jy en {name} hou van mekaar! Stuur nou ń boodskap.',
        'sn': 'Iwe na {name} makafarirana! Tumira meseji iyezvino.',
        'sw': 'Wewe na {name} mmependana! Tuma ujumbe sasa.',
        'zh': '你和 {name} 互相喜欢！立即发送消息吧。',
    },
    'notif_body_match_generic': {
        'en': 'You have a new mutual match! Send a message now.',
        'pt': 'Tens um novo match mútuo! Envia uma mensagem agora.',
        'fr': 'Vous avez un nouveau match mutuel ! Envoyez un message maintenant.',
        'es': '¡Tienes un nuevo match mutuo! Envía un mensaje ahora.',
        'zu': 'Unomdlalo omusha ohlanganyelwe! Thumela umyalezo manje.',
        'xh': 'Unomdlalo omtsha wokudibana! Thumela umyalezo ngoku.',
        'af': 'Jy het ń nuwe wedersydse pasmaat! Stuur nou ń boodskap.',
        'sn': 'Une munhu mutsva amirira! Tumira meseji iyezvino.',
        'sw': 'Una mechi mpya ya pande zote! Tuma ujumbe sasa.',
        'zh': '你有一对新的心动配对！立即发送消息吧。',
    },
    'notif_body_secret_like': {
        'en': 'Someone special in {loc} gave you a secret like... 🔥',
        'pt': 'Alguém especial em {loc} deu-te um like secreto... 🔥',
        'fr': 'Quelqu’un de spécial à {loc} vous a envoyé un like secret... 🔥',
        'es': 'Alguien especial en {loc} te ha dado un like secreto... 🔥',
        'zu': 'Othile okhethekile e-{loc} ukunikeze i-like eyimfihlo... 🔥',
        'xh': 'Umntu okhethekileyo e-{loc} ukunike i-like eyimfihlo... 🔥',
        'af': 'Iemand spesiaal in {loc} het vir jou ń geheime laaik gegee... 🔥',
        'sn': 'Mumwe munhu akakosha mu{loc} akupa like yechakavanzika... 🔥',
        'sw': 'Mtu maalum huko {loc} amekupa like ya siri... 🔥',
        'zh': '{loc} 的一位特别心动人士悄悄赞了你... 🔥',
    },
    'notif_body_interest_signal': {
        'en': '{name} sent you a sign of interest! Reply now 💌',
        'pt': '{name} mandou-te um sinal de interesse! Responde agora 💌',
        'fr': '{name} vous a envoyé un signal d’intérêt ! Répondez maintenant 💌',
        'es': '¡{name} te envió una señal de interés! Responde ahora 💌',
        'zu': 'U-{name} ukuthumelele uphawu lwentshisekelo! Phendula manje 💌',
        'xh': 'U-{name} ukuthumelele uphawu lomdla! Phendula ngoku 💌',
        'af': '{name} het vir jou ń teken van belangstelling gestuur! Antwoord nou 💌',
        'sn': '{name} akutumira chiratidzo chekufarira! Pindura iyezvino 💌',
        'sw': '{name} amekutumia ishara ya nia! Jibu sasa 💌',
        'zh': '{name} 向你发出了心动信号！立即回复 💌',
    },
    'notif_body_interest_irresistible': {
        'en': 'Looks like {name} found your profile irresistible! 😉',
        'pt': 'Parece que {name} achou o teu perfil irresistível! 😉',
        'fr': 'Il semblerait que {name} ait trouvé votre profil irrésistible ! 😉',
        'es': '¡Parece que {name} encontró tu perfil irresistible! 😉',
        'zu': 'Kubukeka sengathi u-{name} uthole iphrofayili yakho ingavimbeleki! 😉',
        'xh': 'Kubonakala ngathi u-{name} ufumene iprofayili yakho ingenakuxhathiswa! 😉',
        'af': 'Dit lyk of {name} jou profiel onweerstaanbaar gevind het! 😉',
        'sn': 'Zvinoita sekuti {name} aona purofayiri yako inokwezva kwazvo! 😉',
        'sw': 'Inaonekana {name} ameona wasifu wako unavutia sana! 😉',
        'zh': '看来 {name} 觉得你的个人资料魅力难挡！😉',
    },
    'notif_body_visit_hello': {
        'en': '{name} just visited your profile. You should say hello! 👋✨',
        'pt': '{name} acaba de visitar o teu perfil. Devias dizer olá! 👋✨',
        'fr': '{name} vient de visiter votre profil. Vous devriez dire bonjour ! 👋✨',
        'es': '¡{name} acaba de visitar tu perfil. ¡Deberías saludar! 👋✨',
        'zu': 'U-{name} usanda kuvakashela iphrofayili yakho. Kufanele uthi sawubona! 👋✨',
        'xh': 'U-{name} usandula ukundwendwela iprofayili yakho. Kufuneka uthi molo! 👋✨',
        'af': '{name} het nou net jou profiel besoek. Jy moet hallo sê! 👋✨',
        'sn': '{name} achangobva kushanya purofayiri yako. Unofanira kutaura mhoro! 👋✨',
        'sw': '{name} ametembelea wasifu wako punde. Unapaswa kumsalimia! 👋✨',
        'zh': '{name} 刚刚浏览了你的主页。快去打个招呼吧！👋✨',
    },
    'notif_body_like_click': {
        'en': '{name} liked your profile! Click to see before it expires 🔥',
        'pt': '{name} gostou do teu perfil! Clica para ver antes que desapareça 🔥',
        'fr': '{name} a aimé votre profil ! Cliquez pour voir avant qu’il ne disparaisse 🔥',
        'es': '¡A {name} le gustó tu perfil! Toca para ver antes de que desaparezca 🔥',
        'zu': 'U-{name} uthande iphrofayili yakho! Chofoza ukuze ubone ngaphambi kokuba kuphele 🔥',
        'xh': 'U-{name} uyithandile iprofayili yakho! Cofa ukuze ubone phambi kokuba iphele 🔥',
        'af': '{name} hou van jou profiel! Klik om te sien voor dit verdwyn 🔥',
        'sn': '{name} afarira purofayiri yako! Dzvanya kuti uone isati yapera 🔥',
        'sw': '{name} amependa wasifu wako! Bofya kuona kabla haijatoweka 🔥',
        'zh': '{name} 喜欢了你的个人主页！点击查看心动详情 🔥',
    },
    'notif_body_high_affinity': {
        'en': 'Someone with {n}% affinity is near you in {loc}! Tap to match!',
        'pt': 'Alguém com {n}% de afinidade está perto de ti em {loc}! Entra agora para dar Match!',
        'fr': 'Une personne avec {n}% d’affinité est près de vous à {loc} ! Cliquez pour matcher !',
        'es': '¡Alguien con {n}% de afinidad está cerca de ti en {loc}! ¡Entra para dar Match!',
        'zu': 'Othile onokuhambisana okungu-{n}% useduze kwakho e-{loc}! Ngena ukuze ufanise!',
        'xh': 'Umntu onokuhambelana okungu-{n}% ukufuphi nawe e-{loc}! Ngena ukuze utshatise!',
        'af': 'Iemand met {n}% affiniteit is naby jou in {loc}! Tik om te pas!',
        'sn': 'Mumwe munhu ane {n}% yekufanana ari pedyo newe mu{loc}! Pinda kuti uwane match!',
        'sw': 'Mtu mwenye ulinganifu wa {n}% yuko karibu nawe huko {loc}! Ingia kupatana!',
        'zh': '在 {loc} 发现与你匹配度高达 {n}% 的心仪对象！立即进入配对！',
    },
    'notif_body_new_city_profiles': {
        'en': '{count} new authentic profiles added in {loc}! Join the conversation ✨',
        'pt': 'Novos {count} perfis adicionados em {loc}! Não fiques de fora da conversa hoje ✨',
        'fr': '{count} nouveaux profils ajoutés à {loc} ! Rejoignez la conversation ✨',
        'es': '¡{count} nuevos perfiles añadidos en {loc}! Únete a la conversación ✨',
        'zu': 'Amaphrofayili amasha angu-{count} angezwe e-{loc}! Joyina ingxoxo namuhla ✨',
        'xh': 'Iiprofayili ezintsha ezingama-{count} zongezwe e-{loc}! Joyina incoko namhlanje ✨',
        'af': '{count} nuwe profiele bygevoeg in {loc}! Sluit aan by die gesprek ✨',
        'sn': 'Mapurofayiri matsva {count} awedzerwa mu{loc}! Pinda munhaurirano nhasi ✨',
        'sw': 'Wasifu mpya {count} umeongezwa huko {loc}! Jiunge na mazungumzo leo ✨',
        'zh': '{loc} 新增了 {count} 位真实心动用户！今天不要错过精彩互动 ✨',
    },
    'notif_body_cultural_vibe': {
        'en': '🎵 You and {name} share the same vibe for {interest}! 94% affinity detected.',
        'pt': '🎵 Tu e {name} partilham a mesma vibe por {interest}! 94% de afinidade detectada.',
        'fr': '🎵 Vous et {name} partagez la même passion pour {interest} ! 94% d’affinité détectée.',
        'es': '🎵 ¡Tú y {name} compartís la misma vibra por {interest}! 94% de afinidad detectada.',
        'zu': '🎵 Wena no-{name} nihlanganyela uthando olufanayo lwe-{interest}! 94% yokuhambisana kutholakele.',
        'xh': '🎵 Wena no-{name} nabelana ngothando olufanayo lwe-{interest}! 94% yokuhambelana kufunyenwe.',
        'af': '🎵 Jy en {name} deel dieselfde passie vir {interest}! 94% affiniteit bespeur.',
        'sn': '🎵 Iwe na {name} munofarira {interest} pamwe chete! 94% yekufanana kwawanikwa.',
        'sw': '🎵 Wewe na {name} mnashiriki shauku sawa ya {interest}! 94% ya ulinganifu imegunduliwa.',
        'zh': '🎵 你和 {name} 对 {interest} 有着相同的热情！测出 94% 的灵魂共鸣。',
    },
    'notif_body_city_seeking': {
        'en': '💍 Found someone in {loc} looking for a serious relationship... Come see who it is!',
        'pt': '💍 Encontrámos alguém em {loc} que também procura um Relacionamento Sério... Vem ver quem é!',
        'fr': '💍 Nous avons trouvé quelqu’un à {loc} qui cherche aussi une relation sérieuse... Venez voir !',
        'es': '💍 ¡Encontramos a alguien en {loc} que también busca una relación seria... ¡Ven a ver quién es!',
        'zu': '💍 Sithole othile e-{loc} ofuna ubudlelwano obubalulekile... Woza uzobona ukuthi ngubani!',
        'xh': '💍 Sifumene umntu e-{loc} ofuna ulwalamano olunzulu... Yiza ubone ukuba ngubani!',
        'af': '💍 Het iemand in {loc} gevind wat ook na ń ernstige verhouding soek... Kom kyk wie dit is!',
        'sn': '💍 Tawana mumwe munhu mu{loc} ari kutsvaga hukama hwakadzama... Uya uone kuti ndiani!',
        'sw': '💍 Tumepata mtu huko {loc} anayetafuta uhusiano mzito... Njoo uone ni nani!',
        'zh': '💍 在 {loc} 发现了同样渴望认真恋爱的 TA... 快来看看是谁吧！',
    },
    'notif_body_loves_interest': {
        'en': '🍲 {name} loves {interest} and just saw your profile... Say hi! 👋',
        'pt': '🍲 {name} ama {interest} e acabou de ver o teu perfil... Que tal mandar um olá? 👋',
        'fr': '🍲 {name} adore {interest} et vient de voir votre profil... Pourquoi pas un bonjour ? 👋',
        'es': '🍲 ¡A {name} le encanta {interest} y acaba de ver tu perfil... ¿Qué tal saludar? 👋',
        'zu': '🍲 U-{name} uthanda i-{interest} futhi usanda kubona iphrofayili yakho... Ithini indaba yokuthi sawubona? 👋',
        'xh': '🍲 U-{name} uyayithanda i-{interest} kwaye usandula ukubona iprofayili yakho... Kutheni ungathi molo? 👋',
        'af': '🍲 {name} is mal oor {interest} en het nou net jou profiel gesien... Sê gerus hallo! 👋',
        'sn': '🍲 {name} anoda {interest} uye achangobva kuona purofayiri yako... Sei usingataure mhoro? 👋',
        'sw': '🍲 {name} anapenda {interest} na ameona wasifu wako punde... Msalimie sasa! 👋',
        'zh': '🍲 {name} 热爱 {interest} 并且刚刚查看了你的资料... 快打个招呼吧！👋',
    },
    'notif_body_30s_photos': {
        'en': '👀 Someone spent over 30 seconds admiring your photos... Open to see who!',
        'pt': '👀 Alguém passou mais de 30 segundos a olhar para as tuas fotos... Entra para descobrir quem foi!',
        'fr': '👀 Quelqu’un a passé plus de 30 secondes à regarder vos photos... Découvrez qui !',
        'es': '👀 ¡Alguien pasó más de 30 segundos mirando tus fotos... ¡Entra para descubrir quién fue!',
        'zu': '👀 Othile uchithe imizuzwana engaphezu kwengu-30 ebuka izithombe zakho... Ngena ukuze uthole ukuthi ngubani!',
        'xh': '👀 Umntu uchithe imizuzwana engaphezulu kwama-30 ejonge iifoto zakho... Ngena ukuze ufumanise ukuba ngubani!',
        'af': '👀 Iemand het meer as 30 sekondes spandeer om na jou foto\'s te kyk... Vind uit wie dit was!',
        'sn': '👀 Mumwe munhu apedza masekonzi anopfuura 30 achitarisa mifananidzo yako... Pinda uone kuti ndiani!',
        'sw': '👀 Mtu ametumia zaidi ya sekunde 30 akiangalia picha zako... Fungua kuona ni nani!',
        'zh': '👀 有人在你的照片上停留欣赏了超过 30 秒... 立即揭晓 TA 是谁！',
    },
    'notif_body_vip_like_deck': {
        'en': '✨ You received a VIP Like! Someone in {loc} pinned your profile at the top.',
        'pt': '✨ Recebeste um Like VIP! Alguém em {loc} colocou o teu perfil no topo do deck.',
        'fr': '✨ Vous avez reçu un Like VIP ! Quelqu’un à {loc} a mis votre profil en haut de la liste.',
        'es': '✨ ¡Has recibido un Like VIP! Alguien en {loc} puso tu perfil en lo más alto.',
        'zu': '✨ Uthole i-VIP Like! Othile e-{loc} ubeke iphrofayili yakho phezulu.',
        'xh': '✨ Ufumene i-VIP Like! Umntu e-{loc} ubeke iprofayili yakho phezulu.',
        'af': '✨ Jy het ń VIP Like ontvang! Iemand in {loc} het jou profiel heel bo geplaas.',
        'sn': '✨ Wawana VIP Like! Mumwe munhu mu{loc} aisa purofayiri yako pamusoro.',
        'sw': '✨ Umepokea VIP Like! Mtu huko {loc} ameweka wasifu wako juu kabisa.',
        'zh': '✨ 你收到了专属 VIP 心动！{loc} 的心仪对象已将你置顶推荐。',
    },
    'notif_body_chemistry': {
        'en': '⚡ 98% Chemistry! SparkMatch algorithm found your highest compatibility this week.',
        'pt': '⚡ 98% de Química! O algoritmo do Dá Match encontrou a tua maior compatibilidade desta semana.',
        'fr': '⚡ 98% d’alchimie ! L’algorithme de SparkMatch a trouvé votre meilleure compatibilité cette semaine.',
        'es': '⚡ ¡98% de química! El algoritmo de SparkMatch encontró tu mayor compatibilidad esta semana.',
        'zu': '⚡ 98% Yokuhambisana! I-algorithm ye-SparkMatch ithole ukuhambisana kwakho okuphezulu kuleli viki.',
        'xh': '⚡ 98% Yekhemistri! I-algorithm yeSparkMatch ifumene ukuhambelana kwakho okuphezulu kule veki.',
        'af': '⚡ 98% Chemie! SparkMatch-algoritme het jou hoogste versoenbaarheid hierdie week gevind.',
        'sn': '⚡ 98% yeChemistry! Algorithm yeSparkMatch yawana kufanana kwako kwepamusoro svondo rino.',
        'sw': '⚡ 98% ya Kemia! Kanuni za SparkMatch zimepata utangamano wako wa juu zaidi wiki hii.',
        'zh': '⚡ 98% 默契火花！SparkMatch 算法为你找到了本周最高默契配对。',
    },
    'notif_body_charm_signal': {
        'en': '🔥 {name} from {loc} sent you a discreet charm signal... Open before it expires!',
        'pt': '🔥 {name} de {loc} mandou-te um sinal de charme discreto... Abre antes que expire!',
        'fr': '🔥 {name} de {loc} vous a envoyé un signal discret... Ouvrez avant qu’il n’expire !',
        'es': '🔥 ¡{name} de {loc} te envió una señal de encanto... ¡Ábrela antes de que caduque!',
        'zu': '🔥 U-{name} wase-{loc} ukuthumelele uphawu lothando... Vula ngaphambi kokuba kuphelelwe yisikhathi!',
        'xh': '🔥 U-{name} wase-{loc} ukuthumelele uphawu lothando... Vula phambi kokuba liphelelwe lixesha!',
        'af': '🔥 {name} van {loc} het vir jou ń bekorende sein gestuur... Maak oop voor dit verval!',
        'sn': '🔥 {name} weku{loc} akutumira chiratidzo chekuda... Vhura isati yapera!',
        'sw': '🔥 {name} kutoka {loc} amekutumia ishara ya mvuto... Fungua kabla haijaisha muda!',
        'zh': '🔥 来自 {loc} 的 {name} 悄悄向你送出了心动魅力... 趁着有效快开启查看！',
    },
    'notif_body_chat_spark': {
        'en': '🧊 Conversation with {name} needs a spark! How about asking about their last trip?',
        'pt': '🧊 A conversa com {name} precisa de faísca! Que tal perguntar sobre a última viagem?',
        'fr': '🧊 La conversation avec {name} a besoin d’une étincelle ! Pourquoi ne pas parler de voyage ?',
        'es': '🧊 ¡La conversación con {name} necesita chispa! ¿Qué tal preguntar sobre el último viaje?',
        'zu': '🧊 Ingxoxo no-{name} idinga inhlansi! Ungathini ngokubuza ngohambo lwabo lokugcina?',
        'xh': '🧊 Incoko no-{name} idinga intlantsi! Ungathini ngokubuza ngohambo lwabo lokugqibela?',
        'af': '🧊 Gesprek met {name} het ń vonk nodig! Vra gerus oor hul laaste reis?',
        'sn': '🧊 Nhaurirano na{name} inoda kupenya! Zvakadii kubvunza nezverwendo rwavo rwekupedzisira?',
        'sw': '🧊 Mazungumzo na {name} yanahitaji cheche! Vipi kuhusu kuuliza kuhusu safari ya mwisho?',
        'zh': '🧊 与 {name} 的聊天需要一点小火花！不妨问问 TA 最近的一趟旅行？',
    },
    'notif_body_chat_cooldown': {
        'en': '⏳ Don\'t let the vibe cool down! {name} replied and is online right now.',
        'pt': '⏳ Não deixes o clima arrefecer! {name} respondeu-te e está online agora mesmo.',
        'fr': '⏳ Ne laissez pas la conversation refroidir ! {name} a répondu et est en ligne actuellement.',
        'es': '⏳ ¡No dejes que se enfríe el ambiente! {name} te respondió y está online ahora mismo.',
        'zu': '⏳ Ungavumeli isimo siphole! U-{name} ukuphendulile futhi uku-inthanethi manje.',
        'xh': '⏳ Ungavumeli imo iphole! U-{name} ukuphendulile kwaye ukwi-intanethi ngoku.',
        'af': '⏳ Moenie die stemming laat afkoel nie! {name} het geantwoord en is nou aanlyn.',
        'sn': '⏳ Usarega mhepo ichitonhora! {name} akupindura uye ari online iyezvino.',
        'sw': '⏳ Usiache hali ipoe! {name} amekujibu na yuko mtandaoni sasa hivi.',
        'zh': '⏳ 别让氛围冷却！{name} 刚回复了你，此刻正在线上哦。',
    },
    'notif_body_match_24h': {
        'en': '👑 It\'s a Match! You have 24h to send the first message before connection expires.',
        'pt': '👑 Deu Match! Tens 24h para enviar a primeira mensagem antes que a conexão desapareça.',
        'fr': '👑 C\'est un Match ! Vous avez 24h pour envoyer le premier message avant expiration.',
        'es': '👑 ¡Hicisteis Match! Tienes 24h para enviar el primer mensaje antes de que caduque.',
        'zu': '👑 Kufanile! Unamahora angu-24 okuthumela umyalezo wokuqala ngaphambi kokuba kuphele.',
        'xh': '👑 Kufanile! Uneeyure ezingama-24 zokuthumela umyalezo wokuqala phambi kokuba kuphele.',
        'af': '👑 Dis ń Pasmaat! Jy het 24 uur om die eerste boodskap te stuur voor dit verval.',
        'sn': '👑 Madaidzika! Une maawa makumi maviri nemana ekutumira meseji yekutanga isati yapera.',
        'sw': '👑 Mmepatana! Una saa 24 za kutuma ujumbe wa kwanza kabla ya muunganisho kuisha.',
        'zh': '👑 配对成功！你有 24 小时发送首条消息，开启心动篇章。',
    },
    'notif_body_chat_question': {
        'en': '💌 {name} asked a question in chat... Reply now and don\'t leave them waiting!',
        'pt': '💌 {name} fez uma pergunta no chat... Dá resposta e não deixes no vácuo!',
        'fr': '💌 {name} a posé une question dans le chat... Répondez sans attendre !',
        'es': '💌 ¡{name} hizo una pregunta en el chat... ¡Responde ahora y no lo dejes en visto!',
        'zu': '💌 U-{name} ubuze umbuzo engxoxweni... Phendula manje ungabashiyi belindile!',
        'xh': '💌 U-{name} ubuze umbuzo encokweni... Phendula ngoku ungabashiyi belindile!',
        'af': '💌 {name} het ń vraag in klets gevra... Antwoord nou en moenie hulle laat wag nie!',
        'sn': '💌 {name} abvunza mubvunzo muchat... Pindura iyezvino usavasiye vakamirira!',
        'sw': '💌 {name} ameuliza swali kwenye gumzo... Jibu sasa na usiwaache wakisubiri!',
        'zh': '💌 {name} 在聊天中提出了一个问题... 快去回复，别让 TA 久等啦！',
    },
    'notif_body_city_boiling': {
        'en': '🔥 {loc} is buzzing today! Over 120 active singles on SparkMatch near you.',
        'pt': '🔥 {loc} está a ferver hoje! Mais de 120 pessoas ativas no Dá Match perto de ti agora.',
        'fr': '🔥 {loc} est en ébullition aujourd’hui ! Plus de 120 personnes actives sur SparkMatch.',
        'es': '🔥 ¡{loc} está que arde hoy! Más de 120 personas activas en SparkMatch cerca de ti.',
        'zu': '🔥 I-{loc} iyashisa namuhla! Bangaphezu kuka-120 abantu abasebenzayo ku-SparkMatch eduze kwakho.',
        'xh': '🔥 I-{loc} iyatshisa namhlanje! Bangaphezu kwe-120 abantu abasebenzayo kwiSparkMatch kufupi nawe.',
        'af': '🔥 {loc} gons vandag! Meer as 120 aktiewe mense op SparkMatch naby jou.',
        'sn': '🔥 {loc} iri kupisa nhasi! Vanhu vanopfuura zana nemakumi maviri vari kushanda paSparkMatch pedyo newe.',
        'sw': '🔥 {loc} inasisimua leo! Zaidi ya watu 120 wako hai kwenye SparkMatch karibu nawe.',
        'zh': '🔥 {loc} 今天超热闹！你身边有超过 120+ 位优质单身用户正在活跃。',
    },
    'notif_body_sunset_coffee': {
        'en': '🌴 Sunset vibe: Who will join you for coffee by the coast or beach promenade?',
        'pt': '🌴 Fim de tarde perfeito: Quem vai ser a tua companhia para um café na Marginal / Costa do Sol?',
        'fr': '🌴 Ambiance coucher de soleil : Qui vous accompagnera pour un café en bord de mer ?',
        'es': '🌴 Atardecer perfecto: ¿Quién te acompañará a tomar un café junto al mar?',
        'zu': '🌴 Ukushona kwelanga okuphelele: Ubani ozoba ngumngane wakho wekhofi ngasolwandle?',
        'xh': '🌴 Ukutshona kwelanga okugqibeleleyo: Ngubani oza kuba liqabane lakho lekofu ngaselwandle?',
        'af': '🌴 Perfekte sonsondergang: Wie gaan jou vergesel vir ń koffie langs die see?',
        'sn': '🌴 Kuvira kwezuva kwakanaka: Ndiani achange ari shamwari yako yekofi pedyo negungwa?',
        'sw': '🌴 Machweo kamili: Nani atakuwa mwenzi wako wa kahawa kando ya pwani?',
        'zh': '🌴 绝美傍晚时光：谁将成为陪伴你在海滨大道共饮咖啡的那个 TA？',
    },
    'notif_body_passport_connections': {
        'en': '✈️ Global Passport: Singles from Lisbon, Luanda, and Maputo are looking for connections in {loc}!',
        'pt': '✈️ Passaporte CPLP: Há perfis de Lisboa e Luanda à procura de conexões em {loc}!',
        'fr': '✈️ Passeport Global : Des célibataires de Lisbonne et Luanda cherchent des connexions à {loc} !',
        'es': '✈️ Pasaporte Global: ¡Perfiles de Lisboa y Luanda buscan conexiones en {loc}!',
        'zu': '✈️ Ipasipoti Yomhlaba: Abantu base-Lisbon nase-Luanda bafuna ukuxhumana e-{loc}!',
        'xh': '✈️ Ipaspoti Yehlabathi: Abantu baseLisbon naseLuanda bafuna uqhagamshelwano e-{loc}!',
        'af': '✈️ Wêreldwye Paspoort: Profiele van Lissabon en Luanda soek verbindings in {loc}!',
        'sn': '✈️ Pasipoti yePasi Rose: Vanhu vanobva kuLisbon neLuanda vari kutsvaga kubatana mu{loc}!',
        'sw': '✈️ Pasipoti ya Ulimwengu: Wasifu kutoka Lisbon na Luanda unatafuta miunganisho huko {loc}!',
        'zh': '✈️ 环球护照漫游：来自里斯本和罗安达的优质用户正在 {loc} 寻找灵魂共鸣！',
    },
    'notif_body_friday_night': {
        'en': '🍹 Friday night on SparkMatch: Your next special conversation can begin right now.',
        'pt': '🍹 Sexta-feira à noite no Dá Match: A tua próxima conversa especial pode começar agora.',
        'fr': '🍹 Vendredi soir sur SparkMatch : Votre prochaine belle conversation peut commencer maintenant.',
        'es': '🍹 Viernes por la noche en SparkMatch: Tu próxima conversación especial puede comenzar ahora.',
        'zu': '🍹 NgoLwesihlanu ebusuku ku-SparkMatch: Ingxoxo yakho ekhethekile elandelayo ingaqala manje.',
        'xh': '🍹 NgoLwesihlanu ebusuku kwiSparkMatch: Incoko yakho ekhethekileyo elandelayo inokuqala ngoku.',
        'af': '🍹 Vrydagaand op SparkMatch: Jou volgende spesiale gesprek kan nou begin.',
        'sn': '🍹 Chishanu manheru paSparkMatch: Nhaurirano yako inotevera inogona kutanga iyezvino.',
        'sw': '🍹 Ijumaa usiku kwenye SparkMatch: Mazungumzo yako maalum yanayofuata yanaweza kuanza sasa.',
        'zh': '🍹 周五微醺夜：你与 TA 的下一段甜蜜邂逅，也许就在此刻开启。',
    },
    'notif_body_swipes_renewed': {
        'en': '🔋 Your 5 daily Swipes have been renewed! Come see who is new today.',
        'pt': '🔋 Os teus 5 Swipes diários foram renovados! Vem ver quem apareceu de novo hoje.',
        'fr': '🔋 Vos 5 Swipes quotidiens ont été renouvelés ! Venez découvrir les nouveaux profils.',
        'es': '🔋 ¡Tus 5 Swipes diarios se han renovado! Ven a ver quién hay de nuevo hoy.',
        'zu': '🔋 Ama-Swipe akho angu-5 ansuku zonke avuselelwe! Woza uzobona ukuthi ngubani omusha namuhla.',
        'xh': '🔋 Ii-Swipe zakho ezi-5 zemihla ngemihla zihlaziyiwe! Yiza ubone ukuba ngubani omtsha namhlanje.',
        'af': '🔋 Jou 5 daaglikse Swipes is hernu! Kom kyk wie is vandag nuut.',
        'sn': '🔋 Swipes dzako shanu dzezuva nezuva dzavandudzwa! Uya uone kuti ndiani mutsva nhasi.',
        'sw': '🔋 Swipes zako 5 za kila siku zimesasishwa! Njoo uone nani mpya leo.',
        'zh': '🔋 你的每日 5 次划动特权已刷新！快来看看今日的新面孔。',
    },
    'notif_body_profile_top_views': {
        'en': '⭐ Your profile is shining! You are among the top viewed profiles in your city this week.',
        'pt': '⭐ O teu perfil está a fazer sucesso! Estás no top de visualizações da tua cidade esta semana.',
        'fr': '⭐ Votre profil cartonne ! Vous êtes parmi les plus consultés de votre ville cette semaine.',
        'es': '⭐ ¡Tu perfil está triunfando! Estás en el top de visitas de tu ciudad esta semana.',
        'zu': '⭐ Iphrofayili yakho iyathandwa! Uphakathi kwabaphezulu ababukwayo edolobheni lakho kuleli viki.',
        'xh': '⭐ Iprofayili yakho iyathandwa! Uphakathi kwabaphezulu abajongwayo kwisixeko sakho kule veki.',
        'af': '⭐ Jou profiel is baie gewild! Jy is onder die mees gekykte in jou stad hierdie week.',
        'sn': '⭐ Purofayiri yako iri kubudirira! Uri pakati pevanhu vanotarisiswa muguta mako svondo rino.',
        'sw': '⭐ Wasifu wako unavuma sana! Uko miongoni mwa watazamaji wa juu katika jiji lako wiki hii.',
        'zh': '⭐ 你的个人资料广受欢迎！本周你位列同城主页浏览量前茅。',
    },
    'notif_body_photo_tip_3x': {
        'en': '📸 Charming Tip: Updating your profile photo boosts your matches by 3x. Try it today!',
        'pt': '📸 Dica de Charme: Adicionar mais uma foto aumenta os teus matches em 3x. Experimenta hoje!',
        'fr': '📸 Conseil séduction : Ajouter une photo de plus multiplie vos matchs par 3. Essayez aujourd’hui !',
        'es': '📸 Consejo de encanto: Añadir una foto más multiplica tus matches por 3. ¡Pruébalo hoy!',
        'zu': '📸 Ithiphu Lebhizinisi: Ukungeza esinye isithombe kwandisa ukufana kwakho ngokuphindwe ka-3. Zama namuhla!',
        'xh': '📸 Icebiso Lomtsalane: Ukongeza enye ifoto kwandisa utshatiso lwakho ngokuphindwe ka-3. Zama namhlanje!',
        'af': '📸 Bekoorlike Wenk: Om nog ń foto by te voeg, verhoog jou pasmaats met 3x. Probeer dit vandag!',
        'sn': '📸 Zano reKukwezva: Kuwedzera mumwe mufananidzo kunowedzera kuwana vanhu zvakapetwa ka3. Edza nhasi!',
        'sw': '📸 Kidokezo cha Kuvutia: Kuongeza picha nyingine huongeza mechi zako mara 3. Jaribu leo!',
        'zh': '📸 魅力小贴士：更新或增添个人照片可将配对率提升 3 倍！立即尝试。',
    },
    'notif_body_daily_gift': {
        'en': '🎁 Gift of the day: Your profile was featured in the radar of 10 new people!',
        'pt': '🎁 Presente do dia: O teu perfil foi destacado no radar de 10 novas pessoas!',
        'fr': '🎁 Cadeau du jour : Votre profil a été mis en avant sur le radar de 10 nouvelles personnes !',
        'es': '🎁 Regalo del día: ¡Tu perfil fue destacado en el radar de 10 nuevas personas!',
        'zu': '🎁 Isipho sosuku: Iphrofayili yakho igqanyiswe ku-radar yabantu abasha abayi-10!',
        'xh': '🎁 Isipho sosuku: Iprofayili yakho iqaqambiswe kwi-radar yabantu abatsha abali-10!',
        'af': '🎁 Geskenk van die dag: Jou profiel is in die radar van 10 nuwe mense uitgelig!',
        'sn': '🎁 Chipo chezuva: Purofayiri yako yaratidzwa mu radar yevanhu gumi vatsva!',
        'sw': '🎁 Zawadi ya siku: Wasifu wako umeangaziwa kwenye rada ya watu 10 wapya!',
        'zh': '🎁 今日专属好礼：你的主页已被推荐置顶至 10 位新用户的探索雷达！',
    },
    'notif_body_retention_nearby': {
        'en': 'There are 5 new authentic profiles near you in {loc}! 🔥',
        'pt': 'Há 5 novos perfis autênticos perto de ti em {loc}! 🔥',
        'fr': 'Il y a 5 nouveaux profils authentiques près de vous à {loc} ! 🔥',
        'es': '¡Hay 5 nuevos perfiles auténticos cerca de ti en {loc}! 🔥',
        'zu': 'Kunamaphrofayili amasha angempela angu-5 eduze kwakho e-{loc}! 🔥',
        'xh': 'Kukho iiprofayili ezintsha zokwenyani ezi-5 kufupi nawe e-{loc}! 🔥',
        'af': 'Daar is 5 nuwe outentieke profiele naby jou in {loc}! 🔥',
        'sn': 'Kune mapurofayiri matsva mashanu echokwadi pedyo newe mu{loc}! 🔥',
        'sw': 'Kuna wasifu 5 mpya wa kweli karibu nawe huko {loc}! 🔥',
        'zh': '在 {loc} 发现了 5 位就在你身边的真实心动新用户！🔥',
    },
    'notif_body_retention_waiting': {
        'en': 'Don\'t miss out! New meaningful connections are waiting for you today ✨',
        'pt': 'Não fiques de fora! Novas conexões estão à tua espera hoje ✨',
        'fr': 'Ne manquez rien ! De nouvelles connexions vous attendent aujourd’hui ✨',
        'es': '¡No te lo pierdas! Nuevas conexiones te esperan hoy ✨',
        'zu': 'Ungaphuthelwa! Ukuxhumana okusha kukulindile namuhla ✨',
        'xh': 'Ungaphoswa! Unxibelelwano olutsha lukulindile namhlanje ✨',
        'af': 'Moenie uitmis nie! Nuwe konneksies wag vandag op jou ✨',
        'sn': 'Usasiyirwe kumashure! Kubatana kutsva kwakakumirira nhasi ✨',
        'sw': 'Usikose! Miunganisho mipya inakungoja leo ✨',
        'zh': '精彩不容错过！今日已有全新的真挚心动连结正在等待着你 ✨',
    },
    'notif_body_retention_serious': {
        'en': 'Someone near you in {loc} is looking for serious conversations 💖',
        'pt': 'Alguém perto de ti em {loc} está à procura de conversas sérias 💖',
        'fr': 'Quelqu’un près de vous à {loc} recherche des conversations sérieuses 💖',
        'es': 'Alguien cerca de ti en {loc} está buscando conversaciones serias 💖',
        'zu': 'Othile oseduze kwakho e-{loc} ufuna izingxoxo ezijulile 💖',
        'xh': 'Umntu okufuphi nawe e-{loc} ufuna iincoko ezinzulu 💖',
        'af': 'Iemand naby jou in {loc} soek na ernstige gesprekke 💖',
        'sn': 'Mumwe munhu ari pedyo newe mu{loc} ari kutsvaga nhaurirano dzakadzama 💖',
        'sw': 'Mtu aliye karibu nawe huko {loc} anatafuta mazungumzo mazito 💖',
        'zh': '在 {loc} 有人正在真诚寻觅能触及心灵的深刻对话 💖',
    },
    'notif_body_retention_visitors': {
        'en': 'You have new visitors on your profile today! Come check them out 👀',
        'pt': 'Tens novos visitantes no teu perfil hoje! Entra para conferir 👀',
        'fr': 'Vous avez de nouveaux visiteurs sur votre profil aujourd’hui ! Venez voir 👀',
        'es': '¡Tienes nuevos visitantes en tu perfil hoy! Entra para verlos 👀',
        'zu': 'Unezivakashi ezintsha kuphrofayili yakho namuhla! Ngena uzobheka 👀',
        'xh': 'Uneendwendwe ezintsha kwiprofayili yakho namhlanje! Ngena uze ujonge 👀',
        'af': 'Jy het vandag nuwe besoekers op jou profiel! Kom kyk gerus 👀',
        'sn': 'Une vashanyi vatsva papurofayiri yako nhasi! Pinda uone 👀',
        'sw': 'Una wageni wapya kwenye wasifu wako leo! Ingia kuangalia 👀',
        'zh': '今天又有新的访客浏览了你的主页！立即进入查看 👀',
    },
}

# Merge domain_keys into data
for k, v_map in domain_keys.items():
    for lang in languages:
        data[lang][k] = v_map.get(lang, v_map['en'])

# Build clean dart code
def escape_dart_str(s):
    return s.replace('\\', '\\\\').replace("'", "\\'").replace('$', '\\$')

dart_lines = []
dart_lines.append("// Auto-generated clean localization provider for SparkMatch")
dart_lines.append("// Supporting 10 Languages: en, pt, fr, es, zu, xh, af, sn, sw, zh")
dart_lines.append("import 'package:flutter/material.dart';")
dart_lines.append("import 'package:flutter_riverpod/flutter_riverpod.dart';")
dart_lines.append("import 'package:shared_preferences/shared_preferences.dart';\n")

dart_lines.append("""class AppLocaleNotifier extends StateNotifier<Locale> {
  static const String _prefKey = 'selected_app_language';

  AppLocaleNotifier() : super(const Locale('en')) {
    _loadSavedLocale();
  }

  Future<void> _loadSavedLocale() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      final savedCode = prefs.getString(_prefKey);
      if (savedCode != null && savedCode.isNotEmpty) {
        state = Locale(savedCode);
      }
    } catch (_) {}
  }

  Future<void> setLocale(String languageCode) async {
    state = Locale(languageCode);
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString(_prefKey, languageCode);
    } catch (_) {}
  }
}

final appLocaleProvider = StateNotifierProvider<AppLocaleNotifier, Locale>((ref) {
  return AppLocaleNotifier();
});

class AppTranslations {
  final String languageCode;

  AppTranslations(this.languageCode);

  static const Map<String, Map<String, String>> _localizedValues = {""")

for lang in languages:
    dart_lines.append(f"    '{lang}': {{")
    for k in sorted(data[lang].keys()):
        val = data[lang][k]
        escaped = escape_dart_str(val)
        dart_lines.append(f"      '{k}': '{escaped}',")
    dart_lines.append("    },")

dart_lines.append("""  };

  String get(String key) {
    return _localizedValues[languageCode]?[key] ??
           _localizedValues['en']?[key] ??
           _localizedValues['pt']?[key] ??
           key;
  }

  // --- Gender Localization ---
  String localizeGender(String? rawGender) {
    if (rawGender == null || rawGender.trim().isEmpty) return '';
    final clean = rawGender.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('mulher') || lower.contains('woman') || lower.contains('femme') || lower.contains('mujer') || lower.contains('female') || lower.contains('umfazi') || lower.contains('vrou') || lower.contains('mukadzi') || lower.contains('mwanamke') || lower.contains('女性') || lower.contains('女士')) {
      return get('gender_woman');
    }
    if (lower.contains('homem') || lower.contains('man') || lower.contains('homme') || lower.contains('hombre') || lower.contains('male') || lower.contains('indoda') || lower.contains('murume') || lower.contains('mwanamume') || lower.contains('男性') || lower.contains('男士')) {
      return get('gender_man');
    }
    if (lower.contains('não-binário') || lower.contains('nao-binario') || lower.contains('non-binary') || lower.contains('non binaire') || lower.contains('no binario') || lower.contains('非二元')) {
      return get('gender_non_binary');
    }
    return clean;
  }

  // --- Relationship Intention Localization ---
  String localizeIntention(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('sério') || lower.contains('serio') || lower.contains('serious') || lower.contains('sérieuse') || lower.contains('seria') || lower.contains('obubalulekile') || lower.contains('olunzulu') || lower.contains('ernstige') || lower.contains('hwakadzama') || lower.contains('mzito') || lower.contains('认真')) {
      return get('relationship_serious');
    }
    if (lower.contains('casual') || lower.contains('algo casual') || lower.contains('something casual') || lower.contains('décontracté') || lower.contains('informal') || lower.contains('kawaida') || lower.contains('随性')) {
      return get('relationship_casual');
    }
    if (lower.contains('amigos') || lower.contains('friends') || lower.contains('amis') || lower.contains('abangane') || lower.contains('vriende') || lower.contains('shamwari') || lower.contains('marafiki') || lower.contains('朋友')) {
      return get('relationship_friendship');
    }
    if (lower.contains('calma') || lower.contains('take it easy') || lower.contains('discover') || lower.contains('tranquillement') || lower.contains('ontdek') || lower.contains('utulivu') || lower.contains('顺其自然')) {
      return get('relationship_open');
    }
    if (lower.contains('conversar') || lower.contains('conectar') || lower.contains('chat') || lower.contains('discuter') || lower.contains('gesels') || lower.contains('zungumza') || lower.contains('畅聊')) {
      return get('relationship_connect');
    }
    if (lower.contains('casamento') || lower.contains('marriage') || lower.contains('mariage') || lower.contains('matrimonio') || lower.contains('umshado') || lower.contains('huwelik') || lower.contains('muchato') || lower.contains('ndoa') || lower.contains('婚姻')) {
      return get('relationship_marriage');
    }
    if (lower.contains('viagem') || lower.contains('travel') || lower.contains('voyage') || lower.contains('viajes') || lower.contains('reismaatjie') || lower.contains('safari') || lower.contains('旅行伴侣')) {
      return get('relationship_travel');
    }

    final direct = get(clean);
    if (direct != clean) {
      return direct;
    }

    return clean;
  }

  // --- Interest & Passions (Likes) Localization ---
  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('semba')) return get('interest_semba');
    if (lower.contains('kizomba')) return get('interest_kizomba');
    if (lower.contains('marrabenta')) return get('interest_marrabenta');
    if (lower.contains('funk')) return get('interest_funk');
    if (lower.contains('fado')) return get('interest_fado');
    if (lower.contains('churrasco') || lower.contains('bbq') || lower.contains('braai') || lower.contains('barbecue') || lower.contains('nyama choma') || lower.contains('烧烤')) return get('interest_churrasco');
    if (lower.contains('praia') || lower.contains('beach') || lower.contains('plage') || lower.contains('playa') || lower.contains('strand') || lower.contains('pwani') || lower.contains('海滩')) return get('interest_praia');
    if (lower.contains('viagens') || lower.contains('travel') || lower.contains('voyages') || lower.contains('viajes') || lower.contains('reis') || lower.contains('kusafiri') || lower.contains('旅行')) return get('interest_viagens');
    if (lower.contains('café') || lower.contains('cafe') || lower.contains('coffee') || lower.contains('koffie') || lower.contains('kahawa') || lower.contains('咖啡')) return get('interest_cafe');
    if (lower.contains('futebol') || lower.contains('football') || lower.contains('soccer') || lower.contains('fútbol') || lower.contains('sokker') || lower.contains('kandanda') || lower.contains('足球')) return get('interest_futebol');
    if (lower.contains('cinema') || lower.contains('pipoca') || lower.contains('movie') || lower.contains('popcorn') || lower.contains('film') || lower.contains('sinema') || lower.contains('电影')) return get('interest_cinema');
    if (lower.contains('gaming') || lower.contains('jogos') || lower.contains('video games') || lower.contains('jeux') || lower.contains('speletjies') || lower.contains('游戏')) return get('interest_gaming');
    if (lower.contains('gastronomia') || lower.contains('culinária') || lower.contains('food') || lower.contains('cuisine') || lower.contains('matapa') || lower.contains('camarão') || lower.contains('mapishi') || lower.contains('美食')) return get('interest_gastronomia');
    if (lower.contains('tecnologia') || lower.contains('tech') || lower.contains('inovação') || lower.contains('innovation') || lower.contains('tecnología') || lower.contains('teknolojia') || lower.contains('科技')) return get('interest_tecnologia');
    if (lower.contains('música') || lower.contains('musica') || lower.contains('music') || lower.contains('musique') || lower.contains('concerts') || lower.contains('festivais') || lower.contains('muziki') || lower.contains('音乐')) return get('interest_musica');
    if (lower.contains('arte') || lower.contains('art') || lower.contains('cultura') || lower.contains('culture') || lower.contains('kuns') || lower.contains('sanaa') || lower.contains('艺术')) return get('interest_arte');
    if (lower.contains('livros') || lower.contains('leitura') || lower.contains('books') || lower.contains('reading') || lower.contains('livres') || lower.contains('libros') || lower.contains('boeke') || lower.contains('vitabu') || lower.contains('阅读')) return get('interest_livros');
    if (lower.contains('fitness') || lower.contains('ginásio') || lower.contains('gym') || lower.contains('musculation') || lower.contains('gimnasio') || lower.contains('fiksheid') || lower.contains('健身')) return get('interest_fitness');
    if (lower.contains('dança') || lower.contains('dance') || lower.contains('danse') || lower.contains('baile') || lower.contains('ukudansa') || lower.contains('dans') || lower.contains('kuceka') || lower.contains('kucheza') || lower.contains('舞蹈')) return get('interest_danca');
    if (lower.contains('fotografia') || lower.contains('photo') || lower.contains('fotografía') || lower.contains('picha') || lower.contains('摄影')) return get('interest_fotografia');
    if (lower.contains('natureza') || lower.contains('nature') || lower.contains('naturaleza') || lower.contains('umvelo') || lower.contains('natuur') || lower.contains('asili') || lower.contains('大自然')) return get('interest_natureza');
    if (lower.contains('pets') || lower.contains('animais') || lower.contains('animals') || lower.contains('animaux') || lower.contains('animales') || lower.contains('izilwane') || lower.contains('diere') || lower.contains('mhuka') || lower.contains('wanyama') || lower.contains('宠物')) return get('interest_pets');
    if (lower.contains('astrologia') || lower.contains('signos') || lower.contains('astrology') || lower.contains('astrologie') || lower.contains('astrología') || lower.contains('falaki') || lower.contains('星座')) return get('interest_astrologia');
    if (lower.contains('vinho') || lower.contains('wine') || lower.contains('vin') || lower.contains('vino') || lower.contains('iwayini') || lower.contains('wyn') || lower.contains('waini') || lower.contains('mvinyo') || lower.contains('红酒')) return get('interest_vinho');
    if (lower.contains('moda') || lower.contains('fashion') || lower.contains('mode') || lower.contains('imfashini') || lower.contains('fashoni') || lower.contains('mitindo') || lower.contains('时尚')) return get('interest_moda');
    if (lower.contains('praia') || lower.contains('sunset') || lower.contains('pôr do sol')) return get('interest_praia');

    final direct = get(clean);
    if (direct != clean) {
      return direct;
    }

    return clean;
  }

  // --- Dislikes & Dealbreakers Localization ---
  String localizeDislike(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('vácuo') || lower.contains('vacuo') || lower.contains('ghosting') || lower.contains('sem resposta')) return get('dislike_ghosting');
    if (lower.contains('atrasos') || lower.contains('pontualidade') || lower.contains('lateness') || lower.contains('unpunctual') || lower.contains('retards') || lower.contains('tardanzas')) return get('dislike_lateness');
    if (lower.contains('mentiras') || lower.contains('falsidade') || lower.contains('lies') || lower.contains('dishonesty') || lower.contains('mensonges') || lower.contains('mentiras')) return get('dislike_lies');
    if (lower.contains('fumar') || lower.contains('tabaco') || lower.contains('cigarro') || lower.contains('vape') || lower.contains('smoking') || lower.contains('fumer') || lower.contains('fumar')) return get('dislike_smoking');
    if (lower.contains('superficialidade') || lower.contains('superficial') || lower.contains('shallow')) return get('dislike_superficial');
    if (lower.contains('preconceito') || lower.contains('prejudice') || lower.contains('préjugé') || lower.contains('prejuicio')) return get('dislike_prejudice');
    if (lower.contains('arrogância') || lower.contains('arrogancia') || lower.contains('arrogance') || lower.contains('arrogancia')) return get('dislike_arrogance');
    if (lower.contains('drama') || lower.contains('desnecessário')) return get('dislike_drama');
    if (lower.contains('uma palavra') || lower.contains('one word') || lower.contains('mensagens curtas')) return get('dislike_short_msgs');
    if (lower.contains('empatia') || lower.contains('falta de empatia') || lower.contains('lack of empathy')) return get('dislike_no_empathy');

    final direct = get(clean);
    if (direct != clean) {
      return direct;
    }

    return clean;
  }

  // --- Desired Qualities Localization ---
  String localizeQuality(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('sinceridade') || lower.contains('honesty') || lower.contains('sincérité') || lower.contains('sinceridad') || lower.contains('ubuqotho') || lower.contains('nyoka')) return get('quality_honesty');
    if (lower.contains('humor') || lower.contains('sentido de humor') || lower.contains('sense of humor') || lower.contains('humour') || lower.contains('ukuhleka')) return get('quality_humor');
    if (lower.contains('gentileza') || lower.contains('bondade') || lower.contains('kindness') || lower.contains('gentillesse') || lower.contains('amabilidade') || lower.contains('umusa')) return get('quality_kindness');
    if (lower.contains('lealdade') || lower.contains('fidelidade') || lower.contains('loyalty') || lower.contains('loyauté') || lower.contains('lealtad') || lower.contains('ukuthembeka')) return get('quality_loyalty');
    if (lower.contains('inteligência') || lower.contains('inteligencia') || lower.contains('inteligência emocional') || lower.contains('intelligence') || lower.contains('emotional intelligence') || lower.contains('ukhono')) return get('quality_intelligence');
    if (lower.contains('confiança') || lower.contains('confidence') || lower.contains('confiance')) return get('quality_confidence');
    if (lower.contains('respeito') || lower.contains('respect') || lower.contains('respeto') || lower.contains('ukuhlonipha')) return get('quality_respect');
    if (lower.contains('ambição') || lower.contains('ambicao') || lower.contains('ambition') || lower.contains('ambición') || lower.contains('isifiso')) return get('quality_ambition');
    if (lower.contains('comunicação') || lower.contains('comunicacao') || lower.contains('communication') || lower.contains('comunicación') || lower.contains('ukuxhumana')) return get('quality_communication');

    final direct = get(clean);
    if (direct != clean) {
      return direct;
    }

    return clean;
  }

  // --- Lifestyle Fields Localization ---
  String localizeEducation(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('licenciatura') || lower.contains('bachelor') || lower.contains('graduate') || lower.contains('baccalaureat') || lower.contains('grado') || lower.contains('digri') || lower.contains('本科')) {
      return get('edu_bachelor');
    }
    if (lower.contains('mestrado') || lower.contains('master') || lower.contains('mâitrise') || lower.contains('máster') || lower.contains('硕士')) {
      return get('edu_master');
    }
    if (lower.contains('doutoramento') || lower.contains('phd') || lower.contains('doctorate') || lower.contains('doctorat') || lower.contains('doctorado') || lower.contains('博士')) {
      return get('edu_phd');
    }
    if (lower.contains('ensino médio') || lower.contains('secundário') || lower.contains('high school') || lower.contains('lycée') || lower.contains('secundaria') || lower.contains('高中')) {
      return get('edu_high_school');
    }
    if (lower.contains('universitário') || lower.contains('estudante') || lower.contains('student') || lower.contains('university') || lower.contains('étudiant') || lower.contains('大学')) {
      return get('edu_student');
    }

    final direct = get(clean);
    if (direct != clean) {
      return direct;
    }

    return clean;
  }

  String localizeDrinking(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('socialmente') || lower.contains('socially') || lower.contains('socialement') || lower.contains('社交')) {
      return get('drink_socially');
    }
    if (lower.contains('não') || lower.contains('nao') || lower.contains('never') || lower.contains('no') || lower.contains('jamais') || lower.contains('cha') || lower.contains('不饮酒') || lower.contains('从不')) {
      return get('drink_never');
    }
    if (lower.contains('frequentemente') || lower.contains('frequently') || lower.contains('souvent') || lower.contains('a menudo') || lower.contains('经常')) {
      return get('drink_frequently');
    }

    return clean;
  }

  String localizeSmoking(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('não') || lower.contains('nao') || lower.contains('never') || lower.contains('no') || lower.contains('non') || lower.contains('cha') || lower.contains('不抽烟') || lower.contains('从不')) {
      return get('smoke_never');
    }
    if (lower.contains('socialmente') || lower.contains('socially') || lower.contains('socialement') || lower.contains('社交')) {
      return get('smoke_socially');
    }
    if (lower.contains('fumador') || lower.contains('frequentemente') || lower.contains('regularly') || lower.contains('fumeur') || lower.contains('fumador') || lower.contains('经常')) {
      return get('smoke_regularly');
    }

    return clean;
  }

  String localizeWantKids(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('quero') || lower.contains('want kids') || lower.contains('veut') || lower.contains('quiero') || lower.contains('aberto a ter') || lower.contains('open to') || lower.contains('想')) {
      return get('kids_want');
    }
    if (lower.contains('não quero') || lower.contains('don\'t want') || lower.contains('ne veut pas') || lower.contains('no quiero') || lower.contains('不想')) {
      return get('kids_dont_want');
    }
    if (lower.contains('não tenho certeza') || lower.contains('not sure') || lower.contains('pas sûr') || lower.contains('no estoy seguro') || lower.contains('不确定')) {
      return get('kids_not_sure');
    }

    return clean;
  }

  String localizeHasKids(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('não tenho') || lower.contains('nao tenho') || lower.contains('don\'t have') || lower.contains('n\'a pas') || lower.contains('no tengo') || lower.contains('无子女') || lower.contains('没有')) {
      return get('has_kids_no');
    }
    if (lower.contains('tenho') || lower.contains('have kids') || lower.contains('a des enfants') || lower.contains('tengo') || lower.contains('有子女') || lower.contains('有孩子')) {
      return get('has_kids_yes');
    }

    return clean;
  }

  String localizePolitics(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('moderado') || lower.contains('moderate') || lower.contains('modéré') || lower.contains('温和')) {
      return get('pol_moderate');
    }
    if (lower.contains('liberal') || lower.contains('progressista') || lower.contains('progressive') || lower.contains('libéral') || lower.contains('自由')) {
      return get('pol_liberal');
    }
    if (lower.contains('conservador') || lower.contains('conservative') || lower.contains('conservateur') || lower.contains('保守')) {
      return get('pol_conservative');
    }
    if (lower.contains('apolítico') || lower.contains('apolitico') || lower.contains('apolitical') || lower.contains('apolitique') || lower.contains('不关心政治')) {
      return get('pol_apolitical');
    }

    return clean;
  }

  String localizeReligion(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('cristão') || lower.contains('cristao') || lower.contains('christian') || lower.contains('chrétien') || lower.contains('cristiano') || lower.contains('基督教')) {
      return get('rel_christian');
    }
    if (lower.contains('muçulmano') || lower.contains('muculmano') || lower.contains('muslim') || lower.contains('musulman') || lower.contains('musulmán') || lower.contains('伊斯兰教')) {
      return get('rel_muslim');
    }
    if (lower.contains('espiritual') || lower.contains('spiritual') || lower.contains('spirituel') || lower.contains('灵性')) {
      return get('rel_spiritual');
    }
    if (lower.contains('ateu') || lower.contains('agnóstico') || lower.contains('agnostico') || lower.contains('atheist') || lower.contains('agnostic') || lower.contains('athée') || lower.contains('agnostique') || lower.contains('ateo') || lower.contains('agnóstico') || lower.contains('无神论') || lower.contains('不可知论')) {
      return get('rel_atheist');
    }

    return clean;
  }

  // --- City and Location Localization ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('maputo')) return get('city_maputo');
    if (lower.contains('luanda')) return get('city_luanda');
    if (lower.contains('lisboa') || lower.contains('lisbon')) return get('city_lisbon');
    if (lower.contains('porto')) return get('city_porto');
    if (lower.contains('são paulo') || lower.contains('sao paulo')) return get('city_sao_paulo');
    if (lower.contains('rio de janeiro') || lower.contains('rio')) return get('city_rio_de_janeiro');
    if (lower.contains('praia')) return get('city_praia');
    if (lower.contains('bissau')) return get('city_bissau');
    if (lower.contains('são tomé') || lower.contains('sao tome')) return get('city_sao_tome');
    if (lower.contains('dili') || lower.contains('díli')) return get('city_dili');
    if (lower.contains('macau')) return get('city_macau');
    if (lower.contains('johannesburg') || lower.contains('joanesburgo')) return get('city_johannesburg');
    if (lower.contains('cape town') || lower.contains('cidade do cabo')) return get('city_cape_town');
    if (lower.contains('durban')) return get('city_durban');
    if (lower.contains('harare')) return get('city_harare');
    if (lower.contains('nairobi')) return get('city_nairobi');
    if (lower.contains('dar es salaam') || lower.contains('dar-es-salaam')) return get('city_dar_es_salaam');
    if (lower.contains('beijing') || lower.contains('pequim')) return get('city_beijing');
    if (lower.contains('shanghai') || lower.contains('xangai')) return get('city_shanghai');
    if (lower.contains('london') || lower.contains('londres')) return get('city_london');
    if (lower.contains('paris')) return get('city_paris');
    if (lower.contains('madrid') || lower.contains('madri')) return get('city_madrid');
    if (lower.contains('new york') || lower.contains('nova iorque') || lower.contains('nova york')) return get('city_new_york');
    if (lower.contains('benguela')) return get('city_benguela');
    if (lower.contains('matola')) return get('city_matola');
    if (lower.contains('beira')) return get('city_beira');
    if (lower.contains('nampula')) return get('city_nampula');
    if (lower.contains('huambo')) return get('city_huambo');
    if (lower.contains('lubango')) return get('city_lubango');
    if (lower.contains('brasilia') || lower.contains('brasília')) return get('city_brasilia');
    if (lower.contains('salvador')) return get('city_salvador');

    return clean;
  }

  String localizeCountry(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('moçambique') || lower.contains('mozambique') || lower.contains('mozambiki') || lower.contains('莫桑比克')) {
      return get('country_mozambique');
    }
    if (lower.contains('angola') || lower.contains('安哥拉')) {
      return get('country_angola');
    }
    if (lower.contains('portugal') || lower.contains('葡萄牙')) {
      return get('country_portugal');
    }
    if (lower.contains('brasil') || lower.contains('brazil') || lower.contains('brézil') || lower.contains('巴西')) {
      return get('country_brazil');
    }
    if (lower.contains('cabo verde') || lower.contains('cape verde') || lower.contains('cap-vert') || lower.contains('佛得角')) {
      return get('country_cape_verde');
    }
    if (lower.contains('guiné-bissau') || lower.contains('guinea-bissau') || lower.contains('guine bissau') || lower.contains('几内亚比绍')) {
      return get('country_guinea_bissau');
    }
    if (lower.contains('são tomé') || lower.contains('sao tome') || lower.contains('saint tome') || lower.contains('圣多美')) {
      return get('country_sao_tome');
    }
    if (lower.contains('timor') || lower.contains('east timor') || lower.contains('东帝汶')) {
      return get('country_timor_leste');
    }
    if (lower.contains('guiné equatorial') || lower.contains('equatorial guinea') || lower.contains('赤道几内亚')) {
      return get('country_equatorial_guinea');
    }
    if (lower.contains('áfrica do sul') || lower.contains('south africa') || lower.contains('afrique du sud') || lower.contains('suid-afrika') || lower.contains('iningizimu afrika') || lower.contains('umzantsi afrika') || lower.contains('南非')) {
      return get('country_south_africa');
    }
    if (lower.contains('zimbábue') || lower.contains('zimbabwe') || lower.contains('津巴布韦')) {
      return get('country_zimbabwe');
    }
    return clean;
  }

  // --- Comprehensive Bio Localization ---
  String localizeBio(String? raw, [String? country]) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    // 1. Founder & Super Admin Bios
    if (lower.contains('super admin') || lower.contains('fundador') || lower.contains('founder') || lower.contains('conectando pessoas') || lower.contains('connecting authentic') || lower.contains('comunidade global') || lower.contains('global community') || lower.contains('umsubathi') || lower.contains('omseki') || lower.contains('stigter') || lower.contains('muvambi') || lower.contains('mwanzilishi') || lower.contains('管理员') || lower.contains('创始人')) {
      return get('bio_founder');
    }

    // 2. Student Bios
    if (lower.contains('estudante') || lower.contains('universitário') || lower.contains('universitario') || lower.contains('student') || lower.contains('étudiant') || lower.contains('estudiante') || lower.contains('umfundi') || lower.contains('mudzidzi') || lower.contains('mwanafunzi') || lower.contains('大学') || lower.contains('在读')) {
      if (lower.contains('medicina') || lower.contains('medicine') || lower.contains('médecine') || lower.contains('médica') || lower.contains('医科') || lower.contains('医学')) {
        return get('bio_student_med');
      }
      if (lower.contains('direito') || lower.contains('law') || lower.contains('droit') || lower.contains('derecho') || lower.contains('umthetho') || lower.contains('法学') || lower.contains('法律')) {
        return get('bio_student_law');
      }
      if (lower.contains('engenharia') || lower.contains('engineering') || lower.contains('ingénierie') || lower.contains('ingeniería') || lower.contains('injiniya') || lower.contains('工科') || lower.contains('工程')) {
        return get('bio_student_eng');
      }
      return get('bio_student');
    }

    // 3. Mock Seeder Profiles Bios
    if (lower.contains('arquiteta de interiores') || lower.contains('arquiteto de interiores') || (lower.contains('marrabenta') && lower.contains('camarão'))) {
      return get('bio_amina');
    }
    if (lower.contains('designer de moda') || (lower.contains('semba') && lower.contains('ilha de luanda'))) {
      return get('bio_kiara');
    }
    if (lower.contains('médica cirurgiã') || lower.contains('medica cirurgia') || (lower.contains('macuti') && lower.contains('barriga doer'))) {
      return get('bio_celma');
    }
    if (lower.contains('restauração') || lower.contains('restauracao') || (lower.contains('benguela') && lower.contains('peixe grelhado'))) {
      return get('bio_weza');
    }
    if (lower.contains('jornalista & apresentadora') || (lower.contains('nacala') && lower.contains('ilhas de moçambique'))) {
      return get('bio_zeneida');
    }
    if (lower.contains('fotógrafa de paisagens') || lower.contains('fotografa de paisagens') || (lower.contains('leba') && lower.contains('montanhas'))) {
      return get('bio_euridice');
    }
    if (lower.contains('produtora cultural') || (lower.contains('morna na alma') && lower.contains('kizomba nos pés'))) {
      return get('bio_catia');
    }
    if (lower.contains('médica veterinária') || lower.contains('medica veterinaria') || (lower.contains('rio tejo') && lower.contains('fado'))) {
      return get('bio_ines');
    }
    if (lower.contains('engenheira de dados') || (lower.contains('funk no talo') && lower.contains('atleta de praia'))) {
      return get('bio_beatriz');
    }
    if (lower.contains('bióloga marinha') || lower.contains('biologa marinha') || (lower.contains('ilha verde') && lower.contains('biodiversidade'))) {
      return get('bio_nayla');
    }
    if (lower.contains('advogada & ativista') || lower.contains('advogado & ativista') || (lower.contains('riqueza cultural') && lower.contains('sorrisos sinceros'))) {
      return get('bio_yara');
    }
    if ((lower.contains('engenheiro civil') && lower.contains('músico')) || (lower.contains('engenheiro civil') && lower.contains('musico'))) {
      return get('bio_gabriel');
    }

    // 4. Generic Repo Bios
    if (lower.contains('conectando com pessoas incríveis') || lower.contains('connecting with amazing people')) {
      return get('bio_connecting');
    }
    if (lower.contains('meaningful sparks and authentic connection') || lower.contains('faíscas especiais e conexões autênticas')) {
      return get('bio_preset_sparks');
    }
    if (lower.contains('demonstrou interesse no teu perfil no dá match') || lower.contains('showed interest in your profile on sparkmatch')) {
      return get('bio_match_interest');
    }

    // 5. Presets
    if (lower.contains('viagens') || lower.contains('travel') || lower.contains('voyages') || lower.contains('apaixonado por viagens') || lower.contains('passionné') || lower.contains('apasionado') || lower.contains('reismaatjie') || lower.contains('kufamba')) {
      if (lower.contains('música') || lower.contains('music') || lower.contains('conversas') || lower.contains('conversations')) {
        return get('bio_preset_travel');
      }
    }
    if (lower.contains('autênticas') || lower.contains('authentic') || lower.contains('authentiques') || lower.contains('auténticas') || lower.contains('inesquecíveis') || lower.contains('unforgettable') || lower.contains('ougenblikke') || lower.contains('ndangariro')) {
      return get('bio_preset_authentic');
    }
    if (lower.contains('música') || lower.contains('music') || lower.contains('musique') || lower.contains('vibrações') || lower.contains('good vibes') || lower.contains('boas vibrações') || lower.contains('energie') || lower.contains('energia')) {
      return get('bio_preset_music');
    }
    if (lower.contains('conhecer pessoas') || lower.contains('meet people') || lower.contains('rencontrer') || lower.contains('fazer amigos') || lower.contains('make friends') || lower.contains('memórias') || lower.contains('memories') || lower.contains('herinneringe')) {
      return get('bio_preset_friends');
    }

    // 6. Standalone Occupations & Professions
    if (lower == 'médico' || lower == 'médica' || lower == 'medico' || lower == 'medica' || lower == 'doctor' || lower == 'médecin') return get('prof_doctor');
    if (lower == 'engenheiro' || lower == 'engenheira' || lower == 'engineer' || lower == 'ingénieur') return get('prof_engineer');
    if (lower == 'arquiteto' || lower == 'arquiteta' || lower == 'architect' || lower == 'architecte') return get('prof_architect');
    if (lower == 'designer' || lower == 'diseñador') return get('prof_designer');
    if (lower == 'advogado' || lower == 'advogada' || lower == 'lawyer' || lower == 'avocat') return get('prof_lawyer');
    if (lower == 'professor' || lower == 'professora' || lower == 'teacher' || lower == 'professeur') return get('prof_teacher');
    if (lower == 'enfermeiro' || lower == 'enfermeira' || lower == 'nurse' || lower == 'infirmier') return get('prof_nurse');
    if (lower == 'empreendedor' || lower == 'empreendedora' || lower == 'empresário' || lower == 'empresária' || lower == 'entrepreneur') return get('prof_entrepreneur');
    if (lower == 'músico' || lower == 'música' || lower == 'musico' || lower == 'musician' || lower == 'musicien') return get('prof_musician');
    if (lower == 'fotógrafo' || lower == 'fotógrafa' || lower == 'fotografo' || lower == 'fotografa' || lower == 'photographer' || lower == 'photographe') return get('prof_photographer');
    if (lower == 'jornalista' || lower == 'journalist' || lower == 'journaliste') return get('prof_journalist');

    // 7. Direct key check
    final direct = get(clean);
    if (direct != clean) {
      return direct;
    }

    return clean;
  }

  // --- Time Ago Formatter ---
  String formatTimeAgo(DateTime dateTime) {
    final now = DateTime.now();
    final difference = now.difference(dateTime);

    if (difference.inSeconds < 60) {
      return get('time_now');
    } else if (difference.inMinutes < 60) {
      return get('time_ago_m').replaceAll('{n}', '${difference.inMinutes}');
    } else if (difference.inHours < 24) {
      return get('time_ago_h').replaceAll('{n}', '${difference.inHours}');
    } else if (difference.inDays == 1) {
      return get('time_yesterday');
    } else if (difference.inDays < 7) {
      return get('time_ago_d').replaceAll('{n}', '${difference.inDays}');
    } else {
      return '${dateTime.day}/${dateTime.month}';
    }
  }

  // --- Dynamic Notification Localizers ---
  String localizeNotificationTitle(String? title, {String? type, String? userName}) {
    if (title == null || title.trim().isEmpty) return get('notifications_title');
    final clean = title.trim();
    final lower = clean.toLowerCase();

    if (lower.contains('deu match') || lower.contains('match!') || type == 'match') {
      return get('notif_title_match');
    }
    if (lower.contains('nova mensagem') || lower.contains('new message') || lower.contains('nouveau message') || lower.contains('nuevo mensaje') || type == 'chat') {
      final name = userName ?? _extractNameFromTitle(clean) ?? '';
      if (name.isNotEmpty) {
        return get('notif_title_message').replaceAll('{name}', name);
      }
      return get('notif_title_message').replaceAll('de {name}', '').replaceAll('from {name}', '').replaceAll('{name}', '').trim();
    }
    if (lower.contains('visitou') || lower.contains('visited') || type == 'profile_visit') {
      return get('notif_title_visit');
    }
    if (lower.contains('gostaram do teu') || lower.contains('liked your profile') || lower.contains('novo like') || type == 'profile_like') {
      return get('notif_title_like');
    }
    if (lower.contains('super like') || lower.contains('superlike') || type == 'super_like') {
      return get('notif_title_super_like');
    }
    if (lower.contains('novo interesse') || lower.contains('new interest') || type == 'indirect_interest' || type == 'interest') {
      return get('notif_title_interest');
    }
    if (lower.contains('afinidade alta') || lower.contains('high affinity') || type == 'high_affinity') {
      return get('notif_title_affinity');
    }
    if (lower.contains('novos perfis') || lower.contains('new profiles') || type == 'new_profiles') {
      final loc = _extractLocationFromBody(clean);
      if (loc != null && loc.isNotEmpty) {
        return get('notif_title_city_profiles').replaceAll('{loc}', localizeCity(loc));
      }
      return get('notif_title_city_profiles').replaceAll('{loc}', '').trim();
    }
    if (lower.contains('sintonia') || lower.contains('cultural harmony') || type == 'cultural_affinity') {
      return get('notif_title_harmony');
    }
    if (lower.contains('olhar para ti') || lower.contains('looking at you') || type == 'curiosity_mystery') {
      return get('notif_title_curiosity');
    }
    if (lower.contains('não deixes a conversa morrer') || lower.contains('keep the spark') || type == 'anti_vacuo') {
      return get('notif_title_antivacuo');
    }
    if (lower.contains('radar de conexões') || lower.contains('connection radar') || type == 'city_peak') {
      final loc = _extractLocationFromBody(clean);
      if (loc != null && loc.isNotEmpty) {
        return get('notif_title_radar').replaceAll('{loc}', localizeCity(loc));
      }
      return get('notif_title_radar').replaceAll('{loc}', '').trim();
    }
    if (lower.contains('bónus diário') || lower.contains('daily bonus') || type == 'daily_reward') {
      return get('notif_title_reward');
    }
    if (lower.contains('3x mais likes') || lower.contains('3x more likes') || type == 'photo_suggestion') {
      return get('notif_title_photo_tip');
    }
    if (lower.contains('dá match hoje') || lower.contains('spark match today') || type == 'retention') {
      return get('notif_title_retention');
    }
    if (lower.contains('pro') || lower.contains('vip') || lower.contains('premium')) {
      return get('notif_title_pro_activated');
    }

    return clean;
  }

  String? _extractNameFromTitle(String title) {
    final match = RegExp(r'(?:de|from|de la parte de|ngokuka)\\s+([A-Za-z\\u00C0-\\u00FF\\s]+)', caseSensitive: false).firstMatch(title);
    if (match != null) {
      return match.group(1)?.trim();
    }
    return null;
  }

  String localizeNotificationBody(String? body, {Map<String, dynamic>? data}) {
    if (body == null || body.trim().isEmpty) return '';
    final clean = body.trim();
    final lower = clean.toLowerCase();

    final userName = data?['userName'] as String? ?? _extractNameFromBody(clean);
    final location = data?['location'] as String? ?? data?['city'] as String? ?? _extractLocationFromBody(clean);
    final interest = data?['interest'] as String?;
    final affinity = data?['affinity'] as String? ?? '98';
    final count = data?['count'] as String? ?? '5';

    // 1. Matches
    if (lower.contains('gostaram um do outro') || lower.contains('deram match') || lower.contains('deu match') || lower.contains('matched')) {
      return userName != null
          ? get('notif_body_match_with_name').replaceAll('{name}', userName)
          : get('notif_body_match_generic');
    }

    // 2. Chat / Messages
    if (lower.contains('enviou-te uma mensagem') || lower.contains('mandou-te uma mensagem') || lower.contains('enviou uma mensagem') || lower.contains('sent you a message') || lower.contains('recebeste uma nova mensagem')) {
      if (userName != null) {
        return get('notif_body_new_msg').replaceAll('{name}', userName);
      }
      return get('notif_body_message_generic');
    }

    // 3. Indirect Interest / Likes
    if (lower.contains('prestes atenção') || lower.contains('attention')) {
      return userName != null
          ? get('notif_body_attention').replaceAll('{name}', userName)
          : get('notif_body_like_generic');
    }
    if (lower.contains('esteve a olhar para o teu perfil') || lower.contains('was checking out your profile')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_viewed_profile')
          .replaceAll('{name}', userName ?? get('someone'))
          .replaceAll('{loc}', locStr);
    }
    if (lower.contains('like secreto') || lower.contains('secret like')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_secret_like').replaceAll('{loc}', locStr);
    }
    if (lower.contains('sinal de interesse') || lower.contains('sign of interest')) {
      return get('notif_body_interest_signal').replaceAll('{name}', userName ?? get('someone'));
    }
    if (lower.contains('irresistível') || lower.contains('irresistivel') || lower.contains('irresistible')) {
      return get('notif_body_interest_irresistible').replaceAll('{name}', userName ?? get('someone'));
    }
    if (lower.contains('acaba de visitar o teu perfil') || (lower.contains('visitar') && lower.contains('dizer olá'))) {
      return get('notif_body_visit_hello').replaceAll('{name}', userName ?? get('someone'));
    }
    if (lower.contains('gostou do teu perfil') || (lower.contains('gostou') && lower.contains('desapareça'))) {
      return get('notif_body_like_click').replaceAll('{name}', userName ?? get('someone'));
    }

    // 4. High Affinity
    if (lower.contains('afinidade') && (lower.contains('está perto de ti') || lower.contains('near you'))) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_high_affinity')
          .replaceAll('{n}', affinity)
          .replaceAll('{loc}', locStr);
    }

    // 5. New City Profiles
    if (lower.contains('perfis adicionados em') || (lower.contains('novos') && lower.contains('perfis adicionados'))) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_new_city_profiles')
          .replaceAll('{count}', count)
          .replaceAll('{loc}', locStr);
    }

    // 6. Cultural Harmony & Shared Interests
    if (lower.contains('partilham a mesma vibe') || lower.contains('share the same vibe')) {
      final interestStr = interest != null ? localizeInterest(interest) : 'Kizomba & Marrabenta';
      return get('notif_body_cultural_vibe')
          .replaceAll('{name}', userName ?? get('someone'))
          .replaceAll('{interest}', interestStr);
    }
    if (lower.contains('encontrámos alguém em') && lower.contains('relacionamento sério')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_city_seeking').replaceAll('{loc}', locStr);
    }
    if (lower.contains('ama') && lower.contains('acabou de ver o teu perfil')) {
      final interestStr = interest != null ? localizeInterest(interest) : 'Música & Praia';
      return get('notif_body_loves_interest')
          .replaceAll('{name}', userName ?? get('someone'))
          .replaceAll('{interest}', interestStr);
    }

    // 7. Curiosity & Mystery
    if (lower.contains('30 segundos') || lower.contains('30 seconds')) {
      return get('notif_body_30s_photos');
    }
    if (lower.contains('like vip') || lower.contains('vip like')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_vip_like_deck').replaceAll('{loc}', locStr);
    }
    if (lower.contains('98% de química') || lower.contains('98% de quimica') || lower.contains('98% chemistry')) {
      return get('notif_body_chemistry');
    }
    if (lower.contains('sinal de charme') || lower.contains('charm signal')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_charm_signal')
          .replaceAll('{name}', userName ?? get('someone'))
          .replaceAll('{loc}', locStr);
    }

    // 8. Anti-Vacuo
    if (lower.contains('precisa de faísca') || lower.contains('needs a spark')) {
      return get('notif_body_chat_spark').replaceAll('{name}', userName ?? get('someone'));
    }
    if (lower.contains('não deixes o clima arrefecer') || lower.contains('nao deixes o clima arrefecer') || lower.contains('cool down')) {
      return get('notif_body_chat_cooldown').replaceAll('{name}', userName ?? get('someone'));
    }
    if (lower.contains('24h para enviar a primeira mensagem') || lower.contains('24h to send the first message')) {
      return get('notif_body_match_24h');
    }
    if (lower.contains('fez uma pergunta no chat') || lower.contains('asked a question in chat')) {
      return get('notif_body_chat_question').replaceAll('{name}', userName ?? get('someone'));
    }

    // 9. City Peak & FOMO
    if (lower.contains('está a ferver hoje') || lower.contains('is buzzing today')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_city_boiling').replaceAll('{loc}', locStr);
    }
    if (lower.contains('marginal / costa do sol') || lower.contains('fim de tarde perfeito')) {
      return get('notif_body_sunset_coffee');
    }
    if (lower.contains('passaporte cplp') || lower.contains('lisboa e luanda')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_passport_connections').replaceAll('{loc}', locStr);
    }
    if (lower.contains('sexta-feira à noite') || lower.contains('friday night')) {
      return get('notif_body_friday_night');
    }

    // 10. Gamification & Rewards
    if (lower.contains('5 swipes diários') || lower.contains('5 daily swipes')) {
      return get('notif_body_swipes_renewed');
    }
    if (lower.contains('top de visualizações') || lower.contains('top viewed')) {
      return get('notif_body_profile_top_views');
    }
    if (lower.contains('3x mais likes') || lower.contains('adicionar mais uma foto') || lower.contains('atualiza a tua foto')) {
      return get('notif_body_photo_tip_3x');
    }
    if (lower.contains('presente do dia') || lower.contains('gift of the day') || lower.contains('radar de 10 novas pessoas')) {
      return get('notif_body_daily_gift');
    }

    // 11. Generic Retention
    if (lower.contains('novos perfis autênticos perto de ti') || lower.contains('5 novos perfis')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_retention_nearby').replaceAll('{loc}', locStr);
    }
    if (lower.contains('novas conexões estão à tua espera') || lower.contains('não fiques de fora')) {
      return get('notif_body_retention_waiting');
    }
    if (lower.contains('está à procura de conversas sérias') || lower.contains('procura de conversas sérias')) {
      final locStr = location != null ? localizeCity(location) : '';
      return get('notif_body_retention_serious').replaceAll('{loc}', locStr);
    }
    if (lower.contains('novos visitantes no teu perfil')) {
      return get('notif_body_retention_visitors');
    }

    return clean;
  }

  String? _extractNameFromBody(String body) {
    final match = RegExp(r'^(?:Tu e\\s+(?:o|a)\\s+|O\\s+|A\\s+)?([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)', caseSensitive: false).firstMatch(body);
    if (match != null) {
      final candidate = match.group(1);
      if (candidate != null && !['Tu', 'Você', 'Alguém', 'Há', 'Novos', 'Não', 'Tens', 'Os', 'O', 'A', 'Recebeste', 'Conexão', 'Passaporte', 'Fim', 'Sexta-feira', 'Presente', 'Atualiza', 'Dica', 'Alguem', 'Nao'].contains(candidate)) {
        return candidate;
      }
    }
    return null;
  }

  String? _extractLocationFromBody(String body) {
    final match = RegExp(r'(?:em|de|in|in)\\s+([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+(?:\\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)?)', caseSensitive: false).firstMatch(body);
    if (match != null) {
      return match.group(1);
    }
    return null;
  }

  // --- Badges & Subscriptions Localization ---
  String localizeBadge(String? badge) {
    if (badge == null || badge.trim().isEmpty) return get('pro_free');
    final clean = badge.toLowerCase();
    if (clean.contains('super admin') || clean.contains('admin')) {
      return get('super_admin');
    }
    if (clean.contains('pro') || clean.contains('premium') || clean.contains('vip')) {
      return get('pro_active');
    }
    if (clean.contains('verificado') || clean.contains('verified')) {
      return get('verified_member');
    }
    return get('pro_free');
  }
}

final appTranslationsProvider = Provider<AppTranslations>((ref) {
  final locale = ref.watch(appLocaleProvider);
  return AppTranslations(locale.languageCode);
});
""")

dart_code = "\n".join(dart_lines)

with open('lib/core/localization/app_language_provider.dart', 'w', encoding='utf-8') as f:
    f.write(dart_code)

print("Successfully regenerated clean lib/core/localization/app_language_provider.dart with full 10-language translations!")
