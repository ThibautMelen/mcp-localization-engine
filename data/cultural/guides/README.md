# 📁 **CULTURAL** - Cultural Adaptation Guide

> **🌍 CULTURAL DATA** | Cultural adaptation data for each locale

## 🎯 **Purpose**

Cultural files contain cultural adaptation data for each locale. They define:

✅ **Cultural values** - Core values and beliefs of the culture  
✅ **Communication style** - How people communicate (directness, formality, humor)  
✅ **Local references** - Historical, cultural, and social references  
✅ **Tone preferences** - Appropriate tone for different contexts  
✅ **Adaptation rules** - Do's and don'ts for cultural adaptation  
✅ **Market insights** - Digital behavior, platforms, payment methods

## 📋 **Required Fields**

### **Core Information**
- `locale_code` - BCP47 locale identifier (e.g., `fr-FR`, `en-US`)
- `locale_name` - Display name (e.g., `French (France)`, `English (United States)`)

### **Cultural Values**
- `cultural_values` - Array of core cultural values
  - Examples: `["Individualism", "Innovation", "Directness"]`

### **Communication Style**
- `communication_style` - Object describing communication patterns
  - `directness` - Level of directness (`Very direct`, `Medium`, `Indirect`)
  - `formality` - Level of formality (`High`, `Medium`, `Low`)
  - `humor` - Type of humor (`Self-deprecating`, `Intellectual`, `Observational`)
  - `personal_space` - Personal space preferences (`Large`, `Moderate`, `Small`)
  - `greeting` - Common greeting style

### **Local References**
- `local_references` - Array of cultural references
  - `type` - Type of reference (`historical`, `cultural`, `landmark`, `art`, etc.)
  - `name` - Name of the reference
  - `description` - Description of the reference

### **Tone Preferences**
- `tone_preferences` - Object with tone examples
  - `formal` - Formal tone example
  - `business` - Business tone example
  - `casual` - Casual tone example
  - `friendly` - Friendly tone example

### **Adaptation Rules**
- `adaptation_rules` - Object with do's and don'ts
  - `do` - Array of recommended practices
  - `dont` - Array of practices to avoid

### **Market Insights**
- `market_insights` - Object with market behavior data
  - `digital_adoption` - Level of digital adoption
  - `preferred_platforms` - Array of popular platforms
  - `payment_methods` - Array of preferred payment methods
  - `shopping_behavior` - Description of shopping behavior

## 📝 **File Naming Convention**

Files must be named using BCP47 locale codes:
- `fr-FR.json` - French (France)
- `en-US.json` - English (United States)
- `de-DE.json` - German (Germany)
- `ja-JP.json` - Japanese (Japan)

## 🔍 **Validation Checklist**

- [ ] All required fields are present
- [ ] Locale code matches filename
- [ ] Cultural values are culturally accurate
- [ ] Communication style reflects actual behavior
- [ ] Local references are authentic and relevant
- [ ] Tone examples are appropriate
- [ ] Adaptation rules are practical
- [ ] Market insights are current
- [ ] JSON syntax is valid

## 🌍 **Examples**

### **French (France)**
```json
{
  "locale_code": "fr-FR",
  "cultural_values": [
    "Savoir-vivre (etiquette)",
    "Rationalité et logique",
    "Sophistication et élégance"
  ],
  "communication_style": {
    "directness": "Medium (respectful but honest)",
    "formality": "High (formal for business/strangers)",
    "humor": "Intellectual, subtle irony"
  }
}
```

### **English (United States)**
```json
{
  "locale_code": "en-US",
  "cultural_values": [
    "Individualism",
    "Innovation",
    "Directness"
  ],
  "communication_style": {
    "directness": "Very direct",
    "formality": "Low to Medium (context-dependent)",
    "humor": "Often self-deprecating, observational"
  }
}
```

## 🚀 **Usage in AI Generation**

The AI uses cultural data to:
1. **Adapt communication style** to match local preferences
2. **Use appropriate tone** for different contexts
3. **Include relevant references** that resonate locally
4. **Follow cultural norms** and avoid cultural faux pas
5. **Optimize for local platforms** and payment methods

## 📚 **Additional Resources**

- **Hofstede Cultural Dimensions**: Cultural value frameworks
- **Local Market Research**: Platform and payment preferences
- **Cultural Sensitivity Guidelines**: Best practices for adaptation

---

*Last updated: 2025-01-11 | Version: 1.0 | Status: Production Ready*
