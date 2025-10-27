"""Tests for validators."""

import pytest
from src.validators import validate_locale_code

def test_validate_locale_code_valid():
    """Test valid locale codes."""
    assert validate_locale_code("fr-FR") is True
    assert validate_locale_code("en-US") is True
    assert validate_locale_code("ja-JP") is True
    assert validate_locale_code("zh-CN") is True

def test_validate_locale_code_invalid():
    """Test invalid locale codes."""
    assert validate_locale_code("FR-FR") is False  # Wrong case
    assert validate_locale_code("fr-fr") is False  # Wrong case
    assert validate_locale_code("french") is False  # Wrong format
    assert validate_locale_code("fr_FR") is False  # Wrong separator
    assert validate_locale_code("fra-FRA") is False  # Too long
    assert validate_locale_code("f-F") is False  # Too short
    assert validate_locale_code("") is False  # Empty
    assert validate_locale_code("fr") is False  # Missing country
