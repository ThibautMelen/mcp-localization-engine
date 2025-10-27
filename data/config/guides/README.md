# 📁 **CONFIG** - Technical Configuration Guide

> **🔧 PRODUCTION DATA** | Technical configuration for each locale

## 🎯 **Purpose**

Config files contain technical configuration data for each locale. They define:

✅ **Technical specifications** - Timezone, currency, encoding, keyboard layout  
✅ **Formatting rules** - Date format, time format, number separators  
✅ **Geographic data** - Region, coordinates, ISO codes  
✅ **Linguistic classification** - Cluster, family, script information  
✅ **Technical constraints** - URL encoding, text size, line height

## 📋 **Required Fields**

### **Metadata**
- `last_updated` - Date de dernière mise à jour (YYYY-MM-DD format)
- `data_quality_score` - Score de qualité des données (0-100)

### **Core Identification**
- `locale` - Identifiant BCP47 de la locale (ex: fr-FR, en-US)
- `language` - Nom complet de la langue (ex: French, English)
- `country` - Nom complet du pays (ex: France, United States)
- `country_code` - Code ISO du pays (ex: FR, US)
- `language_code` - Code ISO de la langue (ex: fr, en, nn, nb, zh, ar...)
- `script_code` - Code du script d'écriture (ex: Latn, Cyrl, Hira, Arab, Ethi, Deva)

### **Text Direction**
- `rtl` - Direction du texte de droite à gauche (boolean)
- `text_direction` - Direction du texte (LTR ou RTL)

### **Linguistic Classification**
- `content_group` - Groupe de gestion de contenu et fallback (peut différer du language_code)
- `is_group_primary` - Whether this is the primary locale for the content_group (boolean)
- `linguistic_family` - Linguistic family classification (e.g., `romance`, `germanic`)
- `language_family` - Language family (e.g., `Indo-European`)

### **Geographic Classification**
- `continent` - Geographic continent (e.g., `americas`, `europe`, `asia`, `africa`, `oceania`)
- `continent_region` - Continental region (e.g., `northern_america`, `western_europe`, `eastern_asia`, `eastern_africa`, `australasia`)

### **Regional Settings**
- `timezone` - Identifiant timezone IANA (ex: Europe/Paris)
- `currency` - Code devise ISO 4217 (ex: EUR, USD)
- `date_format` - Format de date (ex: DD/MM/YYYY, MM/DD/YYYY)
- `time_format` - Format d'heure (12h ou 24h)
- `decimal_separator` - Séparateur décimal (ex: , ou .)
- `thousands_separator` - Séparateur de milliers (ex: , ou espace)

### **Technical Specifications**
- `keyboard_layout` - Disposition clavier (ex: AZERTY, QWERTY)
- `slug_rule` - Règle de slug URL (ex: latin_simple, latin_extended, native_script_major, native_script_minor)

### **Geographic Data**
- `geo_location` - Informations géographiques détaillées
  - `region` - Région géographique (ex: Europe, Americas)
  - `sub_region` - Sous-région (ex: Western Europe, North America)
  - `iso_code` - Code ISO du pays (ex: FR, US)
  - `coordinates` - Coordonnées géographiques (latitude, longitude)

## 🔍 **Field Explanations**

### **Important Distinctions**

**`language_code` vs `content_group`**
- `language_code`: Code ISO de la langue (fr, en, nn, nb, zh, ar...)
- `content_group`: Groupe de gestion de contenu et fallback (peut différer du language_code)

**Exemples de différences :**
- `nn-NO` : `language_code: "nn"`, `content_group: "no"`
- `zh-CN` : `language_code: "zh"`, `content_group: "zh-cn"`
- `ar-SA` : `language_code: "ar"`, `content_group: "ar-sa"`

**`is_group_primary`**
- Indique si cette locale est la locale primaire du `content_group`
- Utilisé pour le fallback de contenu et la canonisation SEO
- Exemples : `en-US` est primaire du groupe `en`, `fr-FR` est primaire du groupe `fr`

**`linguistic_family` vs `language_family`**
- `linguistic_family`: Classification linguistique académique (romance, germanic, slavic...)
- `language_family`: Famille de langues plus large (Indo-European, Sino-Tibetan...)

## 📝 **File Naming Convention**

Files must be named using BCP47 locale codes:
- `fr-FR.json` - French (France)
- `en-US.json` - English (United States)
- `de-DE.json` - German (Germany)
- `ja-JP.json` - Japanese (Japan)

## 🔍 **Validation Checklist**

- [ ] All required fields are present
- [ ] Locale code matches filename
- [ ] Timezone is valid IANA identifier
- [ ] Currency code is valid ISO 4217
- [ ] Coordinates are valid latitude/longitude
- [ ] Boolean fields are true/false
- [ ] JSON syntax is valid
- [ ] Data quality score is between 0-100

## 🌍 **Examples**

### **French (France)**
```json
{
  "last_updated": "2025-01-11",
  "data_quality_score": 100,
  "locale": "fr-FR",
  "language": "French",
  "country": "France",
  "country_code": "FR",
  "language_code": "fr",
  "script_code": "Latn",
  "rtl": false,
  "text_direction": "LTR",
  "content_group": "fr",
  "is_group_primary": true,
  "linguistic_family": "romance",
  "language_family": "Indo-European",
  "continent": "europe",
  "continent_region": "western_europe",
  "timezone": "Europe/Paris",
  "currency": "EUR",
  "date_format": "DD/MM/YYYY",
  "time_format": "24h",
  "decimal_separator": ",",
  "thousands_separator": " ",
  "keyboard_layout": "AZERTY",
  "slug_rule": "latin_extended"
}
```

### **English (United States)**
```json
{
  "last_updated": "2025-01-11",
  "data_quality_score": 100,
  "locale": "en-US",
  "language": "English",
  "country": "United States",
  "country_code": "US",
  "language_code": "en",
  "script_code": "Latn",
  "rtl": false,
  "text_direction": "LTR",
  "content_group": "en",
  "is_group_primary": true,
  "linguistic_family": "germanic",
  "language_family": "Indo-European",
  "continent": "americas",
  "continent_region": "northern_america",
  "timezone": "America/New_York",
  "currency": "USD",
  "date_format": "MM/DD/YYYY",
  "time_format": "12h",
  "decimal_separator": ".",
  "thousands_separator": ",",
  "keyboard_layout": "QWERTY",
  "slug_rule": "latin_simple"
}
```

## 🚀 **Usage in AI Generation**

The AI uses config data to:
1. **Set correct timezone** for date/time operations
2. **Format numbers** with proper separators
3. **Choose appropriate keyboard layout** for input
4. **Determine text direction** for UI layout
5. **Apply slug rules** for URL generation
6. **Classify languages** by cluster and family
7. **Handle geographic data** for location-based features

## 📊 **Statistics**

### Distribution by Slug Rule
| Slug Rule | Count | Percentage | Description |
|-----------|-------|------------|-------------|
| `latin_simple` | 45 | 25.9% | ASCII conversion, no accents |
| `latin_extended` | 81 | 46.6% | Preserve accents and special characters |
| `native_script_major` | 48 | 27.5% | Use native script characters |
| **Total** | **174** | **100%** | |

### Distribution by Script Family
| Script Family | Count | Example Scripts | Languages |
|---------------|-------|------------------|-----------|
| Latin | 126 | `Latn` | English, French, Spanish, German, etc. |
| Cyrillic | 8 | `Cyrl` | Russian, Ukrainian, Bulgarian, Serbian |
| Arabic | 14 | `Arab` | Arabic, Persian, Urdu |
| CJK | 10 | `Hans`, `Hant`, `Hira`, `Hang` | Chinese, Japanese, Korean |
| Indic | 12 | `Deva`, `Beng`, `Gujr`, `Taml`, etc. | Hindi, Bengali, Gujarati, Tamil |
| Other | 4 | `Hebr`, `Grek`, `Thai`, `Geor` | Hebrew, Greek, Thai, Georgian |

### Distribution by Text Direction
| Direction | Count | Percentage | Scripts |
|-----------|-------|------------|---------|
| LTR (Left-to-Right) | 158 | 90.8% | All except Arabic & Hebrew |
| RTL (Right-to-Left) | 16 | 9.2% | Arabic (13), Persian (1), Hebrew (1), Urdu (1) |

### Distribution by Continent
| Continent | Count | Percentage | Top Countries |
|-----------|-------|------------|---------------|
| `europe` | ~80 | 46% | France, Germany, UK, Spain, Italy, Poland, Russia |
| `asia` | ~50 | 29% | India, China, Japan, Saudi Arabia, Thailand, Indonesia |
| `africa` | ~27 | 15% | South Africa, Nigeria, Kenya, Egypt, Morocco |
| `americas` | ~15 | 9% | USA, Canada, Mexico, Brazil, Argentina |
| `oceania` | ~2 | 1% | Australia, New Zealand |

### Distribution by Continental Region (Top 10)
| Region | Continent | Count | Example Locales |
|--------|-----------|-------|-----------------|
| `southern_asia` | Asia | ~15 | en-IN, hi-IN, bn-IN, pa-IN, ur-PK, en-PK |
| `western_europe` | Europe | ~12 | fr-FR, de-DE, nl-NL, fr-BE, de-AT, fr-CH |
| `western_africa` | Africa | ~10 | ha-NG, en-NG, fr-SN, fr-CI, fr-BF, fr-ML |
| `eastern_europe` | Europe | ~10 | ru-RU, pl-PL, cs-CZ, hu-HU, ro-RO, uk-UA |
| `northern_europe` | Europe | ~10 | en-GB, sv-SE, da-DK, fi-FI, nb-NO, ga-IE |
| `south_eastern_asia` | Asia | ~9 | th-TH, vi-VN, id-ID, ms-MY, tl-PH, km-KH |
| `southern_europe` | Europe | ~9 | es-ES, it-IT, el-GR, pt-PT, hr-HR, sl-SI |
| `eastern_asia` | Asia | ~8 | zh-CN, ja-JP, ko-KR, zh-TW, zh-HK, mn-MN |
| `western_asia` | Asia | ~8 | ar-SA, ar-AE, he-IL, tr-TR, ar-JO, ar-KW |
| `central_america` | Americas | ~7 | es-MX, es-GT, es-HN, es-CR, es-PA, es-SV |

## 🚀 **Use Cases**

### 1. URL Slug Generation
```javascript
// Example: Generate locale-specific URL slug
function generateSlug(text, locale) {
  const config = getLocaleConfig(locale);
  
  switch(config.slug_rule) {
    case 'latin_simple':
      return removeAccents(text).toLowerCase().replace(/\s+/g, '-');
    case 'latin_extended':
      return text.toLowerCase().replace(/\s+/g, '-');
    case 'native_script_major':
      return encodeURI(text.toLowerCase().replace(/\s+/g, '-'));
  }
}

// Usage examples:
generateSlug("café", "fr-FR")     // → "café"
generateSlug("café", "en-US")     // → "cafe"
generateSlug("مولد", "ar-SA")     // → "مولد"
```

### 2. RTL Layout Detection
```javascript
// Example: Determine if RTL layout is needed
function isRTL(locale) {
  const config = getLocaleConfig(locale);
  return config.rtl; // Direct boolean check
}

// Example: Apply RTL to document
function applyLocaleDirection(locale) {
  const config = getLocaleConfig(locale);
  document.documentElement.setAttribute('dir', config.rtl ? 'rtl' : 'ltr');
}

// Usage:
applyLocaleDirection('ar-SA'); // Sets dir="rtl"
applyLocaleDirection('en-US'); // Sets dir="ltr"
```

### 3. Font Selection
```javascript
// Example: Load appropriate font based on script
function loadFont(locale) {
  const config = getLocaleConfig(locale);
  
  const fontMap = {
    'Latn': 'Inter, sans-serif',
    'Arab': 'Noto Sans Arabic, sans-serif',
    'Cyrl': 'Roboto, sans-serif',
    'Hans': 'Noto Sans SC, sans-serif',
    'Hant': 'Noto Sans TC, sans-serif',
    'Deva': 'Noto Sans Devanagari, sans-serif',
    'Hira': 'Noto Sans JP, sans-serif',
    'Hang': 'Noto Sans KR, sans-serif'
  };
  
  return fontMap[config.script_code] || 'system-ui';
}

// Usage:
loadFont('zh-CN'); // → "Noto Sans SC, sans-serif"
loadFont('ar-SA'); // → "Noto Sans Arabic, sans-serif"
```

### 4. Geographic Targeting
```javascript
// Example: Get all locales for a specific region
function getLocalesByRegion(continent, region = null) {
  if (region) {
    return locales.filter(l => 
      l.continent === continent && l.continent_region === region
    );
  }
  return locales.filter(l => l.continent === continent);
}

// Usage examples:
getLocalesByRegion('europe') 
// → ['en-GB', 'fr-FR', 'de-DE', 'es-ES', 'it-IT', ...]

getLocalesByRegion('europe', 'western_europe')
// → ['fr-FR', 'de-DE', 'fr-BE', 'nl-NL', 'de-AT', 'de-CH', ...]

getLocalesByRegion('asia', 'south_eastern_asia')
// → ['th-TH', 'vi-VN', 'id-ID', 'ms-MY', 'tl-PH', ...]
```

### 5. Content Group Management
```javascript
// Example: Get all locales within a content group
function getContentGroupLocales(contentGroup) {
  return locales.filter(l => l.content_group === contentGroup);
}

// Example: Get primary locale for a content group
function getPrimaryLocale(contentGroup) {
  return locales.find(l => l.content_group === contentGroup && l.is_group_primary === true);
}

// Example: Get secondary locales in a content group
function getSecondaryLocales(contentGroup) {
  return locales.filter(l => l.content_group === contentGroup && l.is_group_primary === false);
}

// Usage examples:
getContentGroupLocales('es')
// → [es-MX, es-ES, es-AR, es-CO, es-CL, es-PE, ...]

getPrimaryLocale('es')
// → es-MX

getSecondaryLocales('ar')
// → [ar-AE, ar-BH, ar-DZ, ar-EG, ar-JO, ar-KW, ar-LB, ar-MA, ar-OM, ar-QA, ar-TN]
```

### 6. Content Fallback & Redirection
```javascript
// Example: Redirect to primary locale when content unavailable
function getFallbackLocale(requestedLocale) {
  const config = getLocaleConfig(requestedLocale);
  
  // If requested locale is primary, no fallback needed
  if (config.is_group_primary) {
    return requestedLocale;
  }
  
  // Otherwise, fallback to primary locale in same content group
  return getPrimaryLocale(config.content_group).locale;
}

// Example: SEO canonical URL generation
function getCanonicalLocale(locale) {
  const config = getLocaleConfig(locale);
  const primary = getPrimaryLocale(config.content_group);
  
  return {
    current: locale,
    canonical: primary.locale,
    needsCanonicalTag: !config.is_group_primary
  };
}

// Usage:
getFallbackLocale('es-AR') // Returns 'es-MX'
getCanonicalLocale('fr-CA')
// → {
//     current: 'fr-CA',
//     canonical: 'fr-FR',
//     needsCanonicalTag: true
//   }
```

## 📚 **Reference Standards**

- **BCP 47**: [Language tag specification](https://tools.ietf.org/html/bcp47)
- **IANA Timezones**: [Timezone database](https://www.iana.org/time-zones)
- **ISO 4217**: [Currency codes](https://www.iso.org/iso-4217-currency-codes.html)
- **ISO 639**: [Language codes](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes)
- **ISO 3166**: [Country codes](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)
- **ISO 15924**: [Script codes](https://en.wikipedia.org/wiki/ISO_15924)
- **UN M49**: [Geographic regions](https://unstats.un.org/unsd/methodology/m49/)
- **Unicode**: [Character encoding standards](https://unicode.org/)

---

*Last updated: 2025-01-11 | Version: 2.0 | Status: Production Ready*
