# -*- coding: utf-8 -*-
import sys, re

extra_domain_keys = {
    'upload_photo_required': {
        'en': 'Please upload at least one profile photo 📸',
        'pt': 'Por favor adiciona pelo menos uma foto de perfil 📸',
        'fr': 'Veuillez ajouter au moins une photo de profil 📸',
        'es': 'Por favor sube al menos una foto de perfil 📸',
        'zu': 'Sicela ulayishe okungenani isithombe sephrofayela esisodwa 📸',
        'xh': 'Nceda ufake ubuncinane ifoto enye yeprofayili 📸',
        'af': 'Laai asseblief minstens een profielfoto op 📸',
        'sn': 'Ndapota isa mufananidzo wepurofayiri ungangoita mumwe chete 📸',
        'sw': 'Tafadhali pakia angalau picha moja ya wasifu 📸',
        'zh': '请至少上传一张个人照片 📸'
    },
    'relationship_serious': {
        'en': 'Serious Relationship 💍', 'pt': 'Relacionamento Sério 💍', 'fr': 'Relation Sérieuse 💍', 'es': 'Relación Seria 💍',
        'zu': 'Ubudlelwano Obunzulu 💍', 'xh': 'Ulwalamano Olunzulu 💍', 'af': 'Ernstige Verhouding 💍', 'sn': 'Hukama Hwakadzama 💍',
        'sw': 'Uhusiano Mzito 💍', 'zh': '认真恋爱 💍'
    },
    'relationship_casual': {
        'en': 'Casual Dating ✨', 'pt': 'Algo Casual ✨', 'fr': 'Sorties Occasionnelles ✨', 'es': 'Algo Casual ✨',
        'zu': 'Izinto Ezivamile ✨', 'xh': 'Zokuzonwabisa ✨', 'af': 'Korttermyn Afsprake ✨', 'sn': 'Zvisina Kuzvipira ✨',
        'sw': 'Uhusiano wa Kawaida ✨', 'zh': '随性约会 ✨'
    },
    'relationship_friendship': {
        'en': 'New Friends ☕', 'pt': 'Fazer Novos Amigos ☕', 'fr': 'Nouveaux Amis ☕', 'es': 'Hacer Nuevos Amigos ☕',
        'zu': 'Ubungani Obusha ☕', 'xh': 'Abahlobo Abatsha ☕', 'af': 'Nuwe Vriende ☕', 'sn': 'Kuwana Shamwari Idzva ☕',
        'sw': 'Marafiki Wapya ☕', 'zh': '结识新朋友 ☕'
    },
    'relationship_open': {
        'en': 'Open to Explore 🌊', 'pt': 'Descobrir com Calma 🌊', 'fr': 'Découvrir avec Calme 🌊', 'es': 'Descubrir con Calma 🌊',
        'zu': 'Vulelekile Ukubona 🌊', 'xh': 'Vulelekile Ukuhlola 🌊', 'af': 'Oop om te Verken 🌊', 'sn': 'Kuzaruka Kuongorora 🌊',
        'sw': 'Wazi Kuchunguza 🌊', 'zh': '顺其自然 🌊'
    },
    'relationship_connect': {
        'en': 'Chat & Connect 🗣️', 'pt': 'Conversar & Conectar 🗣️', 'fr': 'Discuter & Connecter 🗣️', 'es': 'Conversar y Conectar 🗣️',
        'zu': 'Xoxa & Xhuma 🗣️', 'xh': 'Ncokola & Qhagamshela 🗣️', 'af': 'Gesels & Verbind 🗣️', 'sn': 'Kutaura & Kubatana 🗣️',
        'sw': 'Zungumza & Ungana 🗣️', 'zh': '畅聊与交流 🗣️'
    },
    'relationship_marriage': {
        'en': 'Marriage & Future 💒', 'pt': 'Casamento & Futuro 💒', 'fr': 'Mariage & Avenir 💒', 'es': 'Matrimonio y Futuro 💒',
        'zu': 'Umshado & Ikusasa 💒', 'xh': 'Umtshato & Ikamva 💒', 'af': 'Huwelik & Toekoms 💒', 'sn': 'Muchato & Ramangwana 💒',
        'sw': 'Ndoa & Mustakabali 💒', 'zh': '步入婚姻 💒'
    },
    'relationship_travel': {
        'en': 'Travel Partner ✈️', 'pt': 'Companhia de Viagens ✈️', 'fr': 'Partenaire de Voyage ✈️', 'es': 'Compañero de Viaje ✈️',
        'zu': 'Umngane Wohambo ✈️', 'xh': 'Umhlobo Wohambo ✈️', 'af': 'Reismaatjie ✈️', 'sn': 'Mufambidzani weRwendo ✈️',
        'sw': 'Mwenzangu wa Safari ✈️', 'zh': '旅行伴侣 ✈️'
    },
    'interest_semba': {
        'en': 'Semba 💃', 'pt': 'Semba 💃', 'fr': 'Semba 💃', 'es': 'Semba 💃',
        'zu': 'Semba 💃', 'xh': 'Semba 💃', 'af': 'Semba 💃', 'sn': 'Semba 💃',
        'sw': 'Semba 💃', 'zh': '桑巴舞 💃'
    },
    'interest_kizomba': {
        'en': 'Kizomba 🕺', 'pt': 'Kizomba 🕺', 'fr': 'Kizomba 🕺', 'es': 'Kizomba 🕺',
        'zu': 'Kizomba 🕺', 'xh': 'Kizomba 🕺', 'af': 'Kizomba 🕺', 'sn': 'Kizomba 🕺',
        'sw': 'Kizomba 🕺', 'zh': '基宗巴舞 🕺'
    },
    'interest_marrabenta': {
        'en': 'Marrabenta 🎶', 'pt': 'Marrabenta 🎶', 'fr': 'Marrabenta 🎶', 'es': 'Marrabenta 🎶',
        'zu': 'Marrabenta 🎶', 'xh': 'Marrabenta 🎶', 'af': 'Marrabenta 🎶', 'sn': 'Marrabenta 🎶',
        'sw': 'Marrabenta 🎶', 'zh': '马拉本塔 🎶'
    },
    'interest_funk': {
        'en': 'Funk 🎶', 'pt': 'Funk 🎶', 'fr': 'Funk 🎶', 'es': 'Funk 🎶',
        'zu': 'Funk 🎶', 'xh': 'Funk 🎶', 'af': 'Funk 🎶', 'sn': 'Funk 🎶',
        'sw': 'Funk 🎶', 'zh': '放克音乐 🎶'
    },
    'interest_fado': {
        'en': 'Fado 🎸', 'pt': 'Fado 🎸', 'fr': 'Fado 🎸', 'es': 'Fado 🎸',
        'zu': 'Fado 🎸', 'xh': 'Fado 🎸', 'af': 'Fado 🎸', 'sn': 'Fado 🎸',
        'sw': 'Fado 🎸', 'zh': '法朵吉他 🎸'
    },
    'interest_churrasco': {
        'en': 'Barbecue & Braai 🍖', 'pt': 'Churrasco & Braai 🍖', 'fr': 'Barbecue & Grillades 🍖', 'es': 'Barbacoa & Asado 🍖',
        'zu': 'Unyama & Braai 🍖', 'xh': 'Unyama & Braai 🍖', 'af': 'Braai & Vleis 🍖', 'sn': 'Kugocha Nyama 🍖',
        'sw': 'Nyama Choma 🍖', 'zh': '烧烤派对 🍖'
    },
    'interest_praia': {
        'en': 'Beach & Sunset 🌅', 'pt': 'Praia & Pôr do Sol 🌅', 'fr': 'Plage & Coucher de Soleil 🌅', 'es': 'Playa y Puesta de Sol 🌅',
        'zu': 'Ugu & Ukushona Kwelanga 🌅', 'xh': 'Unxweme & Ukutshona Kwelanga 🌅', 'af': 'Strand & Sonsondergang 🌅', 'sn': 'Pwani & Kuvira Kwezuva 🌅',
        'sw': 'Pwani & Machweo 🌅', 'zh': '海滩与日落 🌅'
    },
    'interest_viagens': {
        'en': 'Travel & Adventures ✈️', 'pt': 'Viagens & Aventuras ✈️', 'fr': 'Voyages & Aventures ✈️', 'es': 'Viajes y Aventuras ✈️',
        'zu': 'Uhambo & Izenzakalo ✈️', 'xh': 'Uhambo & Izinto Ezintsha ✈️', 'af': 'Reise & Avonture ✈️', 'sn': 'Kufamba & Zviitiko ✈️',
        'sw': 'Usafiri & Matukio ✈️', 'zh': '旅行与探索 ✈️'
    },
    'interest_cafe': {
        'en': 'Strong Coffee ☕', 'pt': 'Café Forte ☕', 'fr': 'Café Corsé ☕', 'es': 'Café Fuerte ☕',
        'zu': 'Ikhofi Eliqinile ☕', 'xh': 'Ikofu Eqinileyo ☕', 'af': 'Sterk Koffie ☕', 'sn': 'Kofi Yakasimba ☕',
        'sw': 'Kahawa Kali ☕', 'zh': '浓香咖啡 ☕'
    },
    'interest_futebol': {
        'en': 'Football & Soccer ⚽', 'pt': 'Futebol ⚽', 'fr': 'Football ⚽', 'es': 'Fútbol ⚽',
        'zu': 'Ibhola Lezinyawo ⚽', 'xh': 'Ibhola Ekhatywayo ⚽', 'af': 'Sokker ⚽', 'sn': 'Bhora reTsoka ⚽',
        'sw': 'Kandanda / Soka ⚽', 'zh': '足球 ⚽'
    },
    'interest_cinema': {
        'en': 'Movies & Popcorn 🍿', 'pt': 'Cinema & Pipoca 🍿', 'fr': 'Cinéma & Pop-corn 🍿', 'es': 'Cine y Palomitas 🍿',
        'zu': 'Amabhayisikobho 🍿', 'xh': 'Imiboniso Bhanyabhanya 🍿', 'af': 'Flieks & Springmielies 🍿', 'sn': 'Mafirimu & Pophoni 🍿',
        'sw': 'Sinema & Bisi 🍿', 'zh': '电影与爆米花 🍿'
    },
    'interest_gaming': {
        'en': 'Gaming & Esports 🎮', 'pt': 'Gaming & Jogos 🎮', 'fr': 'Jeux Vidéo & E-sport 🎮', 'es': 'Videojuegos 🎮',
        'zu': 'Imidlalo Yamavidiyo 🎮', 'xh': 'Imidlalo Ye-elektroniki 🎮', 'af': 'Videospeletjies 🎮', 'sn': 'Mitambo yeVhidhiyo 🎮',
        'sw': 'Michezo ya Kidijitali 🎮', 'zh': '电竞与游戏 🎮'
    },
    'interest_gastronomia': {
        'en': 'Local Gastronomy 🍲', 'pt': 'Gastronomia Local 🍲', 'fr': 'Gastronomie Locale 🍲', 'es': 'Gastronomía Local 🍲',
        'zu': 'Ukudla Kwendawo 🍲', 'xh': 'Ukutya Kwalapha 🍲', 'af': 'Plaaslike Kos 🍲', 'sn': 'Zvekudya zveMuno 🍲',
        'sw': 'Vyakula vya Asili 🍲', 'zh': '地道美食 🍲'
    },
    'interest_tecnologia': {
        'en': 'Technology & AI 💻', 'pt': 'Tecnologia & IA 💻', 'fr': 'Technologie & IA 💻', 'es': 'Tecnología e IA 💻',
        'zu': 'Ubuchwepheshe 💻', 'xh': 'Ubuchwepheshe 💻', 'af': 'Tegnologie & KI 💻', 'sn': 'Tekinoroji 💻',
        'sw': 'Teknolojia & AI 💻', 'zh': '科技与人工智能 💻'
    },
    'interest_musica': {
        'en': 'Music & Concerts 🎵', 'pt': 'Música & Concertos 🎵', 'fr': 'Musique & Concerts 🎵', 'es': 'Música y Conciertos 🎵',
        'zu': 'Umculo 🎵', 'xh': 'Umculo 🎵', 'af': 'Musiek & Konserte 🎵', 'sn': 'Mimhanzi 🎵',
        'sw': 'Muziki & Matamasha 🎵', 'zh': '音乐与现场 🎵'
    },
    'interest_arte': {
        'en': 'Art & Culture 🎨', 'pt': 'Arte & Cultura 🎨', 'fr': 'Art & Culture 🎨', 'es': 'Arte y Cultura 🎨',
        'zu': 'Ubuciko & Isiko 🎨', 'xh': 'Ubugcisa & Inkcubeko 🎨', 'af': 'Kuns & Kultuur 🎨', 'sn': 'Unyanzvi & Tsika 🎨',
        'sw': 'Sanaa & Utamaduni 🎨', 'zh': '艺术与文化 🎨'
    },
    'interest_livros': {
        'en': 'Books & Reading 📚', 'pt': 'Livros & Leitura 📚', 'fr': 'Livres & Lecture 📚', 'es': 'Libros y Lectura 📚',
        'zu': 'Izincwadi & Ukufunda 📚', 'xh': 'Iincwadi & Ukufunda 📚', 'af': 'Boeke & Lees 📚', 'sn': 'Mabhuku & Kuverenga 📚',
        'sw': 'Vitabu & Kusoma 📚', 'zh': '书籍与阅读 📚'
    },
    'interest_fitness': {
        'en': 'Fitness & Gym 🏋️', 'pt': 'Fitness & Ginásio 🏋️', 'fr': 'Fitness & Salle de Sport 🏋️', 'es': 'Fitness y Gimnasio 🏋️',
        'zu': 'Ukujima & Impilo 🏋️', 'xh': 'Ukujima & Impilo 🏋️', 'af': 'Fiksheid & Gimnasium 🏋️', 'sn': 'Kusimbisa Muviri 🏋️',
        'sw': 'Mazoezi ya Viungo 🏋️', 'zh': '健身与运动 🏋️'
    },
    'interest_natureza': {
        'en': 'Nature & Outdoors 🌲', 'pt': 'Natureza & Ar Livre 🌲', 'fr': 'Nature & Plein Air 🌲', 'es': 'Naturaleza y Aire Libre 🌲',
        'zu': 'Imvelo 🌲', 'xh': 'Indalo 🌲', 'af': 'Natuur & Buitelewe 🌲', 'sn': 'Zvisikwa 🌲',
        'sw': 'Mazingira Asilia 🌲', 'zh': '户外与大自然 🌲'
    },
    'interest_danca': {
        'en': 'Dance & Rhythm 💃', 'pt': 'Dança & Ritmo 💃', 'fr': 'Danse & Rythme 💃', 'es': 'Danza y Ritmo 💃',
        'zu': 'Ukudansa 💃', 'xh': 'Ukudanisa 💃', 'af': 'Dans & Ritme 💃', 'sn': 'Kutamba 💃',
        'sw': 'Dansi & Midundo 💃', 'zh': '舞蹈与律动 💃'
    },
    'interest_fotografia': {
        'en': 'Photography 📸', 'pt': 'Fotografia 📸', 'fr': 'Photographie 📸', 'es': 'Fotografía 📸',
        'zu': 'Ukuthatha Izithombe 📸', 'xh': 'Ukufota 📸', 'af': 'Fotografie 📸', 'sn': 'Kutora Mifananidzo 📸',
        'sw': 'Upigaji Picha 📸', 'zh': '摄影艺术 📸'
    },
    'interest_animais': {
        'en': 'Pets & Animals 🐾', 'pt': 'Animais de Estimação 🐾', 'fr': 'Animaux de Compagnie 🐾', 'es': 'Mascotas y Animales 🐾',
        'zu': 'Izilwane Ezifuywayo 🐾', 'xh': 'Izilwanyana zaseKhaya 🐾', 'af': 'Troeteldiere 🐾', 'sn': 'Zvipfuyo 🐾',
        'sw': 'Wanyama wa Kufugwa 🐾', 'zh': '萌宠与动物 🐾'
    },
    'interest_festas': {
        'en': 'Parties & Nightlife 🪩', 'pt': 'Festas & Vida Noturna 🪩', 'fr': 'Soirées & Vie Nocturne 🪩', 'es': 'Fiestas y Noche 🪩',
        'zu': 'Imicimbi 🪩', 'xh': 'Imibhiyozo 🪩', 'af': 'Partytjies & Naglewe 🪩', 'sn': 'Mabiko 🪩',
        'sw': 'Sherehe & Maisha ya Usiku 🪩', 'zh': '派对与夜生活 🪩'
    },
    'interest_desporto': {
        'en': 'Sports & Outdoor 🏆', 'pt': 'Desporto 🏆', 'fr': 'Sports & Plein Air 🏆', 'es': 'Deportes 🏆',
        'zu': 'Ezemidlalo 🏆', 'xh': 'Ezemidlalo 🏆', 'af': 'Sport 🏆', 'sn': 'Mitambo 🏆',
        'sw': 'Michezo 🏆', 'zh': '各项体育运动 🏆'
    },
    'interest_moda': {
        'en': 'Fashion & Style 👗', 'pt': 'Moda & Estilo 👗', 'fr': 'Mode & Style 👗', 'es': 'Moda y Estilo 👗',
        'zu': 'Imfashini 👗', 'xh': 'Ifashoni 👗', 'af': 'Mode & Styl 👗', 'sn': 'Fashoni 👗',
        'sw': 'Mitindo ya Mavazi 👗', 'zh': '时尚与穿搭 👗'
    },
    'dislike_unpunctuality': {
        'en': 'Lack of Punctuality ⏰', 'pt': 'Falta de Pontualidade ⏰', 'fr': 'Manque de Ponctualité ⏰', 'es': 'Falta de Puntualidad ⏰',
        'zu': 'Ukungagcini Isikhathi ⏰', 'xh': 'Ukungafiki Ngexesha ⏰', 'af': 'Onbetydsheid ⏰', 'sn': 'Kusakurumidza ⏰',
        'sw': 'Kuchelewa ⏰', 'zh': '不守时间 ⏰'
    },
    'dislike_shallowness': {
        'en': 'Superficiality 🙄', 'pt': 'Superficialidade 🙄', 'fr': 'Superficialité 🙄', 'es': 'Superficialidad 🙄',
        'zu': 'Ukuba Nobuso Kuphela 🙄', 'xh': 'Ubukhohlisi 🙄', 'af': 'Oppervlakkigheid 🙄', 'sn': 'Kusazvibata 🙄',
        'sw': 'Kujidai 🙄', 'zh': '肤浅虚荣 🙄'
    },
    'dislike_prejudice': {
        'en': 'Prejudice & Bigotry 🚫', 'pt': 'Preconceito 🚫', 'fr': 'Préjugés 🚫', 'es': 'Prejuicio 🚫',
        'zu': 'Ubandlululo 🚫', 'xh': 'Ucalucalulo 🚫', 'af': 'Vooroordeel 🚫', 'sn': 'Kusarura 🚫',
        'sw': 'Ubaguzi 🚫', 'zh': '偏见与歧视 🚫'
    },
    'dislike_smoking': {
        'en': 'Vape / Smoking 🚬', 'pt': 'Vape / Cigarro 🚬', 'fr': 'Vape / Cigarette 🚬', 'es': 'Vape / Tabaco 🚬',
        'zu': 'Ugwayi / I-Vape 🚬', 'xh': 'I-Vape / Icuba 🚬', 'af': 'Vaping / Rook 🚬', 'sn': 'Fodya 🚬',
        'sw': 'Uvutaji Sigara 🚬', 'zh': '抽烟 / 电子烟 🚬'
    },
    'dislike_no_humor': {
        'en': 'No Sense of Humor 😶', 'pt': 'Falta de Sentido de Humor 😶', 'fr': 'Pas de Sens de l’Humour 😶', 'es': 'Sin Sentido del Humor 😶',
        'zu': 'Ukuntuleka Kwamahlaya 😶', 'xh': 'Ukungabikho Kwamahlaya 😶', 'af': 'Geen Gevoel vir Humor 😶', 'sn': 'Kusava neMhuri yeKuseka 😶',
        'sw': 'Kukosa Ucheshi 😶', 'zh': '缺乏幽默感 😶'
    },
    'dislike_one_word': {
        'en': 'One-Word Replies 📱', 'pt': 'Mensagens de Uma Palavra 📱', 'fr': 'Réponses d’un Seul Mot 📱', 'es': 'Mensajes de Una Sola Palabra 📱',
        'zu': 'Izimpendulo Zegama Elilodwa 📱', 'xh': 'Iimpendulo Zegama Elinye 📱', 'af': 'Enkelwoord Antwoorde 📱', 'sn': 'Mhinduro dzeIzwi Rimwe 📱',
        'sw': 'Majibu ya Neno Moja 📱', 'zh': '单字敷衍回复 📱'
    },
    'dislike_no_empathy': {
        'en': 'Lack of Empathy 💔', 'pt': 'Falta de Empatia 💔', 'fr': 'Manque d’Empathie 💔', 'es': 'Falta de Empatía 💔',
        'zu': 'Ukungabi Nozwelo 💔', 'xh': 'Ukungabi Nalusini 💔', 'af': 'Gebrek aan Empatie 💔', 'sn': 'Kusava neNgoni 💔',
        'sw': 'Kukosa Huruma 💔', 'zh': '缺乏同理心 💔'
    },
    'dislike_drama': {
        'en': 'Unnecessary Drama 🎭', 'pt': 'Drama Desnecessário 🎭', 'fr': 'Drame Inutile 🎭', 'es': 'Drama Innecesario 🎭',
        'zu': 'Umsindo Ongenasidingo 🎭', 'xh': 'Iingxaki Ezingeyomfuneko 🎭', 'af': 'Onnodige Drama 🎭', 'sn': 'Madzima Asina Basa 🎭',
        'sw': 'Vurugu Zisizo na Sababu 🎭', 'zh': '无理取闹 🎭'
    },
    'notifications_title': {
        'en': 'Notification Center', 'pt': 'Central de Notificações', 'fr': 'Centre de Notifications', 'es': 'Centro de Notificaciones',
        'zu': 'Isizinda Sezaziso', 'xh': 'Iziko Lezaziso', 'af': 'Kennisgewingsentrum', 'sn': 'Nzvimbo yeZviziviso',
        'sw': 'Kituo cha Taarifa', 'zh': '通知中心'
    },
    'super_admin': {
        'en': 'Super Admin ⚡', 'pt': 'Super Admin ⚡', 'fr': 'Super Admin ⚡', 'es': 'Súper Admin ⚡',
        'zu': 'Umlawuli Omkhulu ⚡', 'xh': 'Umlawuli Omkhulu ⚡', 'af': 'Super Admin ⚡', 'sn': 'Mubati Mukuru ⚡',
        'sw': 'Msimamizi Mkuu ⚡', 'zh': '超级管理员 ⚡'
    },
    'verified_member': {
        'en': 'Verified Member ⭐', 'pt': 'Membro Verificado ⭐', 'fr': 'Membre Vérifié ⭐', 'es': 'Miembro Verificado ⭐',
        'zu': 'Ilungu Eliqinisekisiwe ⭐', 'xh': 'Ilungu Eliqinisekisiweyo ⭐', 'af': 'Geverifieerde Lid ⭐', 'sn': 'Nhengo Yakasimbiswa ⭐',
        'sw': 'Mwanachama Aliyethibitishwa ⭐', 'zh': '认证会员 ⭐'
    },
    'pro_active': {
        'en': 'SparkMatch Pro Active 👑', 'pt': 'SparkMatch Pro Ativo 👑', 'fr': 'SparkMatch Pro Actif 👑', 'es': 'SparkMatch Pro Activo 👑',
        'zu': 'SparkMatch Pro Iyasebenza 👑', 'xh': 'SparkMatch Pro Iyasebenza 👑', 'af': 'SparkMatch Pro Aktief 👑', 'sn': 'SparkMatch Pro Inoshanda 👑',
        'sw': 'SparkMatch Pro Inatumika 👑', 'zh': 'SparkMatch Pro 会员已生效 👑'
    },
    'pro_free': {
        'en': 'Free Member', 'pt': 'Membro Gratuito', 'fr': 'Membre Gratuit', 'es': 'Miembro Gratuito',
        'zu': 'Ilungu Lamahhala', 'xh': 'Ilungu Lasimahla', 'af': 'Gratis Lid', 'sn': 'Nhengo yeMahara',
        'sw': 'Mwanachama wa Bure', 'zh': '免费会员'
    },
    'someone': {
        'en': 'Someone', 'pt': 'Alguém', 'fr': 'Quelqu\'un', 'es': 'Alguien',
        'zu': 'Othile', 'xh': 'Umntu', 'af': 'Iemand', 'sn': 'Mumwe Munhu',
        'sw': 'Mtu Fulani', 'zh': '有人'
    },
    'time_now': {
        'en': 'Now', 'pt': 'Agora', 'fr': 'Maintenant', 'es': 'Ahora',
        'zu': 'Manje', 'xh': 'Ngoku', 'af': 'Nou', 'sn': 'Iye Zvino',
        'sw': 'Sasa Hivi', 'zh': '刚刚'
    },
    'time_yesterday': {
        'en': 'Yesterday', 'pt': 'Ontem', 'fr': 'Hier', 'es': 'Ayer',
        'zu': 'Izolo', 'xh': 'Izolo', 'af': 'Gister', 'sn': 'Nezuro',
        'sw': 'Jana', 'zh': '昨天'
    },
    'time_ago_m': {
        'en': '{n}m ago', 'pt': 'há {n}m', 'fr': 'il y a {n}m', 'es': 'hace {n}m',
        'zu': 'emizuzwini engu-{n}', 'xh': 'imizuzu engu-{n} edlulileyo', 'af': '{n}m gelede', 'sn': '{n}m yapfuura',
        'sw': 'dakika {n} zilizopita', 'zh': '{n} 分钟前'
    },
    'time_ago_h': {
        'en': '{n}h ago', 'pt': 'há {n}h', 'fr': 'il y a {n}h', 'es': 'hace {n}h',
        'zu': 'amahora angu-{n}', 'xh': 'iiyure ezingu-{n} ezidlulileyo', 'af': '{n}u gelede', 'sn': '{n}h yapfuura',
        'sw': 'saa {n} zilizopita', 'zh': '{n} 小时前'
    },
    'time_ago_d': {
        'en': '{n}d ago', 'pt': 'há {n}d', 'fr': 'il y a {n}j', 'es': 'hace {n}d',
        'zu': 'izinsuku ezingu-{n}', 'xh': 'iintsuku ezingu-{n} ezidlulileyo', 'af': '{n}d gelede', 'sn': '{n}d yapfuura',
        'sw': 'siku {n} zilizopita', 'zh': '{n} 天前'
    },
    'bio_preset_authentic': {
        'en': 'Looking for meaningful sparks and authentic connection ✨',
        'pt': 'À procura de faíscas genuínas e conexões autênticas ✨',
        'fr': 'À la recherche d’étincelles authentiques et de vraies connexions ✨',
        'es': 'Buscando chispas genuinas y conexiones auténticas ✨',
        'zu': 'Ngifuna ukuxhumana kwangempela okunenjongo ✨',
        'xh': 'Ndifuna unxibelelwano lokwenyani olunentsingiselo ✨',
        'af': 'Op soek na egte vonke en outentieke verbindings ✨',
        'sn': 'Kutsvaga kubatana kwechokwadi kunemusoro ✨',
        'sw': 'Kutafuta uhusiano wa kweli na wa maana ✨',
        'zh': '寻找真诚心灵的共鸣与真实心动 ✨'
    },
    'bio_preset_travel': {
        'en': 'Passionate about travel, local food, and great conversations 🌍☕',
        'pt': 'Apaixonado(a) por viagens, boa gastronomia e conversas inspiradoras 🌍☕',
        'fr': 'Passionné(e) de voyages, de bonne cuisine et de belles discussions 🌍☕',
        'es': 'Apasionado(a) por los viajes, la buena comida y las grandes charlas 🌍☕',
        'zu': 'Nginentshisekelo yohambo, ukudla okumnandi nezingxoxo ezimnandi 🌍☕',
        'xh': 'Ndinomdla wokuhamba, ukutya okumnandi kunye neencoko ezintle 🌍☕',
        'af': 'Passievol oor reis, plaaslike kos en goeie gesprekke 🌍☕',
        'sn': 'Ndinofarira zvekufamba, zvekudya zvakanaka nekukurukura 🌍☕',
        'sw': 'Mpenzi wa safari, vyakula vitamu na mazungumzo mazuri 🌍☕',
        'zh': '热爱旅行、品尝地道美食与深度畅聊 🌍☕'
    },
    'bio_preset_music': {
        'en': 'Music lover, sunset chaser, and always ready for good vibes 🎶🌅',
        'pt': 'Amante de música, pôr do sol na praia e boas energias 🎶🌅',
        'fr': 'Amateur(trice) de musique, de couchers de soleil et de bonnes ondes 🎶🌅',
        'es': 'Amante de la música, atardeceres y siempre con buena vibra 🎶🌅',
        'zu': 'Umthandi womculo, ukushona kwelanga kanye nemizwa emihle 🎶🌅',
        'xh': 'Umthandi womculo, ukutshona kwelanga kunye namandla amahle 🎶🌅',
        'af': 'Musiekliefhebber, sonsondergangkyker en altyd reg vir goeie vibes 🎶🌅',
        'sn': 'Munhu anofarira mimhanzi, kuvira kwezuva uye mufaro 🎶🌅',
        'sw': 'Mpenzi wa muziki, machweo ya jua na ari nzuri 🎶🌅',
        'zh': '音乐发烧友，追逐海滩日落与美好正能量 🎶🌅'
    },
    'bio_preset_friends': {
        'en': 'Here to meet awesome people and explore new horizons together 🚀',
        'pt': 'Aqui para conhecer pessoas incríveis e explorar novos horizontes 🚀',
        'fr': 'Ici pour faire de superbes rencontres et explorer de nouveaux horizons 🚀',
        'es': 'Aquí para conocer personas increíbles y explorar nuevos horizontes 🚀',
        'zu': 'Lapha ukuhlangana nabantu abahle nokuhlola izinto ezintsha 🚀',
        'xh': 'Apha ukudibana nabantu abahle nokuhlola amathuba amatsha 🚀',
        'af': 'Hier om wonderlike mense te ontmoet en nuwe horisonne te verken 🚀',
        'sn': 'Pano kusangana nevanhu vakanaka nekuongorora zvitsva 🚀',
        'sw': 'Hapa kukutana na watu wazuri na kuchunguza mambo mapya 🚀',
        'zh': '在这里结识志同道合的新朋友，一起探索广阔世界 🚀'
    },
}

with open('build_clean_provider.py', 'r', encoding='utf-8') as f:
    orig = f.read()

insert_block = ""
for k, v in extra_domain_keys.items():
    insert_block += f"    '{k}': {{\n"
    for l_code, text in v.items():
        esc = text.replace("'", "\\'")
        insert_block += f"        '{l_code}': '{esc}',\n"
    insert_block += "    },\n"

# Insert right before '# Merge domain_keys into data'
pos = orig.find("# Merge domain_keys into data")
if pos != -1:
    new_code = orig[:pos] + insert_block + "\n" + orig[pos:]
    with open('build_clean_provider.py', 'w', encoding='utf-8') as f:
        f.write(new_code)
    print("Successfully updated build_clean_provider.py with extra domain keys!")
else:
    print("Could not find '# Merge domain_keys into data'!")
