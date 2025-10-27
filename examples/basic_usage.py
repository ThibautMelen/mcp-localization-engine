"""Basic usage example for MCP-Localization-Engine."""

from src.loader import load_locale_config, load_cultural_data, load_rules, list_available_locales

def main():
    """Demonstrate basic usage."""
    print("╔══════════════════════════════════════════════════════════╗")
    print("║        MCP-LOCALIZATION-ENGINE BASIC USAGE              ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # List available locales
    print("📋 Available locales:")
    locales = list_available_locales()
    print(f"   Total: {len(locales)}")
    if locales:
        print(f"   Sample: {', '.join(locales[:5])}...")
    print()
    
    # Test with available locales
    test_locales = ["fr-FR", "en-US"]
    
    for test_locale in test_locales:
        try:
            # Load config
            print(f"📍 Loading config for {test_locale}...")
            config = load_locale_config(test_locale)
            print(f"   Language: {config['language']}")
            print(f"   Timezone: {config['timezone']}")
            print(f"   Currency: {config['currency']}")
            print(f"   Script: {config['script_code']}")
            print(f"   RTL: {config['rtl']}")
            print()
            
            # Load cultural
            print(f"🎭 Loading cultural data for {test_locale}...")
            cultural = load_cultural_data(test_locale)
            print(f"   Values: {', '.join(cultural['cultural_values'][:3])}...")
            print(f"   Business tone: {cultural['tone_examples']['business']}")
            print()
            
        except FileNotFoundError as e:
            print(f"❌ File not found: {e}")
            print()
    
    # Load rules
    try:
        print("📐 Loading slug rules...")
        rules = load_rules("slug")
        print(f"   Rules loaded: {len(rules.get('rules', []))}")
        print()
        
        print("✅ All operations successful!")
    
    except FileNotFoundError as e:
        print(f"❌ Rules file not found: {e}")
        print()
        print("To use this example:")
        print("1. Add locale files to data/locales/")
        print("2. Run: python scripts/generate_locale.py fr-FR")
        print("3. Fill in the generated files")
        print("4. Run this example again")

if __name__ == "__main__":
    main()
