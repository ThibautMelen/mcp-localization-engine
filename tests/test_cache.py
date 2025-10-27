"""Tests for cache manager."""

import time
import pytest
from src.cache import CacheManager

def test_cache_set_get():
    """Test basic cache set and get."""
    cache = CacheManager(ttl=60)
    cache.set("key1", "value1")
    assert cache.get("key1") == "value1"

def test_cache_miss():
    """Test cache miss."""
    cache = CacheManager(ttl=60)
    assert cache.get("nonexistent") is None

def test_cache_expiry():
    """Test cache TTL expiration."""
    cache = CacheManager(ttl=1)  # 1 second TTL
    cache.set("key1", "value1")
    assert cache.get("key1") == "value1"
    
    # Wait for expiry
    time.sleep(1.1)
    assert cache.get("key1") is None

def test_cache_clear():
    """Test cache clear."""
    cache = CacheManager(ttl=60)
    cache.set("key1", "value1")
    cache.set("key2", "value2")
    cache.clear()
    assert cache.get("key1") is None
    assert cache.get("key2") is None

def test_cache_stats():
    """Test cache statistics."""
    cache = CacheManager(ttl=60)
    cache.set("key1", "value1")
    cache.get("key1")  # Hit
    cache.get("key2")  # Miss
    
    stats = cache.stats()
    assert stats["hits"] == 1
    assert stats["misses"] == 1
    assert stats["entries"] == 1
