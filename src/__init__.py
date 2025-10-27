"""
MCP Localization Engine - Global localization data for 174 locales.

This package provides a Model Context Protocol (MCP) server that exposes
localization data for 174 locales worldwide, including technical configurations,
cultural adaptation data, and global rules for content generation.
"""

__version__ = "1.0.0"
__author__ = "SuperNovae Studio"
__license__ = "MIT"

from .loader import load_locale_config, load_cultural_data, load_rules
from .tools import get_locale_config, get_cultural_data, get_rules

__all__ = [
    "load_locale_config",
    "load_cultural_data",
    "load_rules",
    "get_locale_config",
    "get_cultural_data",
    "get_rules",
]
