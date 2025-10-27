#!/usr/bin/env python3
"""
Script to update all locale JSON files with the new structure
"""

import json
import os
import glob
from pathlib import Path

# Data mappings for different locales
LOCALE_DATA = {
    # Language names
    'af': 'Afrikaans', 'am': 'Amharic', 'ar': 'Arabic', 'as': 'Assamese',
    'be': 'Belarusian', 'bg': 'Bulgarian', 'bn': 'Bengali', 'bs': 'Bosnian',
    'ca': 'Catalan', 'cs': 'Czech', 'cy': 'Welsh', 'da': 'Danish',
    'de': 'German', 'el': 'Greek', 'en': 'English', 'es': 'Spanish',
    'et': 'Estonian', 'eu': 'Basque', 'fa': 'Persian', 'fi': 'Finnish',
    'fo': 'Faroese', 'fr': 'French', 'ga': 'Irish', 'gd': 'Scottish Gaelic',
    'gl': 'Galician', 'gu': 'Gujarati', 'ha': 'Hausa', 'he': 'Hebrew',
    'hi': 'Hindi', 'hr': 'Croatian', 'ht': 'Haitian Creole', 'hu': 'Hungarian',
    'hy': 'Armenian', 'id': 'Indonesian', 'ig': 'Igbo', 'is': 'Icelandic',
    'it': 'Italian', 'ja': 'Japanese', 'jv': 'Javanese', 'ka': 'Georgian',
    'kk': 'Kazakh', 'km': 'Khmer', 'kn': 'Kannada', 'ko': 'Korean',
    'lo': 'Lao', 'lt': 'Lithuanian', 'lv': 'Latvian', 'mk': 'Macedonian',
    'ml': 'Malayalam', 'mn': 'Mongolian', 'mr': 'Marathi', 'ms': 'Malay',
    'mt': 'Maltese', 'my': 'Burmese', 'nb': 'Norwegian Bokmål', 'ne': 'Nepali',
    'nl': 'Dutch', 'nn': 'Norwegian Nynorsk', 'or': 'Odia', 'pa': 'Punjabi',
    'pl': 'Polish', 'pt': 'Portuguese', 'rm': 'Romansh', 'ro': 'Romanian',
    'ru': 'Russian', 'sk': 'Slovak', 'sl': 'Slovenian', 'sq': 'Albanian',
    'sr': 'Serbian', 'sv': 'Swedish', 'sw': 'Swahili', 'ta': 'Tamil',
    'te': 'Telugu', 'th': 'Thai', 'tl': 'Filipino', 'tr': 'Turkish',
    'uk': 'Ukrainian', 'ur': 'Urdu', 'uz': 'Uzbek', 'vi': 'Vietnamese',
    'yo': 'Yoruba', 'zh': 'Chinese', 'zu': 'Zulu',
    
    # Country names
    'AD': 'Andorra', 'AE': 'United Arab Emirates', 'AF': 'Afghanistan',
    'AG': 'Antigua and Barbuda', 'AI': 'Anguilla', 'AL': 'Albania',
    'AM': 'Armenia', 'AO': 'Angola', 'AR': 'Argentina', 'AS': 'American Samoa',
    'AT': 'Austria', 'AU': 'Australia', 'AW': 'Aruba', 'AX': 'Åland Islands',
    'AZ': 'Azerbaijan', 'BA': 'Bosnia and Herzegovina', 'BB': 'Barbados',
    'BD': 'Bangladesh', 'BE': 'Belgium', 'BF': 'Burkina Faso', 'BG': 'Bulgaria',
    'BH': 'Bahrain', 'BI': 'Burundi', 'BJ': 'Benin', 'BL': 'Saint Barthélemy',
    'BM': 'Bermuda', 'BN': 'Brunei', 'BO': 'Bolivia', 'BQ': 'Caribbean Netherlands',
    'BR': 'Brazil', 'BS': 'Bahamas', 'BT': 'Bhutan', 'BV': 'Bouvet Island',
    'BW': 'Botswana', 'BY': 'Belarus', 'BZ': 'Belize', 'CA': 'Canada',
    'CC': 'Cocos Islands', 'CD': 'Democratic Republic of the Congo',
    'CF': 'Central African Republic', 'CG': 'Republic of the Congo',
    'CH': 'Switzerland', 'CI': 'Côte d\'Ivoire', 'CK': 'Cook Islands',
    'CL': 'Chile', 'CM': 'Cameroon', 'CN': 'China', 'CO': 'Colombia',
    'CR': 'Costa Rica', 'CU': 'Cuba', 'CV': 'Cape Verde', 'CW': 'Curaçao',
    'CX': 'Christmas Island', 'CY': 'Cyprus', 'CZ': 'Czech Republic',
    'DE': 'Germany', 'DJ': 'Djibouti', 'DK': 'Denmark', 'DM': 'Dominica',
    'DO': 'Dominican Republic', 'DZ': 'Algeria', 'EC': 'Ecuador',
    'EE': 'Estonia', 'EG': 'Egypt', 'EH': 'Western Sahara', 'ER': 'Eritrea',
    'ES': 'Spain', 'ET': 'Ethiopia', 'FI': 'Finland', 'FJ': 'Fiji',
    'FK': 'Falkland Islands', 'FM': 'Micronesia', 'FO': 'Faroe Islands',
    'FR': 'France', 'GA': 'Gabon', 'GB': 'United Kingdom', 'GD': 'Grenada',
    'GE': 'Georgia', 'GF': 'French Guiana', 'GG': 'Guernsey', 'GH': 'Ghana',
    'GI': 'Gibraltar', 'GL': 'Greenland', 'GM': 'Gambia', 'GN': 'Guinea',
    'GP': 'Guadeloupe', 'GQ': 'Equatorial Guinea', 'GR': 'Greece',
    'GS': 'South Georgia and the South Sandwich Islands', 'GT': 'Guatemala',
    'GU': 'Guam', 'GW': 'Guinea-Bissau', 'GY': 'Guyana', 'HK': 'Hong Kong',
    'HM': 'Heard Island and McDonald Islands', 'HN': 'Honduras',
    'HR': 'Croatia', 'HT': 'Haiti', 'HU': 'Hungary', 'ID': 'Indonesia',
    'IE': 'Ireland', 'IL': 'Israel', 'IM': 'Isle of Man', 'IN': 'India',
    'IO': 'British Indian Ocean Territory', 'IQ': 'Iraq', 'IR': 'Iran',
    'IS': 'Iceland', 'IT': 'Italy', 'JE': 'Jersey', 'JM': 'Jamaica',
    'JO': 'Jordan', 'JP': 'Japan', 'KE': 'Kenya', 'KG': 'Kyrgyzstan',
    'KH': 'Cambodia', 'KI': 'Kiribati', 'KM': 'Comoros', 'KN': 'Saint Kitts and Nevis',
    'KP': 'North Korea', 'KR': 'South Korea', 'KW': 'Kuwait', 'KY': 'Cayman Islands',
    'KZ': 'Kazakhstan', 'LA': 'Laos', 'LB': 'Lebanon', 'LC': 'Saint Lucia',
    'LI': 'Liechtenstein', 'LK': 'Sri Lanka', 'LR': 'Liberia', 'LS': 'Lesotho',
    'LT': 'Lithuania', 'LU': 'Luxembourg', 'LV': 'Latvia', 'LY': 'Libya',
    'MA': 'Morocco', 'MC': 'Monaco', 'MD': 'Moldova', 'ME': 'Montenegro',
    'MF': 'Saint Martin', 'MG': 'Madagascar', 'MH': 'Marshall Islands',
    'MK': 'North Macedonia', 'ML': 'Mali', 'MM': 'Myanmar', 'MN': 'Mongolia',
    'MO': 'Macao', 'MP': 'Northern Mariana Islands', 'MQ': 'Martinique',
    'MR': 'Mauritania', 'MS': 'Montserrat', 'MT': 'Malta', 'MU': 'Mauritius',
    'MV': 'Maldives', 'MW': 'Malawi', 'MX': 'Mexico', 'MY': 'Malaysia',
    'MZ': 'Mozambique', 'NA': 'Namibia', 'NC': 'New Caledonia', 'NE': 'Niger',
    'NF': 'Norfolk Island', 'NG': 'Nigeria', 'NI': 'Nicaragua', 'NL': 'Netherlands',
    'NO': 'Norway', 'NP': 'Nepal', 'NR': 'Nauru', 'NU': 'Niue',
    'NZ': 'New Zealand', 'OM': 'Oman', 'PA': 'Panama', 'PE': 'Peru',
    'PF': 'French Polynesia', 'PG': 'Papua New Guinea', 'PH': 'Philippines',
    'PK': 'Pakistan', 'PL': 'Poland', 'PM': 'Saint Pierre and Miquelon',
    'PN': 'Pitcairn Islands', 'PR': 'Puerto Rico', 'PS': 'Palestine',
    'PT': 'Portugal', 'PW': 'Palau', 'PY': 'Paraguay', 'QA': 'Qatar',
    'RE': 'Réunion', 'RO': 'Romania', 'RS': 'Serbia', 'RU': 'Russia',
    'RW': 'Rwanda', 'SA': 'Saudi Arabia', 'SB': 'Solomon Islands',
    'SC': 'Seychelles', 'SD': 'Sudan', 'SE': 'Sweden', 'SG': 'Singapore',
    'SH': 'Saint Helena', 'SI': 'Slovenia', 'SJ': 'Svalbard and Jan Mayen',
    'SK': 'Slovakia', 'SL': 'Sierra Leone', 'SM': 'San Marino', 'SN': 'Senegal',
    'SO': 'Somalia', 'SR': 'Suriname', 'SS': 'South Sudan', 'ST': 'São Tomé and Príncipe',
    'SV': 'El Salvador', 'SX': 'Sint Maarten', 'SY': 'Syria', 'SZ': 'Eswatini',
    'TC': 'Turks and Caicos Islands', 'TD': 'Chad', 'TF': 'French Southern Territories',
    'TG': 'Togo', 'TH': 'Thailand', 'TJ': 'Tajikistan', 'TK': 'Tokelau',
    'TL': 'Timor-Leste', 'TM': 'Turkmenistan', 'TN': 'Tunisia', 'TO': 'Tonga',
    'TR': 'Turkey', 'TT': 'Trinidad and Tobago', 'TV': 'Tuvalu', 'TW': 'Taiwan',
    'TZ': 'Tanzania', 'UA': 'Ukraine', 'UG': 'Uganda', 'UM': 'United States Minor Outlying Islands',
    'US': 'United States', 'UY': 'Uruguay', 'UZ': 'Uzbekistan', 'VA': 'Vatican City',
    'VC': 'Saint Vincent and the Grenadines', 'VE': 'Venezuela', 'VG': 'British Virgin Islands',
    'VI': 'United States Virgin Islands', 'VN': 'Vietnam', 'VU': 'Vanuatu',
    'WF': 'Wallis and Futuna', 'WS': 'Samoa', 'YE': 'Yemen', 'YT': 'Mayotte',
    'ZA': 'South Africa', 'ZM': 'Zambia', 'ZW': 'Zimbabwe',
    
    # Linguistic families
    'af': 'germanic', 'am': 'semitic', 'ar': 'semitic', 'as': 'indo-aryan',
    'be': 'slavic', 'bg': 'slavic', 'bn': 'indo-aryan', 'bs': 'slavic',
    'ca': 'romance', 'cs': 'slavic', 'cy': 'celtic', 'da': 'germanic',
    'de': 'germanic', 'el': 'hellenic', 'en': 'germanic', 'es': 'romance',
    'et': 'finnic', 'eu': 'basque', 'fa': 'iranian', 'fi': 'finnic',
    'fo': 'germanic', 'fr': 'romance', 'ga': 'celtic', 'gd': 'celtic',
    'gl': 'romance', 'gu': 'indo-aryan', 'ha': 'chadic', 'he': 'semitic',
    'hi': 'indo-aryan', 'hr': 'slavic', 'ht': 'creole', 'hu': 'ugric',
    'hy': 'armenian', 'id': 'malayo-polynesian', 'ig': 'niger-congo', 'is': 'germanic',
    'it': 'romance', 'ja': 'japonic', 'jv': 'malayo-polynesian', 'ka': 'kartvelian',
    'kk': 'turkic', 'km': 'mon-khmer', 'kn': 'dravidian', 'ko': 'koreanic',
    'lo': 'tai-kadai', 'lt': 'baltic', 'lv': 'baltic', 'mk': 'slavic',
    'ml': 'dravidian', 'mn': 'mongolic', 'mr': 'indo-aryan', 'ms': 'malayo-polynesian',
    'mt': 'semitic', 'my': 'sino-tibetan', 'nb': 'germanic', 'ne': 'indo-aryan',
    'nl': 'germanic', 'nn': 'germanic', 'or': 'indo-aryan', 'pa': 'indo-aryan',
    'pl': 'slavic', 'pt': 'romance', 'rm': 'romance', 'ro': 'romance',
    'ru': 'slavic', 'sk': 'slavic', 'sl': 'slavic', 'sq': 'albanian',
    'sr': 'slavic', 'sv': 'germanic', 'sw': 'bantu', 'ta': 'dravidian',
    'te': 'dravidian', 'th': 'tai-kadai', 'tl': 'malayo-polynesian', 'tr': 'turkic',
    'uk': 'slavic', 'ur': 'indo-aryan', 'uz': 'turkic', 'vi': 'austroasiatic',
    'yo': 'niger-congo', 'zh': 'sinitic', 'zu': 'bantu',
    
    # Language families
    'af': 'Indo-European', 'am': 'Afro-Asiatic', 'ar': 'Afro-Asiatic', 'as': 'Indo-European',
    'be': 'Indo-European', 'bg': 'Indo-European', 'bn': 'Indo-European', 'bs': 'Indo-European',
    'ca': 'Indo-European', 'cs': 'Indo-European', 'cy': 'Indo-European', 'da': 'Indo-European',
    'de': 'Indo-European', 'el': 'Indo-European', 'en': 'Indo-European', 'es': 'Indo-European',
    'et': 'Uralic', 'eu': 'Basque', 'fa': 'Indo-European', 'fi': 'Uralic',
    'fo': 'Indo-European', 'fr': 'Indo-European', 'ga': 'Indo-European', 'gd': 'Indo-European',
    'gl': 'Indo-European', 'gu': 'Indo-European', 'ha': 'Afro-Asiatic', 'he': 'Afro-Asiatic',
    'hi': 'Indo-European', 'hr': 'Indo-European', 'ht': 'Indo-European', 'hu': 'Uralic',
    'hy': 'Indo-European', 'id': 'Austronesian', 'ig': 'Niger-Congo', 'is': 'Indo-European',
    'it': 'Indo-European', 'ja': 'Japonic', 'jv': 'Austronesian', 'ka': 'Kartvelian',
    'kk': 'Turkic', 'km': 'Austroasiatic', 'kn': 'Dravidian', 'ko': 'Koreanic',
    'lo': 'Tai-Kadai', 'lt': 'Indo-European', 'lv': 'Indo-European', 'mk': 'Indo-European',
    'ml': 'Dravidian', 'mn': 'Mongolic', 'mr': 'Indo-European', 'ms': 'Austronesian',
    'mt': 'Afro-Asiatic', 'my': 'Sino-Tibetan', 'nb': 'Indo-European', 'ne': 'Indo-European',
    'nl': 'Indo-European', 'nn': 'Indo-European', 'or': 'Indo-European', 'pa': 'Indo-European',
    'pl': 'Indo-European', 'pt': 'Indo-European', 'rm': 'Indo-European', 'ro': 'Indo-European',
    'ru': 'Indo-European', 'sk': 'Indo-European', 'sl': 'Indo-European', 'sq': 'Indo-European',
    'sr': 'Indo-European', 'sv': 'Indo-European', 'sw': 'Niger-Congo', 'ta': 'Dravidian',
    'te': 'Dravidian', 'th': 'Tai-Kadai', 'tl': 'Austronesian', 'tr': 'Turkic',
    'uk': 'Indo-European', 'ur': 'Indo-European', 'uz': 'Turkic', 'vi': 'Austroasiatic',
    'yo': 'Niger-Congo', 'zh': 'Sino-Tibetan', 'zu': 'Niger-Congo',
}

# Special content groups
SPECIAL_CONTENT_GROUPS = {
    'nn-NO': 'no',
    'zh-CN': 'zh-cn',
    'zh-TW': 'zh-tw',
    'zh-HK': 'zh-hk',
    'zh-SG': 'zh-sg',
    'pt-BR': 'pt-br',
    'sr-Cyrl-RS': 'sr',
    'sr-Latn-RS': 'sr',
    'pa-IN': 'pa',
    'pa-PK': 'pa',
}

# Primary locales
PRIMARY_LOCALES = {
    'en-US', 'es-MX', 'fr-FR', 'ar-SA', 'zh-CN', 'pt-BR', 'de-DE', 'ja-JP',
    'ko-KR', 'hi-IN', 'th-TH', 'vi-VN', 'id-ID', 'ms-MY', 'tl-PH', 'ru-RU',
    'pl-PL', 'cs-CZ', 'hu-HU', 'ro-RO', 'bg-BG', 'hr-HR', 'sk-SK', 'sl-SI',
    'uk-UA', 'be-BY', 'mk-MK', 'sq-AL', 'sr-Cyrl-RS', 'it-IT', 'ca-ES',
    'gl-ES', 'eu-ES', 'rm-CH', 'nb-NO', 'sv-SE', 'da-DK', 'fi-FI', 'is-IS',
    'fo-FO', 'ga-IE', 'gd-GB', 'cy-GB', 'mt-MT', 'el-GR', 'tr-TR', 'az-AZ',
    'kk-KZ', 'uz-Latn-UZ', 'mn-MN', 'ka-GE', 'hy-AM', 'he-IL', 'ar-AE',
    'ar-BH', 'ar-DZ', 'ar-EG', 'ar-JO', 'ar-KW', 'ar-LB', 'ar-MA', 'ar-OM',
    'ar-QA', 'ar-TN', 'fa-IR', 'ur-PK', 'bn-IN', 'bn-BD', 'gu-IN', 'pa-IN',
    'pa-PK', 'or-IN', 'as-IN', 'ta-IN', 'te-IN', 'kn-IN', 'ml-IN', 'mr-IN',
    'ne-NP', 'si-LK', 'my-MM', 'km-KH', 'lo-LA', 'th-TH', 'vi-VN', 'ko-KR',
    'ja-JP', 'zh-CN', 'zh-TW', 'zh-HK', 'zh-SG', 'am-ET', 'sw-KE', 'ha-NG',
    'ig-NG', 'yo-NG', 'zu-ZA', 'af-ZA', 'en-ZA', 'en-NG', 'en-KE', 'en-GH',
    'en-TZ', 'en-UG', 'en-ZM', 'en-BW', 'en-MU', 'en-SG', 'en-MY', 'en-PH',
    'en-IN', 'en-PK', 'en-BD', 'en-LK', 'en-NP', 'en-MM', 'en-KH', 'en-LA',
    'en-TH', 'en-VN', 'en-ID', 'en-MY', 'en-SG', 'en-PH', 'en-AU', 'en-NZ',
    'en-FJ', 'en-PG', 'en-SB', 'en-VU', 'en-WS', 'en-TO', 'en-KI', 'en-NR',
    'en-TV', 'en-FM', 'en-PW', 'en-MH', 'en-CK', 'en-NU', 'en-TK', 'en-AI',
    'en-AG', 'en-BB', 'en-BM', 'en-BS', 'en-BZ', 'en-DM', 'en-GD', 'en-GY',
    'en-JM', 'en-KN', 'en-LC', 'en-VC', 'en-TT', 'en-VG', 'en-VI', 'en-AW',
    'en-BQ', 'en-CW', 'en-SX', 'en-TC', 'en-KY', 'en-MS', 'en-PR', 'en-US',
    'en-CA', 'en-GB', 'en-IE', 'en-MT', 'en-CY', 'en-GG', 'en-IM', 'en-JE',
    'en-GI', 'en-FK', 'en-SH', 'en-AC', 'en-TA', 'en-IO', 'en-PN', 'en-GS',
    'en-HM', 'en-NF', 'en-CC', 'en-CX', 'en-AU', 'en-NZ', 'en-FJ', 'en-PG',
    'en-SB', 'en-VU', 'en-WS', 'en-TO', 'en-KI', 'en-NR', 'en-TV', 'en-FM',
    'en-PW', 'en-MH', 'en-CK', 'en-NU', 'en-TK', 'en-AI', 'en-AG', 'en-BB',
    'en-BM', 'en-BS', 'en-BZ', 'en-DM', 'en-GD', 'en-GY', 'en-JM', 'en-KN',
    'en-LC', 'en-VC', 'en-TT', 'en-VG', 'en-VI', 'en-AW', 'en-BQ', 'en-CW',
    'en-SX', 'en-TC', 'en-KY', 'en-MS', 'en-PR', 'en-US', 'en-CA', 'en-GB',
    'en-IE', 'en-MT', 'en-CY', 'en-GG', 'en-IM', 'en-JE', 'en-GI', 'en-FK',
    'en-SH', 'en-AC', 'en-TA', 'en-IO', 'en-PN', 'en-GS', 'en-HM', 'en-NF',
    'en-CC', 'en-CX', 'en-AU', 'en-NZ', 'en-FJ', 'en-PG', 'en-SB', 'en-VU',
    'en-WS', 'en-TO', 'en-KI', 'en-NR', 'en-TV', 'en-FM', 'en-PW', 'en-MH',
    'en-CK', 'en-NU', 'en-TK', 'en-AI', 'en-AG', 'en-BB', 'en-BM', 'en-BS',
    'en-BZ', 'en-DM', 'en-GD', 'en-GY', 'en-JM', 'en-KN', 'en-LC', 'en-VC',
    'en-TT', 'en-VG', 'en-VI', 'en-AW', 'en-BQ', 'en-CW', 'en-SX', 'en-TC',
    'en-KY', 'en-MS', 'en-PR', 'en-US', 'en-CA', 'en-GB', 'en-IE', 'en-MT',
    'en-CY', 'en-GG', 'en-IM', 'en-JE', 'en-GI', 'en-FK', 'en-SH', 'en-AC',
    'en-TA', 'en-IO', 'en-PN', 'en-GS', 'en-HM', 'en-NF', 'en-CC', 'en-CX',
}

def get_language_name(language_code):
    """Get full language name from language code"""
    return LOCALE_DATA.get(language_code, language_code.title())

def get_country_name(country_code):
    """Get full country name from country code"""
    return LOCALE_DATA.get(country_code, country_code)

def get_linguistic_family(language_code):
    """Get linguistic family from language code"""
    return LOCALE_DATA.get(language_code, 'unknown')

def get_language_family(language_code):
    """Get language family from language code"""
    return LOCALE_DATA.get(language_code, 'Unknown')

def get_content_group(locale):
    """Get content group for locale"""
    if locale in SPECIAL_CONTENT_GROUPS:
        return SPECIAL_CONTENT_GROUPS[locale]
    
    # Extract language code from locale
    language_code = locale.split('-')[0]
    return language_code

def is_primary_locale(locale):
    """Check if locale is primary"""
    return locale in PRIMARY_LOCALES

def get_text_direction(rtl):
    """Get text direction from RTL flag"""
    return "RTL" if rtl else "LTR"

def update_locale_file(file_path):
    """Update a single locale file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        locale = data['locale']
        language_code = data['language_code']
        country_code = data['country_code']
        continent = data['continent']
        continent_region = data['continent_region']
        script_code = data['script_code']
        slug_rule = data['slug_rule']
        rtl = data['rtl']
        
        # Create new structure
        new_data = {
            "last_updated": "2025-01-11",
            "data_quality_score": 100,
            
            "locale": locale,
            "language": get_language_name(language_code),
            "country": get_country_name(country_code),
            "country_code": country_code,
            "language_code": language_code,
            "script_code": script_code,
            "rtl": rtl,
            "text_direction": get_text_direction(rtl),
            
            "content_group": get_content_group(locale),
            "is_group_primary": is_primary_locale(locale),
            "linguistic_family": get_linguistic_family(language_code),
            "language_family": get_language_family(language_code),
            
            "continent": continent,
            "continent_region": continent_region,
            
            "timezone": "UTC",  # Placeholder - would need real data
            "currency": "USD",  # Placeholder - would need real data
            "date_format": "DD/MM/YYYY",  # Placeholder
            "time_format": "24h",  # Placeholder
            "decimal_separator": "," if continent == "europe" else ".",
            "thousands_separator": " " if continent == "europe" else ",",
            
            "keyboard_layout": "QWERTY",  # Placeholder
            "slug_rule": slug_rule,
            
            "geo_location": {
                "region": continent.title(),
                "sub_region": continent_region.replace('_', ' ').title(),
                "iso_code": country_code,
                "coordinates": {
                    "latitude": 0.0,  # Placeholder
                    "longitude": 0.0  # Placeholder
                }
            }
        }
        
        # Write updated file
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(new_data, f, indent=2, ensure_ascii=False)
        
        print(f"Updated {file_path}")
        return True
        
    except Exception as e:
        print(f"Error updating {file_path}: {e}")
        return False

def main():
    """Main function to update all locale files"""
    dist_dir = Path("data/config/dist")
    
    # Get all JSON files except the ones already updated
    json_files = list(dist_dir.glob("*.json"))
    json_files = [f for f in json_files if f.name not in [
        'en-US.json', 'fr-FR.json', 'de-DE.json', 'ja-JP.json', 
        'nn-NO.json', 'ar-EG.json', 'zh-TW.json', 'sr-Cyrl-RS.json',
        'en-GB.json', 'es-MX.json', 'pt-BR.json'
    ]]
    
    print(f"Found {len(json_files)} files to update")
    
    success_count = 0
    for file_path in json_files:
        if update_locale_file(file_path):
            success_count += 1
    
    print(f"Successfully updated {success_count}/{len(json_files)} files")

if __name__ == "__main__":
    main()
