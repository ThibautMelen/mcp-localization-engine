# 🏗️ ARCHITECTURE

Architecture complète du MCP-LOCALIZATION-ENGINE avec schémas visuels détaillés.

---

## 📐 Vue d'ensemble globale

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                    ARCHITECTURE COMPLÈTE DU SYSTÈME                         ║
╚══════════════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────────────┐
│                         🤖 AGENTS (Claude, OpenAI, etc)                     │
│                                     │                                        │
│                                     │ Appellent les tools                   │
│                                     ↓                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                    🔌 MCP-LOCALIZATION-ENGINE                               │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                     🎯 MCP SERVER LAYER                            │    │
│  │                                                                     │    │
│  │  Tools exposés:                                                    │    │
│  │  ├─ get_locale_config(locale)     → Config technique              │    │
│  │  ├─ get_cultural_data(locale)     → Données culturelles           │    │
│  │  └─ get_rules(rule_type)          → Règles globales               │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                     │                                        │
│                                     ↓                                        │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                    💾 CACHE LAYER                                  │    │
│  │                                                                     │    │
│  │  ├─ Locale configs (cached 24h)                                   │    │
│  │  ├─ Cultural data (cached 24h)                                    │    │
│  │  └─ Rules (cached 24h)                                            │    │
│  │                                                                     │    │
│  │  Performance:                                                       │    │
│  │  ├─ First load: ~100ms                                            │    │
│  │  └─ Cached load: ~2ms ⚡                                           │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                     │                                        │
│                                     ↓                                        │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                    📦 DATA STORAGE LAYER                           │    │
│  │                                                                     │    │
│  │  data/locales/                                                     │    │
│  │  ├─ config/ (174 fichiers)                                        │    │
│  │  │  └─ Métadonnées techniques par locale                          │    │
│  │  │                                                                 │    │
│  │  ├─ cultural/ (174 fichiers)                                      │    │
│  │  │  └─ Données culturelles par locale                             │    │
│  │  │                                                                 │    │
│  │  └─ rules/ (3 fichiers)                                           │    │
│  │     └─ Règles globales (slug, seo, adaptation)                    │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Flux de données détaillé

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                    FLUX D'UNE REQUÊTE COMPLÈTE                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

ÉTAPE 1 : L'agent fait une demande
═══════════════════════════════════

    🤖 Claude (Agent)
         │
         │ mcp.call_tool("get_locale_config", { locale: "fr-FR" })
         ↓

ÉTAPE 2 : Le serveur MCP reçoit la requête
═══════════════════════════════════════════

    🔌 MCP Server (server.py)
         │
         ├─ Validation des paramètres
         │  └─ ✅ locale="fr-FR" est valide
         │
         ├─ Routing vers le bon tool
         │  └─ → get_locale_config handler
         │
         └─ Préparation de la réponse
              ↓

ÉTAPE 3 : Check du cache
═════════════════════════

    💾 Cache Manager
         │
         ├─ Clé: "config:fr-FR"
         │
         ├─ Cache HIT? 
         │  ├─ ✅ OUI → Retourne immédiatement (2ms) ⚡
         │  └─ ❌ NON → Continue au loader
         │
         ↓

ÉTAPE 4 : Chargement des données (si cache MISS)
═════════════════════════════════════════════════

    📂 Data Loader
         │
         ├─ Fichier: data/locales/config/fr-FR.json
         │
         ├─ Lecture du fichier (~50ms)
         │
         ├─ Parse JSON (~20ms)
         │
         ├─ Validation du schéma (~10ms)
         │
         ├─ Mise en cache (TTL: 24h)
         │
         └─ Retourne les données (~100ms total)
              ↓

ÉTAPE 5 : Construction de la réponse
═════════════════════════════════════

    🔧 Response Builder
         │
         ├─ Format: JSON
         │
         ├─ Wrapping MCP format
         │
         └─ Ajout metadata (timestamp, version, etc)
              ↓

ÉTAPE 6 : Retour à l'agent
═══════════════════════════

    🤖 Claude (Agent)
         │
         │ Reçoit:
         │ {
         │   locale_code: "fr-FR",
         │   language: "French",
         │   script: "Latin",
         │   timezone: "Europe/Paris",
         │   currency: "EUR",
         │   ...
         │ }
         │
         └─ ✅ Utilise les données pour générer du contenu
```

---

## 🧩 Architecture des composants

```
┌──────────────────────────────────────────────────────────────┐
│  src/server.py - Point d'entrée MCP                          │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Responsabilités:                                             │
│  ├─ Initialiser le serveur MCP                               │
│  ├─ Enregistrer les tools                                    │
│  ├─ Gérer le cycle de vie                                    │
│  └─ Logging & monitoring                                     │
│                                                               │
│  Dépendances:                                                 │
│  ├─ mcp (Anthropic SDK)                                      │
│  ├─ tools.py                                                 │
│  └─ cache.py                                                 │
│                                                               │
└──────────────────────────────────────────────────────────────┘
              │
              ↓
┌──────────────────────────────────────────────────────────────┐
│  src/tools.py - Implémentation des tools MCP                 │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Tools:                                                       │
│  ├─ get_locale_config(locale)                               │
│  │  └─ Retourne config technique                            │
│  │                                                            │
│  ├─ get_cultural_data(locale)                               │
│  │  └─ Retourne données culturelles                         │
│  │                                                            │
│  └─ get_rules(rule_type)                                    │
│     └─ Retourne règles globales                             │
│                                                               │
│  Chaque tool:                                                 │
│  ├─ Valide les paramètres                                   │
│  ├─ Check le cache                                           │
│  ├─ Load les données si nécessaire                          │
│  └─ Retourne au format MCP                                  │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## ⚡ Performance

```
╔══════════════════════════════════════════════════════════════╗
║                   MÉTRIQUES DE PERFORMANCE                   ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  📊 LATENCY                                                  ║
║  ├─ Cold start: ~100ms                                      ║
║  └─ Warm (cache): ~2ms ⚡                                    ║
║                                                              ║
║  💾 MÉMOIRE                                                  ║
║  ├─ Cache complet: ~50MB                                    ║
║  └─ Par locale: ~300KB                                      ║
║                                                              ║
║  🚀 THROUGHPUT                                               ║
║  └─ ~500 req/s (single process)                             ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```
