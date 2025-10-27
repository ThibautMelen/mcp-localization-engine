# 📁 **SLUG RULES** - Documentation

> **🔒 READ-ONLY** | Universal configuration - Same across all projects

## 🎯 **Purpose**

Slug rules define how URLs are generated for each locale. They determine:

✅ **Whether to keep or remove accents** - Diacritics management according to cultural context  
✅ **Which script to use** - Latin, Cyrillic, Han, Arabic, Devanagari, etc.  
✅ **How to romanize non-Latin characters** - Conversion to Latin alphabet  
✅ **Slug composition rules** - Structure, separators, length

**Communication Philosophy:** Modern, friendly, conversational tone inspired by Netflix, Spotify, Stripe, Canva, Starbucks. Professional yet human, clear yet warm. Works for all sectors: tech, finance, entertainment, sport, art, retail, education, health.  

## 📋 **The Three Slug Rules**

### 1. **`latin_simple.json`** - ASCII Simple
- **Target**: 45 locales using Latin script without diacritics
- **Character handling**: ASCII-only (removes all accents)
- **Examples**: `en-US`, `en-GB`, `en-AU`, `zh-CN`, `zh-HK`, `af-ZA`, `sw-KE`, `ht-HT`
- **Key features**: 
  - Converts `é` → `e`, `ñ` → `n`, `ü` → `u`, `ß` → `ss`
  - Ensures URL compatibility across all systems
  - Best for international audiences and technical contexts

**Example transformations:**
```
"custom-qr-code" → "custom-qr-code"
"weather" → "weather" 
"generator" → "generator"
"calculator" → "calculator"
```

### 2. **`latin_extended.json`** - Latin with Diacritics
- **Target**: 81 locales using Latin script with diacritics
- **Character handling**: Preserves accents and special characters
- **Culture**: Maintains linguistic authenticity
- **Examples**: `fr-FR`, `es-ES`, `de-DE`, `pt-PT`, `it-IT`, `cs-CZ`, `pl-PL`
- **Key features**:
  - Keeps `é`, `ñ`, `ü`, `ç`, `à`, `è`, `ù`, `ß` → `ss` only
  - Preserves cultural and linguistic identity
  - Better for native speakers

**Example transformations:**
```
"weather" → "météo" (with accents)
"generator" → "générateur" (with accents)
"translation" → "traduction" (with accents)
"calculator" → "calculatrice" (with accents)
```

### 3. **`native_script_major.json`** - Native Scripts
- **Target**: 48 locales using non-Latin scripts
- **Character handling**: Uses native characters with transcription/translation
- **Examples**: `ja-JP`, `ko-KR`, `zh-TW`, `ar-SA`, `hi-IN`, `th-TH`, `ru-RU`
- **Key features**:
  - Translates terms to native script (not romanization)
  - Preserves brands with native transcriptions
  - Maintains cultural authenticity

**Example transformations:**
```
"weather" → "天気" (Japanese), "날씨" (Korean), "طقس" (Arabic)
"generator" → "生成器" (Chinese), "генератор" (Russian), "जेनरेटर" (Hindi)
"instagram" → "インスタグラム" (Japanese), "인스타그램" (Korean), "إنستغرام" (Arabic)
```

## 🔧 **Technical Implementation**

### **Character Mapping Examples**
```json
{
  "latin_simple": {
    "é": "e", "è": "e", "ê": "e", "ë": "e",
    "à": "a", "á": "a", "â": "a", "ã": "a", "ä": "a",
    "ñ": "n", "ç": "c", "ü": "u", "ö": "o", "ß": "ss"
  },
  "latin_extended": {
    "é": "é", "è": "è", "ê": "ê", "ë": "ë",
    "à": "à", "á": "á", "â": "â", "ã": "ã", "ä": "ä",
    "ñ": "ñ", "ç": "ç", "ü": "ü", "ö": "ö", "ß": "ss"
  },
  "native_script_major": {
    "ひらがな": "hiragana", "カタカナ": "katakana",
    "한글": "hangeul", "汉字": "hanzi", "العربية": "arabic"
  }
}
```

### **Slug Composition Rules**
1. **Length**: Maximum 80 characters for SEO
2. **Separators**: Hyphens (-) for word separation
3. **Case**: Lowercase only
4. **Special characters**: Removed or converted
5. **Numbers**: Preserved when meaningful

### **Fallback Strategy**
- **Primary**: Use native script if supported
- **Secondary**: Use romanized version
- **Tertiary**: Use ASCII fallback

## 📊 **Locale Distribution**

| Rule Type | Locales Count | Percentage | Examples |
|-----------|---------------|------------|----------|
| `latin_simple` | 45 locales | 26% | en-US, en-GB, zh-CN, zh-HK, af-ZA, sw-KE |
| `latin_extended` | 81 locales | 47% | fr-FR, es-ES, de-DE, pt-PT, it-IT, cs-CZ |
| `native_script_major` | 48 locales | 27% | ja-JP, ko-KR, ar-SA, hi-IN, ru-RU, th-TH |

**Total**: 174 locales covered

## 🚀 **Usage in AI Generation**

The AI uses these rules to:
1. **Generate appropriate URLs** for each locale
2. **Maintain cultural authenticity** while ensuring technical compatibility
3. **Provide fallback options** for complex scripts
4. **Optimize for SEO** with proper slug structure

## 📝 **File Structure**
```
slug_rule/
├── _README/
│   ├── README.md (this file)
│   ├── locale_slug_mapping_174.csv
│   └── slug_rules_summary.csv
├── dist/
│   ├── latin_simple.json
│   ├── latin_extended.json
│   └── native_script_major.json
```

### 📄 **CSV Mapping File**

The `locale_slug_mapping_174.csv` file contains the simplified mapping with only essential columns:

```csv
locale,slug_rule
```

**CSV Columns:**
- `locale` : BCP47 identifier (ex: `fr-FR`, `en-US`, `ar-SA`)
- `slug_rule` : Slug generation rule (ex: `latin_simple`, `latin_extended`, `native_script_major`)

**Example rows:**
```csv
en-US,latin_simple
en-GB,latin_simple
en-AU,latin_simple
fr-FR,latin_extended
fr-CA,latin_extended
es-MX,latin_extended
es-ES,latin_extended
ar-SA,native_script_major
ar-EG,native_script_major
ja-JP,native_script_major
zh-CN,latin_simple
zh-TW,native_script_major
he-IL,native_script_major
fa-IR,native_script_major
pt-BR,latin_extended
pt-PT,latin_extended
```

### 📊 **CSV Summary File**

The `slug_rules_summary.csv` file contains a complete summary of the 3 slug rules:

```csv
rule_id,rule_name,locales_count,percentage,script_type,diacritics_handling,char_replacements,space_replacement,max_length,preserve_technical_caps,keep_diacritics,remove_stopwords,brand_handling,examples
```

**Summary columns:**
- `rule_id` : Rule identifier (ex: `latin_simple`, `latin_extended`, `native_script_major`)
- `rule_name` : Descriptive rule name
- `locales_count` : Number of locales using this rule
- `percentage` : Coverage percentage
- `script_type` : Script type used
- `diacritics_handling` : Diacritics management
- `char_replacements` : Character replacement rules
- `space_replacement` : Space replacement character
- `max_length` : Maximum slug length
- `preserve_technical_caps` : Technical caps preservation
- `keep_diacritics` : Diacritics conservation
- `remove_stopwords` : Stopwords removal
- `brand_handling` : Brand management
- `examples` : Examples of locales using this rule

## 🌍 **Geographic Coverage**

**Distribution by rule type:**
- **`latin_simple`**: 45 locales (26%) - Latin scripts without diacritics
- **`latin_extended`**: 81 locales (47%) - Latin scripts with diacritics
- **`native_script_major`**: 48 locales (27%) - Non-Latin scripts (Arabic, Cyrillic, Han, etc.)

**Geographic distribution:**
- **Europe**: ~80 locales (46%)
- **Asia**: ~50 locales (29%)
- **Africa**: ~27 locales (15%)
- **Americas**: ~15 locales (9%)
- **Oceania**: ~2 locales (1%)

## 🔍 **Validation Checklist**

- [x] All 174 locales are covered
- [x] Character mappings are complete
- [x] Fallback strategies are defined
- [x] SEO optimization rules are applied
- [x] Cultural authenticity is maintained
- [x] Technical compatibility is ensured

## 🛠️ **Implementation Examples**

### **Basic Usage**
```javascript
// Get slug rule for a locale
const slugRule = getSlugRule('fr-FR'); // Returns 'latin_extended'
const config = loadSlugConfig(slugRule);

// Generate slug
const slug = generateSlug('Générateur de QR Code', config);
// Result: "générateur-de-qr-code"
```

### **Advanced Usage**
```javascript
// Handle different script types
const locales = ['en-US', 'fr-FR', 'ja-JP', 'ar-SA'];

locales.forEach(locale => {
  const rule = getSlugRule(locale);
  const config = loadSlugConfig(rule);
  
  console.log(`${locale}: ${rule}`);
  // en-US: latin_simple
  // fr-FR: latin_extended  
  // ja-JP: native_script_major
  // ar-SA: native_script_major
});
```

## 📚 **Additional Resources**

- **Character Encoding**: UTF-8 normalization (NFC)
- **SEO Best Practices**: 80 character limit, hyphen separation
- **Cultural Considerations**: Preserve linguistic authenticity
- **Technical Compatibility**: ASCII fallbacks for complex scripts

## 🔄 **Maintenance**

This configuration is **READ-ONLY** and should not be modified without:
1. **Cultural validation** by native speakers
2. **Technical testing** across all target locales
3. **SEO impact analysis** for existing URLs
4. **Stakeholder approval** for any changes

---

*Last updated: 2025-01-11 | Version: 1.0 | Status: Production Ready*