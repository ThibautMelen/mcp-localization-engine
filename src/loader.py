"""
Data loader with caching.

This module handles loading JSON data from the file system with intelligent caching.
"""

import json
from pathlib import Path
from typing import Dict, Any, List

from .cache import cache_manager
from .validators import validate_locale_code

# Base directory (project root)
BASE_DIR = Path(__file__).parent.parent

def load_locale_config(locale: str) -> Dict[str, Any]:
    """
    Load locale configuration with caching.
    
    Args:
        locale: Locale code (e.g., 'fr-FR')
    
    Returns:
        Configuration dictionary
    
    Raises:
        FileNotFoundError: If config file doesn't exist
        ValueError: If locale format is invalid
    """
    # Validate locale format
    if not validate_locale_code(locale):
        raise ValueError(f"Invalid locale format: {locale}. Expected format: xx-YY (e.g., fr-FR)")
    
    cache_key = f"config:{locale}"
    
    # Check cache
    cached = cache_manager.get(cache_key)
    if cached is not None:
        return cached
    
    # Load from file (NEW structure - dist/ separation!)
    file_path = BASE_DIR / "data" / "config" / "dist" / f"{locale}.json"
    
    if not file_path.exists():
        raise FileNotFoundError(
            f"Config file not found for locale '{locale}'. "
            f"Expected path: {file_path}"
        )
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Cache it
    cache_manager.set(cache_key, data)
    
    return data

def load_cultural_data(locale: str) -> Dict[str, Any]:
    """
    Load cultural data with caching.
    
    Args:
        locale: Locale code (e.g., 'fr-FR')
    
    Returns:
        Cultural data dictionary
    
    Raises:
        FileNotFoundError: If cultural file doesn't exist
        ValueError: If locale format is invalid
    """
    # Validate locale format
    if not validate_locale_code(locale):
        raise ValueError(f"Invalid locale format: {locale}. Expected format: xx-YY (e.g., fr-FR)")
    
    cache_key = f"cultural:{locale}"
    
    # Check cache
    cached = cache_manager.get(cache_key)
    if cached is not None:
        return cached
    
    # Load from file (NEW structure - dist/ separation!)
    file_path = BASE_DIR / "data" / "cultural" / "dist" / f"{locale}.json"
    
    if not file_path.exists():
        raise FileNotFoundError(
            f"Cultural file not found for locale '{locale}'. "
            f"Expected path: {file_path}"
        )
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Cache it
    cache_manager.set(cache_key, data)
    
    return data

def load_rules(rule_type: str) -> Dict[str, Any]:
    """
    Load rules with caching.
    
    Args:
        rule_type: Type of rules ('slug' only - seo and adaptation removed)
    
    Returns:
        Rules dictionary
    
    Raises:
        FileNotFoundError: If rules file doesn't exist
    """
    if rule_type != "slug":
        raise ValueError(f"Only 'slug' rules are supported. Got: {rule_type}")
    
    cache_key = f"rules:{rule_type}"
    
    # Check cache
    cached = cache_manager.get(cache_key)
    if cached is not None:
        return cached
    
    # Load slug rules from NEW structure
    slug_rules = {}
    
    # Load the 3 slug rule files
    rule_files = ["latin_simple", "latin_extended", "native_script_major"]
    
    for rule_file in rule_files:
        file_path = BASE_DIR / "data" / "slug_rules" / "dist" / f"{rule_file}.json"
        
        if not file_path.exists():
            raise FileNotFoundError(
                f"Slug rules file not found: {rule_file}. "
                f"Expected path: {file_path}"
            )
        
        with open(file_path, 'r', encoding='utf-8') as f:
            rule_data = json.load(f)
            slug_rules[rule_file] = rule_data
    
    # Cache it
    cache_manager.set(cache_key, slug_rules)
    
    return slug_rules

def list_available_locales() -> List[str]:
    """
    List all available locales.
    
    Returns:
        Sorted list of locale codes
    """
    config_dir = BASE_DIR / "data" / "config" / "dist"
    
    if not config_dir.exists():
        return []
    
    # Get all .json files and extract locale code (filename without .json)
    locales = [
        f.stem for f in config_dir.glob("*.json")
        if validate_locale_code(f.stem)
    ]
    
    return sorted(locales)
