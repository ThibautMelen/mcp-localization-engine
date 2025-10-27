"""List all available locales with metadata."""

from pathlib import Path
import json
from collections import defaultdict

def list_locales():
    """List all available locales organized by region."""
    base_dir = Path(__file__).parent.parent
    config_dir = base_dir / "data" / "locales" / "config"
    
    if not config_dir.exists():
        print("❌ Config directory not found!")
        print(f"Expected: {config_dir}")
        return
    
    locales_by_region = defaultdict(list)
    total = 0
    
    # Scan all config files
    for config_file in sorted(config_dir.glob("*.json")):
        locale = config_file.stem
        
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            region = data.get("geo_location", {}).get("region", "Unknown")
            language = data.get("language", "Unknown")
            country = data.get("country", "Unknown")
            
            locales_by_region[region].append({
                "locale": locale,
                "language": language,
                "country": country
            })
            total += 1
        
        except Exception as e:
            print(f"⚠️  Error reading {locale}: {e}")
    
    # Print results
    print("╔══════════════════════════════════════════════════════════╗")
    print("║          AVAILABLE LOCALES BY REGION                   ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    for region in sorted(locales_by_region.keys()):
        locales = locales_by_region[region]
        print(f"📍 {region} ({len(locales)} locales)")
        print("─" * 60)
        
        for item in locales:
            print(f"   {item['locale']:8s} - {item['language']} ({item['country']})")
        
        print()
    
    print("─" * 60)
    print(f"✅ Total: {total} locales available")

if __name__ == "__main__":
    list_locales()
