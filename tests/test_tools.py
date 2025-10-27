"""Tests for MCP tools."""

import pytest
from src.tools import get_locale_config, get_cultural_data, get_rules

def test_get_locale_config_not_found():
    """Test getting config for non-existent locale."""
    with pytest.raises(FileNotFoundError) as exc_info:
        get_locale_config("xx-XX")
    assert "not found" in str(exc_info.value).lower()

def test_get_locale_config_invalid_format():
    """Test invalid locale format."""
    with pytest.raises(ValueError) as exc_info:
        get_locale_config("french")
    assert "invalid" in str(exc_info.value).lower()

def test_get_cultural_data_not_found():
    """Test getting cultural data for non-existent locale."""
    with pytest.raises(FileNotFoundError):
        get_cultural_data("xx-XX")

def test_get_rules_invalid_type():
    """Test invalid rule type."""
    with pytest.raises(ValueError) as exc_info:
        get_rules("invalid")
    assert "invalid" in str(exc_info.value).lower()

def test_get_rules_not_found():
    """Test getting non-existent rules."""
    with pytest.raises(FileNotFoundError):
        get_rules("slug")  # Will fail until file exists
