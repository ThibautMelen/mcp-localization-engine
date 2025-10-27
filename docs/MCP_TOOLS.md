# 🔌 MCP TOOLS

Documentation complète des 3 tools exposés par le MCP-LOCALIZATION-ENGINE.

---

## 📋 Vue d'ensemble

```
╔══════════════════════════════════════════════════════════════╗
║                   LES 3 TOOLS DISPONIBLES                   ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  1️⃣  get_locale_config(locale)                              ║
║     → Configuration technique d'une locale                  ║
║                                                              ║
║  2️⃣  get_cultural_data(locale)                              ║
║     → Données culturelles d'une locale                      ║
║                                                              ║
║  3️⃣  get_rules(rule_type)                                   ║
║     → Règles globales (slug/seo/adaptation)                 ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 1️⃣ get_locale_config

### Description

Retourne la configuration technique pour une locale donnée.

### Paramètres

```typescript
{
  locale: string  // Format BCP 47 (ex: "fr-FR", "en-US", "ja-JP")
}
```

### Retour

```json
{
  "locale_code": "fr-FR",
  "language": "French",
  "country": "France",
  "script": "Latin",
  "rtl": false,
  "text_direction": "LTR",
  "timezone": "Europe/Paris",
  "currency": "EUR",
  "date_format": "DD/MM/YYYY",
  "time_format": "24h",
  "character_encoding": "UTF-8",
  "decimal_separator": ",",
  "thousands_separator": ".",
  "linguistic_cluster": "romance",
  "language_family": "Indo-European",
  "keyboard_layout": "AZERTY",
  "voice_language": "fr-FR",
  "geo_location": {
    "region": "Europe",
    "sub_region": "Western Europe",
    "iso_code": "FR",
    "coordinates": {
      "latitude": 46.2276,
      "longitude": 2.2137
    }
  },
  "platform_availability": {
    "ios": true,
    "android": true,
    "web": true,
    "desktop": true
  },
  "technical_rules": {
    "slug_format": "latin_simple",
    "url_encoding": "utf-8",
    "max_url_length": 2048,
    "min_text_size": "12px",
    "line_height": 1.6
  }
}
```

### Cas d'usage

```
┌──────────────────────────────────────────────────────────────┐
│  QUAND UTILISER get_locale_config ?                          │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ✅ Génération d'URLs/slugs                                  │
│     "Comment slugifier ce titre pour fr-FR ?"                │
│     → Utilise technical_rules.slug_format                    │
│                                                               │
│  ✅ Affichage de dates/nombres                               │
│     "Quel format de date pour de-DE ?"                       │
│     → Utilise date_format: "DD.MM.YYYY"                      │
│                                                               │
│  ✅ UI Layout (RTL/LTR)                                      │
│     "Comment afficher l'UI pour ar-SA ?"                     │
│     → Check rtl: true, mirror UI elements                    │
│                                                               │
│  ✅ Localisation technique                                   │
│     "Quelle timezone/currency pour ja-JP ?"                  │
│     → timezone: "Asia/Tokyo", currency: "JPY"                │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### Exemples

```python
# Python
config = mcp.call_tool("get_locale_config", {"locale": "fr-FR"})
slug_format = config["technical_rules"]["slug_format"]
# → "latin_simple"

# JavaScript
const config = await mcp.callTool("get_locale_config", { locale: "ja-JP" });
const isRTL = config.rtl;
// → false
```

---

## 2️⃣ get_cultural_data

### Description

Retourne les données culturelles pour une locale donnée.

### Paramètres

```typescript
{
  locale: string  // Format BCP 47 (ex: "fr-FR", "en-US", "ja-JP")
}
```

### Retour

```json
{
  "locale_code": "fr-FR",
  "locale_name": "French (France)",
  "cultural_values": [
    "Savoir-vivre (etiquette)",
    "Rationalité et logique",
    "Sophistication et élégance",
    "Indépendance intellectuelle",
    "Critique constructive"
  ],
  "communication_style": {
    "directness": "Medium (respectful but honest)",
    "formality": "High (formal for business/strangers)",
    "humor": "Intellectual, subtle irony",
    "personal_space": "Moderate",
    "greeting": "Handshake or kisses (cheek-to-cheek)"
  },
  "local_references": [
    {
      "type": "historical",
      "name": "Révolution Française",
      "description": "Symbol of liberty and human rights"
    },
    {
      "type": "cultural",
      "name": "Cuisine française",
      "description": "World-renowned gastronomy"
    }
  ],
  "tone_examples": {
    "formal": "Nous vous prions de bien vouloir...",
    "business": "Bonjour Madame/Monsieur, je me permets de...",
    "casual": "Salut ! Ça va ?",
    "friendly": "Hey, comment tu vas ?"
  },
  "adaptation_rules": {
    "do": [
      "Use formal 'vous' in business",
      "Emphasize quality and sophistication",
      "Reference French culture and values"
    ],
    "dont": [
      "Don't be overly casual in formal settings",
      "Avoid American-style enthusiasm",
      "Don't ignore intellectual discourse"
    ]
  },
  "market_insights": {
    "digital_adoption": "High",
    "preferred_platforms": ["Google", "YouTube", "Instagram"],
    "payment_methods": ["Credit Card", "PayPal", "Apple Pay"],
    "shopping_behavior": "Research-heavy, value quality"
  }
}
```

### Cas d'usage

```
┌──────────────────────────────────────────────────────────────┐
│  QUAND UTILISER get_cultural_data ?                          │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ✅ Génération de contenu adapté                             │
│     "Écris une landing page pour le marché français"         │
│     → Utilise cultural_values + tone_examples                │
│                                                               │
│  ✅ Choix du ton approprié                                   │
│     "Quel ton utiliser pour un email business en fr-FR ?"    │
│     → tone_examples.business                                 │
│                                                               │
│  ✅ Références culturelles                                    │
│     "Quels exemples utiliser pour le marché US ?"            │
│     → local_references (Silicon Valley, American Dream...)   │
│                                                               │
│  ✅ Adaptation marketing                                      │
│     "Comment approcher le marché japonais ?"                 │
│     → communication_style + adaptation_rules                 │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### Exemples

```python
# Python
cultural = mcp.call_tool("get_cultural_data", {"locale": "ja-JP"})
formality = cultural["communication_style"]["formality"]
# → "Very High (hierarchical respect)"

# JavaScript
const cultural = await mcp.callTool("get_cultural_data", { locale: "en-US" });
const values = cultural.cultural_values;
// → ["Individualism", "Innovation", "Freedom", ...]
```

---

## 3️⃣ get_rules

### Description

Retourne les règles globales (slug, SEO, ou adaptation).

### Paramètres

```typescript
{
  rule_type: "slug" | "seo" | "adaptation"
}
```

### Retour (rule_type: "slug")

```json
{
  "rules": [
    {
      "id": "latin_simple",
      "name": "Simple Latin Characters Only",
      "locales": ["en-US", "en-GB", "fr-FR", "de-DE", ...],
      "algorithm": {
        "1_lowercase": true,
        "2_remove_accents": true,
        "3_remove_special": true,
        "4_spaces_to_hyphen": true,
        "5_max_length": 75
      },
      "example_input": "L'Incroyable QR Code!",
      "example_output": "lincroyable-qr-code"
    },
    {
      "id": "latin_extended",
      "name": "Latin + Extended Unicode",
      "locales": ["tr-TR", "ro-RO", "hu-HU", ...],
      "algorithm": {
        "1_lowercase": true,
        "2_preserve_extended_chars": true,
        "3_spaces_to_hyphen": true
      }
    },
    {
      "id": "native_script_major",
      "name": "Native Script (CJK, Arabic, Cyrillic)",
      "locales": ["zh-CN", "ja-JP", "ar-SA", "ru-RU", ...],
      "algorithm": {
        "1_preserve_native": true,
        "2_transliterate_for_url": "optional"
      }
    }
  ]
}
```

### Retour (rule_type: "seo")

```json
{
  "locale_specific_rules": {
    "en-US": {
      "title_length": "50-60 chars",
      "meta_description": "150-160 chars",
      "h1_count": 1,
      "keyword_density": "0.5-2%",
      "search_volume_priority": "high"
    },
    "ja-JP": {
      "title_length": "30-40 chars",
      "meta_description": "100-120 chars",
      "special_notes": "CJK text takes less space"
    }
  }
}
```

### Cas d'usage

```
┌──────────────────────────────────────────────────────────────┐
│  QUAND UTILISER get_rules ?                                  │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ✅ Génération d'URLs (slug_rules)                           │
│     "Comment slugifier pour 174 locales ?"                   │
│     → Récupère les règles une fois, applique à toutes       │
│                                                               │
│  ✅ Optimisation SEO (seo_rules)                             │
│     "Quelle longueur de meta description pour ja-JP ?"       │
│     → seo_rules.ja-JP.meta_description                       │
│                                                               │
│  ✅ Adaptation par région (adaptation_rules)                 │
│     "Comment adapter le contenu pour l'Europe ?"             │
│     → adaptation_rules.by_region.Europe                      │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### Exemples

```python
# Python
slug_rules = mcp.call_tool("get_rules", {"rule_type": "slug"})
for rule in slug_rules["rules"]:
    if "fr-FR" in rule["locales"]:
        print(rule["id"])  # → "latin_simple"

# JavaScript
const seoRules = await mcp.callTool("get_rules", { rule_type: "seo" });
const titleLength = seoRules.locale_specific_rules["en-US"].title_length;
// → "50-60 chars"
```

---

## 🚀 Patterns d'utilisation

### Pattern 1: Génération de contenu complet

```python
# 1. Récupère config technique
config = mcp.call_tool("get_locale_config", {"locale": "fr-FR"})

# 2. Récupère données culturelles
cultural = mcp.call_tool("get_cultural_data", {"locale": "fr-FR"})

# 3. Récupère règles SEO
seo = mcp.call_tool("get_rules", {"rule_type": "seo"})

# 4. Merge le contexte
context = {
    "config": config,
    "cultural": cultural,
    "seo_rules": seo["locale_specific_rules"]["fr-FR"]
}

# 5. Génère le contenu avec le contexte complet
content = generate_content(context)
```

### Pattern 2: Validation de locale

```python
def is_locale_supported(locale):
    try:
        config = mcp.call_tool("get_locale_config", {"locale": locale})
        return True
    except:
        return False

# Test
print(is_locale_supported("fr-FR"))  # → True
print(is_locale_supported("xx-XX"))  # → False
```

### Pattern 3: Batch loading

```python
# Charge toutes les locales d'un coup (au startup)
locales = ["en-US", "fr-FR", "ja-JP", "de-DE"]
configs = {}
culturals = {}

for locale in locales:
    configs[locale] = mcp.call_tool("get_locale_config", {"locale": locale})
    culturals[locale] = mcp.call_tool("get_cultural_data", {"locale": locale})

# Utilise le cache pour les appels suivants (2ms au lieu de 100ms)
```

---

## ⚡ Performance

```
╔══════════════════════════════════════════════════════════════╗
║                   TEMPS DE RÉPONSE                          ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  get_locale_config()                                        ║
║  ├─ Premier appel (cold): ~100ms                            ║
║  └─ Appels suivants (warm): ~2ms ⚡                          ║
║                                                              ║
║  get_cultural_data()                                        ║
║  ├─ Premier appel (cold): ~100ms                            ║
║  └─ Appels suivants (warm): ~2ms ⚡                          ║
║                                                              ║
║  get_rules()                                                ║
║  ├─ Premier appel (cold): ~50ms                             ║
║  └─ Appels suivants (warm): ~1ms ⚡                          ║
║                                                              ║
║  Cache TTL: 24 heures                                       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 🐛 Gestion d'erreurs

```python
# Locale invalide
try:
    config = mcp.call_tool("get_locale_config", {"locale": "INVALID"})
except Exception as e:
    print(f"Error: {e}")
    # → "Error: Locale not found: INVALID"

# Rule type invalide
try:
    rules = mcp.call_tool("get_rules", {"rule_type": "invalid"})
except Exception as e:
    print(f"Error: {e}")
    # → "Error: Invalid rule_type. Must be: slug, seo, or adaptation"

# Paramètre manquant
try:
    config = mcp.call_tool("get_locale_config", {})
except Exception as e:
    print(f"Error: {e}")
    # → "Error: Missing required parameter: locale"
```

---

```
╔══════════════════════════════════════════════════════════════╗
║  3 tools simples mais puissants pour gérer                  ║
║  174 locales de manière centralisée ! 🚀                    ║
╚══════════════════════════════════════════════════════════════╝
```
