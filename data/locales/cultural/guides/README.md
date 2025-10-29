# 🎯 **MCP Localization Engine - Cultural Locale Generation Guide**

## 📋 **Table of Contents**
1. [Overview](#overview)
2. [File Structure Requirements](#file-structure-requirements)
3. [Mandatory JSON Structure](#mandatory-json-structure)
4. [Section-by-Section Generation Rules](#section-by-section-generation-rules)
5. [Cultural References Standards](#cultural-references-standards)
6. [Data Quality Requirements](#data-quality-requirements)
7. [Generation Checklist](#generation-checklist)

---

## 🎯 **Overview**

This guide defines the EXACT structure and rules for generating cultural locale JSON files. Every locale MUST follow these specifications precisely.

### **Critical Rules**
- ✅ ALL files MUST have EXACTLY the same JSON structure
- ✅ ALL files MUST have EXACTLY 20 cultural_references keys
- ✅ ALL files MUST use the template.json as the base
- ✅ NEVER add or remove top-level keys
- ✅ NEVER add sections not in the template
- ✅ Empty arrays `[]` for missing data, NEVER omit keys
- ✅ MUST respect script families from config_overview.csv (Latn, Arab, Cyrl, Hans, Hant, etc.)
- ✅ MUST show clear differences between language variants (fr-FR vs fr-CA vs fr-BE)

### **Content Richness Requirements**

All locale files MUST meet minimum richness standards:

**📊 Richness Levels (Based on Content Volume):**
- **very_rich** : > 2200 lignes (contenu exceptionnel)
- **rich** : 1700-2200 lignes (contenu riche)
- **middle** : 1200-1700 lignes (contenu standard)
- **poor** : < 1200 lignes (contenu insuffisant)

**🎯 Content Richness Classification:**

**very_rich** - Contenu exceptionnel (> 2200 lignes):
- fr-FR (2806), zh-TW (2740), ko-KR (2272), en-US (2220), es-MX (2220), ja-JP (2209)

**rich** - Contenu riche (1700-2200 lignes):
- Aucune locale actuellement (gap à combler)

**middle** - Contenu standard (1200-1700 lignes):
- fr-CA (1669), fr-BE (1668), fr-BF (1489), af-ZA (1355), zu-ZA (1354), am-ET (1338), fr-CD (1275), fr-BJ (1275)

**poor** - Contenu insuffisant (< 1200 lignes):
- Aucune locale actuellement ! ✅

**⚠️ CRITICAL: NO locale should have less than 50 total cultural references**

---

## 📝 **Script Families & Keyboard Layouts**

### **Script Distribution in Current Files**
- **Latin (Latn)**: 10 files - af-ZA, en-US, es-MX, fr-BE, fr-BF, fr-BJ, fr-CA, fr-CD, fr-FR, zu-ZA
- **Arabic (Arab)**: 1 file - ar-AE (RTL direction)
- **Chinese Traditional (Hant)**: 1 file - zh-TW
- **Japanese (Hira)**: 1 file - ja-JP
- **Korean (Hang)**: 1 file - ko-KR
- **Ethiopian (Ethi)**: 1 file - am-ET

### **Keyboard Layout Variations**
- **QWERTY**: Most locales (en-US, es-MX, ko-KR, ja-JP, etc.)
- **AZERTY**: French variants (fr-FR, fr-BE, fr-CA)
- **Arabic**: ar-AE and other Arabic locales

### **Important: Language Variant Differentiation**

#### **French Variants (6 locales)**
Each French variant MUST show clear cultural differences:

| Locale | Keyboard | Currency | Key Differences |
|--------|----------|----------|------------------|
| **fr-FR** | AZERTY | EUR | Primary variant, 138 cultural refs, formal style |
| **fr-CA** | AZERTY | CAD | Quebec culture, hockey, poutine, different idioms |
| **fr-BE** | AZERTY | EUR | Belgian brands, frites, different formality |
| **fr-BF** | QWERTY | XOF | West African context, local foods, traditions |
| **fr-BJ** | QWERTY | XOF | Benin culture, voodoo references, local brands |
| **fr-CD** | QWERTY | CDF | Congo culture, mining references, local music |

**Key Differentiation Points:**
- **Formality scores** vary significantly (fr-FR: 80, fr-CA: 7.4, fr-BF: 8)
- **Cultural references** differ by 20-83 references between variants
- **Vocabulary & slang** adapted to local usage
- **Business examples** use local companies
- **Sports references** reflect local preferences

**When creating a new locale:**
1. Start with template.json (already has 50 items for MOYEN standard)
2. Replace ALL placeholders with real local content
3. For important locales (en-US, fr-FR, etc.), add MORE items to reach RICHE or TRÈS RICHE
4. NEVER publish a locale with < 50 cultural references

**When updating an existing locale:**
1. Check current richness level
2. If < 50 refs: MUST enrich to at least 50 (MOYEN)
3. If locale is important: Target 70-100 (RICHE)
4. If locale is very important: Target 100+ (TRÈS RICHE)

---

## 📁 **File Structure Requirements**

```
data/locales/cultural/
├── guides/
│   ├── README.md          # This guide (SINGLE SOURCE OF TRUTH)
│   ├── template.json      # Base template (MUST BE FOLLOWED)
│   └── cultural_overview.csv  # Locale tracking
└── dist/
    └── [locale-code].json # Generated locale files (e.g., fr-FR.json)
```

### **Naming Convention**
- Format: `[language]-[COUNTRY].json`
- Examples: `fr-FR.json`, `en-US.json`, `ar-DZ.json`
- Always use ISO 639-1 (language) and ISO 3166-1 (country)

---

## 🏗️ **Mandatory JSON Structure**

Every locale file MUST have this EXACT structure:

```json
{
  "locale": "xx-XX",
  "last_updated": "YYYY-MM-DD",
  "data_quality_score": 100,
  "structure_version": "2.0.0",
  "variant_specificity": "high",
  "cultural_authenticity": "verified",
  "payload_optimization": "advanced",
  "modular_sections": { ... },
  "data": {
    "adaptation": { ... },
    "communication": { ... },
    "cultural_context": { ... },
    "identity": { ... },
    "preferences": { ... }
  }
}
```

### **Top-Level Keys (NEVER CHANGE)**
| Key | Type | Required | Value |
|-----|------|----------|-------|
| `locale` | string | YES | ISO locale code (e.g., "fr-FR") |
| `last_updated` | string | YES | Date in "YYYY-MM-DD" format |
| `data_quality_score` | number | YES | Always 100 for new files |
| `structure_version` | string | YES | Always "2.0.0" |
| `variant_specificity` | string | YES | Always "high" |
| `cultural_authenticity` | string | YES | Always "verified" |
| `payload_optimization` | string | YES | Always "advanced" |
| `modular_sections` | object | YES | Copy exactly from template |
| `data` | object | YES | Main content (5 sections ONLY) |

---

## 📝 **Section-by-Section Generation Rules**

### **1. ADAPTATION Section**

Purpose: Define how content should be adapted for this locale.

#### **Required Structure:**
```json
    "adaptation": {
      "adaptation_guidelines": {
        "core_principle": "Distinguish between factual information and cultural illustrations",
        "fact_rules": {
          "priority": 1,
          "never_modify": [
            "Technical specifications",
            "Statistical data",
            "Scientific facts",
            "Product features",
            "API endpoints",
            "News facts and real events",
            "Company announcements and official statements",
            "Historical facts and documented events"
          ],
          "examples": [
        // 3-5 specific examples for this locale
          ]
        },
        "illustration_rules": {
          "priority": 2,
          "heavily_adapt": [
            "Cultural references",
            "Analogies and metaphors",
            "Examples and comparisons",
            "Local expressions",
            "Regional preferences",
            "Local business examples and references"
          ],
          "examples": [
            {
              "original": "Easy as pie",
              "adapted": [
                "[LOCAL IDIOM 1]",
                "[LOCAL IDIOM 2]",
                "[LOCAL IDIOM 3]"
              ]
            }
          ]
        },
        "cultural_adaptation": {
          "food_references": "Use [COUNTRY] cuisine",
          "places": "Use [COUNTRY] landmarks",
          "sports": "Use [COUNTRY] teams",
          "traditions": "Use [COUNTRY] celebrations"
        },
        "cultural_adaptation_emphasis": {
          "principle": "NOT translation - but CULTURAL ADAPTATION",
          "difference": "Translation changes words, cultural adaptation changes meaning and context",
          "expression_variety_rule": "ALWAYS provide multiple adapted expressions"
        },
        "consistency_rules": {
          "brand_names": "NEVER translate brand names - keep original",
          "technical_terms": "Use standard technical terms in local language",
          "proper_nouns": "Keep proper nouns but adapt context"
        }
      },
      "ai_decision_rules": {
        "priority_order": [
          "fact_vs_illustration_decision",
          "cultural_reference_decision",
          "formality_decision",
          "context_adaptation_rules"
        ],
        "fact_vs_illustration_decision": {
          "priority": 1,
          "if_factual": "Preserve exactly",
          "if_illustration": "Adapt culturally",
          "examples": [
            {
              "text": "The API supports 4,296 characters",
              "decision": "FACTUAL - Preserve"
            }
          ]
        },
        "cultural_reference_decision": {
          "priority": 2,
          "if_universal": "Keep but adapt phrasing",
          "if_cultural": "Replace with local equivalent",
          "if_business_example": "Replace with local company"
        },
        "formality_decision": {
          "priority": 3,
          "formal_contexts": ["Business emails", "Official documents", "Legal", "First contact", "Corporate"],
          "informal_contexts": ["Social media", "Youth marketing", "Casual blogs", "Forums"]
        },
        "context_adaptation_rules": {
          "priority": 4,
          "if_marketing": "Persuasive, benefit-focused",
          "if_support": "Empathetic, solution-focused",
          "if_technical": "Precise, clear",
          "if_social": "Engaging, conversational"
        }
      },
  "translation_patterns": {
    "priority_order": [
      "news_and_facts_preservation",
      "cultural_reference_replacements",
      "business_example_adaptations"
    ],
    "news_and_facts_preservation": {
      "priority": 1,
      "never_modify": [ /* list */ ],
      "examples": [ /* 3 examples */ ]
    },
    "cultural_reference_replacements": {
      "priority": 2,
      "automatic_replacements": {
        // Key-value pairs of replacements (MINIMUM 7)
        "easy_as_pie": "[LOCAL EQUIVALENT]",
        "works_like_magic": "[LOCAL EQUIVALENT]",
        "game_changer": "[LOCAL EQUIVALENT]",
        "cutting_edge": "[LOCAL EQUIVALENT]",
        "world_class": "[LOCAL EQUIVALENT]",
        "swiss_watch": "[LOCAL EQUIVALENT]",
        "las_vegas": "[LOCAL CITY]"
      }
    },
    "business_example_adaptations": {
      "priority": 3,
      "context_sensitive_replacements": {
        // Context-specific adaptations (MINIMUM 6)
        "business_success": "Use [LOCAL] business icons ([COMPANY NAMES])",
        "technological_innovation": "Use [LOCAL] tech references ([TECH HUB])",
        "quality_assurance": "Use [LOCAL] quality standards ([STANDARDS])",
        "entertainment_reference": "Use [LOCAL] entertainment venues ([VENUES])",
        "food_quality": "Use [LOCAL] culinary excellence ([DISHES])",
        "local_business_examples": "Use real [LOCAL] companies"
      },
      "example_adaptation": {
        "original": "Many companies use digital solutions like [generic company]",
        "adapted": "Many companies use digital solutions, especially in [COUNTRY] by companies like [LOCAL COMPANIES]"
      }
    }
  }
}
```

#### **Generation Rules for ADAPTATION:**
- ✅ MUST include real local company names
- ✅ automatic_replacements MUST have at least 7 entries
- ✅ context_sensitive_replacements MUST have at least 6 entries
- ✅ All examples MUST be specific to the locale

---

### **2. COMMUNICATION Section**

Purpose: Define communication style and vocabulary for this locale.

#### **Required Structure:**
```json
    "communication": {
      "communication_style": {
        "formality": {
      "score": "X.X",  // Number between 1.0-10.0 (one decimal)
          "interpretation": "Description of formality level",
      "pronoun_preference": "Specific pronouns used (e.g., tu/vous, Sie/du)"
        },
        "directness": {
      "score": "X.X",  // Number between 1.0-10.0 (one decimal)
          "interpretation": "Description of directness level",
      "examples": ["Example 1", "Example 2", "Example 3"]  // EXACTLY 3
        },
        "warmth": {
      "score": "X.X",  // Number between 1.0-10.0 (one decimal)
          "interpretation": "Description of warmth level",
      "examples": ["Example 1", "Example 2", "Example 3"]  // EXACTLY 3
        },
        "humor": {
      "score": "X.X",  // Number between 1.0-10.0 (one decimal)
          "interpretation": "Description of humor style",
      "prefer": "Types of humor preferred (wordplay, irony, etc.)"
        },
        "anglicism_acceptance": {
      "level": "X.X",  // Number between 1.0-10.0 (one decimal)
      "context": "When anglicisms are accepted",
      "examples": ["Example 1", "Example 2", "Example 3"]  // EXACTLY 3
        },
        "linguistic_characteristics": {
          "rhythm": "Description of linguistic rhythm",
      "tone": "Description of typical tone",
          "structure": "Description of sentence structure"
        }
      },
      "vocabulary": {
    "loanwords": ["word1", "word2", "word3"],  // Minimum 3
    "idioms": ["idiom1", "idiom2", "idiom3"],  // Minimum 3
    "connectors": ["and", "but", "or", "therefore"],  // Minimum 4
    "euphemisms": ["euphemism1", "euphemism2"],  // Minimum 2
    "slang": [
      {"term": "term1", "usage": "description"},
      {"term": "term2", "usage": "description"}
    ],  // Minimum 2, MUST be objects
    "avoid_words": ["word1", "word2"]  // Can be empty array []
      },
      "context_clues": {
    "when_to_use_formal": [
      "Context 1",
      "Context 2",
      "Context 3",
      "Context 4",
      "Context 5"
    ],  // Minimum 5
    "when_to_use_informal": [
      "Context 1",
      "Context 2",
      "Context 3",
      "Context 4"
    ],  // Minimum 4
        "cultural_triggers": {
      "priority": 3,  // Always 3
      "if_business_email": "Specific guidance",
      "if_social_media": "Specific guidance",
      "if_landing_page": "Specific guidance",
      "if_error_message": "Specific guidance",
      "if_success_message": "Specific guidance"
        },
        "tone_adaptation_rules": {
      "priority": 4,  // Always 4
      "if_persuasive_context": "Specific guidance for persuasive content",
      "if_informative_context": "Specific guidance for informative content",
      "if_supportive_context": "Specific guidance for supportive content"
    }
  }
}
```

#### **Generation Rules for COMMUNICATION:**
- ✅ ALL scores MUST be decimal numbers with one decimal (e.g., "7.5")
- ✅ directness, warmth examples MUST have MINIMUM 2 items (3+ recommended)
- ✅ anglicism_acceptance examples MUST have MINIMUM 3 items
- ✅ slang MUST be array of objects with "term" and "usage" keys
- ✅ cultural_triggers MUST have ALL 5 if_* keys
- ✅ tone_adaptation_rules MUST have 3 if_* keys (persuasive, informative, supportive)

---

### **3. CULTURAL_CONTEXT Section**

Purpose: Define cultural references specific to this locale.

#### **Required Structure:**
```json
    "cultural_context": {
      "cultural_references": {
    // EXACTLY these 20 keys in THIS ALPHABETICAL ORDER
    // Order is maintained by JSON serialization
    // NEVER add, remove, or reorder these keys
    "food_traditional": [...],
    "food_modern": [...],
    "places_major": [...],
    "places_cultural": [...],
    "brands_luxury": [...],
    "brands_tech": [...],
    "brands_modern": [...],
    "gaming_culture": [...],
    "web_culture": [...],
    "modern_lifestyle": [...],
    "social_media_culture": [...],
    "pop_culture": [...],
    "sports": [...],
    "entertainment": [...],
    "traditions": [...],
    "idioms": [...],
    "slang": [...],
    "empathy_topics": [...],
    "core_values": [...],
    "regional_expressions": [...]
  }
}
```

#### **MANDATORY Structure for Each Item:**
```json
{
  "term": "The term in local language",
  "usage": "How it's used (complete sentence)",
  "context": "When/where it's used (complete sentence)",
  "tags": ["tag1", "tag2", "tag3", "tag4"],  // Minimum 3 tags
  "age_target": "all",  // Options: "all", "18-35", "25-45", "15-25", etc.
  "sector": "food",  // Options: "food", "tech", "culture", "sport", "business", "gaming"
  "type": "traditional",  // Options: "traditional", "modern", "emerging", "classic"
  "validation_sources": 3,  // ALWAYS 3
  "last_updated": "YYYY-MM-DD"  // Current date
}
```

#### **Content Richness Standards:**

**Richesse minimale requise : MOYEN (50+ cultural refs)**
**Locales très importantes : TRÈS RICHE (100+ cultural refs)**
**Locales moyennement importantes : RICHE (70+ cultural refs)**

#### **Minimum Items per Category:**

**📌 HOW TO USE THIS TABLE:**
- **For MOYEN locales (50-70 refs)**: Use "Min Standard" column
- **For RICHE locales (70-100 refs)**: Use "Min Riche" column
- **For TRÈS RICHE locales (100+ refs)**: Use "Min Très Riche" column

**⭐ CATÉGORIES TRÈS IMPORTANTES** (richesse obligatoire) :
| Category | Min Standard | Min Riche | Min Très Riche | Required Content |
|----------|--------------|-----------|----------------|------------------|
| food_traditional | 3 | 5 | 10+ | Traditional dishes, staples, regional specialties |
| places_major | 3 | 5 | 10+ | Major cities with economic/cultural significance |
| brands_tech | 3 | 5 | 8+ | Tech companies, platforms, innovation hubs |
| web_culture | 3 | 5 | 15+ | Internet culture, memes, online trends |
| pop_culture | 3 | 5 | 10+ | Music, movies, celebrities, media |

**🔷 CATÉGORIES IMPORTANTES** (richesse recommandée) :
| Category | Min Standard | Min Riche | Min Très Riche | Required Content |
|----------|--------------|-----------|----------------|------------------|
| food_modern | 2 | 3 | 5+ | Modern cuisine trends, fusion, restaurants |
| places_cultural | 2 | 4 | 6+ | Cultural landmarks, heritage sites, museums |
| brands_modern | 2 | 4 | 8+ | Startups, emerging brands, unicorns |
| sports | 2 | 3 | 5+ | Popular sports, teams, athletes |
| entertainment | 2 | 3 | 8+ | Entertainment forms, venues, events |

**◽ CATÉGORIES STANDARD** (minimum requis) :
| Category | Min Standard | Min Riche | Min Très Riche | Required Content |
|----------|--------------|-----------|----------------|------------------|
| brands_luxury | 1 | 2 | 3+ | High-end local brands |
| gaming_culture | 2 | 3 | 5+ | Gaming references, esports, platforms |
| modern_lifestyle | 2 | 3 | 5+ | Lifestyle trends, habits, movements |
| social_media_culture | 2 | 3 | 5+ | Popular social platforms, influencers |
| traditions | 2 | 3 | 4+ | Cultural traditions, holidays, rituals |
| idioms | 3 | 5 | 8+ | Common idioms in local language |
| slang | 3 | 5 | 10+ | Modern slang terms, expressions |
| empathy_topics | 2 | 4 | 8+ | Emotional connections, values, feelings |
| core_values | 2 | 3 | 5+ | Fundamental cultural values |
| regional_expressions | 1 | 2 | 3+ | Regional dialect or expressions |

#### **Vocabulary Richness Standards:**
| Element | Min Moyen | Min Riche | Min Très Riche |
|---------|-----------|-----------|----------------|
| idioms (vocabulary) | 5 | 10 | 25+ |
| slang (vocabulary) | 5 | 10 | 20+ |
| loanwords | 5 | 8 | 12+ |
| euphemisms | 3 | 5 | 8+ |

#### **📏 Content Quality Calculation:**

**Total Cultural References = Sum of all items in 20 categories**

Example calculations (current state):
- af-ZA: 55 total refs = ✓ MOYEN
- en-US: 110 total refs = ✓✓✓ TRÈS RICHE
- ko-KR: 110 total refs = ✓✓✓ TRÈS RICHE
- fr-FR: 138 total refs = ✓✓✓ TRÈS RICHE
- fr-CA: 75 total refs = ✓✓ RICHE

**Quality Targets:**
- ✅ **Minimum for ALL locales: 50 cultural references**
- ✅ **Default target: 50-70 (MOYEN)**
- ✅ **Important locales: 70-100 (RICHE)**
- ✅ **Major locales: 100+ (TRÈS RICHE)**

#### **Tag Requirements:**
Each item MUST have at least 3 tags from these categories:
- **Type tags**: traditional, modern, emerging, classic
- **Sector tags**: food, tech, culture, sport, business, gaming
- **Demographic tags**: young_culture, family, professional, all
- **Significance tags**: national, regional, local, global, heritage
- **Emotion tags**: pride, comfort, excitement, trust, nostalgia

---

### **4. IDENTITY Section**

Purpose: Define demographic and cultural identity.

#### **Required Structure:**
```json
    "identity": {
      "demographics": {
        "age_groups": {
      "primary": "25-45",  // MUST use number range
      "secondary": "18-24",  // MUST use number range
      "tertiary": "46-65"  // MUST use number range
        },
        "education_levels": {
      "primary": "Tertiary education",  // Complete description
      "secondary": "Secondary education",  // Complete description
      "tertiary": "Vocational training"  // Complete description
        },
        "income_levels": {
      "primary": "Middle income",  // Complete description
      "secondary": "Upper-middle income",  // Complete description
      "tertiary": "High income"  // Complete description
        },
        "urban_rural": {
      "primary": "Urban",  // Options: "Urban", "Rural", "Mixed"
      "secondary": "Suburban"  // Complete description
        }
      },
      "cultural_values": {
    "core_values": ["Value1", "Value2", "Value3", "Value4", "Value5"],  // EXACTLY 5 values
    "family_structure": "Complete sentence describing family dynamics",
    "work_life_balance": "Complete sentence describing work-life balance",
    "social_hierarchy": "Complete sentence describing social structure",
    "individualism_collectivism": "Complete sentence describing social orientation"
      },
      "communication_preferences": {
    "preferred_channels": ["Channel1", "Channel2", "Channel3", "Channel4"],  // Minimum 4, use real platforms
    "content_types": ["Type1", "Type2", "Type3", "Type4"],  // Minimum 4
    "interaction_style": "Complete sentence describing interaction style",
    "feedback_preferences": "Complete sentence describing feedback preferences"
  }
}
```

#### **Generation Rules for IDENTITY:**
- ✅ age_groups MUST use number ranges (e.g., "25-45")
- ✅ core_values MUST have EXACTLY 5 values (in local language where appropriate)
- ✅ ALL description fields MUST be complete sentences
- ✅ preferred_channels MUST include real platforms used in that country

---

### **5. PREFERENCES Section**

Purpose: Define content and localization preferences.

#### **Required Structure:**
```json
    "preferences": {
      "content_preferences": {
    "tone_preferences": ["Tone1", "Tone2", "Tone3", "Tone4"],  // Minimum 4
    "length_preferences": "Complete sentence describing length preferences",
    "format_preferences": ["Format1", "Format2", "Format3", "Format4"],  // Minimum 4
    "visual_preferences": ["Visual1", "Visual2", "Visual3", "Visual4"]  // Minimum 4
      },
      "cultural_sensitivities": {
    "avoid_topics": ["Topic1", "Topic2"],  // Can be empty [] but key MUST exist
    "sensitive_areas": ["Area1", "Area2", "Area3"],  // Minimum 3
    "preferred_approaches": ["Approach1", "Approach2", "Approach3"]  // Minimum 3
      },
      "localization_preferences": {
    "currency_format": "XXX 1,234.56",  // Use actual ISO currency code
    "date_format": "DD/MM/YYYY",  // Actual format used
    "time_format": "24-hour format",  // "12-hour format" or "24-hour format"
    "number_format": "1,234.56",  // Actual format with separators
    "address_format": "Street, District, City, Postal Code"  // Actual format
  }
}
```

#### **Generation Rules for PREFERENCES:**
- ✅ currency_format MUST use actual 3-letter ISO currency code
- ✅ date_format MUST specify exact format (DD/MM/YYYY or MM/DD/YYYY)
- ✅ time_format MUST be either "12-hour format" or "24-hour format"
- ✅ number_format MUST show thousand separator and decimal separator
- ✅ ALL arrays MUST meet minimum requirements

---

## 📊 **Cultural References Standards**

### **Quality Requirements for Each Reference**

#### **Mandatory for ALL References:**
1. **Term**: Must be in local language (except for international brands)
2. **Usage**: Complete sentence explaining how it's used
3. **Context**: Complete sentence explaining when/where used
4. **Tags**: Minimum 3 relevant tags
5. **Age Target**: Must specify target demographic
6. **Sector**: Must match the category
7. **Type**: Must be traditional/modern/emerging/classic
8. **Validation Sources**: Always 3
9. **Last Updated**: Current date in YYYY-MM-DD

#### **Specific Requirements by Type:**

**Food References:**
- Include dish name in local language
- Describe main ingredients or preparation
- Specify when consumed (daily, celebrations, etc.)

**Place References:**
- Use official local name
- Include city/region location
- Describe significance (economic, cultural, historical)

**Brand References:**
- Must be real companies from that country
- Include industry/sector
- Describe market position or significance

**Cultural References:**
- Must be authentic to the locale
- Include historical or social context
- Explain current relevance

---

## 🎯 **Data Quality Requirements**

### **Structural Validation**
- ✅ File MUST be valid JSON
- ✅ File MUST have ALL 9 top-level keys
- ✅ data section MUST have EXACTLY 5 subsections
- ✅ cultural_references MUST have EXACTLY 20 keys
- ✅ Keys MUST be in the exact order as template

### **Content Validation**
- ✅ NO empty strings ("") - use descriptive text or empty array []
- ✅ NO null values - use empty arrays [] if no data
- ✅ NO missing required fields
- ✅ ALL minimum item counts MUST be met
- ✅ ALL scores MUST be strings with one decimal (e.g., "7.5")

### **Cultural Validation**
- ✅ Company names MUST be real and from that country
- ✅ Cultural references MUST be authentic
- ✅ Examples MUST be in local language where appropriate
- ✅ Currency code MUST match the country
- ✅ Date/time formats MUST match local standards

---

## ✅ **Generation Checklist**

### **Before Starting:**
- [ ] Have template.json file ready
- [ ] Know the locale code (xx-XX format)
- [ ] Research local companies and brands
- [ ] Research cultural references

### **During Generation:**
- [ ] Start by copying template.json
- [ ] Update locale code and date
- [ ] Fill adaptation section with local examples
- [ ] Fill communication with local language examples
- [ ] Add minimum required cultural references
- [ ] Complete identity demographics
- [ ] Set correct localization formats

### **After Generation:**
- [ ] Validate JSON syntax
- [ ] Count cultural_references keys (must be 20)
- [ ] Check all minimum counts are met
- [ ] Verify all scores have one decimal
- [ ] Check all arrays have required items
- [ ] Update cultural_overview.csv

### **Validation Commands:**
```bash
# Validate JSON syntax
python3 -m json.tool [locale].json > /dev/null && echo "✓ Valid JSON" || echo "✗ Invalid JSON"

# Check structure
python3 -c "
import json
f = json.load(open('[locale].json'))
print('Top-level keys:', len(f.keys()), '(should be 9)')
print('Data sections:', len(f['data'].keys()), '(should be 5)')
print('Cultural refs:', len(f['data']['cultural_context']['cultural_references'].keys()), '(should be 20)')
"

# Check line count
# Expected ranges:
#   MOYEN (50-70 refs): 1,200-1,600 lines
#   RICHE (70-100 refs): 1,600-2,200 lines
#   TRÈS RICHE (100+ refs): 2,200-3,000+ lines
wc -l [locale].json
```

---

## 🚨 **Common Errors to Avoid**

### **Structure Errors:**
- ❌ Adding keys not in template
- ❌ Removing required keys
- ❌ Changing key order
- ❌ Adding business_specific or seasonal_context sections

### **Content Errors:**
- ❌ Using empty strings instead of arrays
- ❌ Missing required minimum items
- ❌ Using numbers instead of strings for scores
- ❌ Not using decimal format for scores

### **Cultural Errors:**
- ❌ Using fake company names
- ❌ Mixing languages inappropriately
- ❌ Using wrong currency code
- ❌ Generic instead of local examples

---

## 📝 **Example: Creating ar-NEW.json**

```bash
# Step 1: Copy template
cp guides/template.json dist/ar-NEW.json

# Step 2: Edit file and update:
- locale: "ar-NEW"
- last_updated: "2025-01-15"
- Fill all sections with local content
- ENSURE minimum 50 cultural references total

# Step 3: Validate
python3 -m json.tool dist/ar-NEW.json > /dev/null

# Step 4: Check richness level
python3 -c "
import json
f = json.load(open('dist/ar-NEW.json'))
refs = f['data']['cultural_context']['cultural_references']
total = sum(len(items) for items in refs.values())
print(f'Total cultural refs: {total}')
if total < 50:
    print('❌ INSUFFICIENT - Need', 50-total, 'more items')
elif total < 70:
    print('✓ MOYEN')
elif total < 100:
    print('✓✓ RICHE')
else:
    print('✓✓✓ TRÈS RICHE')
"

# Step 5: Update tracking
echo "ar-NEW,2025-01-15,100,2.0.0,high,verified,advanced,true,true,true,5-layer" >> guides/cultural_overview.csv
```

---

## 📈 **How to Enrich a Locale to "Moyen" Standard**

If a locale has less than 50 cultural references, enrich these categories first:

**Priority 1 - Very Important Categories:**
1. Add more `food_traditional` items (aim for 3-5)
2. Add more `places_major` items (aim for 3-5)
3. Add more `brands_tech` items (aim for 3-5)
4. Add more `web_culture` items (aim for 3-5)
5. Add more `pop_culture` items (aim for 3-5)

**Priority 2 - Important Categories:**
1. Add `food_modern` items (aim for 2-3)
2. Add `places_cultural` items (aim for 2-4)
3. Add `brands_modern` items (aim for 2-4)
4. Add `sports` items (aim for 2-3)
5. Add `entertainment` items (aim for 2-3)

**Priority 3 - Standard Categories:**
1. Enrich `idioms` vocabulary (aim for 5-8)
2. Enrich `slang` vocabulary (aim for 5-8)
3. Add more `idioms` in cultural_references (aim for 3-5)
4. Add more `slang` in cultural_references (aim for 3-5)
5. Add more `empathy_topics` (aim for 2-4)

---

**⚠️ IMPORTANT: This guide is the SINGLE SOURCE OF TRUTH. The template.json provides the structure, but this README provides the rules. Follow both exactly.**
