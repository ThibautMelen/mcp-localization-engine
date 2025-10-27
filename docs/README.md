# 🌍 MCP-LOCALIZATION-ENGINE

Le hub central pour la génération de contenu multilingue. Fournit 174 locales avec configuration technique, données culturelles et règles d'adaptation.

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🎯 QU'EST-CE QUE C'EST ?                                 ║
╚══════════════════════════════════════════════════════════════════════════════╝

                            🤖 CLAUDE / AGENT
                                   │
                                   │ "Donne-moi la config fr-FR"
                                   ↓
                    ┌──────────────────────────────┐
                    │  🔌 MCP-LOCALIZATION-ENGINE │
                    │                              │
                    │  Tools disponibles:          │
                    │  ├─ get_locale_config()     │
                    │  ├─ get_cultural_data()     │
                    │  └─ get_rules()             │
                    └──────────────────────────────┘
                                   │
                                   │ Retourne
                                   ↓
                    { locale: "fr-FR", script: "Latin", 
                      timezone: "Europe/Paris", ... }
```

---

## 📦 Qu'est-ce qu'il contient ?

```
mcp-localization-engine/
├── 📂 data/locales/
│   ├── 📁 config/ (174 fichiers)      → Configuration technique
│   ├── 📁 cultural/ (174 fichiers)    → Données culturelles
│   └── 📁 rules/ (3 fichiers)         → Règles globales
│
└── 📂 src/
    └── server.py                      → Serveur MCP
```

---

## 🎯 À quoi ça sert ?

```
╔══════════════════════════════════════════════════════════════╗
║                   PROBLÈME RÉSOLU                           ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  ❌ AVANT:                                                   ║
║  Chaque projet réinvente la roue pour chaque locale        ║
║  └─ Duplication massive                                     ║
║  └─ Inconsistance culturelle                                ║
║  └─ Maintenance cauchemardesque                             ║
║                                                              ║
║  ✅ APRÈS (avec MCP-LOCALIZATION):                          ║
║  Une source unique de vérité pour 174 locales              ║
║  └─ Config technique partagée                               ║
║  └─ Données culturelles cohérentes                          ║
║  └─ Maintenance centralisée                                 ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 🚀 Quick Start

### 1️⃣ Installation

```bash
git clone https://github.com/supernovae/mcp-localization-engine.git
cd mcp-localization-engine
pip install -r requirements.txt
```

### 2️⃣ Lancer le serveur

```bash
python src/server.py
```

### 3️⃣ Configurer Claude Desktop

Éditer `~/Library/Application Support/Claude/claude_desktop_config.json` :

```json
{
  "mcpServers": {
    "localization": {
      "command": "python",
      "args": ["/path/to/mcp-localization-engine/src/server.py"]
    }
  }
}
```

### 4️⃣ Tester

Dans Claude Desktop :
```
"Utilise le MCP localization pour me donner la config fr-FR"
```

✅ Si Claude répond avec les données → **ÇA MARCHE !** 🎉

---

## 🔌 Les 3 Tools MCP

```
┌──────────────────────────────────────────────────────────────┐
│  1️⃣  get_locale_config(locale)                              │
├──────────────────────────────────────────────────────────────┤
│  Retourne: Configuration technique                           │
│  Exemple:                                                     │
│    Input:  { locale: "fr-FR" }                               │
│    Output: {                                                  │
│      locale_code: "fr-FR",                                   │
│      script: "Latin",                                        │
│      timezone: "Europe/Paris",                               │
│      currency: "EUR",                                        │
│      ...                                                      │
│    }                                                          │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│  2️⃣  get_cultural_data(locale)                              │
├──────────────────────────────────────────────────────────────┤
│  Retourne: Données culturelles                               │
│  Exemple:                                                     │
│    Input:  { locale: "fr-FR" }                               │
│    Output: {                                                  │
│      cultural_values: [...],                                 │
│      communication_style: {...},                             │
│      local_references: [...],                                │
│      tone_examples: {...}                                    │
│    }                                                          │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│  3️⃣  get_rules(rule_type)                                   │
├──────────────────────────────────────────────────────────────┤
│  Retourne: Règles globales                                   │
│  Exemple:                                                     │
│    Input:  { rule_type: "slug" }                             │
│    Output: {                                                  │
│      rules: [                                                 │
│        {                                                      │
│          id: "latin_simple",                                 │
│          locales: ["fr-FR", "en-US", ...],                   │
│          algorithm: {...}                                    │
│        }                                                      │
│      ]                                                        │
│    }                                                          │
└──────────────────────────────────────────────────────────────┘
```

---

## 📊 Statistiques

```
┌─────────────────────────────────────┐
│  📈 COUVERTURE                      │
├─────────────────────────────────────┤
│  Locales:        174                │
│  Continents:     6                  │
│  Langues:        100+               │
│  Pays:           150+               │
├─────────────────────────────────────┤
│  📦 DONNÉES                         │
├─────────────────────────────────────┤
│  Fichiers JSON:  351                │
│  Taille totale:  ~100 MB            │
│  Cache size:     ~50 MB             │
└─────────────────────────────────────┘
```

---

## 📚 Documentation

- [Architecture détaillée](./2-ARCHITECTURE.md) - Schémas complets
- [Structure des données](./3-DATA-STRUCTURE.md) - Format JSON
- [Guide de démarrage](./4-GETTING-STARTED.md) - Pas à pas
- [Documentation MCP Tools](./5-MCP-TOOLS.md) - API référence
- [Guide de test](./6-TESTING.md) - Comment tester

---

```
╔══════════════════════════════════════════════════════════════╗
║  Made with ❤️ by SuperNovae Studio                          ║
║  Powering multilingual content generation worldwide         ║
╚══════════════════════════════════════════════════════════════╝
```
