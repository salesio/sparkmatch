# -*- coding: utf-8 -*-
import sys

new_keys = {
    'gender_sub': {
        'en': 'Select your gender identity and who you are excited to meet.',
        'pt': 'Seleciona a tua identidade de género e quem desejas conhecer.',
        'fr': 'Sélectionnez votre identité de genre et qui vous souhaitez rencontrer.',
        'es': 'Selecciona tu identidad de género y a quién deseas conocer.',
        'zu': 'Khetha ubulili bakho kanye nokuthi ufisa ukuhlangana nobani.',
        'xh': 'Khetha isini sakho kunye nokuba unqwenela ukudibana nabani.',
        'af': 'Kies jou geslagsidentiteit en wie jy graag wil ontmoet.',
        'sn': 'Sarudza murume kana mukadzi uye waunoda kusangana naye.',
        'sw': 'Chagua utambulisho wako wa kijinsia na unayetaka kukutana naye.',
        'zh': '选择你的性别认同以及你期望结识的对象。'
    },
    'profile_details_sub': {
        'en': 'Add your photos and details so the right people can find and spark with you.',
        'pt': 'Adiciona as tuas fotos e detalhes para que as pessoas certas te encontrem e deem match.',
        'fr': 'Ajoutez vos photos et informations pour trouver des personnes qui vous correspondent.',
        'es': 'Añade tus fotos y detalles para que las personas ideales conecten contigo.',
        'zu': 'Faka izithombe zakho nemininingwane ukuze abantu abalungile bakuthole.',
        'xh': 'Faka iifoto zakho neenkcukacha ukuze abantu abafanelekileyo bakufumane.',
        'af': 'Voeg jou foto\'s en besonderhede by sodat die regte mense jou kan vind.',
        'sn': 'Isa mifananidzo yako nezvese nezvako kuti vanhu vakakodzera vakuwane.',
        'sw': 'Weka picha zako na maelezo ili watu sahihi wakupate na kuungana nawe.',
        'zh': '添加你的个人照片与详细信息，让契合的心动对象轻松找到你。'
    },
    'custom_city_hint': {
        'en': 'Or type custom city/neighborhood (e.g. Sandton, Maputo Costa do Sol)...',
        'pt': 'Ou digita cidade/bairro personalizado (ex: Sandton, Maputo Costa do Sol)...',
        'fr': 'Ou saisissez ville/quartier personnalisé (ex: Sandton, Maputo Costa do Sol)...',
        'es': 'O escribe ciudad/barrio personalizado (ej: Sandton, Maputo Costa do Sol)...',
        'zu': 'Noma bhala idolobha/indawo yakho (isb: Sandton, Maputo Costa do Sol)...',
        'xh': 'Okanye bhala idolophu/indawo yakho (umz: Sandton, Maputo Costa do Sol)...',
        'af': 'Of tik gepasmaakte stad/omgewing in (bv. Sandton, Maputo Costa do Sol)...',
        'sn': 'Kana nyora guta/nharaunda yako (semuenzaniso: Sandton, Maputo Costa do Sol)...',
        'sw': 'Au andika mji/mtaa wako maalum (mfano: Sandton, Maputo Costa do Sol)...',
        'zh': '或输入自定义城市/街区（如：Sandton, Maputo Costa do Sol）...'
    },
    'age_label': {
        'en': 'Age (18+)', 'pt': 'Idade (18+)', 'fr': 'Âge (18+)', 'es': 'Edad (18+)',
        'zu': 'Ubudala (18+)', 'xh': 'Ubudala (18+)', 'af': 'Ouderdom (18+)', 'sn': 'Zera (18+)',
        'sw': 'Umri (18+)', 'zh': '年龄 (18+)'
    },
    'bio_hint': {
        'en': 'Share a bit about your passions, favorite travel spots, and vibes...',
        'pt': 'Partilha um pouco sobre as tuas paixões, viagens favoritas e estilo de vida...',
        'fr': 'Partagez vos passions, vos voyages préférés et vos bonnes ondes...',
        'es': 'Comparte un poco sobre tus pasiones, viajes favoritos y vibra...',
        'zu': 'Yabelana ngezinto ozithandayo, izindawo zohambo ozithandayo nokunye...',
        'xh': 'Yabelana ngezinto ozithandayo, iindawo zokuhamba kunye namandla akho...',
        'af': 'Deel ń bietjie oor jou passies, gunsteling reisplekke en vibes...',
        'sn': 'Tsanangura zvishoma nezvezvaunoda, nzvimbo dzaunofarira kufamba nezvimwe...',
        'sw': 'Eleza kidogo kuhusu mambo unayopenda, sehemu unazopenda kusafiri na tabia yako...',
        'zh': '分享你的兴趣爱好、心仪旅行目的地与生活格调...'
    },
    'email_exists_error': {
        'en': 'This email already exists. Incorrect password!',
        'pt': 'Este e-mail já existe. Palavra-passe incorreta!',
        'fr': 'Cet e-mail existe déjà. Mot de passe incorrect !',
        'es': 'Este correo ya existe. ¡Contraseña incorrecta!',
        'zu': 'Le-imeyili isikhona kakade. Iphasiwedi ayilungile!',
        'xh': 'Le-imeyile sele ikhona. Igama lokugqitha alilunganga!',
        'af': 'Hierdie e-pos bestaan reeds. Verkeerde wagwoord!',
        'sn': 'Iyi email yatovapo kare. Pasiwedhi haina kururama!',
        'sw': 'Barua pepe hii ipo tayari. Nenosiri si sahihi!',
        'zh': '此邮箱已注册。密码错误！'
    },
    'email_verification_required': {
        'en': 'Please verify your email to continue profile setup.',
        'pt': 'Por favor confirma o teu e-mail para continuar a configuração do perfil.',
        'fr': 'Veuillez vérifier votre e-mail pour continuer la configuration du profil.',
        'es': 'Por favor verifica tu correo para continuar con la configuración del perfil.',
        'zu': 'Sicela uqinisekise i-imeyili yakho ukuze uqhubeke nokusetha iphrofayela.',
        'xh': 'Nceda uqinisekise i-imeyile yakho ukuze uqhubeke nokuseta iprofayili.',
        'af': 'Verifieer asseblief jou e-pos om profielopstelling voort te sit.',
        'sn': 'Ndapota ongorora email yako kuti uenderere mberi nekugadzira purofayiri.',
        'sw': 'Tafadhali thibitisha barua pepe yako ili kuendelea na usanidi wa wasifu.',
        'zh': '请验证你的电子邮箱以继续完成个人主页设置。'
    },
    'spark_member': {
        'en': 'Spark Member', 'pt': 'Membro Spark', 'fr': 'Membre Spark', 'es': 'Miembro Spark',
        'zu': 'Ilungu Le-Spark', 'xh': 'Ilungu Le-Spark', 'af': 'Spark-Lid', 'sn': 'Nhengo yeSpark',
        'sw': 'Mwanachama wa Spark', 'zh': '心动会员'
    },
}

with open('build_clean_provider.py', 'r', encoding='utf-8') as f:
    orig = f.read()

insert_block = ""
for k, v in new_keys.items():
    insert_block += f"    '{k}': {{\n"
    for l_code, text in v.items():
        esc = text.replace("'", "\\'").replace('\n', '\\n').replace('\r', '')
        insert_block += f"        '{l_code}': '{esc}',\n"
    insert_block += "    },\n"

pos = orig.find("}\n\n# Merge domain_keys into data")
if pos != -1:
    new_code = orig[:pos] + insert_block + orig[pos:]
    with open('build_clean_provider.py', 'w', encoding='utf-8') as f:
        f.write(new_code)
    print("Successfully added new stepper domain keys to build_clean_provider.py!")
else:
    print("Could not find insertion pos in build_clean_provider.py")
