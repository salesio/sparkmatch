# -*- coding: utf-8 -*-
import os, sys, re

# Read notification keys from apply_notification_localization.py
notif_code = open('apply_notification_localization.py', 'r', encoding='utf-8').read()
# Execute notification_keys_data in a local namespace
local_ns = {}
exec(notif_code, {}, local_ns)
notification_keys_data = local_ns.get('notification_keys_data', {})

# Cities
city_keys = {
    'city_johannesburg': {'en': 'Johannesburg', 'pt': 'Joanesburgo', 'fr': 'Johannesburg', 'es': 'Johannesburgo', 'zu': 'eGoli', 'xh': 'eRhawutini', 'af': 'Johannesburg', 'sn': 'Johannesburg', 'sw': 'Johannesburg', 'zh': '约翰内斯堡'},
    'city_cape_town': {'en': 'Cape Town', 'pt': 'Cidade do Cabo', 'fr': 'Le Cap', 'es': 'Ciudad del Cabo', 'zu': 'iKapa', 'xh': 'iKapa', 'af': 'Kaapstad', 'sn': 'Cape Town', 'sw': 'Cape Town', 'zh': '开普敦'},
    'city_durban': {'en': 'Durban', 'pt': 'Durban', 'fr': 'Durban', 'es': 'Durban', 'zu': 'eThekwini', 'xh': 'eThekwini', 'af': 'Durban', 'sn': 'Durban', 'sw': 'Durban', 'zh': '德班'},
    'city_harare': {'en': 'Harare', 'pt': 'Harare', 'fr': 'Harare', 'es': 'Harare', 'zu': 'e-Harare', 'xh': 'eHarare', 'af': 'Harare', 'sn': 'Harare', 'sw': 'Harare', 'zh': '哈拉雷'},
    'city_maputo': {'en': 'Maputo', 'pt': 'Maputo', 'fr': 'Maputo', 'es': 'Maputo', 'zu': 'e-Maputo', 'xh': 'eMaputo', 'af': 'Maputo', 'sn': 'Maputo', 'sw': 'Maputo', 'zh': '马普托'},
    'city_matola': {'en': 'Matola', 'pt': 'Matola', 'fr': 'Matola', 'es': 'Matola', 'zu': 'e-Matola', 'xh': 'eMatola', 'af': 'Matola', 'sn': 'Matola', 'sw': 'Matola', 'zh': '马托拉'},
    'city_beira': {'en': 'Beira', 'pt': 'Beira', 'fr': 'Beira', 'es': 'Beira', 'zu': 'e-Beira', 'xh': 'eBeira', 'af': 'Beira', 'sn': 'Beira', 'sw': 'Beira', 'zh': '贝拉'},
    'city_nampula': {'en': 'Nampula', 'pt': 'Nampula', 'fr': 'Nampula', 'es': 'Nampula', 'zu': 'e-Nampula', 'xh': 'eNampula', 'af': 'Nampula', 'sn': 'Nampula', 'sw': 'Nampula', 'zh': '楠普拉'},
    'city_luanda': {'en': 'Luanda', 'pt': 'Luanda', 'fr': 'Luanda', 'es': 'Luanda', 'zu': 'e-Luanda', 'xh': 'eLuanda', 'af': 'Luanda', 'sn': 'Luanda', 'sw': 'Luanda', 'zh': '罗安达'},
    'city_benguela': {'en': 'Benguela', 'pt': 'Benguela', 'fr': 'Benguela', 'es': 'Benguela', 'zu': 'e-Benguela', 'xh': 'eBenguela', 'af': 'Benguela', 'sn': 'Benguela', 'sw': 'Benguela', 'zh': '本格拉'},
    'city_huambo': {'en': 'Huambo', 'pt': 'Huambo', 'fr': 'Huambo', 'es': 'Huambo', 'zu': 'e-Huambo', 'xh': 'eHuambo', 'af': 'Huambo', 'sn': 'Huambo', 'sw': 'Huambo', 'zh': '万博'},
    'city_lubango': {'en': 'Lubango', 'pt': 'Lubango', 'fr': 'Lubango', 'es': 'Lubango', 'zu': 'e-Lubango', 'xh': 'eLubango', 'af': 'Lubango', 'sn': 'Lubango', 'sw': 'Lubango', 'zh': '卢班戈'},
    'city_lisbon': {'en': 'Lisbon', 'pt': 'Lisboa', 'fr': 'Lisbonne', 'es': 'Lisboa', 'zu': 'e-Lisbon', 'xh': 'eLisbon', 'af': 'Lissabon', 'sn': 'Lisbon', 'sw': 'Lisbon', 'zh': '里斯本'},
    'city_porto': {'en': 'Porto', 'pt': 'Porto', 'fr': 'Porto', 'es': 'Oporto', 'zu': 'e-Porto', 'xh': 'ePorto', 'af': 'Porto', 'sn': 'Porto', 'sw': 'Porto', 'zh': '波尔图'},
    'city_madrid': {'en': 'Madrid', 'pt': 'Madrid', 'fr': 'Madrid', 'es': 'Madrid', 'zu': 'e-Madrid', 'xh': 'eMadrid', 'af': 'Madrid', 'sn': 'Madrid', 'sw': 'Madrid', 'zh': '马德里'},
    'city_paris': {'en': 'Paris', 'pt': 'Paris', 'fr': 'Paris', 'es': 'París', 'zu': 'e-Paris', 'xh': 'eParis', 'af': 'Parys', 'sn': 'Paris', 'sw': 'Paris', 'zh': '巴黎'},
    'city_london': {'en': 'London', 'pt': 'Londres', 'fr': 'Londres', 'es': 'Londres', 'zu': 'e-London', 'xh': 'eLondon', 'af': 'Londen', 'sn': 'London', 'sw': 'London', 'zh': '伦敦'},
    'city_new_york': {'en': 'New York', 'pt': 'Nova Iorque', 'fr': 'New York', 'es': 'Nueva York', 'zu': 'e-New York', 'xh': 'eNew York', 'af': 'New York', 'sn': 'New York', 'sw': 'New York', 'zh': '纽约'},
    'city_sao_paulo': {'en': 'São Paulo', 'pt': 'São Paulo', 'fr': 'São Paulo', 'es': 'São Paulo', 'zu': 'e-São Paulo', 'xh': 'eSão Paulo', 'af': 'São Paulo', 'sn': 'São Paulo', 'sw': 'São Paulo', 'zh': '圣保罗'},
    'city_rio': {'en': 'Rio de Janeiro', 'pt': 'Rio de Janeiro', 'fr': 'Rio de Janeiro', 'es': 'Río de Janeiro', 'zu': 'e-Rio', 'xh': 'eRio', 'af': 'Rio de Janeiro', 'sn': 'Rio', 'sw': 'Rio', 'zh': '里约热内卢'},
    'city_brasilia': {'en': 'Brasília', 'pt': 'Brasília', 'fr': 'Brasília', 'es': 'Brasilia', 'zu': 'e-Brasília', 'xh': 'eBrasília', 'af': 'Brasília', 'sn': 'Brasilia', 'sw': 'Brasilia', 'zh': '巴西利亚'},
    'city_salvador': {'en': 'Salvador', 'pt': 'Salvador', 'fr': 'Salvador', 'es': 'Salvador', 'zu': 'e-Salvador', 'xh': 'eSalvador', 'af': 'Salvador', 'sn': 'Salvador', 'sw': 'Salvador', 'zh': '萨尔瓦多'},
    'city_praia': {'en': 'Praia', 'pt': 'Praia', 'fr': 'Praia', 'es': 'Praia', 'zu': 'e-Praia', 'xh': 'ePraia', 'af': 'Praia', 'sn': 'Praia', 'sw': 'Praia', 'zh': '普拉亚'},
    'city_nairobi': {'en': 'Nairobi', 'pt': 'Nairóbi', 'fr': 'Nairobi', 'es': 'Nairobi', 'zu': 'e-Nairobi', 'xh': 'eNairobi', 'af': 'Nairobi', 'sn': 'Nairobi', 'sw': 'Nairobi', 'zh': '内罗毕'},
    'city_dar_es_salaam': {'en': 'Dar es Salaam', 'pt': 'Dar es Salaam', 'fr': 'Dar es Salaam', 'es': 'Dar es Salaam', 'zu': 'e-Dar es Salaam', 'xh': 'eDar es Salaam', 'af': 'Dar es Salaam', 'sn': 'Dar es Salaam', 'sw': 'Dar es Salaam', 'zh': '达累斯萨拉姆'},
    'city_beijing': {'en': 'Beijing', 'pt': 'Pequim', 'fr': 'Pékin', 'es': 'Pekín', 'zu': 'e-Beijing', 'xh': 'eBeijing', 'af': 'Beijing', 'sn': 'Beijing', 'sw': 'Beijing', 'zh': '北京'},
    'city_shanghai': {'en': 'Shanghai', 'pt': 'Xangai', 'fr': 'Shanghai', 'es': 'Shanghái', 'zu': 'e-Shanghai', 'xh': 'eShanghai', 'af': 'Sjanghai', 'sn': 'Shanghai', 'sw': 'Shanghai', 'zh': '上海'},
}

combined_all = {}
combined_all.update(notification_keys_data)
combined_all.update(city_keys)

with open('build_clean_provider.py', 'r', encoding='utf-8') as f:
    orig = f.read()

insert_block = ""
for k, v in combined_all.items():
    insert_block += f"    '{k}': {{\n"
    for l_code, text in v.items():
        esc = text.replace("'", "\\'").replace('\n', '\\n').replace('\r', '')
        insert_block += f"        '{l_code}': '{esc}',\n"
    insert_block += "    },\n"

# Insert right before '}\n\n# Merge domain_keys into data'
pos = orig.find("}\n\n# Merge domain_keys into data")
if pos != -1:
    new_code = orig[:pos] + insert_block + orig[pos:]
    with open('build_clean_provider.py', 'w', encoding='utf-8') as f:
        f.write(new_code)
    print("Successfully added remaining notification and city keys to build_clean_provider.py!")
else:
    print("Could not find insertion position!")
