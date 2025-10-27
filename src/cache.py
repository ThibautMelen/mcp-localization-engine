"""
Simple in-memory cache with TTL.

This module provides a basic caching mechanism to avoid re-reading JSON files.
"""

import time
from typing import Any, Optional, Dict, Tuple

class CacheManager:
    """
    Simple in-memory cache with time-to-live (TTL).
    
    Attributes:
        _cache: Dictionary storing (value, timestamp) tuples
        _ttl: Time-to-live in seconds (default: 86400 = 24 hours)
        _hits: Number of cache hits
        _misses: Number of cache misses
    """
    
    def __init__(self, ttl: int = 86400):  # 24 hours default
        """
        Initialize cache manager.
        
        Args:
            ttl: Time-to-live in seconds (default: 86400 = 24 hours)
        """
        self._cache: Dict[str, Tuple[Any, float]] = {}
        self._ttl = ttl
        self._hits = 0
        self._misses = 0
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache.
        
        Args:
            key: Cache key
        
        Returns:
            Cached value or None if not found/expired
        """
        if key not in self._cache:
            self._misses += 1
            return None
        
        value, timestamp = self._cache[key]
        
        # Check if expired
        if time.time() - timestamp > self._ttl:
            del self._cache[key]
            self._misses += 1
            return None
        
        self._hits += 1
        return value
    
    def set(self, key: str, value: Any) -> None:
        """
        Set value in cache.
        
        Args:
            key: Cache key
            value: Value to cache
        """
        self._cache[key] = (value, time.time())
    
    def clear(self) -> None:
        """Clear all cache entries."""
        self._cache.clear()
        self._hits = 0
        self._misses = 0
    
    def stats(self) -> Dict[str, Any]:
        """
        Get cache statistics.
        
        Returns:
            Dictionary with cache stats
        """
        total_requests = self._hits + self._misses
        hit_rate = (self._hits / total_requests * 100) if total_requests > 0 else 0
        
        return {
            "entries": len(self._cache),
            "ttl_seconds": self._ttl,
            "hits": self._hits,
            "misses": self._misses,
            "total_requests": total_requests,
            "hit_rate_percent": round(hit_rate, 2)
        }

# Global cache instance
cache_manager = CacheManager()
