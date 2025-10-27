"""Standalone validation script for locale data."""

import json
import sys
from pathlib import Path
from typing import List, Tuple

from src.validators import validate_locale_code, validate_config_file, validate_cultural_file

def validate_all_locales() -> Tuple[int, int]:
    """
    Validate all locale files.
    
    Returns:
        Tuple of (valid_count, total_count)
    """
    base_dir = Path(__file__).parent.parent
    config_dir = base_dir / "data" / "locales" / "config"
    cultural_dir = base_dir / "data" / "locales" / "cultural"
    
    valid_count = 0
    total_count = 0
    
    print("🔍 Validating locale files...")
    print()
    
    # Validate config files
    if config_dir.exists():
        for config_file in sorted(config_dir.glob("*.json")):
            locale = config_file.stem
            total_count += 1
            
            print(f"📄 {locale}.json (config)")
            is_valid, errors = validate_config_file(config_file)
            
            if is_valid:
                print(f"   ✅ Valid")
                valid_count += 1
            else:
                print(f"   ❌ Invalid:")
                for error in errors:
                    print(f"      - {error}")
            print()
    
    # Validate cultural files
    if cultural_dir.exists():
        for cultural_file in sorted(cultural_dir.glob("*.json")):
            locale = cultural_file.stem
            total_count += 1
            
            print(f"🎭 {locale}.json (cultural)")
            is_valid, errors = validate_cultural_file(cultural_file)
            
            if is_valid:
                print(f"   ✅ Valid")
                valid_count += 1
            else:
                print(f"   ❌ Invalid:")
                for error in errors:
                    print(f"      - {error}")
            print()
    
    return valid_count, total_count

def main():
    """Main validation function."""
    print("╔══════════════════════════════════════════════════════════╗")
    print("║           MCP-LOCALIZATION-ENGINE VALIDATION            ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # Check if specific locale requested
    if len(sys.argv) > 1 and sys.argv[1] == "--locale":
        if len(sys.argv) < 3:
            print("❌ Usage: python validate_data.py --locale <locale-code>")
            sys.exit(1)
        
        locale = sys.argv[2]
        if not validate_locale_code(locale):
            print(f"❌ Invalid locale format: {locale}")
            sys.exit(1)
        
        # Validate specific locale
        base_dir = Path(__file__).parent.parent
        config_file = base_dir / "data" / "locales" / "config" / f"{locale}.json"
        cultural_file = base_dir / "data" / "locales" / "cultural" / f"{locale}.json"
        
        print(f"🔍 Validating {locale}...")
        print()
        
        config_valid = True
        cultural_valid = True
        
        if config_file.exists():
            is_valid, errors = validate_config_file(config_file)
            print(f"📄 {locale}.json (config): {'✅ Valid' if is_valid else '❌ Invalid'}")
            if not is_valid:
                for error in errors:
                    print(f"   - {error}")
                config_valid = False
        else:
            print(f"📄 {locale}.json (config): ❌ File not found")
            config_valid = False
        
        if cultural_file.exists():
            is_valid, errors = validate_cultural_file(cultural_file)
            print(f"🎭 {locale}.json (cultural): {'✅ Valid' if is_valid else '❌ Invalid'}")
            if not is_valid:
                for error in errors:
                    print(f"   - {error}")
                cultural_valid = False
        else:
            print(f"🎭 {locale}.json (cultural): ❌ File not found")
            cultural_valid = False
        
        print()
        if config_valid and cultural_valid:
            print("✅ All files valid!")
            sys.exit(0)
        else:
            print("❌ Some files invalid!")
            sys.exit(1)
    
    # Validate all locales
    valid_count, total_count = validate_all_locales()
    
    print("─" * 60)
    print(f"📊 Results: {valid_count}/{total_count} files valid")
    
    if valid_count == total_count:
        print("✅ All files valid!")
        sys.exit(0)
    else:
        print("❌ Some files invalid!")
        sys.exit(1)

if __name__ == "__main__":
    main()
