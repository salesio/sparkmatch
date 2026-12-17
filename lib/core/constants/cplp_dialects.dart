enum CPLPDialect {
  ptMZ, // Português (Moçambique 🇲🇿)
  ptAO, // Português (Angola 🇦🇴)
  ptPT, // Português (Portugal 🇵🇹)
  ptBR, // Português (Brasil 🇧🇷)
  ptCV, // Português (Cabo Verde 🇨🇻)
  enUS, // English (US 🇺🇸)
  enGB, // English (UK 🇬🇧)
  frFR, // Français 🇫🇷
  esES, // Español 🇪🇸
  deDE, // Deutsch 🇩🇪
  itIT, // Italiano 🇮🇹
  zhCN, // 中文 (Mandarin 🇨🇳)
}

class CPLPDialects {
  CPLPDialects._();

  static const Map<CPLPDialect, String> dialectNames = {
    CPLPDialect.ptMZ: 'Português (Moçambique 🇲🇿)',
    CPLPDialect.ptAO: 'Português (Angola 🇦🇴)',
    CPLPDialect.ptPT: 'Português (Portugal 🇵🇹)',
    CPLPDialect.ptBR: 'Português (Brasil 🇧🇷)',
    CPLPDialect.ptCV: 'Português (Cabo Verde 🇨🇻)',
    CPLPDialect.enUS: 'English (US 🇺🇸)',
    CPLPDialect.enGB: 'English (UK 🇬🇧)',
    CPLPDialect.frFR: 'Français (France 🇫🇷)',
    CPLPDialect.esES: 'Español (España 🇪🇸)',
    CPLPDialect.deDE: 'Deutsch (Germany 🇩🇪)',
    CPLPDialect.itIT: 'Italiano (Italy 🇮🇹)',
    CPLPDialect.zhCN: '中文 (Mandarin 🇨🇳)',
  };

  static String getTerm(String key, CPLPDialect dialect) {
    final Map<String, Map<CPLPDialect, String>> dictionary = {
      'match_greeting': {
        CPLPDialect.ptMZ: 'Fixe! Deu Match! 🇲🇿',
        CPLPDialect.ptAO: 'Kaluanda! Deu Match! 🇦🇴',
        CPLPDialect.ptPT: 'Espetáculo! Deu Match! 🇵🇹',
        CPLPDialect.ptBR: 'Show! Deu Match! 🇧🇷',
        CPLPDialect.ptCV: 'Sabi! Deu Match! 🇨🇻',
        CPLPDialect.enUS: "It's a Match! 🎉",
        CPLPDialect.enGB: "Brilliant! It's a Match! 🎉",
        CPLPDialect.frFR: "C'est un Match ! 🎉",
        CPLPDialect.esES: "¡Es un Match! 🎉",
        CPLPDialect.deDE: 'Es ist ein Match! 🎉',
        CPLPDialect.itIT: 'È un Match! 🎉',
        CPLPDialect.zhCN: '恭喜！配对成功！🎉',
      },
      'like_prompt': {
        CPLPDialect.ptMZ: 'Curtiste deste perfil?',
        CPLPDialect.ptAO: 'Curtiste do mambo?',
        CPLPDialect.ptPT: 'Gostaste deste perfil?',
        CPLPDialect.ptBR: 'Curtiu esse perfil?',
        CPLPDialect.ptCV: 'Gosta d’es perfil?',
        CPLPDialect.enUS: 'Do you like this profile?',
        CPLPDialect.enGB: 'Fancy this profile?',
        CPLPDialect.frFR: 'Aimez-vous ce profil ?',
        CPLPDialect.esES: '¿Te gusta este perfil?',
        CPLPDialect.deDE: 'Gefällt dir dieses Profil?',
        CPLPDialect.itIT: 'Ti piace questo profilo?',
        CPLPDialect.zhCN: '喜欢这个个人资料吗？',
      },
      'chat_placeholder': {
        CPLPDialect.ptMZ: 'Manda uma biteda de mensagem...',
        CPLPDialect.ptAO: 'Manda um papo fixe...',
        CPLPDialect.ptPT: 'Escreve uma mensagem...',
        CPLPDialect.ptBR: 'Manda um oi no chat...',
        CPLPDialect.ptCV: 'Manda un mensajen...',
        CPLPDialect.enUS: 'Type a message to start chatting...',
        CPLPDialect.enGB: 'Say hello with a message...',
        CPLPDialect.frFR: 'Envoyez un message...',
        CPLPDialect.esES: 'Escribe un mensaje...',
        CPLPDialect.deDE: 'Schreibe eine Nachricht...',
        CPLPDialect.itIT: 'Scrivi un messaggio...',
        CPLPDialect.zhCN: '输入一条消息开始聊天...',
      },
      'coffee_invite': {
        CPLPDialect.ptMZ: 'Vamos tomar uma Laurentina ou café?',
        CPLPDialect.ptAO: 'Bora tomar uma Cuca ou café?',
        CPLPDialect.ptPT: 'Bora tomar uma bica?',
        CPLPDialect.ptBR: 'Bora tomar um cafezinho?',
        CPLPDialect.ptCV: 'Bora toma un cafe?',
        CPLPDialect.enUS: 'Grab a coffee together? ☕',
        CPLPDialect.enGB: 'Fancy grabbing a coffee or tea? ☕',
        CPLPDialect.frFR: 'Prendre un café ensemble ? ☕',
        CPLPDialect.esES: '¿Nos tomamos un café? ☕',
        CPLPDialect.deDE: 'Lust auf einen Kaffee? ☕',
        CPLPDialect.itIT: 'Prendiamo un caffè insieme? ☕',
        CPLPDialect.zhCN: '一起去喝杯咖啡吗？☕',
      },
    };

    return dictionary[key]?[dialect] ?? dictionary[key]?[CPLPDialect.ptMZ] ?? key;
  }
}
