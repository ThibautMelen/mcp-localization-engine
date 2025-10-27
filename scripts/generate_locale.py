"""Generate a new locale template."""

import json
import sys
from pathlib import Path

def generate_locale(locale: str):
    """
    Generate config and cultural templates for a new locale.
    
    Args:
        locale: Locale code in format xx-YY (e.g., pt-BR)
    """
    
    base_dir = Path(__file__).parent.parent
    
    # Config template
    config_template = {
        "locale_code": locale,
        "language": "TODO - Language name in English",
        "country": "TODO - Country name in English",
        "script": "TODO - Latin | CJK | Arabic | Cyrillic | etc.",
        "rtl": False,  # Set to True for Arabic, Hebrew
        "text_direction": "LTR",  # or RTL
        "timezone": "TODO - IANA timezone (e.g., Europe/Paris)",
        "currency": "TODO - ISO 4217 code (e.g., EUR)",
        "date_format": "DD/MM/YYYY",  # Adjust as needed
        "time_format": "24h",  # or 12h
        "character_encoding": "UTF-8",
        "decimal_separator": ",",  # or "."
        "thousands_separator": ".",  # or ","
        "linguistic_cluster": "TODO - romance | germanic | slavic | etc.",
        "language_family": "TODO - Indo-European | Sino-Tibetan | etc.",
        "keyboard_layout": "TODO - QWERTY | AZERTY | etc.",
        "voice_language": locale,
        "geo_location": {
            "region": "TODO - Europe | Asia | Americas | etc.",
            "sub_region": "TODO - Western Europe | East Asia | etc.",
            "iso_code": "TODO - 2-letter country code",
            "coordinates": {
                "latitude": 0.0,
                "longitude": 0.0
            }
        },
        "platform_availability": {
            "ios": True,
            "android": True,
            "web": True,
            "desktop": True
        },
        "technical_rules": {
            "slug_format": "latin_simple",  # or latin_extended | native_script_major
            "url_encoding": "utf-8",
            "max_url_length": 2048,
            "min_text_size": "12px",
            "line_height": 1.6
        }
    }
    
    # Cultural template
    cultural_template = {
        "locale_code": locale,
        "locale_name": "TODO - Language (Country)",
        "cultural_values": [
            "TODO - Value 1",
            "TODO - Value 2",
            "TODO - Value 3"
        ],
        "communication_style": {
            "directness": "TODO - Very direct | Direct | Medium | Indirect | Very indirect",
            "formality": "TODO - Very high | High | Medium | Low | Very low",
            "humor": "TODO - Describe humor style",
            "personal_space": "TODO - Close | Moderate | Formal distance"
        },
        "tone_preferences": {
            "business": "TODO - Describe business tone",
            "casual": "TODO - Describe casual tone",
            "marketing": "TODO - Describe marketing tone"
        },
        "cultural_references": {
            "work_culture": "TODO - Work culture notes",
            "holidays": "TODO - Important holidays",
            "etiquette": "TODO - Important etiquette rules"
        },
        "adaptation_rules": {
            "avoid": [
                "TODO - What to avoid"
            ],
            "emphasize": [
                "TODO - What to emphasize"
            ]
        },
        "example_phrases": {
            "greeting": "TODO - Greeting phrase",
            "call_to_action": "TODO - CTA phrase",
            "value_proposition": "TODO - Value prop phrase"
        },
        "color_meanings": {
            "red": "TODO - Red meaning",
            "blue": "TODO - Blue meaning",
            "white": "TODO - White meaning"
        }
    }
    
    # Write config
    config_path = base_dir / "data" / "locales" / "config" / f"{locale}.json"
    config_path.parent.mkdir(parents=True, exist_ok=True)
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config_template, f, indent=2, ensure_ascii=False)
    
    # Write cultural
    cultural_path = base_dir / "data" / "locales" / "cultural" / f"{locale}.json"
    cultural_path.parent.mkdir(parents=True, exist_ok=True)
    with open(cultural_path, 'w', encoding='utf-8') as f:
        json.dump(cultural_template, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Created templates for {locale}:")
    print(f"   📄 {config_path}")
    print(f"   📄 {cultural_path}")
    print()
    print("📝 Next steps:")
    print("   1. Fill in all TODO fields with real data")
    print("   2. Research cultural aspects thoroughly")
    print("   3. Validate: python tests/validate_data.py --locale", locale)
    print("   4. Test: python -c \"from src.loader import load_locale_config; print(load_locale_config('" + locale + "'))\"")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scripts/generate_locale.py <locale-code>")
        print("Example: python scripts/generate_locale.py pt-BR")
        print()
        print("Locale format: xx-YY (e.g., fr-FR, en-US, ja-JP)")
        print("  - xx: 2 lowercase letters (language)")
        print("  - YY: 2 uppercase letters (country)")
        sys.exit(1)
    
    locale = sys.argv[1]
    
    # Validate format
    if len(locale) != 5 or locale[2] != "-":
        print("❌ Invalid locale format!")
        print("Expected: xx-YY (e.g., pt-BR)")
        sys.exit(1)
    
    lang, country = locale.split("-")
    if not (lang.islower() and lang.isalpha() and len(lang) == 2):
        print("❌ Invalid language code! Must be 2 lowercase letters.")
        sys.exit(1)
    
    if not (country.isupper() and country.isalpha() and len(country) == 2):
        print("❌ Invalid country code! Must be 2 uppercase letters.")
        sys.exit(1)
    
    generate_locale(locale)
