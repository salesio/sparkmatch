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

# Comprehensive Domain Dictionaries for all 10 Languages
domain_keys = {
    # 1. Countries
    'country_south_africa': {
        'en': 'South Africa 🇿🇦', 'pt': 'África do Sul 🇿🇦', 'fr': 'Afrique du Sud 🇿🇦', 'es': 'Sudáfrica 🇿🇦',
        'zu': 'iNingizimu Afrika 🇿🇦', 'xh': 'uMzantsi Afrika 🇿🇦', 'af': 'Suid-Afrika 🇿🇦', 'sn': 'South Africa 🇿🇦',
        'sw': 'Afrika Kusini 🇿🇦', 'zh': '南非 🇿🇦'
    },
    'country_mozambique': {
        'en': 'Mozambique 🇲🇿', 'pt': 'Moçambique 🇲🇿', 'fr': 'Mozambique 🇲🇿', 'es': 'Mozambique 🇲🇿',
        'zu': 'iMozambiki 🇲🇿', 'xh': 'iMozambiki 🇲🇿', 'af': 'Mosambiek 🇲🇿', 'sn': 'Mozambique 🇲🇿',
        'sw': 'Msumbiji 🇲🇿', 'zh': '莫桑比克 🇲🇿'
    },
    'country_angola': {
        'en': 'Angola 🇦🇴', 'pt': 'Angola 🇦🇴', 'fr': 'Angola 🇦🇴', 'es': 'Angola 🇦🇴',
        'zu': 'i-Angola 🇦🇴', 'xh': 'i-Angola 🇦🇴', 'af': 'Angola 🇦🇴', 'sn': 'Angola 🇦🇴',
        'sw': 'Angola 🇦🇴', 'zh': '安哥拉 🇦🇴'
    },
    'country_zimbabwe': {
        'en': 'Zimbabwe 🇿🇼', 'pt': 'Zimbábue 🇿🇼', 'fr': 'Zimbabwe 🇿🇼', 'es': 'Zimbabue 🇿🇼',
        'zu': 'i-Zimbabwe 🇿🇼', 'xh': 'i-Zimbabwe 🇿🇼', 'af': 'Zimbabwe 🇿🇼', 'sn': 'Zimbabwe 🇿🇼',
        'sw': 'Zimbabwe 🇿🇼', 'zh': '津巴布韦 🇿🇼'
    },
    'country_botswana': {
        'en': 'Botswana 🇧🇼', 'pt': 'Botsuana 🇧🇼', 'fr': 'Botswana 🇧🇼', 'es': 'Botsuana 🇧🇼',
        'zu': 'i-Botswana 🇧🇼', 'xh': 'i-Botswana 🇧🇼', 'af': 'Botswana 🇧🇼', 'sn': 'Botswana 🇧🇼',
        'sw': 'Botswana 🇧🇼', 'zh': '博茨瓦纳 🇧🇼'
    },
    'country_namibia': {
        'en': 'Namibia 🇳🇦', 'pt': 'Namíbia 🇳🇦', 'fr': 'Namibie 🇳🇦', 'es': 'Namibia 🇳🇦',
        'zu': 'i-Namibia 🇳🇦', 'xh': 'i-Namibia 🇳🇦', 'af': 'Namibië 🇳🇦', 'sn': 'Namibia 🇳🇦',
        'sw': 'Namibia 🇳🇦', 'zh': '纳米比亚 🇳🇦'
    },
    'country_malawi': {
        'en': 'Malawi 🇲🇼', 'pt': 'Malawi 🇲🇼', 'fr': 'Malawi 🇲🇼', 'es': 'Malawi 🇲🇼',
        'zu': 'i-Malawi 🇲🇼', 'xh': 'i-Malawi 🇲🇼', 'af': 'Malawi 🇲🇼', 'sn': 'Malawi 🇲🇼',
        'sw': 'Malawi 🇲🇼', 'zh': '马拉维 🇲🇼'
    },
    'country_lesotho': {
        'en': 'Lesotho 🇱🇸', 'pt': 'Lesoto 🇱🇸', 'fr': 'Lesotho 🇱🇸', 'es': 'Lesoto 🇱🇸',
        'zu': 'i-Lesotho 🇱🇸', 'xh': 'i-Lesotho 🇱🇸', 'af': 'Lesotho 🇱🇸', 'sn': 'Lesotho 🇱🇸',
        'sw': 'Lesotho 🇱🇸', 'zh': '莱索托 🇱🇸'
    },
    'country_eswatini': {
        'en': 'Eswatini 🇸🇿', 'pt': 'Essuatíni 🇸🇿', 'fr': 'Eswatini 🇸🇿', 'es': 'Esuatini 🇸🇿',
        'zu': 'e-Swatini 🇸🇿', 'xh': 'e-Swatini 🇸🇿', 'af': 'Eswatini 🇸🇿', 'sn': 'Eswatini 🇸🇿',
        'sw': 'Eswatini 🇸🇿', 'zh': '斯威士兰 🇸🇿'
    },
    'country_zambia': {
        'en': 'Zambia 🇿🇲', 'pt': 'Zâmbia 🇿🇲', 'fr': 'Zambie 🇿🇲', 'es': 'Zambia 🇿🇲',
        'zu': 'i-Zambia 🇿🇲', 'xh': 'i-Zambia 🇿🇲', 'af': 'Zambië 🇿🇲', 'sn': 'Zambia 🇿🇲',
        'sw': 'Zambia 🇿🇲', 'zh': '赞比亚 🇿🇲'
    },
    'country_nigeria': {
        'en': 'Nigeria 🇳🇬', 'pt': 'Nigéria 🇳🇬', 'fr': 'Nigéria 🇳🇬', 'es': 'Nigeria 🇳🇬',
        'zu': 'i-Nigeria 🇳🇬', 'xh': 'i-Nigeria 🇳🇬', 'af': 'Nigerië 🇳🇬', 'sn': 'Nigeria 🇳🇬',
        'sw': 'Nigeria 🇳🇬', 'zh': '尼日利亚 🇳🇬'
    },
    'country_kenya': {
        'en': 'Kenya 🇰🇪', 'pt': 'Quénia 🇰🇪', 'fr': 'Kenya 🇰🇪', 'es': 'Kenia 🇰🇪',
        'zu': 'i-Kenya 🇰🇪', 'xh': 'i-Kenya 🇰🇪', 'af': 'Kenia 🇰🇪', 'sn': 'Kenya 🇰🇪',
        'sw': 'Kenya 🇰🇪', 'zh': '肯尼亚 🇰🇪'
    },
    'country_ghana': {
        'en': 'Ghana 🇬🇭', 'pt': 'Gana 🇬🇭', 'fr': 'Ghana 🇬🇭', 'es': 'Ghana 🇬🇭',
        'zu': 'i-Ghana 🇬🇭', 'xh': 'i-Ghana 🇬🇭', 'af': 'Ghana 🇬🇭', 'sn': 'Ghana 🇬🇭',
        'sw': 'Ghana 🇬🇭', 'zh': '加纳 🇬🇭'
    },
    'country_madagascar': {
        'en': 'Madagascar 🇲🇬', 'pt': 'Madagáscar 🇲🇬', 'fr': 'Madagascar 🇲🇬', 'es': 'Madagascar 🇲🇬',
        'zu': 'i-Madagascar 🇲🇬', 'xh': 'i-Madagascar 🇲🇬', 'af': 'Madagaskar 🇲🇬', 'sn': 'Madagascar 🇲🇬',
        'sw': 'Madagaska 🇲🇬', 'zh': '马达加斯加 🇲🇬'
    },
    'country_tanzania': {
        'en': 'Tanzania 🇹🇿', 'pt': 'Tanzânia 🇹🇿', 'fr': 'Tanzanie 🇹🇿', 'es': 'Tanzania 🇹🇿',
        'zu': 'i-Tanzania 🇹🇿', 'xh': 'i-Tanzania 🇹🇿', 'af': 'Tanzanië 🇹🇿', 'sn': 'Tanzania 🇹🇿',
        'sw': 'Tanzania 🇹🇿', 'zh': '坦桑尼亚 🇹🇿'
    },
    'country_uganda': {
        'en': 'Uganda 🇺🇬', 'pt': 'Uganda 🇺🇬', 'fr': 'Ouganda 🇺🇬', 'es': 'Uganda 🇺🇬',
        'zu': 'i-Uganda 🇺🇬', 'xh': 'i-Uganda 🇺🇬', 'af': 'Uganda 🇺🇬', 'sn': 'Uganda 🇺🇬',
        'sw': 'Uganda 🇺🇬', 'zh': '乌干达 🇺🇬'
    },
    'country_rwanda': {
        'en': 'Rwanda 🇷🇼', 'pt': 'Ruanda 🇷🇼', 'fr': 'Rwanda 🇷🇼', 'es': 'Ruanda 🇷🇼',
        'zu': 'i-Rwanda 🇷🇼', 'xh': 'i-Rwanda 🇷🇼', 'af': 'Rwanda 🇷🇼', 'sn': 'Rwanda 🇷🇼',
        'sw': 'Rwanda 🇷🇼', 'zh': '卢旺达 🇷🇼'
    },
    'country_portugal': {
        'en': 'Portugal 🇵🇹', 'pt': 'Portugal 🇵🇹', 'fr': 'Portugal 🇵🇹', 'es': 'Portugal 🇵🇹',
        'zu': 'i-Portugal 🇵🇹', 'xh': 'i-Portugal 🇵🇹', 'af': 'Portugal 🇵🇹', 'sn': 'Portugal 🇵🇹',
        'sw': 'Ureno 🇵🇹', 'zh': '葡萄牙 🇵🇹'
    },
    'country_brazil': {
        'en': 'Brazil 🇧🇷', 'pt': 'Brasil 🇧🇷', 'fr': 'Brésil 🇧🇷', 'es': 'Brasil 🇧🇷',
        'zu': 'i-Brazil 🇧🇷', 'xh': 'i-Brazil 🇧🇷', 'af': 'Brasilië 🇧🇷', 'sn': 'Brazil 🇧🇷',
        'sw': 'Brazili 🇧🇷', 'zh': '巴西 🇧🇷'
    },
    'country_cape_verde': {
        'en': 'Cape Verde 🇨🇻', 'pt': 'Cabo Verde 🇨🇻', 'fr': 'Cap-Vert 🇨🇻', 'es': 'Cabo Verde 🇨🇻',
        'zu': 'i-Cape Verde 🇨🇻', 'xh': 'i-Cape Verde 🇨🇻', 'af': 'Kaap Verde 🇨🇻', 'sn': 'Cape Verde 🇨🇻',
        'sw': 'Rasi ya Kijani 🇨🇻', 'zh': '佛得角 🇨🇻'
    },
    'country_guinea_bissau': {
        'en': 'Guinea-Bissau 🇬🇼', 'pt': 'Guiné-Bissau 🇬🇼', 'fr': 'Guinée-Bissau 🇬🇼', 'es': 'Guinea-Bisáu 🇬🇼',
        'zu': 'i-Guinea-Bissau 🇬🇼', 'xh': 'i-Guinea-Bissau 🇬🇼', 'af': 'Guinee-Bissau 🇬🇼', 'sn': 'Guinea-Bissau 🇬🇼',
        'sw': 'Ginebisau 🇬🇼', 'zh': '几内亚比绍 🇬🇼'
    },
    'country_sao_tome': {
        'en': 'São Tomé and Príncipe 🇸🇹', 'pt': 'São Tomé e Príncipe 🇸🇹', 'fr': 'Sao Tomé-et-Principe 🇸🇹', 'es': 'Santo Tomé y Príncipe 🇸🇹',
        'zu': 'i-São Tomé and Príncipe 🇸🇹', 'xh': 'i-São Tomé and Príncipe 🇸🇹', 'af': 'São Tomé en Príncipe 🇸🇹', 'sn': 'São Tomé and Príncipe 🇸🇹',
        'sw': 'Sao Tome na Principe 🇸🇹', 'zh': '圣多美和普林西比 🇸🇹'
    },
    'country_timor_leste': {
        'en': 'Timor-Leste 🇹🇱', 'pt': 'Timor-Leste 🇹🇱', 'fr': 'Timor oriental 🇹🇱', 'es': 'Timor Oriental 🇹🇱',
        'zu': 'i-Timor-Leste 🇹🇱', 'xh': 'i-Timor-Leste 🇹🇱', 'af': 'Oos-Timor 🇹🇱', 'sn': 'Timor-Leste 🇹🇱',
        'sw': 'Timor ya Mashariki 🇹🇱', 'zh': '东帝汶 🇹🇱'
    },
    'country_equatorial_guinea': {
        'en': 'Equatorial Guinea 🇬🇶', 'pt': 'Guiné Equatorial 🇬🇶', 'fr': 'Guinée équatoriale 🇬🇶', 'es': 'Guinea Ecuatorial 🇬🇶',
        'zu': 'i-Equatorial Guinea 🇬🇶', 'xh': 'i-Equatorial Guinea 🇬🇶', 'af': 'Ekwatoriaal-Guinee 🇬🇶', 'sn': 'Equatorial Guinea 🇬🇶',
        'sw': 'Ginekweta 🇬🇶', 'zh': '赤道几内亚 🇬🇶'
    },
    'country_united_states': {
        'en': 'United States 🇺🇸', 'pt': 'Estados Unidos 🇺🇸', 'fr': 'États-Unis 🇺🇸', 'es': 'Estados Unidos 🇺🇸',
        'zu': 'i-United States 🇺🇸', 'xh': 'i-United States 🇺🇸', 'af': 'Verenigde State 🇺🇸', 'sn': 'United States 🇺🇸',
        'sw': 'Marekani 🇺🇸', 'zh': '美国 🇺🇸'
    },
    'country_united_kingdom': {
        'en': 'United Kingdom 🇬🇧', 'pt': 'Reino Unido 🇬🇧', 'fr': 'Royaume-Uni 🇬🇧', 'es': 'Reino Unido 🇬🇧',
        'zu': 'i-United Kingdom 🇬🇧', 'xh': 'i-United Kingdom 🇬🇧', 'af': 'Verenigde Koninkryk 🇬🇧', 'sn': 'United Kingdom 🇬🇧',
        'sw': 'Uingereza 🇬🇧', 'zh': '英国 🇬🇧'
    },
    'country_canada': {
        'en': 'Canada 🇨🇦', 'pt': 'Canadá 🇨🇦', 'fr': 'Canada 🇨🇦', 'es': 'Canadá 🇨🇦',
        'zu': 'i-Canada 🇨🇦', 'xh': 'i-Canada 🇨🇦', 'af': 'Kanada 🇨🇦', 'sn': 'Canada 🇨🇦',
        'sw': 'Kanada 🇨🇦', 'zh': '加拿大 🇨🇦'
    },
    'country_france': {
        'en': 'France 🇫🇷', 'pt': 'França 🇫🇷', 'fr': 'France 🇫🇷', 'es': 'Francia 🇫🇷',
        'zu': 'i-France 🇫🇷', 'xh': 'i-France 🇫🇷', 'af': 'Frankryk 🇫🇷', 'sn': 'France 🇫🇷',
        'sw': 'Ufaransa 🇫🇷', 'zh': '法国 🇫🇷'
    },
    'country_germany': {
        'en': 'Germany 🇩🇪', 'pt': 'Alemanha 🇩🇪', 'fr': 'Allemagne 🇩🇪', 'es': 'Alemania 🇩🇪',
        'zu': 'i-Germany 🇩🇪', 'xh': 'i-Germany 🇩🇪', 'af': 'Duitsland 🇩🇪', 'sn': 'Germany 🇩🇪',
        'sw': 'Ujerumani 🇩🇪', 'zh': '德国 🇩🇪'
    },
    'country_spain': {
        'en': 'Spain 🇪🇸', 'pt': 'Espanha 🇪🇸', 'fr': 'Espagne 🇪🇸', 'es': 'España 🇪🇸',
        'zu': 'i-Spain 🇪🇸', 'xh': 'i-Spain 🇪🇸', 'af': 'Spanje 🇪🇸', 'sn': 'Spain 🇪🇸',
        'sw': 'Uhispania 🇪🇸', 'zh': '西班牙 🇪🇸'
    },
    'country_italy': {
        'en': 'Italy 🇮🇹', 'pt': 'Itália 🇮🇹', 'fr': 'Italie 🇮🇹', 'es': 'Italia 🇮🇹',
        'zu': 'i-Italy 🇮🇹', 'xh': 'i-Italy 🇮🇹', 'af': 'Italië 🇮🇹', 'sn': 'Italy 🇮🇹',
        'sw': 'Italia 🇮🇹', 'zh': '意大利 🇮🇹'
    },
    'country_netherlands': {
        'en': 'Netherlands 🇳🇱', 'pt': 'Países Baixos 🇳🇱', 'fr': 'Pays-Bas 🇳🇱', 'es': 'Países Bajos 🇳🇱',
        'zu': 'i-Netherlands 🇳🇱', 'xh': 'i-Netherlands 🇳🇱', 'af': 'Nederland 🇳🇱', 'sn': 'Netherlands 🇳🇱',
        'sw': 'Uholanzi 🇳🇱', 'zh': '荷兰 🇳🇱'
    },
    'country_switzerland': {
        'en': 'Switzerland 🇨🇭', 'pt': 'Suíça 🇨🇭', 'fr': 'Suisse 🇨🇭', 'es': 'Suiza 🇨🇭',
        'zu': 'i-Switzerland 🇨🇭', 'xh': 'i-Switzerland 🇨🇭', 'af': 'Switserland 🇨🇭', 'sn': 'Switzerland 🇨🇭',
        'sw': 'Uswisi 🇨🇭', 'zh': '瑞士 🇨🇭'
    },
    'country_china': {
        'en': 'China 🇨🇳', 'pt': 'China 🇨🇳', 'fr': 'Chine 🇨🇳', 'es': 'China 🇨🇳',
        'zu': 'i-China 🇨🇳', 'xh': 'i-China 🇨🇳', 'af': 'China 🇨🇳', 'sn': 'China 🇨🇳',
        'sw': 'China 🇨🇳', 'zh': '中国 🇨🇳'
    },
    'country_japan': {
        'en': 'Japan 🇯🇵', 'pt': 'Japão 🇯🇵', 'fr': 'Japon 🇯🇵', 'es': 'Japón 🇯🇵',
        'zu': 'i-Japan 🇯🇵', 'xh': 'i-Japan 🇯🇵', 'af': 'Japan 🇯🇵', 'sn': 'Japan 🇯🇵',
        'sw': 'Japani 🇯🇵', 'zh': '日本 🇯🇵'
    },
    'country_india': {
        'en': 'India 🇮🇳', 'pt': 'Índia 🇮🇳', 'fr': 'Inde 🇮🇳', 'es': 'India 🇮🇳',
        'zu': 'i-India 🇮🇳', 'xh': 'i-India 🇮🇳', 'af': 'Indië 🇮🇳', 'sn': 'India 🇮🇳',
        'sw': 'Uhindi 🇮🇳', 'zh': '印度 🇮🇳'
    },
    'country_australia': {
        'en': 'Australia 🇦🇺', 'pt': 'Austrália 🇦🇺', 'fr': 'Australie 🇦🇺', 'es': 'Australia 🇦🇺',
        'zu': 'i-Australia 🇦🇺', 'xh': 'i-Australia 🇦🇺', 'af': 'Australië 🇦🇺', 'sn': 'Australia 🇦🇺',
        'sw': 'Australia 🇦🇺', 'zh': '澳大利亚 🇦🇺'
    },
    'country_new_zealand': {
        'en': 'New Zealand 🇳🇿', 'pt': 'Nova Zelândia 🇳🇿', 'fr': 'Nouvelle-Zélande 🇳🇿', 'es': 'Nueva Zelanda 🇳🇿',
        'zu': 'i-New Zealand 🇳🇿', 'xh': 'i-New Zealand 🇳🇿', 'af': 'Nieu-Seeland 🇳🇿', 'sn': 'New Zealand 🇳🇿',
        'sw': 'Nyuzilandi 🇳🇿', 'zh': '新西兰 🇳🇿'
    },
    'country_uae': {
        'en': 'United Arab Emirates 🇦🇪', 'pt': 'Emirados Árabes Unidos 🇦🇪', 'fr': 'Émirats arabes unis 🇦🇪', 'es': 'Emiratos Árabes Unidos 🇦🇪',
        'zu': 'i-UAE 🇦🇪', 'xh': 'i-UAE 🇦🇪', 'af': 'Verenigde Arabiese Emirate 🇦🇪', 'sn': 'UAE 🇦🇪',
        'sw': 'Falme za Kiarabu 🇦🇪', 'zh': '阿联酋 🇦🇪'
    },
    'country_worldwide': {
        'en': 'Worldwide / Global 🌍', 'pt': 'Mundial / Global 🌍', 'fr': 'Monde entier / Global 🌍', 'es': 'Mundial / Global 🌍',
        'zu': 'Umhlaba Wonke 🌍', 'xh': 'Ihlabathi Lonke 🌍', 'af': 'Wêreldwyd / Globaal 🌍', 'sn': 'Pasi Rose 🌍',
        'sw': 'Ulimwengu Mzima 🌍', 'zh': '全球 / 全世界 🌍'
    },

    # 2. Auth & Region UI Keys
    'choose_language': {
        'en': 'Choose Language 🌍', 'pt': 'Escolhe o Idioma 🌍', 'fr': 'Choisir la langue 🌍', 'es': 'Elige el idioma 🌍',
        'zu': 'Khetha Ulimi 🌍', 'xh': 'Khetha Ulwimi 🌍', 'af': 'Kies Taal 🌍', 'sn': 'Sarudza Mutauro 🌍',
        'sw': 'Chagua Lugha 🌍', 'zh': '选择语言 🌍'
    },
    'choose_language_sub': {
        'en': 'Select your preferred language for the whole app.', 'pt': 'Seleciona o teu idioma preferido para toda a aplicação.',
        'fr': 'Sélectionnez votre langue préférée pour l’ensemble de l’application.', 'es': 'Selecciona tu idioma preferido para toda la aplicación.',
        'zu': 'Khetha ulimi oluthandayo lwe-app yonke.', 'xh': 'Khetha ulwimi oluthandayo kwi-app iphela.',
        'af': 'Kies jou voorkeurtaal vir die hele toepassing.', 'sn': 'Sarudza mutauro waunofarira weapp yese.',
        'sw': 'Chagua lugha unayopendelea kwa programu nzima.', 'zh': '选择您在整个应用中使用的首选语言。'
    },
    'lang_sub_en': {
        'en': 'International standard', 'pt': 'Padrão internacional', 'fr': 'Standard international', 'es': 'Estándar internacional',
        'zu': 'Izinga lamazwe ngamazwe', 'xh': 'Umgangatho wamazwe ngamazwe', 'af': 'Internasionale standaard', 'sn': 'Mwero wepasi rose',
        'sw': 'Kiwango cha kimataifa', 'zh': '国际通用标准'
    },
    'lang_sub_pt': {
        'en': 'Portugal, Mozambique, Angola, Brazil', 'pt': 'Portugal, Moçambique, Angola, Brasil', 'fr': 'Portugal, Mozambique, Angola, Brésil', 'es': 'Portugal, Mozambique, Angola, Brasil',
        'zu': 'i-Portugal, i-Mozambiki, i-Angola, i-Brazil', 'xh': 'iPortugal, iMozambiki, iAngola, iBrazil', 'af': 'Portugal, Mosambiek, Angola, Brasilië', 'sn': 'Portugal, Mozambique, Angola, Brazil',
        'sw': 'Ureno, Msumbiji, Angola, Brazili', 'zh': '葡萄牙、莫桑比克、安哥拉、巴西'
    },
    'lang_sub_zu': {
        'en': 'South Africa', 'pt': 'África do Sul', 'fr': 'Afrique du Sud', 'es': 'Sudáfrica',
        'zu': 'iNingizimu Afrika', 'xh': 'uMzantsi Afrika', 'af': 'Suid-Afrika', 'sn': 'South Africa',
        'sw': 'Afrika Kusini', 'zh': '南非'
    },
    'lang_sub_xh': {
        'en': 'South Africa', 'pt': 'África do Sul', 'fr': 'Afrique du Sud', 'es': 'Sudáfrica',
        'zu': 'iNingizimu Afrika', 'xh': 'uMzantsi Afrika', 'af': 'Suid-Afrika', 'sn': 'South Africa',
        'sw': 'Afrika Kusini', 'zh': '南非'
    },
    'lang_sub_af': {
        'en': 'South Africa & Namibia', 'pt': 'África do Sul e Namíbia', 'fr': 'Afrique du Sud et Namibie', 'es': 'Sudáfrica y Namibia',
        'zu': 'iNingizimu Afrika ne-Namibia', 'xh': 'uMzantsi Afrika ne-Namibia', 'af': 'Suid-Afrika en Namibië', 'sn': 'South Africa & Namibia',
        'sw': 'Afrika Kusini na Namibia', 'zh': '南非与纳米比亚'
    },
    'lang_sub_sn': {
        'en': 'Zimbabwe', 'pt': 'Zimbábue', 'fr': 'Zimbabwe', 'es': 'Zimbabue',
        'zu': 'i-Zimbabwe', 'xh': 'i-Zimbabwe', 'af': 'Zimbabwe', 'sn': 'Zimbabwe',
        'sw': 'Zimbabwe', 'zh': '津巴布韦'
    },
    'lang_sub_sw': {
        'en': 'East & Southern Africa', 'pt': 'África Oriental e Austral', 'fr': 'Afrique de l’Est et australe', 'es': 'África Oriental y Austral',
        'zu': 'Impumalanga neNingizimu ye-Afrika', 'xh': 'Impuma noMzantsi Afrika', 'af': 'Oos- en Suider-Afrika', 'sn': 'Mabvazuva & Maodzanyemba eAfrica',
        'sw': 'Afrika Mashariki na Kusini', 'zh': '东非与南部非洲'
    },
    'lang_sub_fr': {
        'en': 'France & Francophone Africa', 'pt': 'França e África Francófona', 'fr': 'France et Afrique francophone', 'es': 'Francia y África francófona',
        'zu': 'i-France ne-Afrika ekhuluma isiFulentshi', 'xh': 'iFransi ne-Afrika ethetha isiFrentshi', 'af': 'Frankryk en Franstalige Afrika', 'sn': 'France & Francophone Africa',
        'sw': 'Ufaransa na Afrika ya Kifaransa', 'zh': '法国与法语区非洲'
    },
    'lang_sub_es': {
        'en': 'Spain & Latin America', 'pt': 'Espanha e América Latina', 'fr': 'Espagne et Amérique latine', 'es': 'España y América Latina',
        'zu': 'i-Spain ne-Latin America', 'xh': 'iSpain neLatin America', 'af': 'Spanje en Latyns-Amerika', 'sn': 'Spain & Latin America',
        'sw': 'Uhispania na Amerika ya Kusini', 'zh': '西班牙与拉丁美洲'
    },
    'lang_sub_zh': {
        'en': 'Asia & Global', 'pt': 'Ásia e Global', 'fr': 'Asie et Global', 'es': 'Asia y Global',
        'zu': 'i-Asia Nomhlaba Wonke', 'xh': 'i-Asia NeHlabathi Lonke', 'af': 'Asië en Globaal', 'sn': 'Asia & Global',
        'sw': 'Asia na Kimataifa', 'zh': '亚洲与全球'
    },
    'popular_regions': {
        'en': 'Popular Regions', 'pt': 'Regiões Populares', 'fr': 'Régions populaires', 'es': 'Regiones populares',
        'zu': 'Izifunda Ezithandwayo', 'xh': 'Imimandla Ethandwayo', 'af': 'Gewilde Streke', 'sn': 'Matunhu Anozivikanwa',
        'sw': 'Maeneo Maarufu', 'zh': '热门地区'
    },
    'sign_in_title': {
        'en': 'Account & Security 🔐', 'pt': 'Conta & Segurança 🔐', 'fr': 'Compte & Sécurité 🔐', 'es': 'Cuenta y Seguridad 🔐',
        'zu': 'I-akhawunti Nokuphepha 🔐', 'xh': 'I-akhawunti Nokhuseleko 🔐', 'af': 'Rekening & Sekuriteit 🔐', 'sn': 'Akaunti & Chengetedzo 🔐',
        'sw': 'Akaunti na Usalama 🔐', 'zh': '账户与安全 🔐'
    },
    'sign_in_subtitle': {
        'en': 'Sign in to access your authentic matches and conversations.', 'pt': 'Inicia sessão para acederes aos teus matches e conversas autênticas.',
        'fr': 'Connectez-vous pour retrouver vos matchs et discussions authentiques.', 'es': 'Inicia sesión para acceder a tus matches y conversaciones auténticas.',
        'zu': 'Ngena ngemvume ukuze ufinyelele ukufana kwakho nezingxoxo zangempela.', 'xh': 'Ngena ukuze ufikelele kutshatiso lwakho nakwiincoko zokwenyani.',
        'af': 'Meld aan om toegang te kry tot jou outentieke pasmaats en gesprekke.', 'sn': 'Pinda kuti uwane vanhu vako venhaurirano dzechokwadi.',
        'sw': 'Ingia ili kufikia mechi zako na mazungumzo ya kweli.', 'zh': '登录以访问你的心动配对与真实对话。'
    },
    'auth_phone_tab': {
        'en': 'Mobile Phone 📱', 'pt': 'Telemóvel 📱', 'fr': 'Téléphone 📱', 'es': 'Móvil / Celular 📱',
        'zu': 'Ucingo 📱', 'xh': 'Umnxeba 📱', 'af': 'Selfoon 📱', 'sn': 'Nharembozha 📱',
        'sw': 'Simu ya Mkononi 📱', 'zh': '手机号登录 📱'
    },
    'auth_email_tab': {
        'en': 'Email & Password ✉️', 'pt': 'E-mail & Senha ✉️', 'fr': 'E-mail & Mot de passe ✉️', 'es': 'Correo y Contraseña ✉️',
        'zu': 'I-imeyili Nephasiwedi ✉️', 'xh': 'I-imeyile Negama Lokugqitha ✉️', 'af': 'E-pos & Wagwoord ✉️', 'sn': 'Email nePasiwedhi ✉️',
        'sw': 'Barua pepe & Nenosiri ✉️', 'zh': '邮箱密码登录 ✉️'
    },
    'or_continue_with': {
        'en': 'or continue with', 'pt': 'ou continuar com', 'fr': 'ou continuer avec', 'es': 'o continuar con',
        'zu': 'noma qhubeka nge', 'xh': 'okanye qhubeka nge', 'af': 'of gaan voort met', 'sn': 'kana ramba uine',
        'sw': 'au endelea na', 'zh': '或通过以下方式继续'
    },
    'continue_with_google': {
        'en': 'Continue with Google', 'pt': 'Continuar com o Google', 'fr': 'Continuer avec Google', 'es': 'Continuar con Google',
        'zu': 'Qhubeka nge-Google', 'xh': 'Qhubeka ngeGoogle', 'af': 'Gaan voort met Google', 'sn': 'Ramba uine Google',
        'sw': 'Endelea na Google', 'zh': '使用 Google 账号继续'
    },
    'dont_have_account': {
        'en': "Don't have an account?", 'pt': 'Não tens uma conta?', 'fr': "Vous n'avez pas de compte ?", 'es': '¿No tienes cuenta?',
        'zu': 'Awunayo i-akhawunti?', 'xh': 'Awunayo iakhawunti?', 'af': 'Het jy nie ń rekening nie?', 'sn': 'Hauna akaunti?',
        'sw': 'Huna akaunti?', 'zh': '还没有账号？'
    },
    'sign_up_free': {
        'en': 'Sign up for free', 'pt': 'Criar conta grátis', 'fr': 'Inscrivez-vous gratuitement', 'es': 'Regístrate gratis',
        'zu': 'Bhalisa mahhala', 'xh': 'Bhalisa simahla', 'af': 'Sluit gratis aan', 'sn': 'Nyoresa mahara',
        'sw': 'Jisajili bure', 'zh': '免费注册'
    },
    'login': {
        'en': 'Log In', 'pt': 'Iniciar Sessão', 'fr': 'Connexion', 'es': 'Iniciar Sesión',
        'zu': 'Ngena ngemvume', 'xh': 'Ngena', 'af': 'Meld aan', 'sn': 'Pinda',
        'sw': 'Ingia', 'zh': '登录'
    },
    'logout_confirm': {
        'en': 'Are you sure you want to log out?', 'pt': 'Tens a certeza que desejas terminar sessão?', 'fr': 'Êtes-vous sûr de vouloir vous déconnecter ?', 'es': '¿Estás seguro de que deseas cerrar sesión?',
        'zu': 'Uqinisekile ukuthi ufuna ukuphuma?', 'xh': 'Uqinisekile ukuba ufuna ukuphuma?', 'af': 'Is jy seker jy wil afmeld?', 'sn': 'Une chokwadi chekuti unoda kubuda?',
        'sw': 'Una uhakika unataka kuondoka?', 'zh': '您确定要退出登录吗？'
    },
    'bio': {
        'en': 'Bio / About me', 'pt': 'Biografia / Sobre mim', 'fr': 'Bio / À propos de moi', 'es': 'Biografía / Sobre mí',
        'zu': 'I-Bio / Mayelana nami', 'xh': 'I-Bio / Malunga nam', 'af': 'Bio / Oor my', 'sn': 'Bio / Nezve ini',
        'sw': 'Wasifu / Kunihusu', 'zh': '个人简介 / 关于我'
    },
    'complete_profile': {
        'en': 'Complete Profile', 'pt': 'Completar Perfil', 'fr': 'Compléter le profil', 'es': 'Completar perfil',
        'zu': 'Qeda Iphrofayili', 'xh': 'Gqibezela Iprofayili', 'af': 'Voltooi Profiel', 'sn': 'Pedzisa Purofayiri',
        'sw': 'Kamilisha Wasifu', 'zh': '完善个人资料'
    },
    'enter_name_error': {
        'en': 'Please enter your name', 'pt': 'Por favor introduz o teu nome', 'fr': 'Veuillez saisir votre nom', 'es': 'Por favor introduce tu nombre',
        'zu': 'Sicela ufake igama lakho', 'xh': 'Nceda ufake igama lakho', 'af': 'Voer asseblief jou naam in', 'sn': 'Ndapota pinza zita rako',
        'sw': 'Tafadhali weka jina lako', 'zh': '请输入你的姓名'
    },
    'age_requirement_error': {
        'en': 'You must be at least 18 years old to join', 'pt': 'Tens de ter pelo menos 18 anos para entrar', 'fr': 'Vous devez avoir au moins 18 ans pour vous inscrire', 'es': 'Debes tener al menos 18 años para unirte',
        'zu': 'Kufanele ube neminyaka okungenani engu-18 ubudala', 'xh': 'Kufuneka ube neminyaka ubuncinane eyi-18', 'af': 'Jy moet minstens 18 jaar oud wees', 'sn': 'Unofanira kunge uine makore angangoita gumi nemasere',
        'sw': 'Lazima uwe na angalau miaka 18 kujiunga', 'zh': '您必须年满 18 岁方可加入'
    },
    'enter_valid_email': {
        'en': 'Please enter a valid email address', 'pt': 'Por favor introduz um e-mail válido', 'fr': 'Veuillez saisir une adresse e-mail valide', 'es': 'Por favor introduce un correo válido',
        'zu': 'Sicela ufake i-imeyili esemthethweni', 'xh': 'Nceda ufake i-imeyile esemthethweni', 'af': 'Voer asseblief ń geldige e-posadres in', 'sn': 'Ndapota pinza email inoshanda',
        'sw': 'Tafadhali weka barua pepe sahihi', 'zh': '请输入有效的电子邮箱地址'
    },
    'password_min_chars': {
        'en': 'Password must be at least 6 characters', 'pt': 'A palavra-passe deve ter pelo menos 6 caracteres', 'fr': 'Le mot de passe doit comporter au moins 6 caractères', 'es': 'La contraseña debe tener al menos 6 caracteres',
        'zu': 'Iphasiwedi kufanele ibe nezinhlamvu eungenani ezingu-6', 'xh': 'Igama lokugqitha kufuneka libe noonobumba ubuncinane abayi-6', 'af': 'Wagwoord moet minstens 6 karakters lank wees', 'sn': 'Pasiwedhi inofanira kunge iine mavara anosvika matanhatu',
        'sw': 'Nenosiri lazima liwe na angalau herufi 6', 'zh': '密码长度至少需为 6 个字符'
    },
    'email_verification_title': {
        'en': 'Verify Your Email ✉️', 'pt': 'Verifica o teu E-mail ✉️', 'fr': 'Vérifiez votre e-mail ✉️', 'es': 'Verifica tu Correo ✉️',
        'zu': 'Qinisekisa I-imeyili Yakho ✉️', 'xh': 'Qinisekisa I-imeyile Yakho ✉️', 'af': 'Verifieer Jou E-pos ✉️', 'sn': 'Ongorora Email Yako ✉️',
        'sw': 'Thibitisha Barua Pepe Yako ✉️', 'zh': '验证你的电子邮箱 ✉️'
    },
    'email_verification_instructions': {
        'en': 'We sent a confirmation link to your email. Please click the link to activate your profile.', 'pt': 'Enviámos um link de confirmação para o teu e-mail. Clica no link para ativares o teu perfil.',
        'fr': 'Nous avons envoyé un lien de confirmation à votre adresse e-mail. Cliquez sur le lien pour activer votre profil.', 'es': 'Enviamos un enlace de confirmación a tu correo. Haz clic para activar tu perfil.',
        'zu': 'Sithumele isixhumanisi sokuqinisekisa ku-imeyili yakho. Sicela uchofoze isixhumanisi ukuze usebenze iphrofayili yakho.', 'xh': 'Sithumele ikhonkco lokuqinisekisa kwi-imeyile yakho. Nceda ucofe ikhonkco ukuze usebenze iprofayili yakho.',
        'af': 'Ons het ń bevestigingskakel na jou e-pos gestuur. Klik op die skakel om jou profiel te aktiveer.', 'sn': 'Tatumira link yekusimbisa kune email yako. Ndapota tinya link yacho kuti ubate purofayiri yako.',
        'sw': 'Tumetuma kiungo cha uthibitisho kwa barua pepe yako. Tafadhali bofya kiungo ili kuwezesha wasifu wako.', 'zh': '我们已向你的邮箱发送了确认链接。请点击链接以激活你的个人主页。'
    },
    'i_have_confirmed': {
        'en': 'I have verified my email ✅', 'pt': 'Já verifiquei o meu e-mail ✅', 'fr': 'J’ai vérifié mon e-mail ✅', 'es': 'Ya he verificado mi correo ✅',
        'zu': 'Sengiyiqinisekisile i-imeyili yami ✅', 'xh': 'Sendiyiqinisekisile i-imeyile yam ✅', 'af': 'Ek het my e-pos geverifieer ✅', 'sn': 'Ndatoongorora email yangu ✅',
        'sw': 'Nimeshathibitisha barua pepe yangu ✅', 'zh': '我已完成邮箱验证 ✅'
    },
    'email_not_confirmed': {
        'en': 'Email not verified yet. Please check your inbox or spam folder.', 'pt': 'E-mail ainda não verificado. Verifica a tua caixa de entrada ou spam.',
        'fr': 'E-mail pas encore vérifié. Vérifiez votre boîte de réception ou spams.', 'es': 'Correo aún no verificado. Revisa tu bandeja de entrada o spam.',
        'zu': 'I-imeyili ayikaqinisekiswa okwamanje. Hlola ibhokisi lakho lokungenayo.', 'xh': 'I-imeyile ayikaqinisekiswa okwangoku. Jonga i-inbox yakho.',
        'af': 'E-pos is nog nie geverifieer nie. Gaan jou inkassie na.', 'sn': 'Email haisati yaongororwa. Tarisa inbox yako.',
        'sw': 'Barua pepe haijathibitishwa bado. Angalia kikasha chako.', 'zh': '邮箱尚未验证。请检查您的收件箱或垃圾邮件。'
    },
    'resend_email': {
        'en': 'Resend Email', 'pt': 'Reenviar E-mail', 'fr': 'Renvoyer l’e-mail', 'es': 'Reenviar Correo',
        'zu': 'Thumela kabusha i-imeyili', 'xh': 'Thumela kwakhona i-imeyile', 'af': 'Hervoor e-pos', 'sn': 'Tumira zvakare email',
        'sw': 'Tuma tena barua pepe', 'zh': '重新发送邮件'
    },
    'sms_code_sent_to': {
        'en': 'We sent a 6-digit SMS code to {phone}', 'pt': 'Enviámos um código SMS de 6 dígitos para {phone}',
        'fr': 'Nous avons envoyé un code SMS à 6 chiffres au {phone}', 'es': 'Enviamos un código SMS de 6 dígitos a {phone}',
        'zu': 'Sithumele ikhodi ye-SMS enamadijithi angu-6 ku-{phone}', 'xh': 'Sithumele ikhowudi ye-SMS enamadijithi ayi-6 ku-{phone}',
        'af': 'Ons het ń 6-syfer SMS-kode na {phone} gestuur', 'sn': 'Tatumira kodhi yeSMS ye manhamba matanhatu ku{phone}',
        'sw': 'Tumetuma msimbo wa SMS wa tarakimu 6 kwa {phone}', 'zh': '我们已向 {phone} 发送了 6 位数短信验证码'
    },
    'enter_sms_code': {
        'en': 'Enter 6-digit SMS code', 'pt': 'Digita o código SMS de 6 dígitos', 'fr': 'Entrez le code SMS à 6 chiffres', 'es': 'Introduce el código SMS de 6 dígitos',
        'zu': 'Faka ikhodi ye-SMS enamadijithi angu-6', 'xh': 'Faka ikhowudi ye-SMS enamadijithi ayi-6', 'af': 'Voer 6-syfer SMS-kode in', 'sn': 'Pinza kodhi yeSMS ye manhamba matanhatu',
        'sw': 'Weka msimbo wa SMS wa tarakimu 6', 'zh': '请输入 6 位短信验证码'
    },
    'invalid_code': {
        'en': 'Invalid verification code. Please try again.', 'pt': 'Código de verificação inválido. Tenta novamente.', 'fr': 'Code de vérification invalide. Veuillez réessayer.', 'es': 'Código de verificación no válido. Inténtalo de nuevo.',
        'zu': 'Ikhodi yokuqinisekisa engavumelekile. Sicela uzame futhi.', 'xh': 'Ikhowudi yokuqinisekisa engasebenziyo. Nceda uzame kwakhona.', 'af': 'Ongeldige verifikasiekode. Probeer asseblief weer.', 'sn': 'Kodhi yekusimbisa isiriyo. Ndapota edza zvakare.',
        'sw': 'Msimbo batili wa uthibitishaji. Tafadhali jaribu tena.', 'zh': '验证码无效，请重试。'
    },
    'resend_code': {
        'en': 'Resend Code', 'pt': 'Reenviar Código', 'fr': 'Renvoyer le code', 'es': 'Reenviar código',
        'zu': 'Thumela ikhodi kabusha', 'xh': 'Thumela ikhowudi kwakhona', 'af': 'Stuur kode weer', 'sn': 'Tumira zvakare kodhi',
        'sw': 'Tuma tena msimbo', 'zh': '重新获取验证码'
    },
    'code_resent': {
        'en': 'Verification code resent successfully! 📲', 'pt': 'Código de verificação reenviado com sucesso! 📲', 'fr': 'Code de vérification renvoyé avec succès ! 📲', 'es': '¡Código de verificación reenviado con éxito! 📲',
        'zu': 'Ikhodi yokuqinisekisa ithunyelwe kabusha ngempumelelo! 📲', 'xh': 'Ikhowudi yokuqinisekisa ithunyelwe kwakhona ngempumelelo! 📲', 'af': 'Verifikasiekode suksesvol weer gestuur! 📲', 'sn': 'Kodhi yekusimbisa yatumirwa zvakare zvinobudirira! 📲',
        'sw': 'Msimbo wa uthibitishaji umetumwa tena kwa mafanikio! 📲', 'zh': '验证码已成功重新发送！📲'
    },
    'change_number': {
        'en': 'Change Number', 'pt': 'Alterar Número', 'fr': 'Changer de numéro', 'es': 'Cambiar número',
        'zu': 'Shintsha Inombolo', 'xh': 'Tshintsha Inombolo', 'af': 'Verander Nommer', 'sn': 'Chinja Nhamba',
        'sw': 'Badilisha Nambari', 'zh': '更换手机号码'
    },
    'phone_verification_success': {
        'en': 'Phone verified successfully! 🎉', 'pt': 'Telemóvel verificado com sucesso! 🎉', 'fr': 'Téléphone vérifié avec succès ! 🎉', 'es': '¡Teléfono verificado con éxito! 🎉',
        'zu': 'Ucingo luqinisekiswe ngempumelelo! 🎉', 'xh': 'Umnxeba uqinisekiswe ngempumelelo! 🎉', 'af': 'Foon suksesvol geverifieer! 🎉', 'sn': 'Nharembozha yaongororwa zvinobudirira! 🎉',
        'sw': 'Simu imethibitishwa kwa mafanikio! 🎉', 'zh': '手机号验证成功！🎉'
    },
    'phone_auth_failed': {
        'en': 'Phone authentication failed. Please try again.', 'pt': 'Falha na autenticação do telemóvel. Tenta novamente.', 'fr': 'Échec de l’authentification par téléphone. Veuillez réessayer.', 'es': 'Error en la autenticación telefónica. Inténtalo de nuevo.',
        'zu': 'Ukuqinisekiswa kocingo kuhlulekile. Sicela uzame futhi.', 'xh': 'Ukuqinisekiswa komnxeba kusilele. Nceda uzame kwakhona.', 'af': 'Foonverifikasie het misluk. Probeer asseblief weer.', 'sn': 'Kusimbiswa kwenharembozha kwakundikana. Ndapota edza zvakare.',
        'sw': 'Uthibitishaji wa simu umeshindikana. Tafadhali jaribu tena.', 'zh': '手机号验证失败，请重试。'
    },
    'confirming_realtime': {
        'en': 'Confirming in real-time...', 'pt': 'A confirmar em tempo real...', 'fr': 'Confirmation en temps réel...', 'es': 'Confirmando en tiempo real...',
        'zu': 'Iqinisekisa ngesikhathi sangempela...', 'xh': 'Iqinisekisa ngexesha lokwenyani...', 'af': 'Bevestig tans intyds...', 'sn': 'Kusimbisa munguva chaiyo...',
        'sw': 'Inathibitisha kwa wakati halisi...', 'zh': '正在实时确认中...'
    },

    # 3. Welcome Screen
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

    # 4. Bios & Occupations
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
        'en': 'University Student 🎓', 'pt': 'Estudante universitário 🎓', 'fr': 'Étudiant universitaire 🎓', 'es': 'Estudiante universitario 🎓',
        'zu': 'Umfundi wasenyuvesi 🎓', 'xh': 'Umfundi weyunivesithi 🎓', 'af': 'Universiteitstudent 🎓', 'sn': 'Mudzidzi wekuYunivhesiti 🎓',
        'sw': 'Mwanafunzi wa Chuo Kikuu 🎓', 'zh': '大学在读生 🎓'
    },
    'bio_student_med': {
        'en': 'Medical Student 🩺', 'pt': 'Estudante de Medicina 🩺', 'fr': 'Étudiant en médecine 🩺', 'es': 'Estudiante de Medicina 🩺',
        'zu': 'Umfundi Wezokwelapha 🩺', 'xh': 'Umfundi Wezamayeza 🩺', 'af': 'Mediese Student 🩺', 'sn': 'Mudzidzi weChiremba 🩺',
        'sw': 'Mwanafunzi wa Udaktari 🩺', 'zh': '医科在读生 🩺'
    },
    'bio_student_law': {
        'en': 'Law Student ⚖️', 'pt': 'Estudante de Direito ⚖️', 'fr': 'Étudiant en droit ⚖️', 'es': 'Estudiante de Derecho ⚖️',
        'zu': 'Umfundi Wezomthetho ⚖️', 'xh': 'Umfundi Wezomthetho ⚖️', 'af': 'Regstudent ⚖️', 'sn': 'Mudzidzi weMutemo ⚖️',
        'sw': 'Mwanafunzi wa Sheria ⚖️', 'zh': '法学在读生 ⚖️'
    },
    'bio_student_eng': {
        'en': 'Engineering Student 💻', 'pt': 'Estudante de Engenharia 💻', 'fr': 'Étudiant en ingénierie 💻', 'es': 'Estudiante de Ingeniería 💻',
        'zu': 'Umfundi Wezobunjiniyela 💻', 'xh': 'Umfundi Wezobunjineli 💻', 'af': 'Ingenieurstudent 💻', 'sn': 'Mudzidzi weUinjiniya 💻',
        'sw': 'Mwanafunzi wa Uhandisi 💻', 'zh': '工科在读生 💻'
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
        'zh': '请至少上传一张个人照片 📸',
    },
    'relationship_serious': {
        'en': 'Serious Relationship 💍',
        'pt': 'Relacionamento Sério 💍',
        'fr': 'Relation Sérieuse 💍',
        'es': 'Relación Seria 💍',
        'zu': 'Ubudlelwano Obunzulu 💍',
        'xh': 'Ulwalamano Olunzulu 💍',
        'af': 'Ernstige Verhouding 💍',
        'sn': 'Hukama Hwakadzama 💍',
        'sw': 'Uhusiano Mzito 💍',
        'zh': '认真恋爱 💍',
    },
    'relationship_casual': {
        'en': 'Casual Dating ✨',
        'pt': 'Algo Casual ✨',
        'fr': 'Sorties Occasionnelles ✨',
        'es': 'Algo Casual ✨',
        'zu': 'Izinto Ezivamile ✨',
        'xh': 'Zokuzonwabisa ✨',
        'af': 'Korttermyn Afsprake ✨',
        'sn': 'Zvisina Kuzvipira ✨',
        'sw': 'Uhusiano wa Kawaida ✨',
        'zh': '随性约会 ✨',
    },
    'relationship_friendship': {
        'en': 'New Friends ☕',
        'pt': 'Fazer Novos Amigos ☕',
        'fr': 'Nouveaux Amis ☕',
        'es': 'Hacer Nuevos Amigos ☕',
        'zu': 'Ubungani Obusha ☕',
        'xh': 'Abahlobo Abatsha ☕',
        'af': 'Nuwe Vriende ☕',
        'sn': 'Kuwana Shamwari Idzva ☕',
        'sw': 'Marafiki Wapya ☕',
        'zh': '结识新朋友 ☕',
    },
    'relationship_open': {
        'en': 'Open to Explore 🌊',
        'pt': 'Descobrir com Calma 🌊',
        'fr': 'Découvrir avec Calme 🌊',
        'es': 'Descubrir con Calma 🌊',
        'zu': 'Vulelekile Ukubona 🌊',
        'xh': 'Vulelekile Ukuhlola 🌊',
        'af': 'Oop om te Verken 🌊',
        'sn': 'Kuzaruka Kuongorora 🌊',
        'sw': 'Wazi Kuchunguza 🌊',
        'zh': '顺其自然 🌊',
    },
    'relationship_connect': {
        'en': 'Chat & Connect 🗣️',
        'pt': 'Conversar & Conectar 🗣️',
        'fr': 'Discuter & Connecter 🗣️',
        'es': 'Conversar y Conectar 🗣️',
        'zu': 'Xoxa & Xhuma 🗣️',
        'xh': 'Ncokola & Qhagamshela 🗣️',
        'af': 'Gesels & Verbind 🗣️',
        'sn': 'Kutaura & Kubatana 🗣️',
        'sw': 'Zungumza & Ungana 🗣️',
        'zh': '畅聊与交流 🗣️',
    },
    'relationship_marriage': {
        'en': 'Marriage & Future 💒',
        'pt': 'Casamento & Futuro 💒',
        'fr': 'Mariage & Avenir 💒',
        'es': 'Matrimonio y Futuro 💒',
        'zu': 'Umshado & Ikusasa 💒',
        'xh': 'Umtshato & Ikamva 💒',
        'af': 'Huwelik & Toekoms 💒',
        'sn': 'Muchato & Ramangwana 💒',
        'sw': 'Ndoa & Mustakabali 💒',
        'zh': '步入婚姻 💒',
    },
    'relationship_travel': {
        'en': 'Travel Partner ✈️',
        'pt': 'Companhia de Viagens ✈️',
        'fr': 'Partenaire de Voyage ✈️',
        'es': 'Compañero de Viaje ✈️',
        'zu': 'Umngane Wohambo ✈️',
        'xh': 'Umhlobo Wohambo ✈️',
        'af': 'Reismaatjie ✈️',
        'sn': 'Mufambidzani weRwendo ✈️',
        'sw': 'Mwenzangu wa Safari ✈️',
        'zh': '旅行伴侣 ✈️',
    },
    'interest_semba': {
        'en': 'Semba 💃',
        'pt': 'Semba 💃',
        'fr': 'Semba 💃',
        'es': 'Semba 💃',
        'zu': 'Semba 💃',
        'xh': 'Semba 💃',
        'af': 'Semba 💃',
        'sn': 'Semba 💃',
        'sw': 'Semba 💃',
        'zh': '桑巴舞 💃',
    },
    'interest_kizomba': {
        'en': 'Kizomba 🕺',
        'pt': 'Kizomba 🕺',
        'fr': 'Kizomba 🕺',
        'es': 'Kizomba 🕺',
        'zu': 'Kizomba 🕺',
        'xh': 'Kizomba 🕺',
        'af': 'Kizomba 🕺',
        'sn': 'Kizomba 🕺',
        'sw': 'Kizomba 🕺',
        'zh': '基宗巴舞 🕺',
    },
    'interest_marrabenta': {
        'en': 'Marrabenta 🎶',
        'pt': 'Marrabenta 🎶',
        'fr': 'Marrabenta 🎶',
        'es': 'Marrabenta 🎶',
        'zu': 'Marrabenta 🎶',
        'xh': 'Marrabenta 🎶',
        'af': 'Marrabenta 🎶',
        'sn': 'Marrabenta 🎶',
        'sw': 'Marrabenta 🎶',
        'zh': '马拉本塔 🎶',
    },
    'interest_funk': {
        'en': 'Funk 🎶',
        'pt': 'Funk 🎶',
        'fr': 'Funk 🎶',
        'es': 'Funk 🎶',
        'zu': 'Funk 🎶',
        'xh': 'Funk 🎶',
        'af': 'Funk 🎶',
        'sn': 'Funk 🎶',
        'sw': 'Funk 🎶',
        'zh': '放克音乐 🎶',
    },
    'interest_fado': {
        'en': 'Fado 🎸',
        'pt': 'Fado 🎸',
        'fr': 'Fado 🎸',
        'es': 'Fado 🎸',
        'zu': 'Fado 🎸',
        'xh': 'Fado 🎸',
        'af': 'Fado 🎸',
        'sn': 'Fado 🎸',
        'sw': 'Fado 🎸',
        'zh': '法朵吉他 🎸',
    },
    'interest_churrasco': {
        'en': 'Barbecue & Braai 🍖',
        'pt': 'Churrasco & Braai 🍖',
        'fr': 'Barbecue & Grillades 🍖',
        'es': 'Barbacoa & Asado 🍖',
        'zu': 'Unyama & Braai 🍖',
        'xh': 'Unyama & Braai 🍖',
        'af': 'Braai & Vleis 🍖',
        'sn': 'Kugocha Nyama 🍖',
        'sw': 'Nyama Choma 🍖',
        'zh': '烧烤派对 🍖',
    },
    'interest_praia': {
        'en': 'Beach & Sunset 🌅',
        'pt': 'Praia & Pôr do Sol 🌅',
        'fr': 'Plage & Coucher de Soleil 🌅',
        'es': 'Playa y Puesta de Sol 🌅',
        'zu': 'Ugu & Ukushona Kwelanga 🌅',
        'xh': 'Unxweme & Ukutshona Kwelanga 🌅',
        'af': 'Strand & Sonsondergang 🌅',
        'sn': 'Pwani & Kuvira Kwezuva 🌅',
        'sw': 'Pwani & Machweo 🌅',
        'zh': '海滩与日落 🌅',
    },
    'interest_viagens': {
        'en': 'Travel & Adventures ✈️',
        'pt': 'Viagens & Aventuras ✈️',
        'fr': 'Voyages & Aventures ✈️',
        'es': 'Viajes y Aventuras ✈️',
        'zu': 'Uhambo & Izenzakalo ✈️',
        'xh': 'Uhambo & Izinto Ezintsha ✈️',
        'af': 'Reise & Avonture ✈️',
        'sn': 'Kufamba & Zviitiko ✈️',
        'sw': 'Usafiri & Matukio ✈️',
        'zh': '旅行与探索 ✈️',
    },
    'interest_cafe': {
        'en': 'Strong Coffee ☕',
        'pt': 'Café Forte ☕',
        'fr': 'Café Corsé ☕',
        'es': 'Café Fuerte ☕',
        'zu': 'Ikhofi Eliqinile ☕',
        'xh': 'Ikofu Eqinileyo ☕',
        'af': 'Sterk Koffie ☕',
        'sn': 'Kofi Yakasimba ☕',
        'sw': 'Kahawa Kali ☕',
        'zh': '浓香咖啡 ☕',
    },
    'interest_futebol': {
        'en': 'Football & Soccer ⚽',
        'pt': 'Futebol ⚽',
        'fr': 'Football ⚽',
        'es': 'Fútbol ⚽',
        'zu': 'Ibhola Lezinyawo ⚽',
        'xh': 'Ibhola Ekhatywayo ⚽',
        'af': 'Sokker ⚽',
        'sn': 'Bhora reTsoka ⚽',
        'sw': 'Kandanda / Soka ⚽',
        'zh': '足球 ⚽',
    },
    'interest_cinema': {
        'en': 'Movies & Popcorn 🍿',
        'pt': 'Cinema & Pipoca 🍿',
        'fr': 'Cinéma & Pop-corn 🍿',
        'es': 'Cine y Palomitas 🍿',
        'zu': 'Amabhayisikobho 🍿',
        'xh': 'Imiboniso Bhanyabhanya 🍿',
        'af': 'Flieks & Springmielies 🍿',
        'sn': 'Mafirimu & Pophoni 🍿',
        'sw': 'Sinema & Bisi 🍿',
        'zh': '电影与爆米花 🍿',
    },
    'interest_gaming': {
        'en': 'Gaming & Esports 🎮',
        'pt': 'Gaming & Jogos 🎮',
        'fr': 'Jeux Vidéo & E-sport 🎮',
        'es': 'Videojuegos 🎮',
        'zu': 'Imidlalo Yamavidiyo 🎮',
        'xh': 'Imidlalo Ye-elektroniki 🎮',
        'af': 'Videospeletjies 🎮',
        'sn': 'Mitambo yeVhidhiyo 🎮',
        'sw': 'Michezo ya Kidijitali 🎮',
        'zh': '电竞与游戏 🎮',
    },
    'interest_gastronomia': {
        'en': 'Local Gastronomy 🍲',
        'pt': 'Gastronomia Local 🍲',
        'fr': 'Gastronomie Locale 🍲',
        'es': 'Gastronomía Local 🍲',
        'zu': 'Ukudla Kwendawo 🍲',
        'xh': 'Ukutya Kwalapha 🍲',
        'af': 'Plaaslike Kos 🍲',
        'sn': 'Zvekudya zveMuno 🍲',
        'sw': 'Vyakula vya Asili 🍲',
        'zh': '地道美食 🍲',
    },
    'interest_tecnologia': {
        'en': 'Technology & AI 💻',
        'pt': 'Tecnologia & IA 💻',
        'fr': 'Technologie & IA 💻',
        'es': 'Tecnología e IA 💻',
        'zu': 'Ubuchwepheshe 💻',
        'xh': 'Ubuchwepheshe 💻',
        'af': 'Tegnologie & KI 💻',
        'sn': 'Tekinoroji 💻',
        'sw': 'Teknolojia & AI 💻',
        'zh': '科技与人工智能 💻',
    },
    'interest_musica': {
        'en': 'Music & Concerts 🎵',
        'pt': 'Música & Concertos 🎵',
        'fr': 'Musique & Concerts 🎵',
        'es': 'Música y Conciertos 🎵',
        'zu': 'Umculo 🎵',
        'xh': 'Umculo 🎵',
        'af': 'Musiek & Konserte 🎵',
        'sn': 'Mimhanzi 🎵',
        'sw': 'Muziki & Matamasha 🎵',
        'zh': '音乐与现场 🎵',
    },
    'interest_arte': {
        'en': 'Art & Culture 🎨',
        'pt': 'Arte & Cultura 🎨',
        'fr': 'Art & Culture 🎨',
        'es': 'Arte y Cultura 🎨',
        'zu': 'Ubuciko & Isiko 🎨',
        'xh': 'Ubugcisa & Inkcubeko 🎨',
        'af': 'Kuns & Kultuur 🎨',
        'sn': 'Unyanzvi & Tsika 🎨',
        'sw': 'Sanaa & Utamaduni 🎨',
        'zh': '艺术与文化 🎨',
    },
    'interest_livros': {
        'en': 'Books & Reading 📚',
        'pt': 'Livros & Leitura 📚',
        'fr': 'Livres & Lecture 📚',
        'es': 'Libros y Lectura 📚',
        'zu': 'Izincwadi & Ukufunda 📚',
        'xh': 'Iincwadi & Ukufunda 📚',
        'af': 'Boeke & Lees 📚',
        'sn': 'Mabhuku & Kuverenga 📚',
        'sw': 'Vitabu & Kusoma 📚',
        'zh': '书籍与阅读 📚',
    },
    'interest_fitness': {
        'en': 'Fitness & Gym 🏋️',
        'pt': 'Fitness & Ginásio 🏋️',
        'fr': 'Fitness & Salle de Sport 🏋️',
        'es': 'Fitness y Gimnasio 🏋️',
        'zu': 'Ukujima & Impilo 🏋️',
        'xh': 'Ukujima & Impilo 🏋️',
        'af': 'Fiksheid & Gimnasium 🏋️',
        'sn': 'Kusimbisa Muviri 🏋️',
        'sw': 'Mazoezi ya Viungo 🏋️',
        'zh': '健身与运动 🏋️',
    },
    'interest_natureza': {
        'en': 'Nature & Outdoors 🌲',
        'pt': 'Natureza & Ar Livre 🌲',
        'fr': 'Nature & Plein Air 🌲',
        'es': 'Naturaleza y Aire Libre 🌲',
        'zu': 'Imvelo 🌲',
        'xh': 'Indalo 🌲',
        'af': 'Natuur & Buitelewe 🌲',
        'sn': 'Zvisikwa 🌲',
        'sw': 'Mazingira Asilia 🌲',
        'zh': '户外与大自然 🌲',
    },
    'interest_danca': {
        'en': 'Dance & Rhythm 💃',
        'pt': 'Dança & Ritmo 💃',
        'fr': 'Danse & Rythme 💃',
        'es': 'Danza y Ritmo 💃',
        'zu': 'Ukudansa 💃',
        'xh': 'Ukudanisa 💃',
        'af': 'Dans & Ritme 💃',
        'sn': 'Kutamba 💃',
        'sw': 'Dansi & Midundo 💃',
        'zh': '舞蹈与律动 💃',
    },
    'interest_fotografia': {
        'en': 'Photography 📸',
        'pt': 'Fotografia 📸',
        'fr': 'Photographie 📸',
        'es': 'Fotografía 📸',
        'zu': 'Ukuthatha Izithombe 📸',
        'xh': 'Ukufota 📸',
        'af': 'Fotografie 📸',
        'sn': 'Kutora Mifananidzo 📸',
        'sw': 'Upigaji Picha 📸',
        'zh': '摄影艺术 📸',
    },
    'interest_animais': {
        'en': 'Pets & Animals 🐾',
        'pt': 'Animais de Estimação 🐾',
        'fr': 'Animaux de Compagnie 🐾',
        'es': 'Mascotas y Animales 🐾',
        'zu': 'Izilwane Ezifuywayo 🐾',
        'xh': 'Izilwanyana zaseKhaya 🐾',
        'af': 'Troeteldiere 🐾',
        'sn': 'Zvipfuyo 🐾',
        'sw': 'Wanyama wa Kufugwa 🐾',
        'zh': '萌宠与动物 🐾',
    },
    'interest_festas': {
        'en': 'Parties & Nightlife 🪩',
        'pt': 'Festas & Vida Noturna 🪩',
        'fr': 'Soirées & Vie Nocturne 🪩',
        'es': 'Fiestas y Noche 🪩',
        'zu': 'Imicimbi 🪩',
        'xh': 'Imibhiyozo 🪩',
        'af': 'Partytjies & Naglewe 🪩',
        'sn': 'Mabiko 🪩',
        'sw': 'Sherehe & Maisha ya Usiku 🪩',
        'zh': '派对与夜生活 🪩',
    },
    'interest_desporto': {
        'en': 'Sports & Outdoor 🏆',
        'pt': 'Desporto 🏆',
        'fr': 'Sports & Plein Air 🏆',
        'es': 'Deportes 🏆',
        'zu': 'Ezemidlalo 🏆',
        'xh': 'Ezemidlalo 🏆',
        'af': 'Sport 🏆',
        'sn': 'Mitambo 🏆',
        'sw': 'Michezo 🏆',
        'zh': '各项体育运动 🏆',
    },
    'interest_moda': {
        'en': 'Fashion & Style 👗',
        'pt': 'Moda & Estilo 👗',
        'fr': 'Mode & Style 👗',
        'es': 'Moda y Estilo 👗',
        'zu': 'Imfashini 👗',
        'xh': 'Ifashoni 👗',
        'af': 'Mode & Styl 👗',
        'sn': 'Fashoni 👗',
        'sw': 'Mitindo ya Mavazi 👗',
        'zh': '时尚与穿搭 👗',
    },
    'dislike_unpunctuality': {
        'en': 'Lack of Punctuality ⏰',
        'pt': 'Falta de Pontualidade ⏰',
        'fr': 'Manque de Ponctualité ⏰',
        'es': 'Falta de Puntualidad ⏰',
        'zu': 'Ukungagcini Isikhathi ⏰',
        'xh': 'Ukungafiki Ngexesha ⏰',
        'af': 'Onbetydsheid ⏰',
        'sn': 'Kusakurumidza ⏰',
        'sw': 'Kuchelewa ⏰',
        'zh': '不守时间 ⏰',
    },
    'dislike_shallowness': {
        'en': 'Superficiality 🙄',
        'pt': 'Superficialidade 🙄',
        'fr': 'Superficialité 🙄',
        'es': 'Superficialidad 🙄',
        'zu': 'Ukuba Nobuso Kuphela 🙄',
        'xh': 'Ubukhohlisi 🙄',
        'af': 'Oppervlakkigheid 🙄',
        'sn': 'Kusazvibata 🙄',
        'sw': 'Kujidai 🙄',
        'zh': '肤浅虚荣 🙄',
    },
    'dislike_prejudice': {
        'en': 'Prejudice & Bigotry 🚫',
        'pt': 'Preconceito 🚫',
        'fr': 'Préjugés 🚫',
        'es': 'Prejuicio 🚫',
        'zu': 'Ubandlululo 🚫',
        'xh': 'Ucalucalulo 🚫',
        'af': 'Vooroordeel 🚫',
        'sn': 'Kusarura 🚫',
        'sw': 'Ubaguzi 🚫',
        'zh': '偏见与歧视 🚫',
    },
    'dislike_smoking': {
        'en': 'Vape / Smoking 🚬',
        'pt': 'Vape / Cigarro 🚬',
        'fr': 'Vape / Cigarette 🚬',
        'es': 'Vape / Tabaco 🚬',
        'zu': 'Ugwayi / I-Vape 🚬',
        'xh': 'I-Vape / Icuba 🚬',
        'af': 'Vaping / Rook 🚬',
        'sn': 'Fodya 🚬',
        'sw': 'Uvutaji Sigara 🚬',
        'zh': '抽烟 / 电子烟 🚬',
    },
    'dislike_no_humor': {
        'en': 'No Sense of Humor 😶',
        'pt': 'Falta de Sentido de Humor 😶',
        'fr': 'Pas de Sens de l’Humour 😶',
        'es': 'Sin Sentido del Humor 😶',
        'zu': 'Ukuntuleka Kwamahlaya 😶',
        'xh': 'Ukungabikho Kwamahlaya 😶',
        'af': 'Geen Gevoel vir Humor 😶',
        'sn': 'Kusava neMhuri yeKuseka 😶',
        'sw': 'Kukosa Ucheshi 😶',
        'zh': '缺乏幽默感 😶',
    },
    'dislike_one_word': {
        'en': 'One-Word Replies 📱',
        'pt': 'Mensagens de Uma Palavra 📱',
        'fr': 'Réponses d’un Seul Mot 📱',
        'es': 'Mensajes de Una Sola Palabra 📱',
        'zu': 'Izimpendulo Zegama Elilodwa 📱',
        'xh': 'Iimpendulo Zegama Elinye 📱',
        'af': 'Enkelwoord Antwoorde 📱',
        'sn': 'Mhinduro dzeIzwi Rimwe 📱',
        'sw': 'Majibu ya Neno Moja 📱',
        'zh': '单字敷衍回复 📱',
    },
    'dislike_no_empathy': {
        'en': 'Lack of Empathy 💔',
        'pt': 'Falta de Empatia 💔',
        'fr': 'Manque d’Empathie 💔',
        'es': 'Falta de Empatía 💔',
        'zu': 'Ukungabi Nozwelo 💔',
        'xh': 'Ukungabi Nalusini 💔',
        'af': 'Gebrek aan Empatie 💔',
        'sn': 'Kusava neNgoni 💔',
        'sw': 'Kukosa Huruma 💔',
        'zh': '缺乏同理心 💔',
    },
    'dislike_drama': {
        'en': 'Unnecessary Drama 🎭',
        'pt': 'Drama Desnecessário 🎭',
        'fr': 'Drame Inutile 🎭',
        'es': 'Drama Innecesario 🎭',
        'zu': 'Umsindo Ongenasidingo 🎭',
        'xh': 'Iingxaki Ezingeyomfuneko 🎭',
        'af': 'Onnodige Drama 🎭',
        'sn': 'Madzima Asina Basa 🎭',
        'sw': 'Vurugu Zisizo na Sababu 🎭',
        'zh': '无理取闹 🎭',
    },
    'notifications_title': {
        'en': 'Notification Center',
        'pt': 'Central de Notificações',
        'fr': 'Centre de Notifications',
        'es': 'Centro de Notificaciones',
        'zu': 'Isizinda Sezaziso',
        'xh': 'Iziko Lezaziso',
        'af': 'Kennisgewingsentrum',
        'sn': 'Nzvimbo yeZviziviso',
        'sw': 'Kituo cha Taarifa',
        'zh': '通知中心',
    },
    'super_admin': {
        'en': 'Super Admin ⚡',
        'pt': 'Super Admin ⚡',
        'fr': 'Super Admin ⚡',
        'es': 'Súper Admin ⚡',
        'zu': 'Umlawuli Omkhulu ⚡',
        'xh': 'Umlawuli Omkhulu ⚡',
        'af': 'Super Admin ⚡',
        'sn': 'Mubati Mukuru ⚡',
        'sw': 'Msimamizi Mkuu ⚡',
        'zh': '超级管理员 ⚡',
    },
    'verified_member': {
        'en': 'Verified Member ⭐',
        'pt': 'Membro Verificado ⭐',
        'fr': 'Membre Vérifié ⭐',
        'es': 'Miembro Verificado ⭐',
        'zu': 'Ilungu Eliqinisekisiwe ⭐',
        'xh': 'Ilungu Eliqinisekisiweyo ⭐',
        'af': 'Geverifieerde Lid ⭐',
        'sn': 'Nhengo Yakasimbiswa ⭐',
        'sw': 'Mwanachama Aliyethibitishwa ⭐',
        'zh': '认证会员 ⭐',
    },
    'pro_active': {
        'en': 'SparkMatch Pro Active 👑',
        'pt': 'SparkMatch Pro Ativo 👑',
        'fr': 'SparkMatch Pro Actif 👑',
        'es': 'SparkMatch Pro Activo 👑',
        'zu': 'SparkMatch Pro Iyasebenza 👑',
        'xh': 'SparkMatch Pro Iyasebenza 👑',
        'af': 'SparkMatch Pro Aktief 👑',
        'sn': 'SparkMatch Pro Inoshanda 👑',
        'sw': 'SparkMatch Pro Inatumika 👑',
        'zh': 'SparkMatch Pro 会员已生效 👑',
    },
    'pro_free': {
        'en': 'Free Member',
        'pt': 'Membro Gratuito',
        'fr': 'Membre Gratuit',
        'es': 'Miembro Gratuito',
        'zu': 'Ilungu Lamahhala',
        'xh': 'Ilungu Lasimahla',
        'af': 'Gratis Lid',
        'sn': 'Nhengo yeMahara',
        'sw': 'Mwanachama wa Bure',
        'zh': '免费会员',
    },
    'someone': {
        'en': 'Someone',
        'pt': 'Alguém',
        'fr': 'Quelqu\'un',
        'es': 'Alguien',
        'zu': 'Othile',
        'xh': 'Umntu',
        'af': 'Iemand',
        'sn': 'Mumwe Munhu',
        'sw': 'Mtu Fulani',
        'zh': '有人',
    },
    'time_now': {
        'en': 'Now',
        'pt': 'Agora',
        'fr': 'Maintenant',
        'es': 'Ahora',
        'zu': 'Manje',
        'xh': 'Ngoku',
        'af': 'Nou',
        'sn': 'Iye Zvino',
        'sw': 'Sasa Hivi',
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
        'pt': 'há {n}m',
        'fr': 'il y a {n}m',
        'es': 'hace {n}m',
        'zu': 'emizuzwini engu-{n}',
        'xh': 'imizuzu engu-{n} edlulileyo',
        'af': '{n}m gelede',
        'sn': '{n}m yapfuura',
        'sw': 'dakika {n} zilizopita',
        'zh': '{n} 分钟前',
    },
    'time_ago_h': {
        'en': '{n}h ago',
        'pt': 'há {n}h',
        'fr': 'il y a {n}h',
        'es': 'hace {n}h',
        'zu': 'amahora angu-{n}',
        'xh': 'iiyure ezingu-{n} ezidlulileyo',
        'af': '{n}u gelede',
        'sn': '{n}h yapfuura',
        'sw': 'saa {n} zilizopita',
        'zh': '{n} 小时前',
    },
    'time_ago_d': {
        'en': '{n}d ago',
        'pt': 'há {n}d',
        'fr': 'il y a {n}j',
        'es': 'hace {n}d',
        'zu': 'izinsuku ezingu-{n}',
        'xh': 'iintsuku ezingu-{n} ezidlulileyo',
        'af': '{n}d gelede',
        'sn': '{n}d yapfuura',
        'sw': 'siku {n} zilizopita',
        'zh': '{n} 天前',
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
        'zh': '寻找真诚心灵的共鸣与真实心动 ✨',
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
        'zh': '热爱旅行、品尝地道美食与深度畅聊 🌍☕',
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
        'zh': '音乐发烧友，追逐海滩日落与美好正能量 🎶🌅',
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
        'zh': '在这里结识志同道合的新朋友，一起探索广阔世界 🚀',
    },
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
        'en': 'No new notifications.\\nWhen someone likes you, sends a message, or sparks interest, it will appear here.',
        'pt': 'Não tens novas notificações.\\nQuando alguém gostar de ti, enviar uma mensagem ou demonstrar interesse, aparecerá aqui.',
        'fr': 'Aucune nouvelle notification.\\nQuand quelqu’un vous aime, vous envoie un message ou montre de l’intérêt, cela apparaîtra ici.',
        'es': 'No tienes notificaciones nuevas.\\nCuando a alguien le gustes, te envíe un mensaje o muestre interés, aparecerá aquí.',
        'zu': 'Azikho izaziso ezintsha.\\nLapho othile ekuthanda, ekuthumelela umyalezo noma ebonisa intshisekelo, kuzovela lapha.',
        'xh': 'Azikho izaziso ezintsha.\\nXa umntu ekuthanda, ekuthumelela umyalezo okanye ebonisa umdla, kuya kuvela apha.',
        'af': 'Geen nuwe kennisgewings nie.\\nWanneer iemand van jou hou, ń boodskap stuur of belangstelling toon, sal dit hier verskyn.',
        'sn': 'Hapana zviziviso zvitsva.\\nKana mumwe munhu akakuda, akakutumira meseji kana kuratidza kufarira, zvichabuda pano.',
        'sw': 'Hakuna arifa mpya.\\nMtu akikupenda, akikutumia ujumbe au akionyesha nia, itaonekana hapa.',
        'zh': '暂无新通知。\\n当有人喜欢你、发送消息或表达心意时，会显示在此处。',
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
    'city_johannesburg': {
        'en': 'Johannesburg',
        'pt': 'Joanesburgo',
        'fr': 'Johannesburg',
        'es': 'Johannesburgo',
        'zu': 'eGoli',
        'xh': 'eRhawutini',
        'af': 'Johannesburg',
        'sn': 'Johannesburg',
        'sw': 'Johannesburg',
        'zh': '约翰内斯堡',
    },
    'city_cape_town': {
        'en': 'Cape Town',
        'pt': 'Cidade do Cabo',
        'fr': 'Le Cap',
        'es': 'Ciudad del Cabo',
        'zu': 'iKapa',
        'xh': 'iKapa',
        'af': 'Kaapstad',
        'sn': 'Cape Town',
        'sw': 'Cape Town',
        'zh': '开普敦',
    },
    'city_durban': {
        'en': 'Durban',
        'pt': 'Durban',
        'fr': 'Durban',
        'es': 'Durban',
        'zu': 'eThekwini',
        'xh': 'eThekwini',
        'af': 'Durban',
        'sn': 'Durban',
        'sw': 'Durban',
        'zh': '德班',
    },
    'city_harare': {
        'en': 'Harare',
        'pt': 'Harare',
        'fr': 'Harare',
        'es': 'Harare',
        'zu': 'e-Harare',
        'xh': 'eHarare',
        'af': 'Harare',
        'sn': 'Harare',
        'sw': 'Harare',
        'zh': '哈拉雷',
    },
    'city_maputo': {
        'en': 'Maputo',
        'pt': 'Maputo',
        'fr': 'Maputo',
        'es': 'Maputo',
        'zu': 'e-Maputo',
        'xh': 'eMaputo',
        'af': 'Maputo',
        'sn': 'Maputo',
        'sw': 'Maputo',
        'zh': '马普托',
    },
    'city_matola': {
        'en': 'Matola',
        'pt': 'Matola',
        'fr': 'Matola',
        'es': 'Matola',
        'zu': 'e-Matola',
        'xh': 'eMatola',
        'af': 'Matola',
        'sn': 'Matola',
        'sw': 'Matola',
        'zh': '马托拉',
    },
    'city_beira': {
        'en': 'Beira',
        'pt': 'Beira',
        'fr': 'Beira',
        'es': 'Beira',
        'zu': 'e-Beira',
        'xh': 'eBeira',
        'af': 'Beira',
        'sn': 'Beira',
        'sw': 'Beira',
        'zh': '贝拉',
    },
    'city_nampula': {
        'en': 'Nampula',
        'pt': 'Nampula',
        'fr': 'Nampula',
        'es': 'Nampula',
        'zu': 'e-Nampula',
        'xh': 'eNampula',
        'af': 'Nampula',
        'sn': 'Nampula',
        'sw': 'Nampula',
        'zh': '楠普拉',
    },
    'city_luanda': {
        'en': 'Luanda',
        'pt': 'Luanda',
        'fr': 'Luanda',
        'es': 'Luanda',
        'zu': 'e-Luanda',
        'xh': 'eLuanda',
        'af': 'Luanda',
        'sn': 'Luanda',
        'sw': 'Luanda',
        'zh': '罗安达',
    },
    'city_benguela': {
        'en': 'Benguela',
        'pt': 'Benguela',
        'fr': 'Benguela',
        'es': 'Benguela',
        'zu': 'e-Benguela',
        'xh': 'eBenguela',
        'af': 'Benguela',
        'sn': 'Benguela',
        'sw': 'Benguela',
        'zh': '本格拉',
    },
    'city_huambo': {
        'en': 'Huambo',
        'pt': 'Huambo',
        'fr': 'Huambo',
        'es': 'Huambo',
        'zu': 'e-Huambo',
        'xh': 'eHuambo',
        'af': 'Huambo',
        'sn': 'Huambo',
        'sw': 'Huambo',
        'zh': '万博',
    },
    'city_lubango': {
        'en': 'Lubango',
        'pt': 'Lubango',
        'fr': 'Lubango',
        'es': 'Lubango',
        'zu': 'e-Lubango',
        'xh': 'eLubango',
        'af': 'Lubango',
        'sn': 'Lubango',
        'sw': 'Lubango',
        'zh': '卢班戈',
    },
    'city_lisbon': {
        'en': 'Lisbon',
        'pt': 'Lisboa',
        'fr': 'Lisbonne',
        'es': 'Lisboa',
        'zu': 'e-Lisbon',
        'xh': 'eLisbon',
        'af': 'Lissabon',
        'sn': 'Lisbon',
        'sw': 'Lisbon',
        'zh': '里斯本',
    },
    'city_porto': {
        'en': 'Porto',
        'pt': 'Porto',
        'fr': 'Porto',
        'es': 'Oporto',
        'zu': 'e-Porto',
        'xh': 'ePorto',
        'af': 'Porto',
        'sn': 'Porto',
        'sw': 'Porto',
        'zh': '波尔图',
    },
    'city_madrid': {
        'en': 'Madrid',
        'pt': 'Madrid',
        'fr': 'Madrid',
        'es': 'Madrid',
        'zu': 'e-Madrid',
        'xh': 'eMadrid',
        'af': 'Madrid',
        'sn': 'Madrid',
        'sw': 'Madrid',
        'zh': '马德里',
    },
    'city_paris': {
        'en': 'Paris',
        'pt': 'Paris',
        'fr': 'Paris',
        'es': 'París',
        'zu': 'e-Paris',
        'xh': 'eParis',
        'af': 'Parys',
        'sn': 'Paris',
        'sw': 'Paris',
        'zh': '巴黎',
    },
    'city_london': {
        'en': 'London',
        'pt': 'Londres',
        'fr': 'Londres',
        'es': 'Londres',
        'zu': 'e-London',
        'xh': 'eLondon',
        'af': 'Londen',
        'sn': 'London',
        'sw': 'London',
        'zh': '伦敦',
    },
    'city_new_york': {
        'en': 'New York',
        'pt': 'Nova Iorque',
        'fr': 'New York',
        'es': 'Nueva York',
        'zu': 'e-New York',
        'xh': 'eNew York',
        'af': 'New York',
        'sn': 'New York',
        'sw': 'New York',
        'zh': '纽约',
    },
    'city_sao_paulo': {
        'en': 'São Paulo',
        'pt': 'São Paulo',
        'fr': 'São Paulo',
        'es': 'São Paulo',
        'zu': 'e-São Paulo',
        'xh': 'eSão Paulo',
        'af': 'São Paulo',
        'sn': 'São Paulo',
        'sw': 'São Paulo',
        'zh': '圣保罗',
    },
    'city_rio': {
        'en': 'Rio de Janeiro',
        'pt': 'Rio de Janeiro',
        'fr': 'Rio de Janeiro',
        'es': 'Río de Janeiro',
        'zu': 'e-Rio',
        'xh': 'eRio',
        'af': 'Rio de Janeiro',
        'sn': 'Rio',
        'sw': 'Rio',
        'zh': '里约热内卢',
    },
    'city_brasilia': {
        'en': 'Brasília',
        'pt': 'Brasília',
        'fr': 'Brasília',
        'es': 'Brasilia',
        'zu': 'e-Brasília',
        'xh': 'eBrasília',
        'af': 'Brasília',
        'sn': 'Brasilia',
        'sw': 'Brasilia',
        'zh': '巴西利亚',
    },
    'city_salvador': {
        'en': 'Salvador',
        'pt': 'Salvador',
        'fr': 'Salvador',
        'es': 'Salvador',
        'zu': 'e-Salvador',
        'xh': 'eSalvador',
        'af': 'Salvador',
        'sn': 'Salvador',
        'sw': 'Salvador',
        'zh': '萨尔瓦多',
    },
    'city_praia': {
        'en': 'Praia',
        'pt': 'Praia',
        'fr': 'Praia',
        'es': 'Praia',
        'zu': 'e-Praia',
        'xh': 'ePraia',
        'af': 'Praia',
        'sn': 'Praia',
        'sw': 'Praia',
        'zh': '普拉亚',
    },
    'city_nairobi': {
        'en': 'Nairobi',
        'pt': 'Nairóbi',
        'fr': 'Nairobi',
        'es': 'Nairobi',
        'zu': 'e-Nairobi',
        'xh': 'eNairobi',
        'af': 'Nairobi',
        'sn': 'Nairobi',
        'sw': 'Nairobi',
        'zh': '内罗毕',
    },
    'city_dar_es_salaam': {
        'en': 'Dar es Salaam',
        'pt': 'Dar es Salaam',
        'fr': 'Dar es Salaam',
        'es': 'Dar es Salaam',
        'zu': 'e-Dar es Salaam',
        'xh': 'eDar es Salaam',
        'af': 'Dar es Salaam',
        'sn': 'Dar es Salaam',
        'sw': 'Dar es Salaam',
        'zh': '达累斯萨拉姆',
    },
    'city_beijing': {
        'en': 'Beijing',
        'pt': 'Pequim',
        'fr': 'Pékin',
        'es': 'Pekín',
        'zu': 'e-Beijing',
        'xh': 'eBeijing',
        'af': 'Beijing',
        'sn': 'Beijing',
        'sw': 'Beijing',
        'zh': '北京',
    },
    'city_shanghai': {
        'en': 'Shanghai',
        'pt': 'Xangai',
        'fr': 'Shanghai',
        'es': 'Shanghái',
        'zu': 'e-Shanghai',
        'xh': 'eShanghai',
        'af': 'Sjanghai',
        'sn': 'Shanghai',
        'sw': 'Shanghai',
        'zh': '上海',
    },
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
        'zh': '选择你的性别认同以及你期望结识的对象。',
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
        'zh': '添加你的个人照片与详细信息，让契合的心动对象轻松找到你。',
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
        'zh': '或输入自定义城市/街区（如：Sandton, Maputo Costa do Sol）...',
    },
    'age_label': {
        'en': 'Age (18+)',
        'pt': 'Idade (18+)',
        'fr': 'Âge (18+)',
        'es': 'Edad (18+)',
        'zu': 'Ubudala (18+)',
        'xh': 'Ubudala (18+)',
        'af': 'Ouderdom (18+)',
        'sn': 'Zera (18+)',
        'sw': 'Umri (18+)',
        'zh': '年龄 (18+)',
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
        'zh': '分享你的兴趣爱好、心仪旅行目的地与生活格调...',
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
        'zh': '此邮箱已注册。密码错误！',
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
        'zh': '请验证你的电子邮箱以继续完成个人主页设置。',
    },
    'spark_member': {
        'en': 'Spark Member',
        'pt': 'Membro Spark',
        'fr': 'Membre Spark',
        'es': 'Miembro Spark',
        'zu': 'Ilungu Le-Spark',
        'xh': 'Ilungu Le-Spark',
        'af': 'Spark-Lid',
        'sn': 'Nhengo yeSpark',
        'sw': 'Mwanachama wa Spark',
        'zh': '心动会员',
    },
}

# Merge domain_keys into data
for k, v_map in domain_keys.items():
    for lang in languages:
        data[lang][k] = v_map.get(lang, v_map['en'])

print("Parsed key counts per language:")
for lang in languages:
    print(f"  {lang}: {len(data[lang])} keys")

# Build Dart code
dart_code = """import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class AppLocaleNotifier extends StateNotifier<Locale> {
  AppLocaleNotifier() : super(const Locale('en'));

  void setLanguageCode(String languageCode) {
    state = Locale(languageCode);
  }

  void setLocale(String languageCode) {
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
        val = str(val).strip()
        while val.endswith("',") or val.endswith('",') or val.endswith("'") or val.endswith('"') or val.endswith(","):
            if val.endswith("',") or val.endswith('",'):
                val = val[:-2].strip()
            elif val.endswith("'") or val.endswith('"') or val.endswith(","):
                val = val[:-1].strip()
            else:
                break
        while val.startswith("'") or val.startswith('"'):
            val = val[1:].strip()
            
        val = val.replace('\\n', '\n').replace('\\t', '\t').replace('\\r', '')
        val = val.replace("\\'", "'").replace('\\"', '"')
        
        val = val.replace('\\', '\\\\')
        val = val.replace("'", "\\'")
        val = val.replace('\n', '\\n')
        val = val.replace('\r', '')
        val = val.replace('$', '\\$')
        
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

    // Direct key check
    if (clean.startsWith('relationship_')) {
      final val = get(clean);
      if (val != clean) return val;
    }

    if (clean.contains('sério') || clean.contains('serio') || clean.contains('serious') || clean.contains('sérieuse') || clean.contains('seria') || clean.contains('ubudlelwano') || clean.contains('ulwalamano') || clean.contains('ernstig') || clean.contains('hukama') || clean.contains('uhusiano') || clean.contains('认真恋爱')) {
      return get('relationship_serious');
    }
    if (clean.contains('casual') || clean.contains('algo casual') || clean.contains('izinto ezivamile') || clean.contains('zokuzonwabisa') || clean.contains('korttermyn') || clean.contains('zvisina kuzvipira') || clean.contains('ya kawaida') || clean.contains('随性约会')) {
      return get('relationship_casual');
    }
    if (clean.contains('amigo') || clean.contains('amizade') || clean.contains('friend') || clean.contains('amitié') || clean.contains('amistad') || clean.contains('ubungani') || clean.contains('ubuhlobo') || clean.contains('vriende') || clean.contains('vriendskap') || clean.contains('shamwari') || clean.contains('marafiki') || clean.contains('交友') || clean.contains('朋友')) {
      return get('relationship_friendship');
    }
    if (clean.contains('calma') || clean.contains('aberto') || clean.contains('easy') || clean.contains('open') || clean.contains('ouvert') || clean.contains('abierto') || clean.contains('vulekile') || clean.contains('vulelekile') || clean.contains('oop') || clean.contains('kuzaruka') || clean.contains('wazi') || clean.contains('保持开放') || clean.contains('探索')) {
      return get('relationship_open');
    }
    if (clean.contains('conectar') || clean.contains('conversar') || clean.contains('chat') || clean.contains('discuter') || clean.contains('xoxa') || clean.contains('ncokola') || clean.contains('gesels') || clean.contains('taura') || clean.contains('zungumza') || clean.contains('畅聊')) {
      return get('relationship_connect');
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

    // Direct key check
    if (clean.startsWith('interest_')) {
      final val = get(clean);
      if (val != clean) return val;
    }
    if (clean.startsWith('dislike_')) {
      final val = get(clean);
      if (val != clean) return val;
    }

    // Likes & Passions
    if (clean.contains('semba')) return get('interest_semba');
    if (clean.contains('kizomba')) return get('interest_kizomba');
    if (clean.contains('marrabenta')) return get('interest_marrabenta');
    if (clean.contains('funk')) return get('interest_funk');
    if (clean.contains('fado')) return get('interest_fado');
    if (clean.contains('churrasco') || clean.contains('braai') || clean.contains('bbq') || clean.contains('grill') || clean.contains('gochi')) return get('interest_churrasco');
    if (clean.contains('praia') || clean.contains('beach') || clean.contains('plage') || clean.contains('playa') || clean.contains('strande') || clean.contains('pwani') || clean.contains('pôr do sol') || clean.contains('sunset') || clean.contains('海滩')) return get('interest_praia');
    if (clean.contains('viagens') || clean.contains('travel') || clean.contains('voyages') || clean.contains('viajar') || clean.contains('reis') || clean.contains('safari') || clean.contains('kufamba') || clean.contains('kusafiri') || clean.contains('旅行')) return get('interest_viagens');
    if (clean.contains('café') || clean.contains('cafe') || clean.contains('coffee') || clean.contains('koffie') || clean.contains('kahawa') || clean.contains('咖啡')) return get('interest_cafe');
    if (clean.contains('futebol') || clean.contains('soccer') || clean.contains('football') || clean.contains('sokker') || clean.contains('bhora') || clean.contains('kandanda') || clean.contains('足球')) return get('interest_futebol');
    if (clean.contains('cinema') || clean.contains('pipoca') || clean.contains('movies') || clean.contains('films') || clean.contains('películas') || clean.contains('sinema') || clean.contains('popcorn') || clean.contains('电影')) return get('interest_cinema');
    if (clean.contains('gaming') || clean.contains('jogos') || clean.contains('jeux') || clean.contains('videojuegos') || clean.contains('speletjies') || clean.contains('vhidhiyo') || clean.contains('游戏') || clean.contains('电竞')) return get('interest_gaming');
    if (clean.contains('gastronomia') || clean.contains('food') || clean.contains('cuisine') || clean.contains('kos') || clean.contains('chakula') || clean.contains('mapishi') || clean.contains('美食')) return get('interest_gastronomia');
    if (clean.contains('tecnologia') || clean.contains('tech') || clean.contains('tegnologie') || clean.contains('teknolojia') || clean.contains('tekinoroji') || clean.contains('科技')) return get('interest_tecnologia');
    if (clean.contains('música') || clean.contains('musica') || clean.contains('music') || clean.contains('musiek') || clean.contains('muziki') || clean.contains('mimhanzi') || clean.contains('音乐')) return get('interest_musica');
    if (clean.contains('arte') || clean.contains('art') || clean.contains('kuns') || clean.contains('sanaa') || clean.contains('unyanzvi') || clean.contains('艺术')) return get('interest_arte');
    if (clean.contains('livros') || clean.contains('reading') || clean.contains('lecture') || clean.contains('libros') || clean.contains('boeke') || clean.contains('vitabu') || clean.contains('mabhuku') || clean.contains('阅读')) return get('interest_livros');
    if (clean.contains('fitness') || clean.contains('gym') || clean.contains('academia') || clean.contains('ginásio') || clean.contains('mazoezi') || clean.contains('kusimbisa') || clean.contains('健身')) return get('interest_fitness');
    if (clean.contains('natureza') || clean.contains('nature') || clean.contains('naturaleza') || clean.contains('natuur') || clean.contains('asili') || clean.contains('zvisikwa') || clean.contains('大自然')) return get('interest_natureza');
    if (clean.contains('dança') || clean.contains('danca') || clean.contains('dance') || clean.contains('baile') || clean.contains('dans') || clean.contains('dansi') || clean.contains('kutamba') || clean.contains('舞蹈')) return get('interest_danca');
    if (clean.contains('fotografia') || clean.contains('photography') || clean.contains('photographie') || clean.contains('fotografie') || clean.contains('picha') || clean.contains('mifananidzo') || clean.contains('摄影')) return get('interest_fotografia');
    if (clean.contains('animais') || clean.contains('pets') || clean.contains('animaux') || clean.contains('mascotas') || clean.contains('izilwane') || clean.contains('dier') || clean.contains('zvipfuyo') || clean.contains('wanyama') || clean.contains('宠物')) return get('interest_animais');
    if (clean.contains('festa') || clean.contains('party') || clean.contains('fête') || clean.contains('fiesta') || clean.contains('iparty') || clean.contains('partytjies') || clean.contains('mabiko') || clean.contains('sherehe') || clean.contains('派对')) return get('interest_festas');
    if (clean.contains('desporto') || clean.contains('sports') || clean.contains('sport') || clean.contains('deportes') || clean.contains('ezemidlalo') || clean.contains('mitambo') || clean.contains('michezo') || clean.contains('体育')) return get('interest_desporto');
    if (clean.contains('moda') || clean.contains('fashion') || clean.contains('mode') || clean.contains('imfashini') || clean.contains('fashoni') || clean.contains('mitindo') || clean.contains('时尚')) return get('interest_moda');

    // Dislikes & Dealbreakers fallback
    final dislikeMatch = localizeDislike(raw);
    if (dislikeMatch != raw) return dislikeMatch;

    return raw;
  }

  String localizeDislike(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();

    if (clean.startsWith('dislike_')) {
      final val = get(clean);
      if (val != clean) return val;
    }

    if (clean.contains('pontualidade') || clean.contains('tardiness') || clean.contains('retard') || clean.contains('impuntualidad') || clean.contains('laatkom') || clean.contains('kununoka') || clean.contains('kuchelewa') || clean.contains('不守时')) return get('dislike_unpunctuality');
    if (clean.contains('superficialidade') || clean.contains('shallowness') || clean.contains('superficial') || clean.contains('oppervlakkig') || clean.contains('kusadzika') || clean.contains('kutojali') || clean.contains('肤浅')) return get('dislike_shallowness');
    if (clean.contains('preconceito') || clean.contains('prejudice') || clean.contains('préjugé') || clean.contains('prejuicio') || clean.contains('ubandlululo') || clean.contains('ucalucalulo') || clean.contains('kusarura') || clean.contains('ubaguzi') || clean.contains('偏见')) return get('dislike_prejudice');
    if (clean.contains('vape') || clean.contains('cigarro') || clean.contains('smoking') || clean.contains('cigaret') || clean.contains('fumar') || clean.contains('fodya') || clean.contains('kuvuta') || clean.contains('抽烟')) return get('dislike_smoking');
    if (clean.contains('humor') || clean.contains('amahlaya') || clean.contains('amancoko') || clean.contains('kuseka') || clean.contains('ucheshi') || clean.contains('幽默')) return get('dislike_no_humor');
    if (clean.contains('uma palavra') || clean.contains('one-word') || clean.contains('un mot') || clean.contains('una palabra') || clean.contains('izwi rimwe') || clean.contains('neno moja') || clean.contains('一字')) return get('dislike_one_word');
    if (clean.contains('empatia') || clean.contains('empathy') || clean.contains('empathie') || clean.contains('empatía') || clean.contains('tsitsi') || clean.contains('huruma') || clean.contains('同理心')) return get('dislike_no_empathy');
    if (clean.contains('drama') || clean.contains('mhirizhonga') || clean.contains('migogoro')) return get('dislike_drama');

    return raw;
  }

  String localizeInterest(String? raw) {
    return localizeTag(raw);
  }

  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    // Maputo
    if (lower.contains('maputo')) return get('city_maputo');
    // Luanda
    if (lower.contains('luanda')) return get('city_luanda');
    // Lisbon / Lisboa
    if (lower.contains('lisboa') || lower.contains('lisbon')) return get('city_lisbon');
    // Porto
    if (lower.contains('porto')) return get('city_porto');
    // Praia (Cape Verde)
    if (lower.contains('praia') && (lower.contains('cabo') || lower.contains('verde') || lower.contains('cape'))) return get('city_praia');
    // São Paulo / Sao Paulo
    if (lower.contains('são paulo') || lower.contains('sao paulo')) return get('city_sao_paulo');
    // Rio de Janeiro
    if (lower.contains('rio de janeiro') || lower.contains('rio')) return get('city_rio');
    // Johannesburg / Joanesburgo
    if (lower.contains('johannesburg') || lower.contains('joanesburgo') || lower.contains('joburg')) return get('city_johannesburg');
    // Cape Town / Cidade do Cabo
    if (lower.contains('cape town') || lower.contains('cidade do cabo') || lower.contains('kaapstad')) return get('city_cape_town');
    // Durban
    if (lower.contains('durban')) return get('city_durban');
    // Harare
    if (lower.contains('harare')) return get('city_harare');
    // Nairobi
    if (lower.contains('nairobi')) return get('city_nairobi');
    // Dar es Salaam
    if (lower.contains('dar es salaam') || lower.contains('dar-es-salaam')) return get('city_dar_es_salaam');
    // Beijing / Pequim
    if (lower.contains('beijing') || lower.contains('pequim')) return get('city_beijing');
    // Shanghai / Xangai
    if (lower.contains('shanghai') || lower.contains('xangai')) return get('city_shanghai');
    // London / Londres
    if (lower.contains('london') || lower.contains('londres')) return get('city_london');
    // Paris
    if (lower.contains('paris')) return get('city_paris');
    // Madrid / Madri
    if (lower.contains('madrid') || lower.contains('madri')) return get('city_madrid');
    // New York / Nova Iorque / Nova York
    if (lower.contains('new york') || lower.contains('nova iorque') || lower.contains('nova york')) return get('city_new_york');
    // Benguela
    if (lower.contains('benguela')) return get('city_benguela');
    // Matola
    if (lower.contains('matola')) return get('city_matola');
    // Beira
    if (lower.contains('beira')) return get('city_beira');
    // Nampula
    if (lower.contains('nampula')) return get('city_nampula');
    // Huambo
    if (lower.contains('huambo')) return get('city_huambo');
    // Lubango
    if (lower.contains('lubango')) return get('city_lubango');
    // Brasilia / Brasília
    if (lower.contains('brasilia') || lower.contains('brasília')) return get('city_brasilia');
    // Salvador
    if (lower.contains('salvador')) return get('city_salvador');

    return clean;
  }

  String localizeCountry(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.trim();
    final lower = clean.toLowerCase();

    // Direct key check
    if (clean.startsWith('country_')) {
      final direct = get(clean);
      if (direct != clean) return direct;
    }

    if (lower.contains('áfrica do sul') || lower.contains('south africa') || lower.contains('afrique du sud') || lower.contains('suid-afrika') || lower.contains('iningizimu afrika') || lower.contains('umzantsi afrika') || lower.contains('南非')) {
      return get('country_south_africa');
    }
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
    if (lower.contains('zimbábue') || lower.contains('zimbabwe') || lower.contains('津巴布韦')) {
      return get('country_zimbabwe');
    }
    if (lower.contains('botsuana') || lower.contains('botswana') || lower.contains('博茨瓦纳')) {
      return get('country_botswana');
    }
    if (lower.contains('namíbia') || lower.contains('namibia') || lower.contains('纳米比亚')) {
      return get('country_namibia');
    }
    if (lower.contains('malawi') || lower.contains('马拉维')) {
      return get('country_malawi');
    }
    if (lower.contains('lesoto') || lower.contains('lesotho') || lower.contains('莱索托')) {
      return get('country_lesotho');
    }
    if (lower.contains('essuatíni') || lower.contains('eswatini') || lower.contains('swatini') || lower.contains('斯威士兰')) {
      return get('country_eswatini');
    }
    if (lower.contains('zâmbia') || lower.contains('zambia') || lower.contains('赞比亚')) {
      return get('country_zambia');
    }
    if (lower.contains('nigéria') || lower.contains('nigeria') || lower.contains('尼日利亚')) {
      return get('country_nigeria');
    }
    if (lower.contains('quénia') || lower.contains('kenya') || lower.contains('kenia') || lower.contains('肯尼亚')) {
      return get('country_kenya');
    }
    if (lower.contains('gana') || lower.contains('ghana') || lower.contains('加纳')) {
      return get('country_ghana');
    }
    if (lower.contains('madagáscar') || lower.contains('madagascar') || lower.contains('马达加斯加')) {
      return get('country_madagascar');
    }
    if (lower.contains('tanzânia') || lower.contains('tanzania') || lower.contains('坦桑尼亚')) {
      return get('country_tanzania');
    }
    if (lower.contains('uganda') || lower.contains('ouganda') || lower.contains('乌干达')) {
      return get('country_uganda');
    }
    if (lower.contains('ruanda') || lower.contains('rwanda') || lower.contains('卢旺达')) {
      return get('country_rwanda');
    }
    if (lower.contains('estados unidos') || lower.contains('united states') || lower.contains('états-unis') || lower.contains('usa') || lower.contains('eua') || lower.contains('美国')) {
      return get('country_united_states');
    }
    if (lower.contains('reino unido') || lower.contains('united kingdom') || lower.contains('royaume-uni') || lower.contains('uk') || lower.contains('英国')) {
      return get('country_united_kingdom');
    }
    if (lower.contains('canadá') || lower.contains('canada') || lower.contains('加拿大')) {
      return get('country_canada');
    }
    if (lower.contains('frança') || lower.contains('france') || lower.contains('francia') || lower.contains('法国')) {
      return get('country_france');
    }
    if (lower.contains('alemanha') || lower.contains('germany') || lower.contains('allemagne') || lower.contains('alemania') || lower.contains('duitsland') || lower.contains('德国')) {
      return get('country_germany');
    }
    if (lower.contains('espanha') || lower.contains('spain') || lower.contains('espagne') || lower.contains('españa') || lower.contains('spanje') || lower.contains('西班牙')) {
      return get('country_spain');
    }
    if (lower.contains('itália') || lower.contains('italy') || lower.contains('italie') || lower.contains('italia') || lower.contains('意大利')) {
      return get('country_italy');
    }
    if (lower.contains('países baixos') || lower.contains('netherlands') || lower.contains('pays-bas') || lower.contains('nederland') || lower.contains('荷兰')) {
      return get('country_netherlands');
    }
    if (lower.contains('suíça') || lower.contains('switzerland') || lower.contains('suisse') || lower.contains('suiza') || lower.contains('switserland') || lower.contains('瑞士')) {
      return get('country_switzerland');
    }
    if (lower.contains('china') || lower.contains('chine') || lower.contains('中国')) {
      return get('country_china');
    }
    if (lower.contains('japão') || lower.contains('japan') || lower.contains('japon') || lower.contains('日本')) {
      return get('country_japan');
    }
    if (lower.contains('índia') || lower.contains('india') || lower.contains('inde') || lower.contains('印度')) {
      return get('country_india');
    }
    if (lower.contains('austrália') || lower.contains('australia') || lower.contains('australie') || lower.contains('澳大利亚')) {
      return get('country_australia');
    }
    if (lower.contains('nova zelândia') || lower.contains('new zealand') || lower.contains('nouvelle-zélande') || lower.contains('nueva zelanda') || lower.contains('新西兰')) {
      return get('country_new_zealand');
    }
    if (lower.contains('emirados') || lower.contains('emirates') || lower.contains('émirats') || lower.contains('uae') || lower.contains('阿联酋')) {
      return get('country_uae');
    }
    if (lower.contains('mundial') || lower.contains('global') || lower.contains('worldwide') || lower.contains('monde') || lower.contains('全球')) {
      return get('country_worldwide');
    }

    final direct = get(clean);
    if (direct != clean) {
      return direct;
    }

    return clean;
  }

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
"""

with open('lib/core/localization/app_language_provider.dart', 'w', encoding='utf-8') as f:
    f.write(dart_code)

print("Successfully regenerated clean lib/core/localization/app_language_provider.dart with all countries and auth keys!")
