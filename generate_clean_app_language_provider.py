# -*- coding: utf-8 -*-
import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('build_full_translations.py', 'r', encoding='utf-8') as f:
    code = f.read()

languages = ['en', 'pt', 'fr', 'es', 'zu', 'xh', 'af', 'sn', 'sw', 'zh']
data = {lang: {} for lang in languages}

# Find all dictionary blocks for each language
for lang in languages:
    pattern = rf"'{lang}':\s*\{{([\s\S]*?)\n\s*\}},"
    matches = re.findall(pattern, code)
    for block in matches:
        lines = block.splitlines()
        current_key = None
        current_val_lines = []
        for line in lines:
            m = re.match(r"^\s*\'([a-zA-Z0-9_]+)\':\s*['\"](.*)$", line)
            if m:
                if current_key:
                    raw_val = "\n".join(current_val_lines).rstrip("',\" ")
                    data[lang][current_key] = raw_val
                current_key = m.group(1)
                current_val_lines = [m.group(2)]
            elif current_key is not None:
                current_val_lines.append(line)
        if current_key:
            raw_val = "\n".join(current_val_lines).rstrip("',\" ")
            data[lang][current_key] = raw_val

# Also merge notification_keys_data from apply_notification_localization.py
import apply_notification_localization
for k, v_map in apply_notification_localization.notification_keys_data.items():
    for lang in languages:
        data[lang][k] = v_map.get(lang, v_map['en'])

# Extra Phone & Auth keys
phone_auth_keys = {
    'auth_phone_tab': {
        'en': 'Mobile Phone 📱',
        'pt': 'Telemóvel 📱',
        'fr': 'Téléphone 📱',
        'es': 'Teléfono móvil 📱',
        'zu': 'Ucingo 📱',
        'xh': 'Ifowuni 📱',
        'af': 'Selfoon 📱',
        'sn': 'Nhare 📱',
        'sw': 'Simu ya Mkononi 📱',
        'zh': '手机号码 📱',
    },
    'auth_email_tab': {
        'en': 'Email & Password ✉️',
        'pt': 'E-mail & Senha ✉️',
        'fr': 'E-mail & Mot de passe ✉️',
        'es': 'Correo & Contraseña ✉️',
        'zu': 'I-imeyili nephasiwedi ✉️',
        'xh': 'I-imeyile negama lokugqitha ✉️',
        'af': 'E-pos & Wagwoord ✉️',
        'sn': 'Email & Pasiwedi ✉️',
        'sw': 'Barua pepe & Nenosiri ✉️',
        'zh': '电子邮箱与密码 ✉️',
    },
    'sms_code_sent_to': {
        'en': 'We sent a 6-digit verification code to',
        'pt': 'Enviámos um código de verificação de 6 dígitos para',
        'fr': 'Nous avons envoyé un code de vérification à 6 chiffres à',
        'es': 'Enviamos un código de verificación de 6 dígitos a',
        'zu': 'Sithumele ikhodi yokuqinisekisa enezinombolo eziyisi-6 ku',
        'xh': 'Sithumele ikhowudi yokuqinisekisa enamanani ama-6 ku',
        'af': 'Ons het ń 6-syfer verifikasiekode gestuur na',
        'sn': 'Tatumira kodhi ye-SMS ine manhamba 6 kuna',
        'sw': 'Tumetuma nambari ya uthibitishaji ya tarakimu 6 kwa',
        'zh': '我们已将 6 位数验证码发送至',
    },
    'enter_sms_code': {
        'en': 'Enter 6-digit SMS code',
        'pt': 'Insere o código SMS de 6 dígitos',
        'fr': 'Entrez le code SMS à 6 chiffres',
        'es': 'Introduce el código SMS de 6 dígitos',
        'zu': 'Faka ikhodi ye-SMS enezinombolo eziyisi-6',
        'xh': 'Faka ikhowudi ye-SMS enamanani ama-6',
        'af': 'Voer 6-syfer SMS-kode in',
        'sn': 'Isa kodhi ye-SMS ine manhamba 6',
        'sw': 'Weka nambari ya SMS ya tarakimu 6',
        'zh': '请输入 6 位数短信验证码',
    },
    'change_number': {
        'en': 'Change Phone Number',
        'pt': 'Alterar Número de Telemóvel',
        'fr': 'Changer de numéro',
        'es': 'Cambiar número de teléfono',
        'zu': 'Shintsha Inombolo Yocingo',
        'xh': 'Tshintsha Inombolo Yefowuni',
        'af': 'Verander Telefoonnommer',
        'sn': 'Chinja Nhamba yeFoni',
        'sw': 'Badilisha Nambari ya Simu',
        'zh': '更换手机号码',
    },
    'phone_auth_failed': {
        'en': 'Phone verification failed. Please check the code and try again.',
        'pt': 'Falha na verificação por telefone. Verifica o código e tenta novamente.',
        'fr': 'Échec de la vérification. Veuillez vérifier le code et réessayer.',
        'es': 'Error en la verificación. Comprueba el código e inténtalo de nuevo.',
        'zu': 'Ukuqinisekiswa kwefoni kuhlulekile. Hlola ikhodi bese uzama futhi.',
        'xh': 'Ukuqinisekiswa kwefowuni akuphumelelanga. Jonga ikhowudi uze uzame kwakhona.',
        'af': 'Foonverifikasie het misluk. Gaan asseblief die kode na en probeer weer.',
        'sn': 'Kusimbisa nhare kwakundikana. Tarisa kodhi uedze zvakare.',
        'sw': 'Uthibitishaji wa simu umeshindwa. Tafadhali kagua nambari na ujaribu tena.',
        'zh': '手机验证失败。请检查验证码后重试。',
    },
    'phone_number': {
        'en': 'Phone Number',
        'pt': 'Número de Telemóvel',
        'fr': 'Numéro de téléphone',
        'es': 'Número de teléfono',
        'zu': 'Inombolo yocingo',
        'xh': 'Inombolo yefowuni',
        'af': 'Telefoonnommer',
        'sn': 'Nhamba yefoni',
        'sw': 'Nambari ya Simu',
        'zh': '手机号码',
    },
    'enter_phone': {
        'en': 'Please enter a valid phone number.',
        'pt': 'Por favor insere um número de telemóvel válido.',
        'fr': 'Veuillez entrer un numéro de téléphone valide.',
        'es': 'Por favor introduce un número de teléfono válido.',
        'zu': 'Sicela ufake inombolo yocingo evumelekile.',
        'xh': 'Nceda ufake inombolo yefowuni esebenzayo.',
        'af': 'Voer asseblief ń geldige telefoonnommer in.',
        'sn': 'Isa nhamba yefoni inoshanda.',
        'sw': 'Tafadhali weka nambari sahihi ya simu.',
        'zh': '请输入有效的手机号码。',
    },
    'send_code': {
        'en': 'Send SMS Code 📩',
        'pt': 'Enviar Código SMS 📩',
        'fr': 'Envoyer le code SMS 📩',
        'es': 'Enviar código SMS 📩',
        'zu': 'Thumela Ikhodi ye-SMS 📩',
        'xh': 'Thumela Ikhowudi ye-SMS 📩',
        'af': 'Stuur SMS-kode 📩',
        'sn': 'Tumira Kodhi ye-SMS 📩',
        'sw': 'Tuma Nambari ya SMS 📩',
        'zh': '发送短信验证码 📩',
    },
    'verify_code': {
        'en': 'Verify Code & Sign In 🚀',
        'pt': 'Verificar Código & Entrar 🚀',
        'fr': 'Vérifier le code & Entrer 🚀',
        'es': 'Verificar código y entrar 🚀',
        'zu': 'Qinisekisa Ikhodi & Ngena 🚀',
        'xh': 'Qinisekisa Ikhowudi & Ngena 🚀',
        'af': 'Verifieer Kode & Teken In 🚀',
        'sn': 'Simbisa Kodhi & Pinda 🚀',
        'sw': 'Thibitisha Nambari & Ingia 🚀',
        'zh': '验证并登录 🚀',
    },
    'sign_in_title': {
        'en': 'Sign In to Your Account 🔑',
        'pt': 'Entrar na Tua Conta 🔑',
        'fr': 'Connexion à votre compte 🔑',
        'es': 'Iniciar sesión en tu cuenta 🔑',
        'zu': 'Ngena ku-akhawunti yakho 🔑',
        'xh': 'Ngena kwiakhawunti yakho 🔑',
        'af': 'Teken in op jou rekening 🔑',
        'sn': 'Pinda muakaunti yako 🔑',
        'sw': 'Ingia kwenye Akaunti Yako 🔑',
        'zh': '登录您的账户 🔑',
    },
    'sign_in_subtitle': {
        'en': 'Choose your authentication method to access your profile and messages.',
        'pt': 'Escolhe o método de autenticação para aceder ao teu perfil e mensagens.',
        'fr': 'Choisissez votre méthode d\'authentification pour accéder à votre profil et messages.',
        'es': 'Elige tu método de autenticación para acceder a tu perfil y mensajes.',
        'zu': 'Khetha indlela yakho yokuqinisekisa ukuze ufinyelele iphrofayili nemilayezo yakho.',
        'xh': 'Khetha indlela yakho yokuqinisekisa ukufikelela kwiprofayili nemiyalezo yakho.',
        'af': 'Kies jou verifikasiemetode om toegang tot jou profiel en boodskappe te kry.',
        'sn': 'Sarudza nzira yekupinda nayo kuti uwane purofayiri nemeseji dzako.',
        'sw': 'Chagua njia yako ya uthibitishaji ili kufikia wasifu wako na jumbe.',
        'zh': '选择您的身份验证方式以访问个人资料和消息。',
    },
    'continue_with_google': {
        'en': 'Continue with Google Account',
        'pt': 'Entrar com Conta Google',
        'fr': 'Continuer avec Google',
        'es': 'Continuar con cuenta de Google',
        'zu': 'Qhubeka ne-akhawunti ye-Google',
        'xh': 'Qhubeka ne-akhawunti yakwaGoogle',
        'af': 'Gaan voort met Google-rekening',
        'sn': 'Enderera mberi neGoogle Account',
        'sw': 'Endelea na Akaunti ya Google',
        'zh': '使用 Google 账户继续',
    },
    'or_continue_with': {
        'en': 'or continue with',
        'pt': 'ou continuar com',
        'fr': 'ou continuer avec',
        'es': 'o continuar con',
        'zu': 'noma qhubeka nge',
        'xh': 'okanye qhubeka nge',
        'af': 'of gaan voort met',
        'sn': 'kana kuenderera mberi ne',
        'sw': 'au endelea na',
        'zh': '或通过以下方式继续',
    },
    'dont_have_account': {
        'en': 'Don\'t have an account yet? ',
        'pt': 'Ainda não tens conta? ',
        'fr': 'Vous n\'avez pas encore de compte ? ',
        'es': '¿Aún no tienes cuenta? ',
        'zu': 'Awukabi nayo i-akhawunti? ',
        'xh': 'Awunayo iakhawunti okwangoku? ',
        'af': 'Het jy nog nie ń rekening nie? ',
        'sn': 'Hausati wave neakaundi here? ',
        'sw': 'Huna akaunti bado? ',
        'zh': '还没有账户？ ',
    },
    'sign_up_free': {
        'en': 'Create Free Account',
        'pt': 'Criar Conta Grátis',
        'fr': 'Créer un compte gratuit',
        'es': 'Crear cuenta gratis',
        'zu': 'Dala i-akhawunti yamahhala',
        'xh': 'Yenza iakhawunti yasimahla',
        'af': 'Skep Gratis Rekening',
        'sn': 'Gadzira Akaunti Yemahara',
        'sw': 'Unda Akaunti Bure',
        'zh': '免费创建账户',
    },
    'enter_valid_email': {
        'en': 'Please enter a valid email address.',
        'pt': 'Por favor insere um e-mail válido.',
        'fr': 'Veuillez saisir une adresse e-mail valide.',
        'es': 'Por favor introduce un correo electrónico válido.',
        'zu': 'Sicela ufake ikheli le-imeyili elivumelekile.',
        'xh': 'Nceda ufake idilesi ye-imeyile esebenzayo.',
        'af': 'Voer asseblief ń geldige e-posadres in.',
        'sn': 'Isa email inoshanda.',
        'sw': 'Tafadhali weka anwani sahihi ya barua pepe.',
        'zh': '请输入有效的电子邮箱地址。',
    },
    'password_min_chars': {
        'en': 'Password must be at least 6 characters.',
        'pt': 'A palavra-passe deve ter pelo menos 6 caracteres.',
        'fr': 'Le mot de passe doit comporter au moins 6 caractères.',
        'es': 'La contraseña debe tener al menos 6 caracteres.',
        'zu': 'Iphasiwedi kufanele ibe nezinhlamvu okungenani eziyisi-6.',
        'xh': 'Igama lokugqitha kufuneka libe noonobumba abangama-6 ubuncinane.',
        'af': 'Wagwoord moet minstens 6 karakters lank wees.',
        'sn': 'Pasiwedi inofanira kuva nemavara anopfuura 6.',
        'sw': 'Nenosiri lazima liwe na angalau herufi 6.',
        'zh': '密码至少需要 6 个字符。',
    },
    'resend_code': {
        'en': 'Resend SMS Code',
        'pt': 'Reenviar Código SMS',
        'fr': 'Renvoyer le code SMS',
        'es': 'Reenviar código SMS',
        'zu': 'Phinda uthumele ikhodi',
        'xh': 'Phinda uthumele ikhowudi',
        'af': 'Herstuur SMS-kode',
        'sn': 'Tumira zvakare kodhi',
        'sw': 'Tuma Nambari Tena',
        'zh': '重新发送短信验证码',
    },
    'code_resent': {
        'en': 'SMS code sent again! 📩',
        'pt': 'Código SMS reenviado! 📩',
        'fr': 'Code SMS renvoyé ! 📩',
        'es': '¡Código SMS reenviado! 📩',
        'zu': 'Ikhodi ye-SMS ithunyelwe futhi! 📩',
        'xh': 'Ikhowudi ye-SMS ithunyelwe kwakhona! 📩',
        'af': 'SMS-kode weer gestuur! 📩',
        'sn': 'Kodhi yatumirwa zvakare! 📩',
        'sw': 'Nambari ya SMS imetumwa tena! 📩',
        'zh': '短信验证码已重新发送！📩',
    },
    'invalid_code': {
        'en': 'Please enter the complete 6-digit code.',
        'pt': 'Por favor insere o código completo de 6 dígitos.',
        'fr': 'Veuillez saisir le code complet à 6 chiffres.',
        'es': 'Por favor introduce el código completo de 6 dígitos.',
        'zu': 'Sicela ufake ikhodi ephelele enezinombolo eziyisi-6.',
        'xh': 'Nceda ufake ikhowudi epheleleyo enamanani ama-6.',
        'af': 'Voer asseblief die volledige 6-syferkode in.',
        'sn': 'Isa kodhi yakazara ine manhamba 6.',
        'sw': 'Tafadhali weka nambari kamili ya tarakimu 6.',
        'zh': '请输入完整的 6 位验证码。',
    },
    'phone_verification_success': {
        'en': 'Phone verified successfully! 🚀',
        'pt': 'Telemóvel verificado com sucesso! 🚀',
        'fr': 'Téléphone vérifié avec succès ! 🚀',
        'es': '¡Teléfono verificado con éxito! 🚀',
        'zu': 'Ucingo luqinisekiswe ngempumelelo! 🚀',
        'xh': 'Ifowuni iqinisekiswe ngempumelelo! 🚀',
        'af': 'Foon suksesvol geverifieer! 🚀',
        'sn': 'Nhare yasimbiswa zvinobudirira! 🚀',
        'sw': 'Simu imethibitishwa kikamilifu! 🚀',
        'zh': '手机验证成功！🚀',
    },
    'choose_country_code': {
        'en': 'Country Code',
        'pt': 'Indicativo',
        'fr': 'Indicatif pays',
        'es': 'Código de país',
        'zu': 'Ikhodi yezwe',
        'xh': 'Ikhowudi yelizwe',
        'af': 'Landskode',
        'sn': 'Kodhi yenyika',
        'sw': 'Nambari ya Nchi',
        'zh': '国家区号',
    },
}

for k, v_map in phone_auth_keys.items():
    for lang in languages:
        data[lang][k] = v_map.get(lang, v_map['en'])


stepper_extra_keys = {'popular_regions': {'en': 'Popular & Nearby Regions:', 'pt': 'Regiões Populares & Próximas:', 'fr': 'Régions populaires et proches :', 'es': 'Regiones populares y cercanas:', 'zu': 'Izifunda ezidumile neziseduze:', 'xh': 'Imimandla eyaziwayo nekufuphi:', 'af': 'Gewilde en nabygeleë streke:', 'sn': 'Matunhu anozivikanwa nepedyo:', 'sw': 'Mikoa Maarufu na ya Karibu:', 'zh': '热门及邻近地区：'}, 'profile_photos': {'en': 'Profile Photos (At least 1 photo):', 'pt': 'Fotos de Perfil (Pelo menos 1 foto):', 'fr': 'Photos de profil (Au moins 1 photo) :', 'es': 'Fotos de perfil (Al menos 1 foto):', 'zu': 'Izithombe zephrofayili (Okungenani isithombe esingu-1):', 'xh': 'Iifoto zeprofayili (Ubuncinane ifoto enye):', 'af': "Profielfoto's (Minstens 1 foto):", 'sn': 'Mifananidzo yePurofayiri (Kana mufananidzo mumwe chete):', 'sw': 'Picha za Wasifu (Angalau picha 1):', 'zh': '个人资料照片（至少 1 张）：'}, 'complete_profile': {'en': 'Complete Profile & Start Matching 🚀', 'pt': 'Concluir Perfil & Começar Conexões 🚀', 'fr': 'Compléter le profil et commencer les rencontres 🚀', 'es': 'Completar perfil y empezar a conectar 🚀', 'zu': 'Qedela Iphrofayili & Qala Ukufanisa 🚀', 'xh': 'Gqibezela Iprofayili & Qala Ukudibanisa 🚀', 'af': 'Voltooi Profiel & Begin Pasmaats Vind 🚀', 'sn': 'Pedza Purofayiri & Tanga Kuwana Vadiwa 🚀', 'sw': 'Kamilisha Wasifu & Anza Kupata Watu 🚀', 'zh': '完成个人资料并开始匹配 🚀'}, 'upload_photo': {'en': 'Upload', 'pt': 'Carregar', 'fr': 'Téléverser', 'es': 'Subir', 'zu': 'Layisha', 'xh': 'Layisha', 'af': 'Laai op', 'sn': 'Isa Mufananidzo', 'sw': 'Pakia', 'zh': '上传'}, 'age_requirement_error': {'en': 'You must be at least 18 years old to join SparkMatch.', 'pt': 'Deves ter pelo menos 18 anos para te juntares ao SparkMatch.', 'fr': 'Vous devez avoir au moins 18 ans pour rejoindre SparkMatch.', 'es': 'Debes tener al menos 18 años para unirte a SparkMatch.', 'zu': 'Kufanele ube neminyaka okungenani engu-18 ubudala ukuze ujoyine i-SparkMatch.', 'xh': 'Kufuneka ube neminyaka eyi-18 ubuncinane ukuze ujoyine iSparkMatch.', 'af': 'Jy moet minstens 18 jaar oud wees om by SparkMatch aan te sluit.', 'sn': 'Unofanira kunge uine makore 18 zvichikwira kuti upinde muSparkMatch.', 'sw': 'Lazima uwe na umri wa angalau miaka 18 ili kujiunga na SparkMatch.', 'zh': '您必须年满 18 岁才能加入 SparkMatch。'}, 'enter_name_error': {'en': 'Please enter your name.', 'pt': 'Por favor introduz o teu nome.', 'fr': 'Veuillez saisir votre nom.', 'es': 'Por favor introduce tu nombre.', 'zu': 'Sicela ufake igama lakho.', 'xh': 'Nceda ufake igama lakho.', 'af': 'Voer asseblief jou naam in.', 'sn': 'Isa zita rako.', 'sw': 'Tafadhali weka jina lako.', 'zh': '请输入您的姓名。'}, 'i_have_confirmed': {'en': 'I Have Confirmed 🚀', 'pt': 'Já Confirmei 🚀', 'fr': "J'ai confirmé 🚀", 'es': 'Ya he confirmado 🚀', 'zu': 'Sengiqinisekisile 🚀', 'xh': 'Sendiqinisekisile 🚀', 'af': 'Ek het bevestig 🚀', 'sn': 'Ndasimbisa 🚀', 'sw': 'Nimeshathibitisha 🚀', 'zh': '我已确认 🚀'}, 'resend_email': {'en': 'Resend Email', 'pt': 'Reenviar E-mail', 'fr': "Renvoyer l'e-mail", 'es': 'Reenviar correo', 'zu': 'Phinda uthumele i-imeyili', 'xh': 'Phinda uthumele i-imeyile', 'af': 'Herstuur E-pos', 'sn': 'Tumira zvakare Email', 'sw': 'Tuma Barua Pepe Tena', 'zh': '重新发送邮件'}, 'email_verification_title': {'en': 'Email Verification 📧', 'pt': 'Verificação de E-mail 📧', 'fr': "Vérification de l'e-mail 📧", 'es': 'Verificación de correo 📧', 'zu': 'Ukuqinisekiswa Kwe-imeyili 📧', 'xh': 'Ukuqinisekiswa Kwe-imeyile 📧', 'af': 'E-pos Verifikasie 📧', 'sn': 'Kusimbisa Email 📧', 'sw': 'Uthibitishaji wa Barua Pepe 📧', 'zh': '电子邮箱验证 📧'}, 'email_verification_instructions': {'en': 'We sent an official verification link to your email inbox.\\n\\n1. Open your email app (Inbox or Spam).\\n2. Tap the confirmation link sent by SparkMatch.\\n3. Return here and tap "I Have Confirmed".', 'pt': 'Enviámos uma ligação de verificação oficial para a tua caixa de correio.\\n\\n1. Abre o teu e-mail (Entrada ou Spam).\\n2. Clica no link de confirmação do SparkMatch.\\n3. Volta aqui e clica em "Já Confirmei".', 'fr': 'Nous avons envoyé un lien de confirmation à votre boîte de réception.\\n\\n1. Ouvrez vos e-mails (Boîte ou Spam).\\n2. Cliquez sur le lien envoyé par SparkMatch.\\n3. Revenez ici et cliquez sur "J\'ai confirmé".', 'es': 'Hemos enviado un enlace de confirmación a tu correo.\\n\\n1. Abre tu correo (Entrada o Spam).\\n2. Pulsa en el enlace enviado por SparkMatch.\\n3. Vuelve aquí y pulsa en "Ya he confirmado".', 'zu': 'Sithumele isixhumanisi sokuqinisekisa ku-imeyili yakho.\\n\\n1. Vula i-imeyili yakho.\\n2. Chofoza isixhumanisi se-SparkMatch.\\n3. Buyela lapha bese uchofoza "Sengiqinisekisile".', 'xh': 'Sithumele ikhonkco lokuqinisekisa kwi-imeyile yakho.\\n\\n1. Vula i-imeyile yakho.\\n2. Cofa ikhonkco leSparkMatch.\\n3. Buyela apha uze ucofe "Sendiqinisekisile".', 'af': 'Ons het ń amptelike verifikasieskakel na jou e-posbus gestuur.\\n\\n1. Maak jou e-pos oop.\\n2. Tik op die bevestigingskakel van SparkMatch.\\n3. Kom terug hierheen en tik "Ek het bevestig".', 'sn': 'Tatumira link yekusimbisa kune email yako.\\n\\n1. Vhura email yako.\\n2. Dzvanya link yeSparkMatch.\\n3. Dzokera pano wodzvanya "Ndasimbisa".', 'sw': 'Tumetuma kiungo cha uthibitishaji kwenye barua pepe yako.\\n\\n1. Fungua barua pepe yako.\\n2. Bonyeza kiungo kilichotumwa na SparkMatch.\\n3. Rudi hapa na ubonyeze "Nimeshathibitisha".', 'zh': '我们已向您的电子邮箱发送了官方验证链接。\\n\\n1. 打开您的邮箱（收件箱或垃圾箱）。\\n2. 点击 SparkMatch 发送的确认链接。\\n3. 返回此处并点击“我已确认”。'}, 'email_not_confirmed': {'en': 'Email not confirmed yet. Please tap the link sent to your inbox.', 'pt': 'E-mail ainda não confirmado. Clica no link enviado para a tua caixa de correio.', 'fr': 'E-mail non encore confirmé. Veuillez cliquer sur le lien reçu.', 'es': 'Correo aún no confirmado. Por favor pulsa en el enlace recibido.', 'zu': 'I-imeyili ayikaqinisekiswa okwamanje. Sicela uchofoze isixhumanisi esithunyelwe.', 'xh': 'I-imeyile ayikaqinisekiswa okwangoku. Nceda ucofe ikhonkco elithunyelweyo.', 'af': 'E-pos is nog nie bevestig nie. Tik asseblief op die skakel wat gestuur is.', 'sn': 'Email haisati yasimbiswa. Dzvanya link yatumirwa kune email yako.', 'sw': 'Barua pepe haijathibitishwa bado. Tafadhali bonyeza kiungo kilichotumwa.', 'zh': '电子邮箱尚未确认。请点击发送到您邮箱的链接。'}, 'confirming_realtime': {'en': 'Awaiting confirmation in real time...', 'pt': 'A aguardar confirmação em tempo real...', 'fr': 'En attente de confirmation en temps réel...', 'es': 'Esperando confirmación en tiempo real...', 'zu': 'Ilinde ukuqinisekiswa ngesikhathi sangempela...', 'xh': 'Ilinde ukuqinisekiswa ngexesha langempela...', 'af': 'Wag tans vir intydse bevestiging...', 'sn': 'Kumirira kusimbiswa munguva chaiyo...', 'sw': 'Inasubiri uthibitisho papo hapo...', 'zh': '正在实时等待确认...'}}
for k, v_map in stepper_extra_keys.items():
    for lang in languages:
        data[lang][k] = v_map.get(lang, v_map["en"])

print("Parsed key counts per language:")
for lang in languages:
    print(f"  {lang}: {len(data[lang])} keys")

# Build the final clean Dart file
dart_code = """import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class AppLocaleNotifier extends StateNotifier<Locale> {
  AppLocaleNotifier() : super(const Locale('en'));

  void setLanguageCode(String languageCode) {
    state = Locale(languageCode);
  }
}

final appLocaleProvider = StateNotifierProvider<AppLocaleNotifier, Locale>((ref) {
  return AppLocaleNotifier();
});

class LanguageOption {
  final String code;
  final String name;
  final String flag;

  const LanguageOption({required this.code, required this.name, required this.flag});

  String get displayName => '$name $flag';
}

class AppTranslations {
  final String languageCode;

  AppTranslations(this.languageCode);

  static const List<LanguageOption> supportedLanguages = [
    LanguageOption(code: 'en', name: 'English (US)', flag: '🇺🇸'),
    LanguageOption(code: 'pt', name: 'Português', flag: '🇵🇹'),
    LanguageOption(code: 'fr', name: 'Français', flag: '🇫🇷'),
    LanguageOption(code: 'es', name: 'Español', flag: '🇪🇸'),
    LanguageOption(code: 'zu', name: 'isiZulu', flag: '🇿🇦'),
    LanguageOption(code: 'xh', name: 'isiXhosa', flag: '🇿🇦'),
    LanguageOption(code: 'af', name: 'Afrikaans', flag: '🇿🇦'),
    LanguageOption(code: 'sn', name: 'chiShona', flag: '🇿🇼'),
    LanguageOption(code: 'sw', name: 'Kiswahili', flag: '🇹🇿'),
    LanguageOption(code: 'zh', name: '中文 (Chinese)', flag: '🇨🇳'),
  ];

  static final Map<String, Map<String, String>> _localizedValues = {
"""

for lang in languages:
    dart_code += f"    '{lang}': {{\n"
    for k in sorted(data[lang].keys()):
        val = data[lang][k]
        val = re.sub(r"^['\"]|['\"]$", "", val)
        val = val.replace('\r', '').replace('\n', '\\n')
        val = val.replace("\\'", "'").replace("'", "\\'")
        dart_code += f"      '{k}': '{val}',\n"
    dart_code += "    },\n"

dart_code += """  };

  String get(String key) {
    return _localizedValues[languageCode]?[key] ??
        _localizedValues['en']?[key] ??
        key;
  }

  // --- Dynamic Profile Attribute Localizers ---
  String localizeIntention(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();
    if (clean.contains('sério') || clean.contains('serio') || clean.contains('serious') || clean.contains('sérieuse') || clean.contains('seria') || clean.contains('ubudlelwano') || clean.contains('ulwalamano') || clean.contains('ernstig') || clean.contains('hukama') || clean.contains('uhusiano') || clean.contains('认真恋爱')) {
      return get('relationship_serious');
    }
    if (clean.contains('casual') || clean.contains('algo casual') || clean.contains('izinto ezivamile') || clean.contains('zokuzonwabisa') || clean.contains('korttermyn') || clean.contains('zvisina kuzvipira') || clean.contains('ya kawaida') || clean.contains('随性约会')) {
      return get('relationship_casual');
    }
    if (clean.contains('amizade') || clean.contains('friendship') || clean.contains('amitié') || clean.contains('amistad') || clean.contains('ubungani') || clean.contains('ubuhlobo') || clean.contains('vriendskap') || clean.contains('ushamwari') || clean.contains('urafiki') || clean.contains('交友知己')) {
      return get('relationship_friendship');
    }
    if (clean.contains('aberto') || clean.contains('open') || clean.contains('ouvert') || clean.contains('abierto') || clean.contains('vulekile') || clean.contains('vulelekile') || clean.contains('oop') || clean.contains('kuzaruka') || clean.contains('wazi') || clean.contains('保持开放')) {
      return get('relationship_open');
    }
    if (clean.contains('casamento') || clean.contains('marriage') || clean.contains('mariage') || clean.contains('matrimonio') || clean.contains('umshado') || clean.contains('umtshato') || clean.contains('huwelik') || clean.contains('muchato') || clean.contains('ndoa') || clean.contains('步入婚姻')) {
      return get('relationship_marriage');
    }
    if (clean.contains('viagem') || clean.contains('travel') || clean.contains('voyage') || clean.contains('viajes') || clean.contains('uhambo') || clean.contains('ukuhamba') || clean.contains('reis') || clean.contains('kufamba') || clean.contains('safari') || clean.contains('旅行伴侣')) {
      return get('relationship_travel');
    }
    return raw;
  }

  String localizeTag(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();
    if (clean.contains('kizomba')) return get('interest_kizomba');
    if (clean.contains('marrabenta')) return get('interest_marrabenta');
    if (clean.contains('praia') || clean.contains('beach') || clean.contains('plage') || clean.contains('playa') || clean.contains('strande') || clean.contains('pwani') || clean.contains('海滩')) return get('interest_praia');
    if (clean.contains('viagens') || clean.contains('travel') || clean.contains('voyages') || clean.contains('viajar') || clean.contains('reis') || clean.contains('safari') || clean.contains('旅行')) return get('interest_viagens');
    if (clean.contains('gastronomia') || clean.contains('food') || clean.contains('cuisine') || clean.contains('kos') || clean.contains('chakula') || clean.contains('美食')) return get('interest_gastronomia');
    if (clean.contains('música') || clean.contains('musica') || clean.contains('music') || clean.contains('musiek') || clean.contains('muziki') || clean.contains('音乐')) return get('interest_musica');
    if (clean.contains('tecnologia') || clean.contains('tech') || clean.contains('tegnologie') || clean.contains('teknolojia') || clean.contains('科技')) return get('interest_tecnologia');
    if (clean.contains('arte') || clean.contains('art') || clean.contains('kuns') || clean.contains('sanaa') || clean.contains('艺术')) return get('interest_arte');
    if (clean.contains('livros') || clean.contains('reading') || clean.contains('lecture') || clean.contains('libros') || clean.contains('boeke') || clean.contains('vitabu') || clean.contains('阅读')) return get('interest_livros');
    if (clean.contains('fitness') || clean.contains('gym') || clean.contains('academia') || clean.contains('mazoezi') || clean.contains('健身')) return get('interest_fitness');
    if (clean.contains('cinema') || clean.contains('movies') || clean.contains('films') || clean.contains('películas') || clean.contains('sinema') || clean.contains('电影')) return get('interest_cinema');
    if (clean.contains('natureza') || clean.contains('nature') || clean.contains('naturaleza') || clean.contains('natuur') || clean.contains('asili') || clean.contains('大自然')) return get('interest_natureza');
    if (clean.contains('café') || clean.contains('cafe') || clean.contains('coffee') || clean.contains('koffie') || clean.contains('kahawa') || clean.contains('咖啡')) return get('interest_cafe');
    if (clean.contains('dança') || clean.contains('danca') || clean.contains('dance') || clean.contains('baile') || clean.contains('dans') || clean.contains('dansi') || clean.contains('舞蹈')) return get('interest_danca');
    if (clean.contains('fotografia') || clean.contains('photography') || clean.contains('photographie') || clean.contains('fotografie') || clean.contains('picha') || clean.contains('摄影')) return get('interest_fotografia');
    if (clean.contains('empreendedorismo') || clean.contains('business') || clean.contains('entrepreneurship') || clean.contains('besigheid') || clean.contains('biashara') || clean.contains('创业商业')) return get('interest_empreendedorismo');
    if (clean.contains('espiritualidade') || clean.contains('spirituality') || clean.contains('spiritualité') || clean.contains('geestelikheid') || clean.contains('kiroho') || clean.contains('心灵修行')) return get('interest_espiritualidade');
    if (clean.contains('conversas') || clean.contains('conversations') || clean.contains('gesprekke') || clean.contains('mazungumzo') || clean.contains('深度交谈')) return get('interest_conversas');
    if (clean.contains('falsidade') || clean.contains('dishonesty') || clean.contains('mensonge') || clean.contains('oneerlikheid') || clean.contains('uongo') || clean.contains('虚伪谎言')) return get('dislike_falsidade');
    if (clean.contains('atrasos') || clean.contains('lateness') || clean.contains('retards') || clean.contains('laatheid') || clean.contains('kuchelewa') || clean.contains('习惯迟到')) return get('dislike_atrasos');
    if (clean.contains('arrogância') || clean.contains('arrogancia') || clean.contains('arrogance') || clean.contains('arrogansie') || clean.contains('kiburi') || clean.contains('傲慢无礼')) return get('dislike_arrogancia');
    if (clean.contains('fumar') || clean.contains('smoking') || clean.contains('fumer') || clean.contains('rook') || clean.contains('uvutaji') || clean.contains('吸烟')) return get('dislike_fumar');
    if (clean.contains('negatividade') || clean.contains('negativity') || clean.contains('négativité') || clean.contains('negatiwiteit') || clean.contains('hasi') || clean.contains('消极负能量')) return get('dislike_negatividade');
    if (clean.contains('falta de respeito') || clean.contains('disrespect') || clean.contains('irrespect') || clean.contains('onrespek') || clean.contains('kukosa heshima') || clean.contains('缺乏尊重')) return get('dislike_falta_respeito');
    if (clean.contains('vácuo') || clean.contains('vacuo') || clean.contains('ghosting') || clean.contains('kupuuza') || clean.contains('已读不回')) return get('dislike_vacuo');
    if (clean.contains('preconceito') || clean.contains('prejudice') || clean.contains('préjugé') || clean.contains('vooroordeel') || clean.contains('ubaguzi') || clean.contains('歧视偏见')) return get('dislike_preconceito');
    return raw;
  }

  String localizeBio(String? rawBio) {
    if (rawBio == null || rawBio.trim().isEmpty) return '';
    final clean = rawBio.toLowerCase();
    if (clean.contains('paixão por música e boas conversas') || clean.contains('passion for music') || clean.contains('passion pour la musique') || clean.contains('pasión por la música') || clean.contains('intshisekelo yomculo') || clean.contains('umdla kumculo') || clean.contains('passie vir musiek') || clean.contains('kuda mimhanzi') || clean.contains('mapenzi ya muziki') || clean.contains('热爱音乐与深度交流')) {
      return get('demo_bio_1');
    }
    if (clean.contains('sempre pronto para uma nova aventura') || clean.contains('always ready for a new adventure') || clean.contains('toujours prêt pour une nouvelle aventure') || clean.contains('siempre listo para una nueva aventura') || clean.contains('ngihlale ngilungele uhambo') || clean.contains('ndihlala ndilungele uhambo') || clean.contains('altyd gereed vir ń nuwe avontuur') || clean.contains('ndakagadzirira rwendo rutsva') || clean.contains('siku zote niko tayari kwa safari mpya') || clean.contains('热爱生活与大自然探索')) {
      return get('demo_bio_2');
    }
    if (clean.contains('criativo, sonhador') || clean.contains('creative, dreamer') || clean.contains('créatif, rêveur') || clean.contains('creativo, soñador') || clean.contains('nginobuciko') || clean.contains('ndinobuchule') || clean.contains('kreatief, dromer') || clean.contains('muumbi wezvinhu') || clean.contains('mbunifu, mwenye ndoto') || clean.contains('崇尚真诚与艺术创意')) {
      return get('demo_bio_3');
    }
    if (clean.contains('amante de viagens, praia') || clean.contains('lover of travel') || clean.contains('amateur de voyages') || clean.contains('amante de los viajes') || clean.contains('umthandi wohambo') || clean.contains('umthandi wokuhamba') || clean.contains('liefhebber van reis') || clean.contains('anoda kufamba') || clean.contains('mpenzi wa safari') || clean.contains('寻找志同道合的人生伴侣')) {
      return get('demo_bio_4');
    }
    return rawBio;
  }

  static const Map<String, Map<String, String>> _countriesMap = {
    'worldwide': {
      'en': 'Worldwide 🌍',
      'pt': 'Mundial (Todos os Países) 🌍',
      'fr': 'Monde Entier 🌍',
      'es': 'Mundial (Todos los países) 🌍',
      'zu': 'Umhlaba Wonke 🌍',
      'xh': 'Ihlabathi Lonke 🌍',
      'af': 'Wêreldwyd 🌍',
      'sn': 'Pasirose 🌍',
      'sw': 'Dunia Nzima 🌍',
      'zh': '全球所有国家 🌍',
    },
    'south_africa': {
      'en': 'South Africa 🇿🇦',
      'pt': 'África do Sul 🇿🇦',
      'fr': 'Afrique du Sud 🇿🇦',
      'es': 'Sudáfrica 🇿🇦',
      'zu': 'iNingizimu Afrika 🇿🇦',
      'xh': 'uMzantsi Afrika 🇿🇦',
      'af': 'Suid-Afrika 🇿🇦',
      'sn': 'South Africa 🇿🇦',
      'sw': 'Afrika Kusini 🇿🇦',
      'zh': '南非 🇿🇦',
    },
    'mozambique': {
      'en': 'Mozambique 🇲🇿',
      'pt': 'Moçambique 🇲🇿',
      'fr': 'Mozambique 🇲🇿',
      'es': 'Mozambique 🇲🇿',
      'zu': 'iMozambiki 🇲🇿',
      'xh': 'iMozambiki 🇲🇿',
      'af': 'Mosambiek 🇲🇿',
      'sn': 'Mozambique 🇲🇿',
      'sw': 'Msumbiji 🇲🇿',
      'zh': '莫桑比克 🇲🇿',
    },
    'angola': {
      'en': 'Angola 🇦🇴',
      'pt': 'Angola 🇦🇴',
      'fr': 'Angola 🇦🇴',
      'es': 'Angola 🇦🇴',
      'zu': 'i-Angola 🇦🇴',
      'xh': 'i-Angola 🇦🇴',
      'af': 'Angola 🇦🇴',
      'sn': 'Angola 🇦🇴',
      'sw': 'Angola 🇦🇴',
      'zh': '安哥拉 🇦🇴',
    },
    'brazil': {
      'en': 'Brazil 🇧🇷',
      'pt': 'Brasil 🇧🇷',
      'fr': 'Brésil 🇧🇷',
      'es': 'Brasil 🇧🇷',
      'zu': 'i-Brazil 🇧🇷',
      'xh': 'i-Brazil 🇧🇷',
      'af': 'Brasilië 🇧🇷',
      'sn': 'Brazil 🇧🇷',
      'sw': 'Brazili 🇧🇷',
      'zh': '巴西 🇧🇷',
    },
    'portugal': {
      'en': 'Portugal 🇵🇹',
      'pt': 'Portugal 🇵🇹',
      'fr': 'Portugal 🇵🇹',
      'es': 'Portugal 🇵🇹',
      'zu': 'i-Portugal 🇵🇹',
      'xh': 'i-Portugal 🇵🇹',
      'af': 'Portugal 🇵🇹',
      'sn': 'Ureno 🇵🇹',
      'sw': 'Ureno 🇵🇹',
      'zh': '葡萄牙 🇵🇹',
    },
    'cabo_verde': {
      'en': 'Cape Verde 🇨🇻',
      'pt': 'Cabo Verde 🇨🇻',
      'fr': 'Cap-Vert 🇨🇻',
      'es': 'Cabo Verde 🇨🇻',
      'zu': 'i-Cape Verde 🇨🇻',
      'xh': 'i-Cape Verde 🇨🇻',
      'af': 'Kaap Verde 🇨🇻',
      'sn': 'Cape Verde 🇨🇻',
      'sw': 'Rasi Kijani 🇨🇻',
      'zh': '佛得角 🇨🇻',
    },
    'sao_tome': {
      'en': 'São Tomé & Príncipe 🇸🇹',
      'pt': 'São Tomé e Príncipe 🇸🇹',
      'fr': 'Sao Tomé-et-Principe 🇸🇹',
      'es': 'Santo Tomé y Príncipe 🇸🇹',
      'zu': 'i-Sao Tome 🇸🇹',
      'xh': 'i-Sao Tome 🇸🇹',
      'af': 'São Tomé en Príncipe 🇸🇹',
      'sn': 'São Tomé 🇸🇹',
      'sw': 'Sao Tome na Principe 🇸🇹',
      'zh': '圣多美和普林西比 🇸🇹',
    },
    'guinea_bissau': {
      'en': 'Guinea-Bissau 🇬🇼',
      'pt': 'Guiné-Bissau 🇬🇼',
      'fr': 'Guinée-Bissau 🇬🇼',
      'es': 'Guinea-Bisáu 🇬🇼',
      'zu': 'i-Guinea-Bissau 🇬🇼',
      'xh': 'i-Guinea-Bissau 🇬🇼',
      'af': 'Guinee-Bissau 🇬🇼',
      'sn': 'Guinea-Bissau 🇬🇼',
      'sw': 'Ginebisau 🇬🇼',
      'zh': '几内亚比绍 🇬🇼',
    },
    'timor_leste': {
      'en': 'East Timor 🇹🇱',
      'pt': 'Timor-Leste 🇹🇱',
      'fr': 'Timor oriental 🇹🇱',
      'es': 'Timor Oriental 🇹🇱',
      'zu': 'i-East Timor 🇹🇱',
      'xh': 'i-East Timor 🇹🇱',
      'af': 'Oos-Timor 🇹🇱',
      'sn': 'East Timor 🇹🇱',
      'sw': 'Timor ya Mashariki 🇹🇱',
      'zh': '东帝汶 🇹🇱',
    },
    'united_states': {
      'en': 'United States 🇺🇸',
      'pt': 'Estados Unidos 🇺🇸',
      'fr': 'États-Unis 🇺🇸',
      'es': 'Estados Unidos 🇺🇸',
      'zu': 'iMelika 🇺🇸',
      'xh': 'iMelika 🇺🇸',
      'af': 'Verenigde State 🇺🇸',
      'sn': 'United States 🇺🇸',
      'sw': 'Marekani 🇺🇸',
      'zh': '美国 🇺🇸',
    },
    'united_kingdom': {
      'en': 'United Kingdom 🇬🇧',
      'pt': 'Reino Unido 🇬🇧',
      'fr': 'Royaume-Uni 🇬🇧',
      'es': 'Reino Unido 🇬🇧',
      'zu': 'i-United Kingdom 🇬🇧',
      'xh': 'i-United Kingdom 🇬🇧',
      'af': 'Verenigde Koninkryk 🇬🇧',
      'sn': 'United Kingdom 🇬🇧',
      'sw': 'Uingereza 🇬🇧',
      'zh': '英国 🇬🇧',
    },
    'france': {
      'en': 'France 🇫🇷',
      'pt': 'França 🇫🇷',
      'fr': 'France 🇫🇷',
      'es': 'Francia 🇫🇷',
      'zu': 'iFulansi 🇫🇷',
      'xh': 'iFransi 🇫🇷',
      'af': 'Frankryk 🇫🇷',
      'sn': 'France 🇫🇷',
      'sw': 'Ufaransa 🇫🇷',
      'zh': '法国 🇫🇷',
    },
    'germany': {
      'en': 'Germany 🇩🇪',
      'pt': 'Alemanha 🇩🇪',
      'fr': 'Allemagne 🇩🇪',
      'es': 'Alemania 🇩🇪',
      'zu': 'iJalimane 🇩🇪',
      'xh': 'iJamani 🇩🇪',
      'af': 'Duitsland 🇩🇪',
      'sn': 'Germany 🇩🇪',
      'sw': 'Ujerumani 🇩🇪',
      'zh': '德国 🇩🇪',
    },
    'spain': {
      'en': 'Spain 🇪🇸',
      'pt': 'Espanha 🇪🇸',
      'fr': 'Espagne 🇪🇸',
      'es': 'España 🇪🇸',
      'zu': 'i-Spain 🇪🇸',
      'xh': 'i-Spain 🇪🇸',
      'af': 'Spanje 🇪🇸',
      'sn': 'Spain 🇪🇸',
      'sw': 'Uhispania 🇪🇸',
      'zh': '西班牙 🇪🇸',
    },
    'china': {
      'en': 'China 🇨🇳',
      'pt': 'China 🇨🇳',
      'fr': 'Chine 🇨🇳',
      'es': 'China 🇨🇳',
      'zu': 'iShayina 🇨🇳',
      'xh': 'iTshayina 🇨🇳',
      'af': 'China 🇨🇳',
      'sn': 'China 🇨🇳',
      'sw': 'China 🇨🇳',
      'zh': '中国 🇨🇳',
    },
    'zimbabwe': {
      'en': 'Zimbabwe 🇿🇼',
      'pt': 'Zimbabué 🇿🇼',
      'fr': 'Zimbabwe 🇿🇼',
      'es': 'Zimbabue 🇿🇼',
      'zu': 'iZimbabwe 🇿🇼',
      'xh': 'iZimbabwe 🇿🇼',
      'af': 'Zimbabwe 🇿🇼',
      'sn': 'Zimbabwe 🇿🇼',
      'sw': 'Zimbabwe 🇿🇼',
      'zh': '津巴布韦 🇿🇼',
    },
    'botswana': {
      'en': 'Botswana 🇧🇼',
      'pt': 'Botsuana 🇧🇼',
      'fr': 'Botswana 🇧🇼',
      'es': 'Botsuana 🇧🇼',
      'zu': 'iBotswana 🇧🇼',
      'xh': 'iBotswana 🇧🇼',
      'af': 'Botswana 🇧🇼',
      'sn': 'Botswana 🇧🇼',
      'sw': 'Botswana 🇧🇼',
      'zh': '博茨瓦纳 🇧🇼',
    },
    'namibia': {
      'en': 'Namibia 🇳🇦',
      'pt': 'Namíbia 🇳🇦',
      'fr': 'Namibie 🇳🇦',
      'es': 'Namibia 🇳🇦',
      'zu': 'iNamibia 🇳🇦',
      'xh': 'iNamibia 🇳🇦',
      'af': 'Namibië 🇳🇦',
      'sn': 'Namibia 🇳🇦',
      'sw': 'Namibia 🇳🇦',
      'zh': '纳米比亚 🇳🇦',
    },
  };

  String localizeCountry(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();

    String? key;
    if (clean.contains('worldwide') || clean.contains('global') || clean.contains('mundial') || clean.contains('monde') || clean.contains('umhlaba') || clean.contains('ihlabathi') || clean.contains('wêreldwyd') || clean.contains('pasirose') || clean.contains('dunia') || clean.contains('全球')) {
      key = 'worldwide';
    } else if (clean.contains('south africa') || clean.contains('áfrica do sul') || clean.contains('africa do sul') || clean.contains('afrique du sud') || clean.contains('sudáfrica') || clean.contains('iningizimu') || clean.contains('umzantsi') || clean.contains('suid-afrika') || clean.contains('afrika kusini') || clean.contains('南非')) {
      key = 'south_africa';
    } else if (clean.contains('moçambique') || clean.contains('mozambique') || clean.contains('mosambiek') || clean.contains('msumbiji') || clean.contains('莫桑比克')) {
      key = 'mozambique';
    } else if (clean.contains('angola') || clean.contains('安哥拉')) {
      key = 'angola';
    } else if (clean.contains('brasil') || clean.contains('brazil') || clean.contains('brésil') || clean.contains('brasilië') || clean.contains('巴西')) {
      key = 'brazil';
    } else if (clean.contains('portugal') || clean.contains('ureno') || clean.contains('葡萄牙')) {
      key = 'portugal';
    } else if (clean.contains('cabo verde') || clean.contains('cape verde') || clean.contains('cap-vert') || clean.contains('kaap verde') || clean.contains('rasi kijani') || clean.contains('佛得角')) {
      key = 'cabo_verde';
    } else if (clean.contains('são tomé') || clean.contains('sao tome') || clean.contains('santo tomé') || clean.contains('圣多美')) {
      key = 'sao_tome';
    } else if (clean.contains('guiné-bissau') || clean.contains('guinea-bissau') || clean.contains('guinée-bissau') || clean.contains('guinea-bisáu') || clean.contains('guinee-bissau') || clean.contains('ginebisau') || clean.contains('几内亚比绍')) {
      key = 'guinea_bissau';
    } else if (clean.contains('timor') || clean.contains('东帝汶')) {
      key = 'timor_leste';
    } else if (clean.contains('united states') || clean.contains('estados unidos') || clean.contains('états-unis') || clean.contains('imelika') || clean.contains('verenigde state') || clean.contains('marekani') || clean.contains('美国')) {
      key = 'united_states';
    } else if (clean.contains('united kingdom') || clean.contains('reino unido') || clean.contains('royaume-uni') || clean.contains('verenigde koninkryk') || clean.contains('uingereza') || clean.contains('英国')) {
      key = 'united_kingdom';
    } else if (clean.contains('france') || clean.contains('frança') || clean.contains('francia') || clean.contains('ifulansi') || clean.contains('ifransi') || clean.contains('frankryk') || clean.contains('ufaransa') || clean.contains('法国')) {
      key = 'france';
    } else if (clean.contains('germany') || clean.contains('alemanha') || clean.contains('allemagne') || clean.contains('alemania') || clean.contains('ijalimane') || clean.contains('ijamani') || clean.contains('duitsland') || clean.contains('ujerumani') || clean.contains('德国')) {
      key = 'germany';
    } else if (clean.contains('spain') || clean.contains('espanha') || clean.contains('espagne') || clean.contains('españa') || clean.contains('spanje') || clean.contains('uhispania') || clean.contains('西班牙')) {
      key = 'spain';
    } else if (clean.contains('china') || clean.contains('chine') || clean.contains('ishayina') || clean.contains('itshayina') || clean.contains('中国')) {
      key = 'china';
    } else if (clean.contains('zimbabwe') || clean.contains('zimbabué') || clean.contains('zimbabue') || clean.contains('津巴布韦')) {
      key = 'zimbabwe';
    } else if (clean.contains('botswana') || clean.contains('botsuana') || clean.contains('博茨瓦纳')) {
      key = 'botswana';
    } else if (clean.contains('namibia') || clean.contains('namíbia') || clean.contains('namibie') || clean.contains('namibië') || clean.contains('纳米比亚')) {
      key = 'namibia';
    }

    if (key != null && _countriesMap.containsKey(key)) {
      return _countriesMap[key]?[languageCode] ?? _countriesMap[key]?['en'] ?? raw;
    }
    return raw;
  }

  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }

  // --- Notifications Real-Time Dynamic Localization ---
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

  String localizeNotificationTitle(String? title, {String? type, String? userName}) {
    if (title == null || title.trim().isEmpty) return get('notifications_title');
    final clean = title.toLowerCase().trim();

    if (clean.contains('deu match') || clean.contains('match!') || type == 'match') {
      return get('notif_title_match');
    }
    if (clean.contains('nova mensagem') || clean.contains('new message') || clean.contains('nouveau message') || type == 'chat') {
      final name = userName ?? _extractNameFromTitle(title) ?? '';
      if (name.isNotEmpty) {
        return get('notif_title_message').replaceAll('{name}', name);
      }
      return get('notif_title_message').replaceAll('de {name}', '').replaceAll('from {name}', '').replaceAll('{name}', '').trim();
    }
    if (clean.contains('visitou') || clean.contains('visited') || type == 'profile_visit') {
      return get('notif_title_visit');
    }
    if (clean.contains('gostaram do teu') || clean.contains('liked your profile') || type == 'profile_like') {
      return get('notif_title_like');
    }
    if (clean.contains('novo interesse') || clean.contains('new interest') || type == 'indirect_interest' || type == 'interest') {
      return get('notif_title_interest');
    }
    if (clean.contains('afinidade alta') || clean.contains('high affinity') || type == 'high_affinity') {
      return get('notif_title_affinity');
    }
    if (clean.contains('novos perfis em') || clean.contains('new profiles in') || type == 'new_profiles') {
      final loc = _extractLocationFromBody(title);
      if (loc != null && loc.isNotEmpty) {
        return get('notif_title_city_profiles').replaceAll('{loc}', localizeCity(loc));
      }
      return get('notif_title_city_profiles').replaceAll('{loc}', '').trim();
    }
    if (clean.contains('sintonia detectada') || clean.contains('cultural') || type == 'cultural_affinity') {
      return get('notif_title_cultural');
    }
    if (clean.contains('olhar para ti') || clean.contains('looking at you') || type == 'curiosity_mystery') {
      return get('notif_title_curiosity');
    }
    if (clean.contains('conversa morrer') || clean.contains('anti_vacuo') || type == 'anti_vacuo') {
      return get('notif_title_antivacuo');
    }
    if (clean.contains('radar de conexões') || clean.contains('connection radar') || type == 'city_peak') {
      final loc = _extractLocationFromBody(title);
      if (loc != null && loc.isNotEmpty) {
        return get('notif_title_radar').replaceAll('{loc}', localizeCity(loc));
      }
      return get('notif_title_radar').replaceAll('{loc}', '').trim();
    }
    if (clean.contains('bónus diário') || clean.contains('daily match bonus') || type == 'daily_reward') {
      return get('notif_title_daily_bonus');
    }
    if (clean.contains('3x mais likes') || clean.contains('3x more likes') || type == 'photo_suggestion') {
      return get('notif_title_photo_tip');
    }
    if (clean.contains('dá match hoje') || clean.contains('sparkmatch today') || type == 'retention') {
      return get('notif_title_retention');
    }
    if (clean.contains('pro') || clean.contains('vip') || clean.contains('premium')) {
      return get('notif_title_pro_activated');
    }

    return title;
  }

  String? _extractNameFromTitle(String title) {
    final match = RegExp(r'(?:de|from|de la parte de|ngokuka)\s+([A-Za-z\u00C0-\u00FF\s]+)', caseSensitive: false).firstMatch(title);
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
    final affinity = data?['affinity'] as String? ?? '98';
    final count = data?['count'] as String? ?? '5';
    final interest = data?['interest'] as String? ?? 'Kizomba & Viagens';

    // 1. Match body
    if (lower.contains('gostaram um do outro') || (lower.contains('match') && lower.contains('mensagem'))) {
      final name = userName ?? '';
      return get('notif_body_match').replaceAll('{name}', name);
    }

    // 2. Attention
    if (lower.contains('prestes atenção') || lower.contains('wants your attention')) {
      final name = userName ?? '';
      return get('notif_body_attention').replaceAll('{name}', name);
    }

    // 3. Looked at profile
    if (lower.contains('esteve a olhar para o teu perfil') || lower.contains('was checking out your profile')) {
      final name = userName ?? '';
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_viewed_profile').replaceAll('{name}', name).replaceAll('{loc}', loc);
    }

    // 4. Secret like
    if (lower.contains('like secreto') || lower.contains('secretly liked')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_secret_like').replaceAll('{loc}', loc);
    }

    // 5. Spark of interest
    if (lower.contains('sinal de interesse') || lower.contains('spark of interest')) {
      final name = userName ?? '';
      return get('notif_body_spark_interest').replaceAll('{name}', name);
    }

    // 6. Irresistible
    if (lower.contains('irresistível') || lower.contains('irresistible')) {
      final name = userName ?? '';
      return get('notif_body_irresistible').replaceAll('{name}', name);
    }

    // 7. Profile peek / visit
    if (lower.contains('visitar o teu perfil') || lower.contains('visited your profile')) {
      final name = userName ?? '';
      return get('notif_body_profile_peek').replaceAll('{name}', name);
    }

    // 8. Profile like
    if (lower.contains('gostou do teu perfil') || lower.contains('liked your profile')) {
      final name = userName ?? '';
      return get('notif_body_someone_liked').replaceAll('{name}', name);
    }

    // 9. High affinity
    if (lower.contains('afinidade está perto') || lower.contains('affinity is near')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_high_affinity').replaceAll('{affinity}', affinity).replaceAll('{loc}', loc);
    }

    // 10. New profiles in city
    if (lower.contains('perfis adicionados em') || lower.contains('new profiles added in')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_new_profiles').replaceAll('{count}', count).replaceAll('{loc}', loc);
    }

    // 11. Cultural vibe
    if (lower.contains('partilham a mesma vibe') || lower.contains('share the same vibe')) {
      final name = userName ?? '';
      return get('notif_body_cultural_vibe').replaceAll('{name}', name).replaceAll('{interest}', localizeInterest(interest));
    }

    // 12. Cultural goal
    if (lower.contains('encontrámos alguém em') || lower.contains('found someone in')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_cultural_goal').replaceAll('{loc}', loc);
    }

    // 13. Cultural interest
    if (lower.contains('e acabou de ver o teu perfil') || lower.contains('just saw your profile')) {
      final name = userName ?? '';
      return get('notif_body_cultural_interest').replaceAll('{name}', name).replaceAll('{interest}', localizeInterest(interest));
    }

    // 14. Cultural authentic
    if (lower.contains('conexão cultural autêntica') || lower.contains('authentic connection')) {
      final name = userName ?? '';
      return get('notif_body_cultural_authentic').replaceAll('{name}', name);
    }

    // 15. Curiosity 30s
    if (lower.contains('30 segundos') || lower.contains('30 seconds')) {
      return get('notif_body_curiosity_30s');
    }

    // 16. VIP Like
    if (lower.contains('like vip') || lower.contains('vip like')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_vip_like').replaceAll('{loc}', loc);
    }

    // 17. Chemistry 98
    if (lower.contains('química') || lower.contains('chemistry')) {
      return get('notif_body_chemistry_98');
    }

    // 18. Charm hint
    if (lower.contains('sinal de charme') || lower.contains('charming hint')) {
      final name = userName ?? '';
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_charm_hint').replaceAll('{name}', name).replaceAll('{loc}', loc);
    }

    // 19. Chat spark
    if (lower.contains('precisa de faísca') || lower.contains('needs a spark')) {
      final name = userName ?? '';
      return get('notif_body_chat_spark').replaceAll('{name}', name);
    }

    // 20. Chat momentum
    if (lower.contains('não deixes o clima arrefecer') || lower.contains('keep the momentum going')) {
      final name = userName ?? '';
      return get('notif_body_chat_momentum').replaceAll('{name}', name);
    }

    // 21. Chat 24h
    if (lower.contains('24h para enviar a primeira mensagem') || lower.contains('24h to send the first message')) {
      return get('notif_body_chat_24h');
    }

    // 22. Chat question
    if (lower.contains('fez uma pergunta no chat') || lower.contains('asked a question in chat')) {
      final name = userName ?? '';
      return get('notif_body_chat_question').replaceAll('{name}', name);
    }

    // 23. Radar buzz
    if (lower.contains('está a ferver hoje') || lower.contains('buzzing today')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_radar_buzz').replaceAll('{loc}', loc);
    }

    // 24. Radar afternoon
    if (lower.contains('fim de tarde perfeito') || lower.contains('sunset vibes') || lower.contains('perfect afternoon')) {
      return get('notif_body_radar_afternoon');
    }

    // 25. Radar passport
    if (lower.contains('passaporte cplp') || lower.contains('passaporte global') || lower.contains('global passport')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_radar_passport').replaceAll('{loc}', loc);
    }

    // 26. Radar weekend
    if (lower.contains('fim de semana no dá match') || lower.contains('weekend vibes') || lower.contains('sexta-feira à noite')) {
      return get('notif_body_radar_weekend');
    }

    // 27. Swipes refreshed
    if (lower.contains('swipes diários foram renovados') || lower.contains('daily swipes are refreshed')) {
      return get('notif_body_swipes_refreshed');
    }

    // 28. Trending
    if (lower.contains('está a fazer sucesso') || lower.contains('profile is trending')) {
      return get('notif_body_profile_trending');
    }

    // 29. Photo tip
    if (lower.contains('adicionar mais uma foto aumenta os teus matches') || lower.contains('adding one more photo increases')) {
      return get('notif_body_photo_tip');
    }

    // 30. Radar gift
    if (lower.contains('presente do dia') || lower.contains('gift of the day')) {
      return get('notif_body_radar_gift');
    }

    // 31. Photo update
    if (lower.contains('atualiza a tua foto de perfil') || lower.contains('update your profile photo')) {
      return get('notif_body_photo_update');
    }

    // 32. Retention nearby
    if (lower.contains('novos perfis autênticos perto de ti em')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_retention_nearby').replaceAll('{loc}', loc);
    }

    // 33. Retention waiting
    if (lower.contains('novas conexões estão à tua espera hoje')) {
      return get('notif_body_retention_waiting');
    }

    // 34. Retention serious
    if (lower.contains('está à procura de conversas sérias')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_retention_serious').replaceAll('{loc}', loc);
    }

    // 35. Retention visitors
    if (lower.contains('tens novos visitantes no teu perfil hoje')) {
      return get('notif_body_retention_visitors');
    }

    // 36. Pro activated
    if (lower.contains('vip') || lower.contains('premium') || lower.contains('pro ativado') || lower.contains('subscrição')) {
      return get('notif_body_pro_activated');
    }

    return body;
  }

  String? _extractNameFromBody(String body) {
    final match = RegExp(r'^(?:Tu e\s+(?:o|a)\s+|O\s+|A\s+)?([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)', caseSensitive: false).firstMatch(body);
    if (match != null) {
      final candidate = match.group(1);
      if (candidate != null && !['Tu', 'Você', 'Alguém', 'Há', 'Novos', 'Não', 'Tens', 'Os', 'O', 'A', 'Recebeste', 'Conexão', 'Passaporte', 'Fim', 'Sexta-feira', 'Presente', 'Atualiza', 'Dica'].contains(candidate)) {
        return candidate;
      }
    }
    return null;
  }

  String? _extractLocationFromBody(String body) {
    final match = RegExp(r'(?:em|de|in|in)\s+([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+(?:\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)?)', caseSensitive: false).firstMatch(body);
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
"""

with open('lib/core/localization/app_language_provider.dart', 'w', encoding='utf-8') as f:
    f.write(dart_code)

print("Generated clean and pristine lib/core/localization/app_language_provider.dart with phone auth keys!")
