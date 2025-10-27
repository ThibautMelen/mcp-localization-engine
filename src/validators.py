"""
Data validators for locale codes and JSON schemas.
"""

import json
from pathlib import Path
from typing import Tuple, List

def validate_locale_code(locale: str) -> bool:
    """
    Validate locale code format (BCP 47).
    
    Format: xx-YY where:
    - xx: 2 lowercase letters (language code)
    - YY: 2 uppercase letters (country code)
    
    Args:
        locale: Locale code to validate
    
    Returns:
        True if valid, False otherwise
    
    Examples:
        >>> validate_locale_code("fr-FR")
        True
        >>> validate_locale_code("en-US")
        True
        >>> validate_locale_code("FR-fr")
        False
        >>> validate_locale_code("french")
        False
    """
    if not isinstance(locale, str):
        return False
    
    parts = locale.split("-")
    if len(parts) != 2:
        return False
    
    language, country = parts
    
    # Language code: 2 lowercase letters
    if not (len(language) == 2 and language.islower() and language.isalpha()):
        return False
    
    # Country code: 2 uppercase letters
    if not (len(country) == 2 and country.isupper() and country.isalpha()):
        return False
    
    return True

def validate_config_file(file_path: Path) -> Tuple[bool, List[str]]:
    """
    Validate a config JSON file structure.
    
    Args:
        file_path: Path to config file
    
    Returns:
        Tuple of (is_valid, list_of_errors)
    """
    errors = []
    
    if not file_path.exists():
        return False, [f"File not found: {file_path}"]
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return False, [f"Invalid JSON: {e}"]
    
    # Required fields for config
    required_fields = [
        "locale_code", "language", "country", "script",
        "rtl", "timezone", "currency", "date_format"
    ]
    
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")
    
    # Validate locale_code format
    if "locale_code" in data:
        if not validate_locale_code(data["locale_code"]):
            errors.append(f"Invalid locale_code format: {data['locale_code']}")
    
    # Validate specific field types
    if "rtl" in data and not isinstance(data["rtl"], bool):
        errors.append(f"Field 'rtl' must be boolean, got: {type(data['rtl']).__name__}")
    
    return len(errors) == 0, errors

def validate_cultural_file(file_path: Path) -> Tuple[bool, List[str]]:
    """
    Validate a cultural JSON file structure.
    
    Args:
        file_path: Path to cultural file
    
    Returns:
        Tuple of (is_valid, list_of_errors)
    """
    errors = []
    
    if not file_path.exists():
        return False, [f"File not found: {file_path}"]
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return False, [f"Invalid JSON: {e}"]
    
    # Required fields for cultural
    required_fields = [
        "locale_code", "locale_name", "cultural_values",
        "communication_style", "tone_preferences"
    ]
    
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")
    
    # Validate locale_code format
    if "locale_code" in data:
        if not validate_locale_code(data["locale_code"]):
            errors.append(f"Invalid locale_code format: {data['locale_code']}")
    
    return len(errors) == 0, errors
