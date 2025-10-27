# 🚀 GETTING STARTED

Guide pratique pour démarrer avec MCP-LOCALIZATION-ENGINE en 5 minutes.

---

## ⏱️ Timeline

```
┌──────────────────────────────────────────────────────────────┐
│  🎯 OBJECTIF: MCP fonctionnel en 5 minutes                  │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ⏰ 1 min   Setup initial                                    │
│  ⏰ 1 min   Installation dépendances                         │
│  ⏰ 1 min   Lancer le serveur                                │
│  ⏰ 1 min   Configurer Claude                                │
│  ⏰ 1 min   Premier test                                     │
│  ───────────────────────────                                 │
│  ✅ 5 min   TOTAL                                            │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## 📥 Étape 1: Setup initial (1 min)

```bash
# Clone le repo
git clone https://github.com/supernovae/mcp-localization-engine.git
cd mcp-localization-engine

# Vérifie la structure
tree -L 2
```

Tu devrais voir :
```
mcp-localization-engine/
├── data/
│   └── locales/
├── src/
│   └── server.py
├── tests/
├── README.md
└── requirements.txt
```

---

## 📦 Étape 2: Installation (1 min)

```bash
# Crée un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installe les dépendances
pip install -r requirements.txt
```

Les dépendances installées :
```
┌─────────────────────────────────────────────────┐
│  📦 PACKAGES                                    │
├─────────────────────────────────────────────────┤
│  mcp              → SDK Anthropic               │
│  pydantic         → Validation                  │
│  python-dotenv    → Config                      │
└─────────────────────────────────────────────────┘
```

---

## 🏃 Étape 3: Lancer le serveur (1 min)

```bash
# Méthode 1: Direct
python src/server.py

# Méthode 2: Avec logs détaillés
python src/server.py --verbose

# Méthode 3: En background (Unix)
nohup python src/server.py > server.log 2>&1 &
```

Tu verras :
```
╔═══════════════════════════════════════════════════════╗
║  🌍 MCP-LOCALIZATION-ENGINE                          ║
║  ──────────────────────────────────────              ║
║  ✅ Server started                                   ║
║  ✅ Loaded 174 locales                               ║
║  ✅ Cache initialized                                ║
║  ✅ Ready to accept connections                      ║
║                                                       ║
║  📊 Stats:                                           ║
║     Config files:    174                             ║
║     Cultural files:  174                             ║
║     Rules files:     3                               ║
║     Cache size:      ~50MB                           ║
║                                                       ║
║  🔌 Listening on stdio...                            ║
╚═══════════════════════════════════════════════════════╝
```

---

## ⚙️ Étape 4: Configuration Claude Desktop (1 min)

### Sur macOS/Linux

```bash
# Édite le fichier de config
nano ~/Library/Application\ Support/Claude/claude_desktop_config.json
```

### Sur Windows

```bash
# Édite le fichier de config
notepad %APPDATA%\Claude\claude_desktop_config.json
```

### Configuration à ajouter

```json
{
  "mcpServers": {
    "localization": {
      "command": "python",
      "args": [
        "/CHEMIN/ABSOLU/vers/mcp-localization-engine/src/server.py"
      ]
    }
  }
}
```

**⚠️ IMPORTANT:** Remplace `/CHEMIN/ABSOLU/vers/` par le vrai chemin !

### Vérifier le chemin

```bash
# Sur macOS/Linux
pwd

# Sur Windows
cd
```

Exemple de config complète :
```json
{
  "mcpServers": {
    "localization": {
      "command": "python",
      "args": [
        "/Users/thibaut/dev/mcp-localization-engine/src/server.py"
      ]
    }
  }
}
```

### Redémarrer Claude Desktop

```
1. Quitte Claude Desktop complètement (Cmd+Q / Alt+F4)
2. Relance Claude Desktop
3. Attends quelques secondes pour l'initialisation
```

---

## ✅ Étape 5: Premier test (1 min)

### Test simple

Dans Claude Desktop, tape :
```
Utilise le MCP localization pour me donner la config fr-FR
```

### Réponse attendue

```json
{
  "locale_code": "fr-FR",
  "language": "French",
  "country": "France",
  "script": "Latin",
  "timezone": "Europe/Paris",
  "currency": "EUR",
  ...
}
```

### Tests additionnels

```
┌──────────────────────────────────────────────────────────────┐
│  TEST 1: Config technique                                    │
├──────────────────────────────────────────────────────────────┤
│  "Donne-moi la config technique pour ja-JP"                 │
│                                                               │
│  ✅ Devrait retourner: script CJK, timezone Asia/Tokyo, etc  │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│  TEST 2: Données culturelles                                 │
├──────────────────────────────────────────────────────────────┤
│  "Quelles sont les valeurs culturelles de en-US ?"          │
│                                                               │
│  ✅ Devrait retourner: individualism, innovation, etc        │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│  TEST 3: Règles de slug                                      │
├──────────────────────────────────────────────────────────────┤
│  "Donne-moi les règles de slug"                             │
│                                                               │
│  ✅ Devrait retourner: latin_simple, latin_extended, etc     │
└──────────────────────────────────────────────────────────────┘
```

---

## 🔧 Troubleshooting

```
╔══════════════════════════════════════════════════════════════╗
║                   PROBLÈMES COURANTS                        ║
╚══════════════════════════════════════════════════════════════╝
```

### Problème 1: "Module mcp not found"

```bash
# Solution: Installe les dépendances
pip install -r requirements.txt

# Ou directement
pip install mcp
```

### Problème 2: "Permission denied"

```bash
# Solution: Donne les permissions
chmod +x src/server.py

# Ou lance avec python explicitement
python src/server.py
```

### Problème 3: "Claude ne voit pas le MCP"

```
Solutions:
1️⃣  Vérifie le chemin absolu dans la config
2️⃣  Redémarre Claude Desktop COMPLÈTEMENT
3️⃣  Vérifie que le serveur tourne (python src/server.py)
4️⃣  Regarde les logs de Claude Desktop
```

### Problème 4: "Locale not found"

```bash
# Vérifie que le fichier existe
ls data/locales/config/fr-FR.json

# Si absent, crée-le en suivant le schéma
# Voir: 3-DATA-STRUCTURE.md
```

### Logs Claude Desktop

```bash
# Sur macOS
tail -f ~/Library/Logs/Claude/mcp*.log

# Sur Linux
tail -f ~/.config/Claude/logs/mcp*.log

# Sur Windows
type %APPDATA%\Claude\logs\mcp*.log
```

---

## 🎯 Checklist de vérification

```
┌──────────────────────────────────────────────────────────────┐
│  ✅ VÉRIFICATIONS AVANT DE CONTINUER                         │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  📁 Structure:                                                │
│  ✅ Repo cloné                                               │
│  ✅ data/locales/ existe avec 351 fichiers                   │
│  ✅ src/server.py existe                                     │
│                                                               │
│  📦 Installation:                                             │
│  ✅ venv créé et activé                                      │
│  ✅ requirements.txt installé                                │
│  ✅ mcp package disponible                                   │
│                                                               │
│  🏃 Serveur:                                                  │
│  ✅ python src/server.py démarre sans erreur                │
│  ✅ Message "Ready to accept connections" affiché           │
│                                                               │
│  ⚙️ Configuration:                                            │
│  ✅ claude_desktop_config.json édité                         │
│  ✅ Chemin absolu correct                                    │
│  ✅ Claude Desktop redémarré                                 │
│                                                               │
│  🧪 Tests:                                                    │
│  ✅ Claude peut appeler get_locale_config                    │
│  ✅ Retourne les bonnes données                              │
│  ✅ Cache fonctionne (appels rapides)                        │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## 🚀 Prochaines étapes

Une fois que tout fonctionne :

```
┌──────────────────────────────────────────────────────────────┐
│  1️⃣  Complète tes données                                    │
│     └─ Ajoute/modifie les 174 fichiers config/cultural     │
│                                                               │
│  2️⃣  Valide tes données                                      │
│     └─ python tests/validate_data.py                         │
│                                                               │
│  3️⃣  Crée ton premier MCP projet                            │
│     └─ mcp-qr-code-ai qui utilise mcp-localization          │
│                                                               │
│  4️⃣  Crée une SKILL                                          │
│     └─ skill-multilingual-content-generation                 │
│                                                               │
│  5️⃣  Teste end-to-end                                        │
│     └─ Agent → Skill → MCPs → Contenu généré                │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## 💡 Tips & Astuces

```
╔══════════════════════════════════════════════════════════════╗
║                    CONSEILS PRATIQUES                       ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  💾 Cache warmup:                                            ║
║  Au démarrage, toutes les locales sont chargées en cache.  ║
║  Premier appel: ~100ms, suivants: ~2ms ⚡                   ║
║                                                              ║
║  🔄 Hot reload:                                              ║
║  Modifie un fichier JSON pendant que le serveur tourne →   ║
║  Cache invalidé automatiquement au prochain appel           ║
║                                                              ║
║  📊 Monitoring:                                              ║
║  Utilise --verbose pour voir tous les appels en temps réel ║
║                                                              ║
║  🐛 Debugging:                                               ║
║  Ajoute des print() dans src/server.py, ils apparaîtront   ║
║  dans le terminal où tu as lancé le serveur                 ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

```
╔══════════════════════════════════════════════════════════════╗
║  Bravo ! Tu as un MCP fonctionnel en 5 minutes ! 🎉        ║
║  Direction: les docs suivantes pour aller plus loin        ║
╚══════════════════════════════════════════════════════════════╝
```
