# 📊 STRUCTURE DES DONNÉES

Documentation complète des schémas JSON et de l'organisation des données.

---

## 🗂️ Organisation des fichiers

```
data/locales/
│
├── 📂 config/ ────────────── 174 fichiers de configuration technique
│   ├── en-US.json
│   ├── fr-FR.json
│   ├── ja-JP.json
│   └── ... (171 autres)
│
├── 📂 cultural/ ──────────── 174 fichiers de données culturelles
│   ├── en-US.json
│   ├── fr-FR.json
│   ├── ja-JP.json
│   └── ... (171 autres)
│
└── 📂 rules/ ─────────────── 3 fichiers de règles globales
    ├── slug_rules.json
    ├── seo_rules.json
    └── adaptation_rules.json
```

---

## 1️⃣ CONFIG TECHNIQUE (config/*.json)

```
╔══════════════════════════════════════════════════════════════╗
║           SCHÉMA: Configuration Technique                   ║
╚══════════════════════════════════════════════════════════════╝
```

### Structure JSON

```json
{
  "locale_code": "fr-FR",           // ✅ REQUIS - Format BCP 47
  "language": "French",             // ✅ REQUIS
  "country": "France",              // ✅ REQUIS
  
  "script": "Latin",                // ✅ REQUIS - Latin, Cyrillic, Arabic, CJK
  "rtl": false,                     // ✅ REQUIS - Right-to-left ?
  "text_direction": "LTR",          // ✅ REQUIS - LTR ou RTL
  
  "timezone": "Europe/Paris",       // ✅ REQUIS - IANA timezone
  "currency": "EUR",                // ✅ REQUIS - ISO 4217
  "date_format": "DD/MM/YYYY",      // ⭕ OPTIONNEL
  "time_format": "24h",             // ⭕ OPTIONNEL - 12h ou 24h
  
  "character_encoding": "UTF-8",    // ⭕ OPTIONNEL
  "decimal_separator": ",",         // ⭕ OPTIONNEL
  "thousands_separator": ".",       // ⭕ OPTIONNEL
  
  "linguistic_cluster": "romance",  // ⭕ OPTIONNEL
  "language_family": "Indo-European", // ⭕ OPTIONNEL
  
  "keyboard_layout": "AZERTY",      // ⭕ OPTIONNEL
  "voice_language": "fr-FR",        // ⭕ OPTIONNEL - Pour TTS
  
  "geo_location": {                 // ⭕ OPTIONNEL
    "region": "Europe",
    "sub_region": "Western Europe",
    "iso_code": "FR",               // ISO 3166-1 alpha-2
    "coordinates": {
      "latitude": 46.2276,
      "longitude": 2.2137
    }
  },
  
  "platform_availability": {        // ⭕ OPTIONNEL
    "ios": true,
    "android": true,
    "web": true,
    "desktop": true
  },
  
  "technical_rules": {              // ✅ REQUIS
    "slug_format": "latin_simple",  // latin_simple, latin_extended, native_script_major
    "url_encoding": "utf-8",
    "max_url_length": 2048,
    "min_text_size": "12px",
    "line_height": 1.6
  }
}
```

### Cas spéciaux

```
┌─────────────────────────────────────────────────────────────┐
│  🔄 RTL Languages (Arabic, Hebrew)                          │
├─────────────────────────────────────────────────────────────┤
│  {                                                           │
│    "locale_code": "ar-SA",                                  │
│    "script": "Arabic",                                      │
│    "rtl": true,                     ← Important !           │
│    "text_direction": "RTL",         ← Important !           │
│    "technical_rules": {                                     │
│      "slug_format": "native_script_major",                  │
│      "mirror_ui_elements": true    ← Mirroring UI           │
│    }                                                         │
│  }                                                           │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  🈯 CJK Languages (Chinese, Japanese, Korean)                │
├─────────────────────────────────────────────────────────────┤
│  {                                                           │
│    "locale_code": "ja-JP",                                  │
│    "script": "CJK (Hiragana, Katakana, Kanji)",            │
│    "technical_rules": {                                     │
│      "slug_format": "native_script_major",                  │
│      "character_width": "full_width",                       │
│      "line_breaking": "CJK_compatible"                      │
│    }                                                         │
│  }                                                           │
└─────────────────────────────────────────────────────────────┘
```

---

## 2️⃣ DONNÉES CULTURELLES (cultural/*.json)

```
╔══════════════════════════════════════════════════════════════╗
║           SCHÉMA: Données Culturelles                       ║
╚══════════════════════════════════════════════════════════════╝
```

### Structure JSON

```json
{
  "locale_code": "fr-FR",           // ✅ REQUIS
  "locale_name": "French (France)", // ✅ REQUIS
  
  "cultural_values": [              // ✅ REQUIS - 5-10 valeurs
    "Savoir-vivre (etiquette)",
    "Rationalité et logique",
    "Sophistication et élégance",
    "Indépendance intellectuelle",
    "Critique constructive"
  ],
  
  "communication_style": {          // ✅ REQUIS
    "directness": "Medium (respectful but honest)",
    "formality": "High (formal for business/strangers)",
    "humor": "Intellectual, subtle irony",
    "personal_space": "Moderate",
    "greeting": "Handshake or kisses (cheek-to-cheek)"
  },
  
  "local_references": [             // ✅ REQUIS - 10-20 références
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
  
  "tone_examples": {                // ✅ REQUIS
    "formal": "Nous vous prions de bien vouloir...",
    "business": "Bonjour Madame/Monsieur, je me permets de...",
    "casual": "Salut ! Ça va ?",
    "friendly": "Hey, comment tu vas ?"
  },
  
  "adaptation_rules": {             // ✅ REQUIS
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
  
  "market_insights": {              // ⭕ OPTIONNEL
    "digital_adoption": "High",
    "preferred_platforms": ["Google", "YouTube", "Instagram"],
    "payment_methods": ["Credit Card", "PayPal", "Apple Pay"],
    "shopping_behavior": "Research-heavy, value quality"
  }
}
```

### Visualisation

```
┌──────────────────────────────────────────────────────────────┐
│  EXEMPLE COMPLET: fr-FR                                      │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  🎯 Valeurs culturelles (5):                                 │
│  ├─ Savoir-vivre                                             │
│  ├─ Rationalité                                              │
│  ├─ Sophistication                                           │
│  ├─ Indépendance intellectuelle                             │
│  └─ Critique constructive                                    │
│                                                               │
│  💬 Style de communication:                                   │
│  ├─ Directness: Medium                                       │
│  ├─ Formality: High                                         │
│  └─ Humor: Intellectual irony                                │
│                                                               │
│  📚 Références locales (15):                                  │
│  ├─ Révolution Française                                     │
│  ├─ Cuisine française                                        │
│  ├─ Tour Eiffel                                              │
│  └─ ... (12 autres)                                          │
│                                                               │
│  🎭 Exemples de ton (4):                                     │
│  ├─ Formal: "Nous vous prions..."                           │
│  ├─ Business: "Bonjour Madame..."                           │
│  ├─ Casual: "Salut ! Ça va ?"                               │
│  └─ Friendly: "Hey, comment tu vas ?"                       │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## 3️⃣ RÈGLES GLOBALES (rules/*.json)

### A. slug_rules.json

```json
{
  "rules": [
    {
      "id": "latin_simple",
      "name": "Simple Latin Characters Only",
      "locales": ["en-US", "en-GB", "fr-FR", "de-DE", "es-ES", ...],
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

### B. seo_rules.json

```json
{
  "locale_specific_rules": {
    "en-US": {
      "title_length": "50-60 chars",
      "meta_description": "150-160 chars",
      "h1_count": 1,
      "keyword_density": "0.5-2%",
      "focus_keywords": ["keyword1", "keyword2"],
      "search_volume_priority": "high",
      "intent": "commercial + informational"
    },
    "ja-JP": {
      "title_length": "30-40 chars",
      "meta_description": "100-120 chars",
      "special_notes": "CJK text takes less space"
    }
  }
}
```

### C. adaptation_rules.json

```json
{
  "content_adaptation": {
    "by_region": {
      "Europe": {
        "gdpr_compliance": true,
        "data_privacy_emphasis": true,
        "localization_depth": "high"
      },
      "Asia": {
        "mobile_first": true,
        "localization_depth": "critical"
      }
    },
    "content_types": {
      "landing_page": {
        "rtl_support": "required",
        "cultural_adaptation": "high"
      },
      "blog_post": {
        "cultural_adaptation": "medium"
      }
    }
  }
}
```

---

## 📏 Champs requis vs optionnels

```
╔══════════════════════════════════════════════════════════════╗
║                RÉCAPITULATIF DES CHAMPS                     ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  CONFIG (config/*.json)                                     ║
║  ✅ REQUIS:                                                 ║
║     ├─ locale_code, language, country                       ║
║     ├─ script, rtl, text_direction                          ║
║     ├─ timezone, currency                                   ║
║     └─ technical_rules.slug_format                          ║
║                                                              ║
║  ⭕ OPTIONNEL:                                               ║
║     ├─ date_format, time_format                             ║
║     ├─ keyboard_layout, voice_language                      ║
║     └─ geo_location, platform_availability                  ║
║                                                              ║
║  CULTURAL (cultural/*.json)                                 ║
║  ✅ REQUIS:                                                 ║
║     ├─ locale_code, locale_name                             ║
║     ├─ cultural_values (5-10 items)                         ║
║     ├─ communication_style                                  ║
║     ├─ local_references (10-20 items)                       ║
║     ├─ tone_examples                                        ║
║     └─ adaptation_rules                                     ║
║                                                              ║
║  ⭕ OPTIONNEL:                                               ║
║     └─ market_insights                                      ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 🔍 Validation

Les données sont validées automatiquement au chargement:

```
┌─────────────────────────────────────────────────────────────┐
│  CHECKLIST DE VALIDATION                                     │
├─────────────────────────────────────────────────────────────┤
│  ✅ Tous les champs requis présents                         │
│  ✅ Formats corrects (timezone IANA, currency ISO)          │
│  ✅ Valeurs cohérentes (rtl ↔ text_direction)              │
│  ✅ JSON syntaxe valide                                     │
│  ✅ Encodage UTF-8                                          │
└─────────────────────────────────────────────────────────────┘
```

---

```
╔══════════════════════════════════════════════════════════════╗
║  Structure des données conçue pour être claire,             ║
║  complète et facile à maintenir ! 📊                        ║
╚══════════════════════════════════════════════════════════════╝
```
