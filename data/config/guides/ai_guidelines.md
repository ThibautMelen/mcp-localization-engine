# 🤖 **AI Guidelines for Config Files**

> **Guidelines for AI agents creating and updating config files**

## 🎯 **AI Instructions**

When creating or updating config files, follow these guidelines:

### **1. Data Accuracy**
- ✅ **Use real data** - No placeholder values
- ✅ **Verify timezones** - Use valid IANA timezone identifiers
- ✅ **Check currency codes** - Use valid ISO 4217 codes
- ✅ **Validate coordinates** - Use accurate latitude/longitude
- ✅ **Confirm keyboard layouts** - Use actual keyboard layouts
- ✅ **Verify content groups** - Ensure proper grouping logic

### **2. Cultural Sensitivity**
- ✅ **Respect local conventions** - Use actual local formats
- ✅ **Consider regional differences** - Same language, different countries
- ✅ **Account for script variations** - Different scripts for same language
- ✅ **Include RTL support** - Proper text direction for Arabic/Hebrew
- ✅ **Handle content groups** - Group locales by business logic, not just language

### **3. Technical Standards**
- ✅ **BCP 47 compliance** - Use standard locale codes
- ✅ **Unicode support** - UTF-8 encoding for all characters
- ✅ **Platform compatibility** - Check actual platform support
- ✅ **URL encoding** - Ensure URL compatibility
- ✅ **Slug rules** - Use appropriate slug rules for each script

### **4. Data Sources**
- ✅ **Official sources** - Use government/standard body data
- ✅ **Current information** - Verify data is up-to-date
- ✅ **Multiple verification** - Cross-check with multiple sources
- ✅ **Native speaker input** - When possible, get local input

## 📋 **Required Validation**

Before saving any config file:

1. **JSON Syntax** - Validate JSON structure
2. **Required Fields** - All mandatory fields present
3. **Data Types** - Correct data types (boolean, string, number)
4. **Value Ranges** - Coordinates within valid ranges
5. **Code Standards** - BCP 47, ISO 4217, IANA compliance
6. **Content Group Logic** - Verify grouping makes business sense

## 🔍 **Common Mistakes to Avoid**

- ❌ **Placeholder values** - No "TBD" or "TODO" values
- ❌ **Incorrect timezones** - Use IANA identifiers, not city names
- ❌ **Wrong currency codes** - Use ISO 4217, not symbols
- ❌ **Invalid coordinates** - Check latitude (-90 to 90) and longitude (-180 to 180)
- ❌ **Missing RTL support** - Don't forget right-to-left languages
- ❌ **Wrong content groups** - Don't assume language_code = content_group
- ❌ **Incorrect script codes** - Use proper Unicode script codes (Latn, Cyrl, Hira, etc.)

## 🌍 **Examples by Region**

### **Europe**
- **Date format**: DD/MM/YYYY or DD.MM.YYYY
- **Time format**: 24-hour format
- **Decimal separator**: Comma (,)
- **Thousands separator**: Space ( ) or period (.)
- **Script**: Mostly Latin (Latn), some Cyrillic (Cyrl)

### **Americas**
- **Date format**: MM/DD/YYYY
- **Time format**: 12-hour format
- **Decimal separator**: Period (.)
- **Thousands separator**: Comma (,)
- **Script**: Mostly Latin (Latn)

### **Asia**
- **Date format**: YYYY/MM/DD or YYYY-MM-DD
- **Time format**: 24-hour format
- **Decimal separator**: Period (.)
- **Thousands separator**: Comma (,)
- **Script**: Han (Hans/Hant), Hiragana (Hira), Arabic (Arab)

## 🔗 **Content Group Guidelines**

### **Standard Cases (language_code = content_group)**
- `fr-FR` → `content_group: "fr"`
- `en-US` → `content_group: "en"`
- `de-DE` → `content_group: "de"`

### **Special Cases (language_code ≠ content_group)**
- `nn-NO` → `language_code: "nn"`, `content_group: "no"`
- `zh-CN` → `language_code: "zh"`, `content_group: "zh-cn"`
- `zh-TW` → `language_code: "zh"`, `content_group: "zh-tw"`
- `ar-SA` → `language_code: "ar"`, `content_group: "ar-sa"`
- `ar-EG` → `language_code: "ar"`, `content_group: "ar-eg"`

### **Primary Locale Selection**
- Choose based on market size, digital penetration, cultural influence
- Examples: `en-US` (not `en-GB`), `es-MX` (not `es-ES`), `pt-BR` (not `pt-PT`)

## 🚀 **AI Workflow**

1. **Research** - Gather accurate data from official sources
2. **Validate** - Check all values against standards
3. **Group Logic** - Determine appropriate content_group
4. **Format** - Ensure proper JSON structure
5. **Test** - Validate with JSON schema
6. **Review** - Double-check for accuracy

## 📚 **Reference Standards**

- **BCP 47**: https://tools.ietf.org/html/bcp47
- **IANA Timezones**: https://www.iana.org/time-zones
- **ISO 4217**: https://www.iso.org/iso-4217-currency-codes.html
- **Unicode Scripts**: https://unicode.org/standard/supported.html
- **Unicode**: https://unicode.org/

---

*For AI agents: Always prioritize accuracy over speed. Better to take time and get it right than to create incorrect data.*
