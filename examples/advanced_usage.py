"""Advanced usage example for MCP-Localization-Engine."""

import json
from src.loader import load_locale_config, load_cultural_data, load_rules
from src.cache import cache_manager

def demonstrate_caching():
    """Demonstrate caching behavior."""
    print("🔄 Caching Demonstration")
    print("─" * 40)
    
    # Clear cache
    cache_manager.clear()
    print("Cache cleared")
    
    # First load (cold)
    print("First load (cold cache)...")
    config1 = load_locale_config("fr-FR")
    print(f"Loaded: {config1['language']}")
    
    # Second load (warm)
    print("Second load (warm cache)...")
    config2 = load_locale_config("fr-FR")
    print(f"Loaded: {config2['language']}")
    
    # Show cache stats
    stats = cache_manager.stats()
    print(f"Cache stats: {stats['hits']} hits, {stats['misses']} misses")
    print(f"Hit rate: {stats['hit_rate_percent']:.1f}%")
    print()

def demonstrate_error_handling():
    """Demonstrate error handling."""
    print("⚠️  Error Handling Demonstration")
    print("─" * 40)
    
    # Test invalid locale format
    try:
        load_locale_config("invalid-format")
    except ValueError as e:
        print(f"Invalid format error: {e}")
    
    # Test non-existent locale
    try:
        load_locale_config("xx-XX")
    except FileNotFoundError as e:
        print(f"Not found error: {e}")
    
    # Test invalid rule type
    try:
        load_rules("invalid_rule")
    except ValueError as e:
        print(f"Invalid rule type: {e}")
    
    print()

def demonstrate_data_structure():
    """Demonstrate data structure access."""
    print("📊 Data Structure Demonstration")
    print("─" * 40)
    
    # Load French data
    config = load_locale_config("fr-FR")
    cultural = load_cultural_data("fr-FR")
    
    print("French Configuration:")
    print(f"  Timezone: {config['timezone']}")
    print(f"  Currency: {config['currency']}")
    print(f"  Date format: {config['date_format']}")
    print(f"  Keyboard: {config['keyboard_layout']}")
    print()
    
    print("French Cultural Data:")
    print(f"  Values: {len(cultural['cultural_values'])} cultural values")
    print(f"  References: {len(cultural['local_references'])} local references")
    print(f"  Communication style: {cultural['communication_style']['directness']}")
    print()
    
    # Load American data for comparison
    config_us = load_locale_config("en-US")
    cultural_us = load_cultural_data("en-US")
    
    print("American Configuration:")
    print(f"  Timezone: {config_us['timezone']}")
    print(f"  Currency: {config_us['currency']}")
    print(f"  Date format: {config_us['date_format']}")
    print(f"  Keyboard: {config_us['keyboard_layout']}")
    print()
    
    print("American Cultural Data:")
    print(f"  Values: {len(cultural_us['cultural_values'])} cultural values")
    print(f"  References: {len(cultural_us['local_references'])} local references")
    print(f"  Communication style: {cultural_us['communication_style']['directness']}")
    print()

def demonstrate_rules():
    """Demonstrate rules usage."""
    print("📐 Rules Demonstration")
    print("─" * 40)
    
    # Load different rule types
    slug_rules = load_rules("slug")
    seo_rules = load_rules("seo")
    adaptation_rules = load_rules("adaptation")
    
    print("Slug Rules:")
    for rule in slug_rules['rules']:
        print(f"  {rule['id']}: {rule['name']}")
        print(f"    Locales: {', '.join(rule['locales'][:3])}...")
        print(f"    Example: '{rule['example_input']}' → '{rule['example_output']}'")
        print()
    
    print("SEO Rules:")
    for locale, rules in seo_rules['locale_specific_rules'].items():
        print(f"  {locale}:")
        print(f"    Title length: {rules['title_length']}")
        print(f"    Meta description: {rules['meta_description']}")
        print()
    
    print("Adaptation Rules:")
    for region, rules in adaptation_rules['content_adaptation']['by_region'].items():
        print(f"  {region}:")
        print(f"    Localization depth: {rules['localization_depth']}")
        print(f"    Cultural sensitivity: {rules['cultural_sensitivity']}")
        print()

def main():
    """Run advanced usage demonstrations."""
    print("╔══════════════════════════════════════════════════════════╗")
    print("║       MCP-LOCALIZATION-ENGINE ADVANCED USAGE            ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    try:
        demonstrate_caching()
        demonstrate_error_handling()
        demonstrate_data_structure()
        demonstrate_rules()
        
        print("✅ All demonstrations completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during demonstration: {e}")
        print("Make sure locale files are properly set up.")

if __name__ == "__main__":
    main()
