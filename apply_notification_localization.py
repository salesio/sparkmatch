# -*- coding: utf-8 -*-
import os, sys, re

# Notification dictionary entries for all 10 languages
notification_keys_data = {
    'notifications_title': {
        'en': 'Notifications 🔔',
        'pt': 'Notificações 🔔',
        'fr': 'Notifications 🔔',
        'es': 'Notificaciones 🔔',
        'zu': 'Izaziso 🔔',
        'xh': 'Izaziso 🔔',
        'af': 'Kennisgewings 🔔',
        'sn': 'Zviziviso 🔔',
        'sw': 'Arifa 🔔',
        'zh': '通知 🔔',
    },
    'explore_profiles_btn': {
        'en': 'Explore Profiles 🚀',
        'pt': 'Explorar Perfis 🚀',
        'fr': 'Explorer les Profils 🚀',
        'es': 'Explorar Perfiles 🚀',
        'zu': 'Hlola Amaphrofayili 🚀',
        'xh': 'Khangela Iiprofayili 🚀',
        'af': 'Verken Profiele 🚀',
        'sn': 'Ongorora Mapurofayiri 🚀',
        'sw': 'Gundua Wasifu 🚀',
        'zh': '探索个人资料 🚀',
    },
    'mark_all_read': {
        'en': 'Mark all as read',
        'pt': 'Marcar como lidas',
        'fr': 'Tout marquer comme lu',
        'es': 'Marcar todo como leído',
        'zu': 'Maka konke njengokufundiwe',
        'xh': 'Phawula zonke njengezifundiweyo',
        'af': 'Merk alles as gelees',
        'sn': 'Maka zvese sezvakaverengwa',
        'sw': 'Weka alama zote zimesomwa',
        'zh': '全部标为已读',
    },
    'clear_all': {
        'en': 'Clear all',
        'pt': 'Limpar tudo',
        'fr': 'Tout effacer',
        'es': 'Borrar todo',
        'zu': 'Sula konke',
        'xh': 'Cima konke',
        'af': 'Maak alles skoon',
        'sn': 'Bvisa zvese',
        'sw': 'Futa zote',
        'zh': '清空全部',
    },
    'all_notifs_marked_read': {
        'en': 'All notifications marked as read ✨',
        'pt': 'Todas as notificações foram marcadas como lidas ✨',
        'fr': 'Toutes les notifications ont été marquées comme lues ✨',
        'es': 'Todas las notificaciones fueron marcadas como leídas ✨',
        'zu': 'Zonke izaziso zimakwe njengezifundiwe ✨',
        'xh': 'Zonke izaziso ziphawulwe njengezifundiweyo ✨',
        'af': 'Alle kennisgewings gemerk as gelees ✨',
        'sn': 'Zviziviso zvese zvamakwa sezvakaverengwa ✨',
        'sw': 'Arifa zote zimewekwa alama kama zimesomwa ✨',
        'zh': '所有通知已标记为已读 ✨',
    },
    'clear_notifs_title': {
        'en': 'Clear Notifications?',
        'pt': 'Limpar Notificações?',
        'fr': 'Effacer les notifications ?',
        'es': '¿Borrar notificaciones?',
        'zu': 'Sula Izaziso?',
        'xh': 'Cima Izaziso?',
        'af': 'Maak Kennisgewings Skoon?',
        'sn': 'Bvisa Zviziviso?',
        'sw': 'Futa Arifa?',
        'zh': '清空通知？',
    },
    'clear_notifs_confirm': {
        'en': 'Are you sure you want to clear your entire notification history?',
        'pt': 'Tens a certeza que desejas apagar todo o histórico de notificações?',
        'fr': 'Êtes-vous sûr de vouloir effacer tout l’historique des notifications ?',
        'es': '¿Estás seguro de que deseas borrar todo el historial de notificaciones?',
        'zu': 'Uqinisekile ukuthi ufuna ukusula wonke umlando wezaziso?',
        'xh': 'Uqinisekile ukuba ufuna ukucima yonke imbali yezaziso?',
        'af': 'Is jy seker jy wil jou hele kennisgewinggeskiedenis skoonmaak?',
        'sn': 'Une chokwadi chekuti unoda kubvisa nhoroondo yese yezviziviso?',
        'sw': 'Una uhakika unataka kufuta historia yote ya arifa?',
        'zh': '您确定要清除所有通知记录吗？',
    },
    'time_now': {
        'en': 'Just now',
        'pt': 'Agora',
        'fr': 'À l’instant',
        'es': 'Ahora',
        'zu': 'Manje',
        'xh': 'Ngoku',
        'af': 'Nou net',
        'sn': 'Iyezvino',
        'sw': 'Sasa hivi',
        'zh': '刚刚',
    },
    'time_yesterday': {
        'en': 'Yesterday',
        'pt': 'Ontem',
        'fr': 'Hier',
        'es': 'Ayer',
        'zu': 'Izolo',
        'xh': 'Izolo',
        'af': 'Gister',
        'sn': 'Nezuro',
        'sw': 'Jana',
        'zh': '昨天',
    },
    'time_ago_m': {
        'en': '{n}m ago',
        'pt': 'Há {n}m',
        'fr': 'Il y a {n}m',
        'es': 'Hace {n}m',
        'zu': 'Emizuzwini engu-{n}',
        'xh': 'Kwimizuzu engu-{n}',
        'af': '{n}m gelede',
        'sn': 'Maminitsi {n} apfuura',
        'sw': 'Dakika {n} zilizopita',
        'zh': '{n}分钟前',
    },
    'time_ago_h': {
        'en': '{n}h ago',
        'pt': 'Há {n}h',
        'fr': 'Il y a {n}h',
        'es': 'Hace {n}h',
        'zu': 'Emahoreni angu-{n}',
        'xh': 'Kwiiyure ezingo-{n}',
        'af': '{n}u gelede',
        'sn': 'Maawa {n} apfuura',
        'sw': 'Masaa {n} yaliyopita',
        'zh': '{n}小时前',
    },
    'time_ago_d': {
        'en': '{n}d ago',
        'pt': 'Há {n}d',
        'fr': 'Il y a {n}j',
        'es': 'Hace {n}d',
        'zu': 'Ezinsukwini ezingu-{n}',
        'xh': 'Kwiintsuku ezingo-{n}',
        'af': '{n}d gelede',
        'sn': 'Mazuva {n} apfuura',
        'sw': 'Siku {n} zilizopita',
        'zh': '{n}天前',
    },
    'notif_all_caught_up': {
        'en': 'All caught up! ✨',
        'pt': 'Tudo em dia! ✨',
        'fr': 'Tout est à jour ! ✨',
        'es': '¡Todo al día! ✨',
        'zu': 'Konke kuhamba kahle! ✨',
        'xh': 'Yonke into ihamba kakuhle! ✨',
        'af': 'Alles op datum! ✨',
        'sn': 'Zvese zviri kufamba zvakanaka! ✨',
        'sw': 'Mambo yote shwari! ✨',
        'zh': '已处理全部通知！✨',
    },
    'notif_empty_desc': {
        'en': 'No new notifications.\nWhen someone likes you, sends a message, or sparks interest, it will appear here.',
        'pt': 'Não tens novas notificações.\nQuando alguém gostar de ti, enviar uma mensagem ou demonstrar interesse, aparecerá aqui.',
        'fr': 'Aucune nouvelle notification.\nQuand quelqu’un vous aime, vous envoie un message ou montre de l’intérêt, cela apparaîtra ici.',
        'es': 'No tienes notificaciones nuevas.\nCuando a alguien le gustes, te envíe un mensaje o muestre interés, aparecerá aquí.',
        'zu': 'Azikho izaziso ezintsha.\nLapho othile ekuthanda, ekuthumelela umyalezo noma ebonisa intshisekelo, kuzovela lapha.',
        'xh': 'Azikho izaziso ezintsha.\nXa umntu ekuthanda, ekuthumelela umyalezo okanye ebonisa umdla, kuya kuvela apha.',
        'af': 'Geen nuwe kennisgewings nie.\nWanneer iemand van jou hou, ń boodskap stuur of belangstelling toon, sal dit hier verskyn.',
        'sn': 'Hapana zviziviso zvitsva.\nKana mumwe munhu akakuda, akakutumira meseji kana kuratidza kufarira, zvichabuda pano.',
        'sw': 'Hakuna arifa mpya.\nMtu akikupenda, akikutumia ujumbe au akionyesha nia, itaonekana hapa.',
        'zh': '暂无新通知。\n当有人喜欢你、发送消息或表达心意时，会显示在此处。',
    },
    'notif_title_match': {
        'en': '🎉 It\'s a Match!',
        'pt': '🎉 Deu Match!',
        'fr': '🎉 C\'est un Match !',
        'es': '🎉 ¡Hicisteis Match!',
        'zu': '🎉 Kufanile!',
        'xh': '🎉 Kufanile!',
        'af': '🎉 Dis ń Pasmaat!',
        'sn': '🎉 Madaidzika!',
        'sw': '🎉 Mmepatana!',
        'zh': '🎉 配对成功！',
    },
    'notif_body_match': {
        'en': 'You and {name} liked each other! Send a message now.',
        'pt': 'Tu e {name} gostaram um do outro! Envia uma mensagem agora.',
        'fr': 'Vous et {name} vous êtes plu mutuellement ! Envoyez un message maintenant.',
        'es': '¡A ti y a {name} os gustáis mutuamente! Envía un mensaje ahora.',
        'zu': 'Wena no-{name} nithandane! Thumela umyalezo manje.',
        'xh': 'Wena no-{name} nithandene! Thumela umyalezo ngoku.',
        'af': 'Jy en {name} hou van mekaar! Stuur nou ń boodskap.',
        'sn': 'Iwe na {name} makafarirana! Tumira meseji iyezvino.',
        'sw': 'Wewe na {name} mmependana! Tuma ujumbe sasa.',
        'zh': '你和 {name} 互相喜欢！立即发送消息吧。',
    },
    'notif_title_message': {
        'en': '💬 New Message from {name}',
        'pt': '💬 Nova Mensagem de {name}',
        'fr': '💬 Nouveau message de {name}',
        'es': '💬 Nuevo mensaje de {name}',
        'zu': '💬 Umyalezo omusha ovela ku-{name}',
        'xh': '💬 Umyalezo omtsha ovela ku-{name}',
        'af': '💬 Nuwe boodskap van {name}',
        'sn': '💬 Meseji itsva kubva kuna {name}',
        'sw': '💬 Ujumbe mpya kutoka kwa {name}',
        'zh': '💬 来自 {name} 的新消息',
    },
    'notif_body_new_msg': {
        'en': 'You received a new message from {name}',
        'pt': 'Recebeste uma nova mensagem de {name}',
        'fr': 'Vous avez reçu un nouveau message de {name}',
        'es': 'Has recibido un nuevo mensaje de {name}',
        'zu': 'Uthole umyalezo omusha ovela ku-{name}',
        'xh': 'Ufumene umyalezo omtsha ovela ku-{name}',
        'af': 'Jy het ń nuwe boodskap van {name} ontvang',
        'sn': 'Wagamuchira meseji itsva kubva kuna {name}',
        'sw': 'Umepokea ujumbe mpya kutoka kwa {name}',
        'zh': '你收到了来自 {name} 的新消息',
    },
    'notif_title_interest': {
        'en': '👀 New Spark of Interest!',
        'pt': '👀 Novo Interesse!',
        'fr': '👀 Nouvel intérêt !',
        'es': '👀 ¡Nuevo interés!',
        'zu': '👀 Intshisekelo Entsha!',
        'xh': '👀 Umdla Omtsha!',
        'af': '👀 Nuwe Belangstelling!',
        'sn': '👀 Kufarirwa Kutsva!',
        'sw': '👀 Nia Mpya!',
        'zh': '👀 收到新的心动！',
    },
    'notif_body_attention': {
        'en': '{name} wants your attention... 💖',
        'pt': '{name} quer que prestes atenção... 💖',
        'fr': '{name} veut votre attention... 💖',
        'es': '{name} quiere que le prestes atención... 💖',
        'zu': 'U-{name} ufuna ukunaka kwakho... 💖',
        'xh': 'U-{name} ufuna ingqwalasela yakho... 💖',
        'af': '{name} wil jou aandag hê... 💖',
        'sn': '{name} anoda kuti umutarisise... 💖',
        'sw': '{name} anataka umjali... 💖',
        'zh': '{name} 正在吸引你的注意... 💖',
    },
    'notif_body_viewed_profile': {
        'en': '{name} from {loc} was checking out your profile! 👀✨',
        'pt': '{name} de {loc} esteve a olhar para o teu perfil! 👀✨',
        'fr': '{name} de {loc} a regardé votre profil ! 👀✨',
        'es': '¡{name} de {loc} estuvo mirando tu perfil! 👀✨',
        'zu': 'U-{name} wase-{loc} ubuka iphrofayili yakho! 👀✨',
        'xh': 'U-{name} wase-{loc} ujonge iprofayili yakho! 👀✨',
        'af': '{name} van {loc} het na jou profiel gekyk! 👀✨',
        'sn': '{name} weku {loc} anga achitarisa purofayiri yako! 👀✨',
        'sw': '{name} kutoka {loc} amekuwa akiangalia wasifu wako! 👀✨',
        'zh': '来自 {loc} 的 {name} 正在浏览你的资料！👀✨',
    },
    'notif_body_secret_like': {
        'en': 'Someone special in {loc} secretly liked you... 🔥',
        'pt': 'Alguém especial em {loc} deu-te um like secreto... 🔥',
        'fr': 'Quelqu’un de spécial à {loc} vous a aimé en secret... 🔥',
        'es': 'Alguien especial en {loc} te dio un like secreto... 🔥',
        'zu': 'Othile okhethekile e-{loc} ukuthande ngasese... 🔥',
        'xh': 'Umntu okhethekileyo e-{loc} ukuthande ngasese... 🔥',
        'af': 'Iemand spesiaal in {loc} het in die geheim van jou gehou... 🔥',
        'sn': 'Mumwe munhu akakosha mu {loc} akakufarira pachivande... 🔥',
        'sw': 'Mtu maalum huko {loc} amekupa like ya siri... 🔥',
        'zh': '在 {loc} 有位特别的人悄悄喜欢了你... 🔥',
    },
    'notif_body_spark_interest': {
        'en': '{name} sent you a spark of interest! Reply now 💌',
        'pt': '{name} mandou-te um sinal de interesse! Responde agora 💌',
        'fr': '{name} vous a envoyé un signal d’intérêt ! Répondez maintenant 💌',
        'es': '¡{name} te envió una señal de interés! Responde ahora 💌',
        'zu': 'U-{name} ukuthumelele uphawu lwentshisekelo! Phendula manje 💌',
        'xh': 'U-{name} ukuthumelele uphawu lomdla! Phendula ngoku 💌',
        'af': '{name} het vir jou ń teken van belangstelling gestuur! Antwoord nou 💌',
        'sn': '{name} akutumira chiratidzo chekufarira! Pindura iyezvino 💌',
        'sw': '{name} amekutumia ishara ya kupendezwa! Jibu sasa 💌',
        'zh': '{name} 给你发送了心动信号！立即回复 💌',
    },
    'notif_body_irresistible': {
        'en': 'It looks like {name} found your profile irresistible! 😉',
        'pt': 'Parece que {name} achou o teu perfil irresistível! 😉',
        'fr': 'Il semble que {name} a trouvé votre profil irrésistible ! 😉',
        'es': '¡Parece que a {name} le pareció irresistible tu perfil! 😉',
        'zu': 'Kubukeka sengathi u-{name} uthole iphrofayili yakho ingenakuvinjelwa! 😉',
        'xh': 'Kubonakala ngathi u-{name} ufumene iprofayili yakho ingenakuxhathiswa! 😉',
        'af': 'Dit lyk asof {name} jou profiel onweerstaanbaar gevind het! 😉',
        'sn': 'Zvinoratidza kuti {name} aona purofayiri yako ichinakidza zvikuru! 😉',
        'sw': 'Inaonekana {name} amevutiwa sana na wasifu wako! 😉',
        'zh': '看来 {name} 觉得你的个人资料极具吸引力！😉',
    },
    'notif_title_visit': {
        'en': '👀 Someone visited your profile!',
        'pt': '👀 Alguém visitou o teu perfil!',
        'fr': '👀 Quelqu’un a visité votre profil !',
        'es': '👀 ¡Alguien visitó tu perfil!',
        'zu': '👀 Othile uvakashele iphrofayili yakho!',
        'xh': '👀 Umntu utyelele iprofayili yakho!',
        'af': '👀 Iemand het jou profiel besoek!',
        'sn': '👀 Mumwe munhu ashanyira purofayiri yako!',
        'sw': '👀 Mtu ametembelea wasifu wako!',
        'zh': '👀 有人查看了你的个人资料！',
    },
    'notif_body_profile_peek': {
        'en': '{name} just visited your profile. You should say hi! 👋✨',
        'pt': '{name} acaba de visitar o teu perfil. Devias dizer olá! 👋✨',
        'fr': '{name} vient de visiter votre profil. Vous devriez dire bonjour ! 👋✨',
        'es': '{name} acaba de visitar tu perfil. ¡Deberías decir hola! 👋✨',
        'zu': 'U-{name} usanda kuvakashela iphrofayili yakho. Kufanele uthi sawubona! 👋✨',
        'xh': 'U-{name} usandula ukutyelela iprofayili yakho. Kufuneka uthi molo! 👋✨',
        'af': '{name} het pas jou profiel besoek. Jy behoort hallo te sê! 👋✨',
        'sn': '{name} achangobva kushanyira purofayiri yako. Unofanira kutaura hello! 👋✨',
        'sw': '{name} ametembelea wasifu wako sasa hivi. Unapaswa kumsalimia! 👋✨',
        'zh': '{name} 刚刚查看了你的资料。去打个招呼吧！👋✨',
    },
    'notif_title_like': {
        'en': '💖 Someone liked your profile!',
        'pt': '💖 Gostaram do teu perfil!',
        'fr': '💖 Quelqu’un a aimé votre profil !',
        'es': '💖 ¡Le gustaste a alguien!',
        'zu': '💖 Othile uthande iphrofayili yakho!',
        'xh': '💖 Umntu uthande iprofayili yakho!',
        'af': '💖 Iemand het van jou profiel gehou!',
        'sn': '💖 Mumwe munhu afarira purofayiri yako!',
        'sw': '💖 Mtu amependa wasifu wako!',
        'zh': '💖 有人喜欢了你的个人资料！',
    },
    'notif_body_someone_liked': {
        'en': '{name} liked your profile! Click to see before it disappears 🔥',
        'pt': '{name} gostou do teu perfil! Clica para ver antes que desapareça 🔥',
        'fr': '{name} a aimé votre profil ! Cliquez pour voir avant que cela ne disparaisse 🔥',
        'es': '¡A {name} le gustó tu perfil! Toca para ver antes de que desaparezca 🔥',
        'zu': 'U-{name} uthande iphrofayili yakho! Qhafaza ukuze ubone ngaphambi kokuba kuphele 🔥',
        'xh': 'U-{name} uthande iprofayili yakho! Cofa ukuze ubone phambi kokuba iphele 🔥',
        'af': '{name} het van jou profiel gehou! Klik om te sien voor dit verdwyn 🔥',
        'sn': '{name} afarira purofayiri yako! Dzvanya kuti uone isati yapera 🔥',
        'sw': '{name} amependa wasifu wako! Bofya ili kuona kabla haijatoweka 🔥',
        'zh': '{name} 喜欢了你的个人资料！点击查看详情 🔥',
    },
    'notif_title_affinity': {
        'en': '🔥 High Affinity Detected!',
        'pt': '🔥 Afinidade Alta Detectada!',
        'fr': '🔥 Forte affinité détectée !',
        'es': '🔥 ¡Alta afinidad detectada!',
        'zu': '🔥 Ukuhambisana Okuphezulu Kutholakele!',
        'xh': '🔥 Ukuhambelana Okuphezulu Kufunyenwe!',
        'af': '🔥 Hoë Affiniteit Bespeur!',
        'sn': '🔥 Kuyanana Kwepamusoro Kwavepo!',
        'sw': '🔥 Uwiano wa Juu Umegunduliwa!',
        'zh': '🔥 发现高度契合的对象！',
    },
    'notif_body_high_affinity': {
        'en': 'Someone with {affinity}% affinity is near you in {loc}! Connect now!',
        'pt': 'Alguém com {affinity}% de afinidade está perto de ti em {loc}! Entra agora para dar Match!',
        'fr': 'Quelqu’un avec {affinity}% d’affinité est près de vous à {loc} ! Connectez-vous !',
        'es': '¡Alguien con {affinity}% de afinidad está cerca de ti en {loc}! ¡Conecta ahora!',
        'zu': 'Othile onokuhambisana okungu-{affinity}% useduze nawe e-{loc}! Xhuma manje!',
        'xh': 'Umntu onokuhambelana okungu-{affinity}% ukufutshane nawe e-{loc}! Qhagamshelana ngoku!',
        'af': 'Iemand met {affinity}% ooreenkoms is naby jou in {loc}! Maak nou kontak!',
        'sn': 'Mumwe munhu ane {affinity}% yekuyanana ari pedyo newe mu {loc}! Batanidzai iyezvino!',
        'sw': 'Mtu mwenye uwiano wa {affinity}% yuko karibu nawe huko {loc}! Ungana sasa!',
        'zh': '在 {loc} 有位与你契合度高达 {affinity}% 的用户！立即配对！',
    },
    'notif_title_city_profiles': {
        'en': '📍 New Profiles in {loc}',
        'pt': '📍 Novos Perfis em {loc}',
        'fr': '📍 Nouveaux profils à {loc}',
        'es': '📍 Nuevos perfiles en {loc}',
        'zu': '📍 Amaphrofayili Amasha e-{loc}',
        'xh': '📍 Iiprofayili Ezintsha e-{loc}',
        'af': '📍 Nuwe Profiele in {loc}',
        'sn': '📍 Mapurofayiri Matsva mu {loc}',
        'sw': '📍 Wasifu Mpya huko {loc}',
        'zh': '📍 {loc} 地区新加入的用户',
    },
    'notif_body_new_profiles': {
        'en': '{count} new profiles added in {loc}! Don\'t miss out today ✨',
        'pt': 'Novos {count} perfis adicionados em {loc}! Não fiques de fora da conversa hoje ✨',
        'fr': '{count} nouveaux profils ajoutés à {loc} ! Ne manquez rien aujourd’hui ✨',
        'es': '¡{count} nuevos perfiles añadidos en {loc}! No te lo pierdas hoy ✨',
        'zu': 'Amaphrofayili amasha angu-{count} angezwe e-{loc}! Ungasali namuhla ✨',
        'xh': 'Iiprofayili ezintsha ezingama-{count} zongezwe e-{loc}! Ungaphoswa namhlanje ✨',
        'af': '{count} nuwe profiele bygevoeg in {loc}! Moenie vandag uitmis nie ✨',
        'sn': 'Mapurofayiri matsva {count} awedzerwa mu {loc}! Usasara nhasi ✨',
        'sw': 'Wasifu mpya {count} umeongezwa huko {loc}! Usikose leo ✨',
        'zh': '{loc} 新增了 {count} 位新朋友！快来看看吧 ✨',
    },
    'notif_title_cultural': {
        'en': '🎵 Cultural Harmony!',
        'pt': '🎵 Sintonia Detectada!',
        'fr': '🎵 Harmonie culturelle !',
        'es': '🎵 ¡Sintonía cultural!',
        'zu': '🎵 Ukuhambisana Kwezamasiko!',
        'xh': '🎵 Uvumelwano Lwenkcubeko!',
        'af': '🎵 Kulturele Harmonie!',
        'sn': '🎵 Kuyanana Kwetsika!',
        'sw': '🎵 Uwiano wa Kitamaduni!',
        'zh': '🎵 发现文化共鸣！',
    },
    'notif_body_cultural_vibe': {
        'en': 'You and {name} share the same passion for {interest}! 94% affinity detected.',
        'pt': 'Tu e {name} partilham a mesma vibe por {interest}! 94% de afinidade detectada.',
        'fr': 'Vous et {name} partagez la même passion pour {interest} ! 94% d’affinité détectée.',
        'es': '¡Tú y {name} compartís la misma pasión por {interest}! 94% de afinidad detectada.',
        'zu': 'Wena no-{name} nihlanganyela intshisekelo efanayo ye-{interest}! Ukuhambisana okungu-94%.',
        'xh': 'Wena no-{name} ninomdla ofanayo kwi-{interest}! Ukuhambelana okungama-94%.',
        'af': 'Jy en {name} deel dieselfde passie vir {interest}! 94% ooreenkoms bespeur.',
        'sn': 'Iwe na {name} munofarira zvese {interest}! 94% yekuyanana yaonekwa.',
        'sw': 'Wewe na {name} mnapenda {interest}! Uwiano wa 94% umegunduliwa.',
        'zh': '你和 {name} 对 {interest} 拥有共同的热情！契合度达 94%。',
    },
    'notif_body_cultural_goal': {
        'en': 'We found someone in {loc} looking for a serious relationship... Come see who!',
        'pt': 'Encontrámos alguém em {loc} que também procura um Relacionamento Sério... Vem ver quem é!',
        'fr': 'Nous avons trouvé quelqu’un à {loc} qui recherche une relation sérieuse... Venez voir !',
        'es': 'Encontramos a alguien en {loc} que busca una relación seria... ¡Ven a ver quién es!',
        'zu': 'Sithole othile e-{loc} ofuna ubudlelwano obuqinile... Woza uzobona ukuthi ungubani!',
        'xh': 'Sifumene umntu e-{loc} ofuna ulwalamano olunzulu... Yiza ubone ukuba ngubani!',
        'af': 'Ons het iemand in {loc} gevind wat ń ernstige verhouding soek... Kom kyk wie dit is!',
        'sn': 'Tawana mumwe munhu mu {loc} ari kutsvaga hukama hwakasimba... Huya uone!',
        'sw': 'Tumempata mtu huko {loc} anayetafuta uhusiano wa dhati... Njoo uone ni nani!',
        'zh': '我们在 {loc} 发现了一位同样寻找真挚伴侣的用户... 快来看看吧！',
    },
    'notif_body_cultural_interest': {
        'en': '{name} loves {interest} and just checked out your profile... Say hi! 👋',
        'pt': '{name} ama {interest} e acabou de ver o teu perfil... Que tal mandar um olá? 👋',
        'fr': '{name} adore {interest} et vient de regarder votre profil... Dites bonjour ! 👋',
        'es': 'A {name} le encanta {interest} y acaba de ver tu perfil... ¡Mándale un saludo! 👋',
        'zu': 'U-{name} uthanda i-{interest} futhi usanda kubuka iphrofayili yakho... Thumela sawubona! 👋',
        'xh': 'U-{name} uthanda i-{interest} kwaye usandula ukujonga iprofayili yakho... Bulisa! 👋',
        'af': '{name} is mal oor {interest} en het pas na jou profiel gekyk... Sê hallo! 👋',
        'sn': '{name} anoda {interest} uye achangotarisisa purofayiri yako... Iti hello! 👋',
        'sw': '{name} anapenda {interest} na ameangalia wasifu wako sasa hivi... Msalimie! 👋',
        'zh': '{name} 热爱 {interest} 并且刚刚查看了你的资料... 去打个招呼吧！👋',
    },
    'notif_body_cultural_authentic': {
        'en': 'Authentic Connection: You and {name} have matching vibes and life goals!',
        'pt': 'Conexão Cultural autêntica: Tu e {name} têm gostos e planos de vida idênticos!',
        'fr': 'Connexion authentique : Vous et {name} avez des objectifs de vie et passions similaires !',
        'es': 'Conexión auténtica: ¡Tú y {name} tenéis gustos y metas de vida afines!',
        'zu': 'Ukuxhumana Kweqiniso: Wena no-{name} ninemigomo efanayo yempilo nezifiso!',
        'xh': 'Uqhagamshelwano Oluyinyani: Wena no-{name} nineenjongo ezifanayo zobomi!',
        'af': 'Egte Konneksie: Jy en {name} deel dieselfde lewensdoelwitte en smaak!',
        'sn': 'Kubatana Kwechokwadi: Iwe na {name} mune zvinangwa zvakafanana zveupenyu!',
        'sw': 'Muungano wa Kweli: Wewe na {name} mna malengo na matakwa yanayofanana maishani!',
        'zh': '真实契合：你和 {name} 拥有极其相似的兴趣与人生愿景！',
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
        'sw': '👀 Kuna mtu anayekutazama...',
        'zh': '👀 有人正在关注你...',
    },
    'notif_body_curiosity_30s': {
        'en': 'Someone spent over 30 seconds viewing your photos... Check who it was!',
        'pt': 'Alguém passou mais de 30 segundos a olhar para as tuas fotos... Entra para descobrir quem foi!',
        'fr': 'Quelqu’un a passé plus de 30 secondes à regarder vos photos... Découvrez qui c’est !',
        'es': 'Alguien pasó más de 30 segundos mirando tus fotos... ¡Descubre quién fue!',
        'zu': 'Othile uchithe imizuzwana engaphezu kwengama-30 ebuka izithombe zakho... Bona ukuthi ungubani!',
        'xh': 'Umntu uchithe imizuzwana engaphezulu kwengama-30 ejonge iifoto zakho... Fumana ukuba ngubani!',
        'af': 'Iemand het meer as 30 sekondes spandeer om na jou foto\'s te kyk... Vind uit wie dit was!',
        'sn': 'Mumwe munhu atora masekonzi anopfuura 30 achitarisa mifananidzo yako... Huya uone!',
        'sw': 'Mtu ametumia zaidi ya sekunde 30 akiangalia picha zako... Ingia ugundue ni nani!',
        'zh': '有人在你的照片上停留了超过30秒... 快来看看是谁！',
    },
    'notif_body_vip_like': {
        'en': 'You received a VIP Like! Someone in {loc} placed you at the top.',
        'pt': 'Recebeste um Like VIP! Alguém em {loc} colocou o teu perfil no topo.',
        'fr': 'Vous avez reçu un Like VIP ! Quelqu’un à {loc} vous a mis en tête.',
        'es': '¡Recibiste un Like VIP! Alguien en {loc} te colocó en lo más alto.',
        'zu': 'Uthole i-VIP Like! Othile e-{loc} ubeke iphrofayili yakho phezulu.',
        'xh': 'Ufumene i-VIP Like! Umntu e-{loc} ubeke iprofayili yakho phezulu.',
        'af': 'Jy het ń BBP-hou-van gekry! Iemand in {loc} het jou boaan geplaas.',
        'sn': 'Wawana VIP Like! Mumwe munhu mu {loc} aisa purofayiri yako pamusoro.',
        'sw': 'Umepokea Like ya VIP! Mtu huko {loc} ameweka wasifu wako juu.',
        'zh': '你收到了一个 VIP 点赞！在 {loc} 的某人将你置顶推荐。',
    },
    'notif_body_chemistry_98': {
        'en': '98% Chemistry! Our algorithm found your highest match of the week.',
        'pt': '98% de Química! O algoritmo encontrou a tua maior compatibilidade desta semana.',
        'fr': '98% d’alchimie ! Notre algorithme a trouvé votre meilleure compatibilité de la semaine.',
        'es': '¡98% de química! Nuestro algoritmo encontró tu mayor compatibilidad de la semana.',
        'zu': 'Ubudlelwano obungu-98%! I-algorithm ithole ukufana kwakho okuphezulu kuleli sonto.',
        'xh': 'I-98% yoBudlelwane! I-algorithm ifumene ukutshatyaliswa kwakho okuphezulu kule veki.',
        'af': '98% Chemie! Ons algoritme het jou hoogste pasmaat van die week gevind.',
        'sn': '98% Yekuyanana! Yedu algorithm yawana munhu anonyatso kuenderana newe svondo rino.',
        'sw': 'Kemia ya 98%! Mfumo wetu umepata mshirika wako wa juu zaidi wiki hii.',
        'zh': '98% 默契度！算法为你匹配了本周最合拍的对象。',
    },
    'notif_body_charm_hint': {
        'en': '{name} from {loc} sent you a charming hint... Open before it expires!',
        'pt': '{name} de {loc} mandou-te um sinal de charme discreto... Abre antes que expire!',
        'fr': '{name} de {loc} vous a envoyé un signe de charme discret... Ouvrez avant expiration !',
        'es': '{name} de {loc} te envió un guiño de encanto... ¡Ábrelo antes de que expire!',
        'zu': 'U-{name} wase-{loc} ukuthumelele uphawu oluhle... Vula ngaphambi kokuba kuphele!',
        'xh': 'U-{name} wase-{loc} ukuthumelele uphawu oluhle... Vula phambi kokuba kuphele!',
        'af': '{name} van {loc} het vir jou ń bekoorlike wenk gestuur... Maak oop voor dit verval!',
        'sn': '{name} weku {loc} akutumira chiratidzo cherudo... Vhura isati yapera!',
        'sw': '{name} kutoka {loc} amekutumia dokezo la kupendeza... Fungua kabla halijaisha!',
        'zh': '来自 {loc} 的 {name} 向你投递了心意暗示... 快在失效前打开！',
    },
    'notif_title_antivacuo': {
        'en': '💬 Keep the conversation going!',
        'pt': '💬 Não deixes a conversa morrer!',
        'fr': '💬 Gardez la conversation active !',
        'es': '💬 ¡Mantén viva la conversación!',
        'zu': '💬 Ungavumeli ingxoxo iphele!',
        'xh': '💬 Musa ukuvumela incoko iphele!',
        'af': '💬 Hou die gesprek aan die gang!',
        'sn': '💬 Usarega hurukuro ichipera!',
        'sw': '💬 Usiache mazungumzo yakome!',
        'zh': '💬 保持互动，让话题继续！',
    },
    'notif_body_chat_spark': {
        'en': 'The chat with {name} needs a spark! Ask about their latest trip? ✈️',
        'pt': 'A conversa com {name} precisa de faísca! Que tal perguntar sobre a última viagem? ✈️',
        'fr': 'La discussion avec {name} a besoin d’une étincelle ! Et si vous parliez de voyages ? ✈️',
        'es': '¡La charla con {name} necesita chispa! ¿Qué tal preguntar sobre su último viaje? ✈️',
        'zu': 'Ingxoxo no-{name} idinga ukukhanya! Buza ngohambo lwabo lwakamuva? ✈️',
        'xh': 'Incoko no-{name} idinga ukukhanya! Buza ngohambo lwabo lwakutsha nje? ✈️',
        'af': 'Die geselsie met {name} kort ń vonk! Vra oor hul laaste reis? ✈️',
        'sn': 'Hurukuro na {name} inoda moto! Bvunza nezverwendo rwavo rwapedzisira? ✈️',
        'sw': 'Mazungumzo na {name} yanahitaji msisimko! Muulize kuhusu safari yake ya hivi karibuni? ✈️',
        'zh': '和 {name} 的聊天需要一点火花！问问TA最近的旅行经历吧？✈️',
    },
    'notif_body_chat_momentum': {
        'en': 'Keep the momentum! {name} replied and is online right now.',
        'pt': 'Não deixes o clima arrefecer! {name} respondeu-te e está online agora mesmo.',
        'fr': 'Gardez le rythme ! {name} vous a répondu et est en ligne actuellement.',
        'es': '¡No dejes que se enfríe! {name} te respondió y está online ahora mismo.',
        'zu': 'Gcina umdlandla! U-{name} ukuphendulile futhi uku-inthanethi manje.',
        'xh': 'Gcina umdla! U-{name} ukuphendule kwaye ukwi-intanethi ngoku.',
        'af': 'Hou die gang! {name} het geantwoord en is nou aanlyn.',
        'sn': 'Enderera mberi! {name} akupindura uye ari online iyezvino.',
        'sw': 'Endeleza kasi! {name} amekujibu na yuko hewani sasa hivi.',
        'zh': '趁热打铁！{name} 回复了你且当前在线。',
    },
    'notif_body_chat_24h': {
        'en': 'It\'s a Match! You have 24h to send the first message before the connection expires.',
        'pt': 'Deu Match! Tens 24h para enviar a primeira mensagem antes que a conexão expire.',
        'fr': 'C\'est un Match ! Vous avez 24h pour envoyer le premier message avant expiration.',
        'es': '¡Es un Match! Tienes 24h para enviar el primer mensaje antes de que expire.',
        'zu': 'Kufanile! Unamahora angama-24 okuthumela umyalezo wokuqala ngaphambi kokuba kuphele.',
        'xh': 'Kufanile! Uneeyure ezingama-24 zokuthumela umyalezo wokuqala phambi kokuba kuphele.',
        'af': 'Dis ń Pasmaat! Jy het 24 uur om die eerste boodskap te stuur voor dit verval.',
        'sn': 'Madaidzika! Une maawa 24 ekutumira meseji yekutanga isati yapera.',
        'sw': 'Mmepatana! Una saa 24 za kutuma ujumbe wa kwanza kabla muunganisho haujaisha.',
        'zh': '配对成功！你有 24 小时时间发送第一条消息。',
    },
    'notif_body_chat_question': {
        'en': '{name} asked a question in chat... Reply now and keep talking! 💌',
        'pt': '{name} fez uma pergunta no chat... Dá resposta e não deixes no vácuo! 💌',
        'fr': '{name} a posé une question dans le chat... Répondez vite ! 💌',
        'es': '{name} hizo una pregunta en el chat... ¡Respóndele ahora! 💌',
        'zu': 'U-{name} ubuze umbuzo engxoxweni... Phendula manje! 💌',
        'xh': 'U-{name} ubuze umbuzo kwingxoxo... Phendula ngoku! 💌',
        'af': '{name} het ń vraag gevra... Antwoord nou en hou aan gesels! 💌',
        'sn': '{name} abvunza mubvunzo... Pindura iyezvino! 💌',
        'sw': '{name} ameuliza swali kwenye gumzo... Mjibu sasa! 💌',
        'zh': '{name} 在聊天中问了你一个问题... 快去回复吧！💌',
    },
    'notif_title_radar': {
        'en': '📍 Connection Radar in {loc}',
        'pt': '📍 Radar de Conexões em {loc}',
        'fr': '📍 Radar de connexions à {loc}',
        'es': '📍 Radar de conexiones en {loc}',
        'zu': '📍 I-Radar Yokuxhuma e-{loc}',
        'xh': '📍 I-Radar Yoqhagamshelwano e-{loc}',
        'af': '📍 Konneksieradar in {loc}',
        'sn': '📍 Radar Yekubatana mu {loc}',
        'sw': '📍 Rada ya Miunganisho huko {loc}',
        'zh': '📍 {loc} 附近雷达动态',
    },
    'notif_body_radar_buzz': {
        'en': '{loc} is buzzing today! Over 120 active singles near you right now. 🔥',
        'pt': '{loc} está a ferver hoje! Mais de 120 pessoas ativas no Dá Match perto de ti agora. 🔥',
        'fr': '{loc} bouillonne aujourd’hui ! Plus de 120 célibataires actifs près de vous. 🔥',
        'es': '¡{loc} está que arde hoy! Más de 120 personas activas cerca de ti ahora. 🔥',
        'zu': 'I-{loc} iyaphila namuhla! Bangaphezu kuka-120 abantu abasebenzayo eduze nawe. 🔥',
        'xh': 'I-{loc} iyaphila namhlanje! Bangaphezulu kwama-120 abantu abasebenzayo kufutshane nawe. 🔥',
        'af': '{loc} bruis vandag! Meer as 120 aktiewe mense naby jou nou. 🔥',
        'sn': '{loc} iri kupisa nhasi! Vanhu vanopfuura 120 vari online pedyo newe. 🔥',
        'sw': '{loc} inasisimka leo! Zaidi ya watu 120 wako mtandaoni karibu nawe sasa. 🔥',
        'zh': '{loc} 今日十分活跃！你附近有超过 120 位活跃单身用户。🔥',
    },
    'notif_body_radar_afternoon': {
        'en': 'Sunset vibes: Who will be your company for a warm coffee today? ☕🌅',
        'pt': 'Fim de tarde perfeito: Quem vai ser a tua companhia para um café na Marginal? ☕🌅',
        'fr': 'Fin d’après-midi idéale : Qui sera votre compagnie pour un café au coucher du soleil ? ☕🌅',
        'es': 'Tarde perfecta: ¿Quién será tu compañía para un café al atardecer? ☕🌅',
        'zu': 'Ntambama emnandi: Ubani ozoba ngumngane wakho wekhofi namuhla? ☕🌅',
        'xh': 'Malanga amnandi: Ngubani oza kuba liqabane lakho lekofu namhlanje? ☕🌅',
        'af': 'Perfekte laatmiddag: Wie sal jou geselskap wees vir ń sonsondergangkoffie? ☕🌅',
        'sn': 'Manheru akanaka: Ndiani achange anewe pakofi nhasi? ☕🌅',
        'sw': 'Jioni nzuri: Ni nani atakuwa mwenzi wako wa kahawa jioni hii? ☕🌅',
        'zh': '傍晚的美好时光：谁会与你共饮一杯日落咖啡？☕🌅',
    },
    'notif_body_radar_passport': {
        'en': 'Global Passport: Members from Lisbon and Luanda are looking for connections in {loc}!',
        'pt': 'Passaporte Global: Há perfis de Lisboa e Luanda à procura de conexões em {loc}!',
        'fr': 'Passeport Mondial : Des profils de Lisbonne et Luanda cherchent des liens à {loc} !',
        'es': 'Pasaporte Global: ¡Hay personas de Lisboa y Luanda buscando conectar en {loc}!',
        'zu': 'Iphasiphothi Yomhlaba: Abantu baseLisbon naseLuanda bafuna ukuxhumana e-{loc}!',
        'xh': 'Ipaspoti Yehlabathi: Abantu baseLisbon naseLuanda bafuna uqhagamshelwano e-{loc}!',
        'af': 'Globale Paspoort: Mense van Lissabon en Luanda soek konneksies in {loc}!',
        'sn': 'Pasirose Pasipoti: Vanhu vekuLisbon neLuanda vari kutsvaga kubatana mu {loc}!',
        'sw': 'Pasipoti ya Kidunia: Watu kutoka Lisbon na Luanda wanatafuta miunganisho huko {loc}!',
        'zh': '全球漫游：来自里斯本和罗安达的用户正在 {loc} 寻找交流与结识！',
    },
    'notif_body_radar_weekend': {
        'en': 'Weekend vibes: Your next special conversation can start right now. ✨',
        'pt': 'Fim de semana no Dá Match: A tua próxima conversa especial pode começar agora. ✨',
        'fr': 'Ambiance week-end : Votre prochaine belle rencontre peut commencer dès maintenant. ✨',
        'es': 'Fin de semana: Tu próxima conversación especial puede comenzar ahora mismo. ✨',
        'zu': 'Impelasonto enhle: Ingxoxo yakho ekhethekile elandelayo ingaqala manje. ✨',
        'xh': 'Impelaveki emnandi: Incoko yakho ekhethekileyo elandelayo ingaqala ngoku. ✨',
        'af': 'Naweekgevoel: Jou volgende spesiale gesprek kan nou begin. ✨',
        'sn': 'Kupera kwevhiki: Hurukuro yako inotevera inogona kutanga iyezvino. ✨',
        'sw': 'Mwisho wa wiki: Mazungumzo yako maalum yanaweza kuanza sasa hivi. ✨',
        'zh': '周末特刊：一段难忘的精彩对话此刻就能开启。✨',
    },
    'notif_title_daily_bonus': {
        'en': '✨ Daily Spark Bonus',
        'pt': '✨ Bónus Diário Dá Match',
        'fr': '✨ Bonus quotidien Spark',
        'es': '✨ Bono diario Spark',
        'zu': '✨ Ibhonasi Yansuku Zonke',
        'xh': '✨ Ibhonasi Yemihla Ngemihla',
        'af': '✨ Daaglikse Bonus',
        'sn': '✨ Bhonasi Yemazuva Ese',
        'sw': '✨ Bonasi ya Kila Siku',
        'zh': '✨ 每日专属奖励',
    },
    'notif_body_swipes_refreshed': {
        'en': 'Your 5 daily swipes are refreshed! Come see who is new today.',
        'pt': 'Os teus 5 Swipes diários foram renovados! Vem ver quem apareceu de novo hoje.',
        'fr': 'Vos 5 swipes quotidiens sont rechargés ! Venez découvrir les nouveaux profils.',
        'es': '¡Tus 5 swipes diarios se han recargado! Ven a ver las novedades de hoy.',
        'zu': 'Ama-swipe akho ama-5 ansuku zonke avuselelwe! Woza uzobona ukuthi ubani omusha namuhla.',
        'xh': 'Ii-swipe zakho ezi-5 zemihla ngemihla zihlaziyiwe! Yiza ubone ukuba ngubani omtsha namhlanje.',
        'af': 'Jou 5 daaglikse swipes is herlaai! Kom kyk wie is nuut vandag.',
        'sn': 'Ma-swipes ako 5 ezuva rega rega avandudzwa! Huya uone vatsva nhasi.',
        'sw': 'Mizunguko yako 5 ya kila siku imesasishwa! Njoo uone nani mpya leo.',
        'zh': '每日 5 次划卡机会已刷新！快来看看今天的新朋友。',
    },
    'notif_body_profile_trending': {
        'en': 'Your profile is trending! You are among the top views in your city this week.',
        'pt': 'O teu perfil está a fazer sucesso! Estás no top de visualizações da tua cidade esta semana.',
        'fr': 'Votre profil cartonne ! Vous êtes dans le top des vues de votre ville cette semaine.',
        'es': '¡Tu perfil es tendencia! Estás en el top de visitas de tu ciudad esta semana.',
        'zu': 'Iphrofayili yakho iyashisa! Uphakathi kokubukwa okuphezulu edolobheni lakho kuleli sonto.',
        'xh': 'Iprofayili yakho iyathandwa! Uphakathi kweembono eziphezulu kwisixeko sakho kule veki.',
        'af': 'Jou profiel is gewild! Jy is onder die top besoeke in jou stad hierdie week.',
        'sn': 'Purofayiri yako iri kudiwa! Uri pamusoro pevanoonekwa muguta rako svondo rino.',
        'sw': 'Wasifu wako unavuma! Uko miongoni mwa waliotazamwa zaidi mjini mwako wiki hii.',
        'zh': '你的个人主页热度飙升！位列本周同城浏览量前列。',
    },
    'notif_title_photo_tip': {
        'en': '📸 Get 3x More Likes!',
        'pt': '📸 Recebe 3x mais Likes!',
        'fr': '📸 Obtenez 3x plus de Likes !',
        'es': '📸 ¡Consigue 3x más Likes!',
        'zu': '📸 Thola ukuthandwa okuphindwe ka-3!',
        'xh': '📸 Fumana ukuthandwa okuphindwe ka-3!',
        'af': '📸 Kry 3x meer Hou-vans!',
        'sn': '📸 Wana ma-likes akapetwa ka-3!',
        'sw': '📸 Pata Likes mara 3 zaidi!',
        'zh': '📸 获得 3 倍更多点赞！',
    },
    'notif_body_photo_tip': {
        'en': 'Charm Tip: Adding one more photo increases your match rate by 3x! Try it today.',
        'pt': 'Dica de Charme: Adicionar mais uma foto aumenta os teus matches em 3x. Experimenta hoje!',
        'fr': 'Astuce Charme : Ajouter une photo de plus multiplie vos matchs par 3 ! Essayez aujourd’hui.',
        'es': 'Consejo: ¡Añadir una foto más aumenta tus matches x3! Pruébalo hoy.',
        'zu': 'Icebo: Ukwengeza esinye isithombe kwandisa ukufana kwakho ngokuphindwe ka-3! Zame namuhla.',
        'xh': 'Icebiso: Ukongeza enye ifoto kwandisa ukutshatyaliswa kwakho ngokuphindwe ka-3! Zame namhlanje.',
        'af': 'Wenk: Om nog ń foto by te voeg, verhoog jou pasmaattempo met 3x! Probeer dit vandag.',
        'sn': 'Zano: Kuwedzera mumwe mufananidzo kunowedzera kuwana vanhu kakapetwa ka-3! Zama nhasi.',
        'sw': 'Dokezo: Kuongeza picha nyingine huongeza mechi zako mara 3! Jaribu leo.',
        'zh': '魅力秘诀：增添一张生活照可让配对成功率提升 3 倍！立即试试。',
    },
    'notif_body_photo_update': {
        'en': 'Update your profile photo and stand out in your city!',
        'pt': 'Atualiza a tua foto de perfil e destaca-te na tua cidade!',
        'fr': 'Mettez à jour votre photo de profil et démarquez-vous dans votre ville !',
        'es': '¡Actualiza tu foto de perfil y destaca en tu ciudad!',
        'zu': 'Buyekeza isithombe sakho sephrofayili futhi ugqame edolobheni lakho!',
        'xh': 'Hlaziya ifoto yakho yeprofayili kwaye ugqame kwisixeko sakho!',
        'af': 'Dateer jou profielfoto op en staan uit in jou stad!',
        'sn': 'Vandudza mufananidzo wepurofayiri yako uye udeedzereke muguta rako!',
        'sw': 'Sasisha picha yako ya wasifu na ujitokeze mjini mwako!',
        'zh': '更新个人头像，在同城中脱颖而出！',
    },
    'notif_body_radar_gift': {
        'en': 'Gift of the day: Your profile was featured on the radar of 10 new people!',
        'pt': 'Presente do dia: O teu perfil foi destacado no radar de 10 novas pessoas!',
        'fr': 'Cadeau du jour : Votre profil a été mis en avant sur le radar de 10 nouvelles personnes !',
        'es': 'Regalo del día: ¡Tu perfil se ha destacado en el radar de 10 personas nuevas!',
        'zu': 'Isipho sanamuhla: Iphrofayili yakho ibonakaliswe ku-radar yabantu abasha abayi-10!',
        'xh': 'Isipho sanamhlanje: Iprofayili yakho ibonakaliswe kwi-radar yabantu abatsha abali-10!',
        'af': 'Geskenk van die dag: Jou profiel is op die radar van 10 nuwe mense uitgelig!',
        'sn': 'Chipo chezuva: Purofayiri yako yaiswa paradar yevanhu vatsva 10!',
        'sw': 'Zawadi ya siku: Wasifu wako umeangaziwa kwenye rada ya watu wapya 10!',
        'zh': '今日赠礼：你的个人资料已推送到 10 位新用户的专属雷达中！',
    },
    'notif_title_retention': {
        'en': '🔥 Spark Connections Today',
        'pt': '🔥 Dá Match Hoje',
        'fr': '🔥 Créez des étincelles aujourd’hui',
        'es': '🔥 Conecta hoy mismo',
        'zu': '🔥 Xhuma Namuhla',
        'xh': '🔥 Qhagamshelana Namhlanje',
        'af': '🔥 Maak Vandag Kontak',
        'sn': '🔥 Batana Nhasi',
        'sw': '🔥 Ungana Leo',
        'zh': '🔥 今日心动发现',
    },
    'notif_body_retention_nearby': {
        'en': '5 authentic new profiles near you in {loc}! 🔥',
        'pt': 'Há 5 novos perfis autênticos perto de ti em {loc}! 🔥',
        'fr': '5 nouveaux profils authentiques près de chez vous à {loc} ! 🔥',
        'es': '¡Hay 5 nuevos perfiles auténticos cerca de ti en {loc}! 🔥',
        'zu': 'Kukhona amaphrofayili amasha ayi-5 e-{loc}! 🔥',
        'xh': 'Kukho iiprofayili ezintsha ezi-5 e-{loc}! 🔥',
        'af': 'Daar is 5 nuwe profiele naby jou in {loc}! 🔥',
        'sn': 'Kune mapurofayiri matsva 5 pedyo newe mu {loc}! 🔥',
        'sw': 'Kuna wasifu mpya 5 wa dhati karibu nawe huko {loc}! 🔥',
        'zh': '在 {loc} 发现 5 位全新真实用户！🔥',
    },
    'notif_body_retention_waiting': {
        'en': 'Don\'t miss out! New connections are waiting for you today ✨',
        'pt': 'Não fiques de fora! Novas conexões estão à tua espera hoje ✨',
        'fr': 'Ne manquez rien ! De nouvelles connexions vous attendent aujourd’hui ✨',
        'es': '¡No te quedes fuera! Nuevas conexiones te esperan hoy ✨',
        'zu': 'Ungasali! Ukuxhumana okusha kukulindile namuhla ✨',
        'xh': 'Ungaphoswa! Uqhagamshelwano olutsha lukulindile namhlanje ✨',
        'af': 'Moenie uitmis nie! Nuwe konneksies wag vandag op jou ✨',
        'sn': 'Usasara! Kuyanana kutsva kwakakumirira nhasi ✨',
        'sw': 'Usikose! Miunganisho mipya inakusubiri leo ✨',
        'zh': '精彩不容错过！今天有新的好友正在等待与你相遇 ✨',
    },
    'notif_body_retention_serious': {
        'en': 'Someone near you in {loc} is looking for serious conversations 💖',
        'pt': 'Alguém perto de ti em {loc} está à procura de conversas sérias 💖',
        'fr': 'Quelqu’un près de chez vous à {loc} cherche des échanges sérieux 💖',
        'es': 'Alguien cerca de ti en {loc} busca conversaciones sinceras 💖',
        'zu': 'Othile oseduze nawe e-{loc} ufuna izingxoxo eziqotho 💖',
        'xh': 'Umntu okufutshane nawe e-{loc} ufuna iincoko ezinzulu 💖',
        'af': 'Iemand naby jou in {loc} soek ernstige gesprekke 💖',
        'sn': 'Mumwe munhu ari pedyo newe mu {loc} ari kutsvaga hurukuro dzechokwadi 💖',
        'sw': 'Mtu aliye karibu nawe huko {loc} anatafuta mazungumzo ya dhati 💖',
        'zh': '在 {loc} 附近有人正在寻找真挚走心的交流 💖',
    },
    'notif_body_retention_visitors': {
        'en': 'You have new profile visitors today! Tap to check them out 👀',
        'pt': 'Tens novos visitantes no teu perfil hoje! Entra para conferir 👀',
        'fr': 'Vous avez de nouveaux visiteurs sur votre profil aujourd’hui ! Venez voir 👀',
        'es': '¡Tienes nuevos visitantes en tu perfil hoy! Toca para verlos 👀',
        'zu': 'Unabavakashi abasha kuphrofayili yakho namuhla! Ngena ukuze ubone 👀',
        'xh': 'Unabatyeleli abatsha kwiprofayili yakho namhlanje! Ngena ujonge 👀',
        'af': 'Jy het vandag nuwe profielbesoekers! Klik om te kyk 👀',
        'sn': 'Une vashanyi vatsva papurofayiri yako nhasi! Huya uone 👀',
        'sw': 'Una wageni wapya kwenye wasifu wako leo! Ingia uangalie 👀',
        'zh': '今天有新访客浏览了你的主页！点击查看 👀',
    },
    'notif_title_pro_activated': {
        'en': '👑 VIP Subscription Active!',
        'pt': '👑 Subscrição VIP Ativa!',
        'fr': '👑 Abonnement VIP Actif !',
        'es': '👑 ¡Suscripción VIP Activa!',
        'zu': '👑 Ukubhalisa kwe-VIP Kuyasebenza!',
        'xh': '👑 Ubhaliso lwe-VIP Luyasebenza!',
        'af': '👑 BBP-intekening Aktief!',
        'sn': '👑 Kunyoresa kwe-VIP Kunoshanda!',
        'sw': '👑 Usajili wa VIP Umewashwa!',
        'zh': '👑 VIP 会员已激活！',
    },
    'notif_body_pro_activated': {
        'en': 'Your SparkMatch VIP subscription is active. Enjoy unlimited likes & global passport!',
        'pt': 'A tua subscrição VIP no Dá Match está ativa. Aproveita likes ilimitados e passaporte mundial!',
        'fr': 'Votre abonnement VIP est actif. Profitez des likes illimités et du passeport mondial !',
        'es': 'Tu suscripción VIP está activa. ¡Disfruta de likes ilimitados y pasaporte mundial!',
        'zu': 'Ukubhalisa kwakho kwe-VIP kuyasebenza. Jabulela ukuthanda okungenamkhawulo nephasiyomhlaba!',
        'xh': 'Ubhaliso lwakho lwe-VIP luyasebenza. Yonwabela ukuthandwa okungenamda nepaspoti yehlabathi!',
        'af': 'Jou BBP-intekening is aktief. Geniet onbeperkte hou-vans en wêreldwye paspoort!',
        'sn': 'Kunyoresa kwako kwe-VIP kwave kushanda. Nakidzwa nema-likes asina muganhu!',
        'sw': 'Usajili wako wa VIP umewashwa. Furahia likes zisizo na kikomo na pasipoti ya dunia!',
        'zh': '你的 VIP 会员权益已生效。尽情享受无限喜欢与全球漫游功能！',
    },
}

with open('build_full_translations.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Let's inspect how _localizedValues is constructed in build_full_translations.py
# We can inject these keys into each language dictionary
for lang in ['en', 'pt', 'fr', 'es', 'zu', 'xh', 'af', 'sn', 'sw', 'zh']:
    target_pattern = f"'{lang}': {{"
    if target_pattern in content:
        for k in notification_keys_data.keys():
            content = re.sub(rf"^\s*'{k}':\s*'.*?',\n", "", content, flags=re.MULTILINE | re.DOTALL)
            content = re.sub(rf"^\s*'{k}':\s*'[\s\S]*?',\n", "", content)

        lines_to_insert = []
        for k, v_map in notification_keys_data.items():
            val = v_map.get(lang, v_map['en']).replace("'", "\\'").replace("\n", "\\n")
            entry = f"      '{k}': '{val}',\n"
            lines_to_insert.append(entry)
        
        replacement = f"'{lang}': {{\n" + "".join(lines_to_insert)
        content = content.replace(f"'{lang}': {{\n", replacement, 1)

# Now let's inject helper methods into AppTranslations class
helper_methods = """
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
"""

# Let's remove any previous definition of formatTimeAgo / localizeNotificationTitle / localizeNotificationBody if present
content = re.sub(r'// --- Notifications Real-Time Dynamic Localization ---[\s\S]*?(?=String localizeBadge|\Z)', '', content)

# Inject before localizeBadge
content = content.replace("  String localizeBadge(String? badge) {", helper_methods + "\n  String localizeBadge(String? badge) {")

with open('build_full_translations.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated build_full_translations.py with notification localization data!")
