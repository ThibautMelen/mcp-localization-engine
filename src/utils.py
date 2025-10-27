"""
Utility functions.
"""

from typing import Tuple

def parse_locale_code(locale: str) -> Tuple[str, str]:
    """
    Parse locale code into language and country.
    
    Args:
        locale: Locale code (e.g., 'fr-FR')
    
    Returns:
        Tuple of (language_code, country_code)
    
    Raises:
        ValueError: If locale format is invalid
    
    Examples:
        >>> parse_locale_code("fr-FR")
        ('fr', 'FR')
        >>> parse_locale_code("en-US")
        ('en', 'US')
    """
    parts = locale.split("-")
    if len(parts) != 2:
        raise ValueError(f"Invalid locale format: {locale}")
    return parts[0], parts[1]

def get_region_from_locale(locale: str) -> str:
    """
    Get human-readable region name from locale.
    
    NOTE: This is for documentation/display purposes only!
    DO NOT use for file structure (we use FLAT structure).
    
    Args:
        locale: Locale code
    
    Returns:
        Region name (e.g., 'Europe', 'Asia', etc.)
    """
    _, country = parse_locale_code(locale)
    
    # Mapping for documentation only
    europe = ["GB", "FR", "DE", "ES", "IT", "PT", "NL", "BE", "CH", "AT", "SE", "NO", 
              "DK", "FI", "PL", "CZ", "HU", "RO", "BG", "GR", "IE", "LU", "SK", "HR", 
              "SI", "EE", "LV", "LT", "IS", "MT", "CY"]
    
    asia = ["JP", "CN", "TW", "HK", "KR", "TH", "VN", "ID", "PH", "MY", "SG", "IN", 
            "BD", "PK", "LK", "MM", "KH", "LA", "BN", "MN", "KZ", "UZ", "KG", "TJ"]
    
    americas = ["US", "CA", "MX", "BR", "AR", "CL", "CO", "PE", "VE", "EC", "BO", 
                "PY", "UY", "GT", "HN", "SV", "NI", "CR", "PA", "DO", "PR", "CU"]
    
    middle_east = ["SA", "AE", "EG", "IL", "IR", "IQ", "JO", "KW", "LB", "OM", 
                   "QA", "SY", "YE", "BH", "PS", "DZ", "MA", "TN", "LY", "SD"]
    
    africa = ["ZA", "KE", "TZ", "ET", "NG", "GH", "CI", "SN", "ML", "BF", "NE", 
              "TD", "CM", "ZW", "MW", "ZM", "MZ", "AO", "MG"]
    
    oceania = ["AU", "NZ", "FJ", "PG", "NC", "PF", "WS", "TO", "VU"]
    
    if country in europe:
        return "Europe"
    elif country in asia:
        return "Asia"
    elif country in americas:
        return "Americas"
    elif country in middle_east:
        return "Middle East"
    elif country in africa:
        return "Africa"
    elif country in oceania:
        return "Oceania"
    else:
        return "Other"
