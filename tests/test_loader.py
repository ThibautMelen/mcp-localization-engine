"""Tests for loader module."""

import pytest
from src.loader import load_locale_config, load_cultural_data, load_rules, list_available_locales

def test_load_locale_config_success():
    """Test successful config loading."""
    config = load_locale_config("fr-FR")
    assert config["locale_code"] == "fr-FR"
    assert config["language"] == "French"
    assert config["currency"] == "EUR"

def test_load_cultural_data_success():
    """Test successful cultural data loading."""
    cultural = load_cultural_data("fr-FR")
    assert cultural["locale_code"] == "fr-FR"
    assert "cultural_values" in cultural
    assert len(cultural["cultural_values"]) > 0

def test_load_rules_success():
    """Test successful rules loading."""
    rules = load_rules("slug")
    assert "rules" in rules
    assert len(rules["rules"]) > 0

def test_list_available_locales():
    """Test listing available locales."""
    locales = list_available_locales()
    assert isinstance(locales, list)
    assert "fr-FR" in locales
    assert "en-US" in locales
