"""
MCP Tools implementation.

This module provides the three main tools exposed by the MCP server:
- get_locale_config: Technical configuration for a locale
- get_cultural_data: Cultural adaptation data for a locale
- get_rules: Global rules (slug, seo, adaptation)
"""

from typing import Dict, Any
from .loader import load_locale_config, load_cultural_data, load_rules

def get_locale_config(locale: str) -> Dict[str, Any]:
    """
    Get technical configuration for a locale.
    
    Args:
        locale: Locale code in BCP 47 format (e.g., 'fr-FR')
    
    Returns:
        Dictionary with technical configuration data
    
    Raises:
        FileNotFoundError: If locale file doesn't exist
        ValueError: If locale format is invalid
    """
    return load_locale_config(locale)

def get_cultural_data(locale: str) -> Dict[str, Any]:
    """
    Get cultural adaptation data for a locale.
    
    Args:
        locale: Locale code in BCP 47 format (e.g., 'fr-FR')
    
    Returns:
        Dictionary with cultural data
    
    Raises:
        FileNotFoundError: If locale file doesn't exist
        ValueError: If locale format is invalid
    """
    return load_cultural_data(locale)

def get_rules(rule_type: str) -> Dict[str, Any]:
    """
    Get slug rules (only slug rules are supported).
    
    Args:
        rule_type: Type of rules ('slug' only)
    
    Returns:
        Dictionary with slug rules data
    
    Raises:
        ValueError: If rule_type is invalid
        FileNotFoundError: If rules file doesn't exist
    """
    if rule_type != "slug":
        raise ValueError(
            f"Invalid rule_type: {rule_type}. "
            f"Only 'slug' rules are supported."
        )
    return load_rules(rule_type)
