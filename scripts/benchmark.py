"""Benchmark MCP server performance."""

import time
import statistics
from src.loader import load_locale_config, load_cultural_data, load_rules
from src.cache import cache_manager

def benchmark_load_config(locale: str, iterations: int = 100):
    """Benchmark config loading."""
    times = []
    
    # Clear cache
    cache_manager.clear()
    
    # Cold load (no cache)
    start = time.perf_counter()
    load_locale_config(locale)
    cold_time = (time.perf_counter() - start) * 1000  # ms
    
    # Warm loads (with cache)
    for _ in range(iterations):
        start = time.perf_counter()
        load_locale_config(locale)
        times.append((time.perf_counter() - start) * 1000)  # ms
    
    return {
        "cold": cold_time,
        "warm_mean": statistics.mean(times),
        "warm_median": statistics.median(times),
        "warm_min": min(times),
        "warm_max": max(times),
        "warm_stdev": statistics.stdev(times) if len(times) > 1 else 0
    }

def main():
    """Run benchmarks."""
    print("╔══════════════════════════════════════════════════════════╗")
    print("║           MCP-LOCALIZATION-ENGINE BENCHMARK             ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # Test with available locales
    test_locales = ["fr-FR", "en-US"]
    
    for test_locale in test_locales:
        try:
            print(f"Testing locale: {test_locale}")
            print("Running 100 iterations...")
            print()
            
            results = benchmark_load_config(test_locale, 100)
            
            print("Results:")
            print(f"  Cold load (no cache):  {results['cold']:.2f}ms")
            print(f"  Warm load (cached):    {results['warm_mean']:.2f}ms (mean)")
            print(f"                         {results['warm_median']:.2f}ms (median)")
            print(f"                         {results['warm_min']:.2f}ms (min)")
            print(f"                         {results['warm_max']:.2f}ms (max)")
            print(f"                         {results['warm_stdev']:.2f}ms (stdev)")
            print()
            
            speedup = results['cold'] / results['warm_mean']
            print(f"Cache speedup: {speedup:.1f}x faster")
            
            # Cache stats
            stats = cache_manager.stats()
            print()
            print("Cache statistics:")
            print(f"  Hit rate: {stats['hit_rate_percent']:.1f}%")
            print(f"  Total requests: {stats['total_requests']}")
            print(f"  Cache hits: {stats['hits']}")
            print(f"  Cache misses: {stats['misses']}")
            print()
            print("─" * 60)
            print()
        
        except FileNotFoundError:
            print(f"❌ Locale file not found: {test_locale}")
            print("Add locale files first, then run benchmark.")
            print()

if __name__ == "__main__":
    main()
