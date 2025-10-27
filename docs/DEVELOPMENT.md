# 🧪 TESTING

Guide complet pour tester le MCP-LOCALIZATION-ENGINE.

---

## 🎯 Stratégie de test

```
╔══════════════════════════════════════════════════════════════╗
║                   PYRAMIDE DE TESTS                         ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║                       🔺                                     ║
║                      /  \                                    ║
║                     / E2E\           1-5 tests              ║
║                    /______\          (End-to-end)           ║
║                   /        \                                 ║
║                  /Integration\      10-20 tests             ║
║                 /____________\      (Tools + Data)          ║
║                /              \                              ║
║               /     Unit Tests \    50+ tests               ║
║              /__________________\   (Functions)             ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 1️⃣ Tests Unitaires

### Test de validation des données

```python
# tests/test_validation.py

import json
from pathlib import Path

def test_config_files_exist():
    """Vérifie que les 174 fichiers config existent"""
    config_dir = Path("data/locales/config")
    files = list(config_dir.glob("*.json"))
    assert len(files) == 174, f"Expected 174 config files, found {len(files)}"

def test_cultural_files_exist():
    """Vérifie que les 174 fichiers cultural existent"""
    cultural_dir = Path("data/locales/cultural")
    files = list(cultural_dir.glob("*.json"))
    assert len(files) == 174, f"Expected 174 cultural files, found {len(files)}"

def test_rules_files_exist():
    """Vérifie que les 3 fichiers rules existent"""
    rules_dir = Path("data/locales/rules")
    expected = ["slug_rules.json", "seo_rules.json", "adaptation_rules.json"]
    for rule_file in expected:
        assert (rules_dir / rule_file).exists(), f"Missing {rule_file}"

def test_config_structure():
    """Vérifie la structure des fichiers config"""
    config_file = Path("data/locales/config/fr-FR.json")
    with open(config_file) as f:
        data = json.load(f)
    
    # Champs requis
    required = ["locale_code", "language", "country", "script", "rtl", 
                "timezone", "currency", "technical_rules"]
    for field in required:
        assert field in data, f"Missing required field: {field}"
    
    # Format locale_code
    assert data["locale_code"] == "fr-FR", "locale_code format invalid"
    
    # RTL type
    assert isinstance(data["rtl"], bool), "rtl must be boolean"
    
    # Technical rules
    assert "slug_format" in data["technical_rules"], "Missing slug_format"

def test_cultural_structure():
    """Vérifie la structure des fichiers cultural"""
    cultural_file = Path("data/locales/cultural/fr-FR.json")
    with open(cultural_file) as f:
        data = json.load(f)
    
    # Champs requis
    required = ["locale_code", "cultural_values", "communication_style",
                "local_references", "tone_examples", "adaptation_rules"]
    for field in required:
        assert field in data, f"Missing required field: {field}"
    
    # Valeurs culturelles (5-10)
    assert 5 <= len(data["cultural_values"]) <= 10, "cultural_values should have 5-10 items"
    
    # Références locales (10-20)
    assert 10 <= len(data["local_references"]) <= 20, "local_references should have 10-20 items"
    
    # Tone examples
    assert "formal" in data["tone_examples"], "Missing formal tone example"
```

### Lancer les tests unitaires

```bash
# Installer pytest
pip install pytest

# Lancer les tests
pytest tests/test_validation.py -v

# Avec coverage
pytest tests/test_validation.py --cov=src --cov-report=html
```

---

## 2️⃣ Tests d'intégration

### Test des tools MCP

```python
# tests/test_mcp_tools.py

import asyncio
from src.tools import get_locale_config, get_cultural_data, get_rules

def test_get_locale_config():
    """Test get_locale_config avec différentes locales"""
    # Test fr-FR
    config = asyncio.run(get_locale_config({"locale": "fr-FR"}))
    assert config["locale_code"] == "fr-FR"
    assert config["timezone"] == "Europe/Paris"
    assert config["currency"] == "EUR"
    
    # Test ja-JP
    config = asyncio.run(get_locale_config({"locale": "ja-JP"}))
    assert config["locale_code"] == "ja-JP"
    assert config["script"] == "CJK (Hiragana, Katakana, Kanji)"
    assert config["timezone"] == "Asia/Tokyo"
    
    # Test ar-SA (RTL)
    config = asyncio.run(get_locale_config({"locale": "ar-SA"}))
    assert config["rtl"] == True
    assert config["text_direction"] == "RTL"

def test_get_cultural_data():
    """Test get_cultural_data"""
    cultural = asyncio.run(get_cultural_data({"locale": "fr-FR"}))
    
    assert cultural["locale_code"] == "fr-FR"
    assert len(cultural["cultural_values"]) >= 5
    assert "communication_style" in cultural
    assert "formal" in cultural["tone_examples"]

def test_get_rules():
    """Test get_rules"""
    # Slug rules
    rules = asyncio.run(get_rules({"rule_type": "slug"}))
    assert "rules" in rules
    assert len(rules["rules"]) >= 3
    
    # SEO rules
    rules = asyncio.run(get_rules({"rule_type": "seo"}))
    assert "locale_specific_rules" in rules
    
    # Adaptation rules
    rules = asyncio.run(get_rules({"rule_type": "adaptation"}))
    assert "content_adaptation" in rules

def test_error_handling():
    """Test gestion d'erreurs"""
    # Locale invalide
    with pytest.raises(Exception):
        asyncio.run(get_locale_config({"locale": "INVALID"}))
    
    # Rule type invalide
    with pytest.raises(Exception):
        asyncio.run(get_rules({"rule_type": "invalid"}))
    
    # Paramètre manquant
    with pytest.raises(Exception):
        asyncio.run(get_locale_config({}))
```

### Lancer les tests d'intégration

```bash
pytest tests/test_mcp_tools.py -v
```

---

## 3️⃣ Tests End-to-End

### Test avec Claude Desktop

```
╔══════════════════════════════════════════════════════════════╗
║                   TESTS MANUELS E2E                         ║
╚══════════════════════════════════════════════════════════════╝
```

#### Test 1: Config basique

```
👤 USER:
"Utilise le MCP localization pour me donner la config de fr-FR"

✅ RÉSULTAT ATTENDU:
{
  locale_code: "fr-FR",
  timezone: "Europe/Paris",
  currency: "EUR",
  ...
}
```

#### Test 2: Données culturelles

```
👤 USER:
"Quelles sont les valeurs culturelles du marché japonais ?"

✅ RÉSULTAT ATTENDU:
Liste des valeurs culturelles ja-JP:
- Harmony (wa)
- Respect for hierarchy
- Attention to detail
- Group orientation
- ...
```

#### Test 3: Génération de slug

```
👤 USER:
"Comment slugifier 'L'Incroyable QR Code ⚡' pour fr-FR ?"

✅ RÉSULTAT ATTENDU:
D'après les règles slug pour fr-FR (latin_simple):
→ "lincroyable-qr-code"
(accents supprimés, minuscules, espaces → tirets)
```

#### Test 4: Comparaison multi-locales

```
👤 USER:
"Compare les styles de communication de en-US, ja-JP et fr-FR"

✅ RÉSULTAT ATTENDU:
Tableau comparatif des 3 locales avec:
- Directness
- Formality
- Humor
- ...
```

---

## 4️⃣ Tests de performance

### Script de benchmark

```python
# tests/benchmark.py

import time
import asyncio
from src.tools import get_locale_config

async def benchmark_locale_config(locale, iterations=100):
    """Benchmark get_locale_config"""
    # Cold start
    start = time.time()
    await get_locale_config({"locale": locale})
    cold_time = (time.time() - start) * 1000  # ms
    
    # Warm (cached)
    times = []
    for _ in range(iterations):
        start = time.time()
        await get_locale_config({"locale": locale})
        times.append((time.time() - start) * 1000)  # ms
    
    avg_warm = sum(times) / len(times)
    
    print(f"\n{locale}:")
    print(f"  Cold start: {cold_time:.2f}ms")
    print(f"  Warm (avg):  {avg_warm:.2f}ms")
    print(f"  Speedup:     {cold_time/avg_warm:.1f}x")
    
    return {"cold": cold_time, "warm": avg_warm}

async def main():
    locales = ["fr-FR", "en-US", "ja-JP", "ar-SA"]
    results = {}
    
    for locale in locales:
        results[locale] = await benchmark_locale_config(locale)
    
    print("\n" + "="*50)
    print("RÉSUMÉ:")
    print("="*50)
    total_cold = sum(r["cold"] for r in results.values()) / len(results)
    total_warm = sum(r["warm"] for r in results.values()) / len(results)
    print(f"Moyenne cold start: {total_cold:.2f}ms")
    print(f"Moyenne warm:       {total_warm:.2f}ms")
    print(f"Cache speedup:      {total_cold/total_warm:.1f}x")

if __name__ == "__main__":
    asyncio.run(main())
```

### Lancer le benchmark

```bash
python tests/benchmark.py
```

### Résultats attendus

```
╔══════════════════════════════════════════════════════════════╗
║                   RÉSULTATS ATTENDUS                        ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  fr-FR:                                                     ║
║    Cold start: ~100ms                                       ║
║    Warm (avg):  ~2ms                                        ║
║    Speedup:     50x ⚡                                       ║
║                                                              ║
║  en-US:                                                     ║
║    Cold start: ~100ms                                       ║
║    Warm (avg):  ~2ms                                        ║
║    Speedup:     50x ⚡                                       ║
║                                                              ║
║  Moyenne cold start: ~100ms                                 ║
║  Moyenne warm:       ~2ms                                   ║
║  Cache speedup:      50x ⚡                                  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 5️⃣ Tests de régression

### Checklist avant chaque release

```
┌──────────────────────────────────────────────────────────────┐
│  ✅ TESTS DE RÉGRESSION                                      │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  📊 Données:                                                  │
│  ✅ 174 fichiers config présents                            │
│  ✅ 174 fichiers cultural présents                          │
│  ✅ 3 fichiers rules présents                               │
│  ✅ Tous les JSON sont valides                              │
│  ✅ Tous les champs requis présents                         │
│                                                               │
│  🔌 Tools MCP:                                                │
│  ✅ get_locale_config fonctionne (10 locales test)          │
│  ✅ get_cultural_data fonctionne (10 locales test)          │
│  ✅ get_rules fonctionne (3 types)                          │
│  ✅ Gestion d'erreurs correcte                              │
│                                                               │
│  ⚡ Performance:                                              │
│  ✅ Cold start < 150ms                                       │
│  ✅ Warm < 5ms                                               │
│  ✅ Cache hit rate > 95%                                     │
│  ✅ Memory < 100MB                                           │
│                                                               │
│  🧪 End-to-End:                                               │
│  ✅ Claude Desktop peut appeler les tools                   │
│  ✅ Retour des bonnes données                               │
│  ✅ Pas d'erreurs dans les logs                             │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## 🤖 CI/CD Tests (GitHub Actions)

```yaml
# .github/workflows/test.yml

name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest pytest-cov
    
    - name: Run unit tests
      run: pytest tests/test_validation.py -v
    
    - name: Run integration tests
      run: pytest tests/test_mcp_tools.py -v
    
    - name: Run benchmark
      run: python tests/benchmark.py
    
    - name: Check coverage
      run: pytest --cov=src --cov-report=term-missing
```

---

## 🐛 Debugging

### Activer les logs détaillés

```bash
# Lancer avec verbosité
python src/server.py --verbose

# Voir tous les appels
python src/server.py --debug
```

### Logs typiques

```
[2025-01-15 10:30:15] INFO: Server started
[2025-01-15 10:30:15] INFO: Loading 174 locales...
[2025-01-15 10:30:16] INFO: Cache initialized (50MB)
[2025-01-15 10:30:16] INFO: Ready to accept connections

[2025-01-15 10:30:20] DEBUG: Tool called: get_locale_config
[2025-01-15 10:30:20] DEBUG: Parameters: {"locale": "fr-FR"}
[2025-01-15 10:30:20] DEBUG: Cache MISS
[2025-01-15 10:30:20] INFO: Loading data/locales/config/fr-FR.json
[2025-01-15 10:30:20] DEBUG: Validation OK
[2025-01-15 10:30:20] DEBUG: Cache SET (TTL: 24h)
[2025-01-15 10:30:20] INFO: Response sent (102ms)

[2025-01-15 10:30:25] DEBUG: Tool called: get_locale_config
[2025-01-15 10:30:25] DEBUG: Parameters: {"locale": "fr-FR"}
[2025-01-15 10:30:25] DEBUG: Cache HIT ⚡
[2025-01-15 10:30:25] INFO: Response sent (2ms)
```

---

## 📊 Métriques à surveiller

```
╔══════════════════════════════════════════════════════════════╗
║                   MÉTRIQUES CLÉS                            ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  ⏱️  LATENCY                                                 ║
║  ├─ P50: < 5ms                                              ║
║  ├─ P95: < 10ms                                             ║
║  └─ P99: < 100ms                                            ║
║                                                              ║
║  💾 CACHE                                                    ║
║  ├─ Hit rate: > 95%                                         ║
║  ├─ Size: < 100MB                                           ║
║  └─ TTL: 24h                                                ║
║                                                              ║
║  ✅ SUCCESS RATE                                             ║
║  └─ > 99.9%                                                 ║
║                                                              ║
║  🚫 ERROR RATE                                               ║
║  └─ < 0.1%                                                  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

```
╔══════════════════════════════════════════════════════════════╗
║  Tests complets pour garantir la qualité et la fiabilité   ║
║  du MCP-LOCALIZATION-ENGINE ! ✅                            ║
╚══════════════════════════════════════════════════════════════╝
```
