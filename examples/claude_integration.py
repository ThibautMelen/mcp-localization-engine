"""Example: How Claude uses the MCP."""

from src.tools import get_locale_config, get_cultural_data, get_rules

def simulate_claude_workflow():
    """Simulate how Claude would use this MCP to generate content."""
    
    print("╔══════════════════════════════════════════════════════════╗")
    print("║     CLAUDE WORKFLOW SIMULATION                          ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # Scenario: Claude needs to generate a landing page for Japanese market
    locale = "fr-FR"  # Using French as example since we have the data
    
    print(f"📝 Task: Generate landing page for {locale}")
    print()
    
    try:
        # Step 1: Get technical config
        print("Step 1: Get technical configuration")
        print(f"   → Calling get_locale_config('{locale}')")
        config = get_locale_config(locale)
        print(f"   ✓ Got: timezone={config['timezone']}, currency={config['currency']}")
        print()
        
        # Step 2: Get cultural data
        print("Step 2: Get cultural adaptation data")
        print(f"   → Calling get_cultural_data('{locale}')")
        cultural = get_cultural_data(locale)
        print(f"   ✓ Got: tone={cultural['tone_examples']['business']}")
        print()
        
        # Step 3: Get SEO rules
        print("Step 3: Get SEO rules")
        print("   → Calling get_rules('seo')")
        seo_rules = get_rules("seo")
        locale_seo = seo_rules.get("locale_specific_rules", {}).get(locale, {})
        print(f"   ✓ Got: title_length={locale_seo.get('title_length', 'N/A')}")
        print()
        
        # Step 4: Generate content (simulated)
        print("Step 4: Generate adapted content")
        print("   → Using gathered data to generate...")
        print()
        print("   Generated content:")
        print("   ─────────────────────────────")
        print(f"   Title (60 chars): Générateur de QR Code Gratuit")
        print(f"   Currency: € (from {config['currency']})")
        print(f"   Tone: {cultural['tone_examples']['business']}")
        print(f"   Date format: {config['date_format']}")
        print(f"   Cultural value: {cultural['cultural_values'][0]}")
        print("   ─────────────────────────────")
        print()
        
        print("✅ Content generation complete!")
        print()
        print("💡 This demonstrates how Claude uses MCP tools to:")
        print("   1. Get technical specs for proper formatting")
        print("   2. Get cultural context for appropriate tone")
        print("   3. Get SEO rules for optimization")
        print("   4. Generate perfectly adapted content")
    
    except Exception as e:
        print(f"❌ Error: {e}")
        print()
        print("Add locale files to test this workflow!")

def simulate_multiple_locales():
    """Simulate generating content for multiple locales."""
    print("\n" + "="*60)
    print("🌍 MULTIPLE LOCALES SIMULATION")
    print("="*60)
    print()
    
    locales = ["fr-FR", "en-US"]
    
    for locale in locales:
        try:
            print(f"📍 Generating content for {locale}")
            
            config = get_locale_config(locale)
            cultural = get_cultural_data(locale)
            
            print(f"   Language: {config['language']}")
            print(f"   Currency: {config['currency']}")
            print(f"   Communication: {cultural['communication_style']['directness']}")
            print(f"   Sample greeting: {cultural['tone_examples']['casual']}")
            print()
            
        except Exception as e:
            print(f"   ❌ Error with {locale}: {e}")
            print()

if __name__ == "__main__":
    simulate_claude_workflow()
    simulate_multiple_locales()
