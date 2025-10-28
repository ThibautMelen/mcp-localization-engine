# 🌐 MCP-LOCALIZATION-ENGINE HTTP Server
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import json
import os
from pathlib import Path

# 🚀 Créer l'app FastAPI
app = FastAPI(
    title="MCP-LOCALIZATION-ENGINE",
    description="Hub central pour la génération de contenu multilingue",
    version="1.0.0"
)

# 📊 Modèles Pydantic
class LocaleRequest(BaseModel):
    locale: str

class RuleTypeRequest(BaseModel):
    rule_type: str

# 🔧 Fonctions utilitaires
def load_json_file(file_path: str) -> Dict[str, Any]:
    """Charge un fichier JSON"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"File not found: {file_path}")
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON: {e}")

def get_config_file_path(locale: str) -> str:
    """Retourne le chemin du fichier config pour une locale"""
    return f"data/config/dist/{locale}.json"

def get_cultural_file_path(locale: str) -> str:
    """Retourne le chemin du fichier cultural pour une locale"""
    return f"data/cultural/dist/{locale}.json"

def get_slug_rule_file_path(rule_type: str) -> str:
    """Retourne le chemin du fichier slug rule"""
    return f"data/slug_rules/dist/{rule_type}.json"

# 🎯 1️⃣ get_locale_config(locale)
@app.post("/get_locale_config")
async def get_locale_config(request: LocaleRequest):
    """
    Retourne la configuration technique d'une locale
    
    Input:  { "locale": "fr-FR" }
    Output: { timezone, currency, date_format, script, slug_rule_type, ... }
    """
    locale = request.locale
    
    # 📁 Charger le fichier config
    config_path = get_config_file_path(locale)
    config_data = load_json_file(config_path)
    
    return {
        "success": True,
        "locale": locale,
        "data": config_data
    }

# 🎯 2️⃣ get_cultural_data(locale)
@app.post("/get_cultural_data")
async def get_cultural_data(request: LocaleRequest):
    """
    Retourne les données culturelles avancées d'une locale
    
    Input:  { "locale": "fr-FR" }
    Output: { tone, values, references, sensibilities, communication_style, ... }
    """
    locale = request.locale
    
    # 📁 Charger le fichier cultural
    cultural_path = get_cultural_file_path(locale)
    
    # ✅ Vérifier si le fichier existe
    if not os.path.exists(cultural_path):
        return {
            "success": False,
            "error": f"Cultural data not available for {locale}",
            "available_locales": ["en-US", "fr-FR", "fr-CA", "fr-BE", "es-MX"],
            "suggestion": f"Use get_locale_config('{locale}') for technical configuration"
        }
    
    cultural_data = load_json_file(cultural_path)
    
    return {
        "success": True,
        "locale": locale,
        "data": cultural_data
    }

# 🎯 3️⃣ get_slug_rules(rule_type)
@app.post("/get_slug_rules")
async def get_slug_rules(request: RuleTypeRequest):
    """
    Retourne les règles de slugification détaillées
    
    Input:  { "rule_type": "latin_simple" }
    Output: { pattern, rules, examples, ... }
    """
    rule_type = request.rule_type
    
    # 📁 Charger le fichier slug rule
    slug_path = get_slug_rule_file_path(rule_type)
    slug_data = load_json_file(slug_path)
    
    return {
        "success": True,
        "rule_type": rule_type,
        "data": slug_data
    }

# 📊 Endpoint de santé
@app.get("/health")
async def health_check():
    """Vérification de santé du service"""
    return {
        "status": "healthy",
        "service": "MCP-LOCALIZATION-ENGINE",
        "version": "1.0.0",
        "available_endpoints": [
            "/get_locale_config",
            "/get_cultural_data", 
            "/get_slug_rules",
            "/health"
        ]
    }

# 📋 Endpoint pour lister les locales disponibles
@app.get("/locales")
async def list_locales():
    """Liste toutes les locales disponibles"""
    config_dir = Path("data/config/dist")
    cultural_dir = Path("data/cultural/dist")
    
    config_locales = [f.stem for f in config_dir.glob("*.json")]
    cultural_locales = [f.stem for f in cultural_dir.glob("*.json")]
    
    return {
        "config_locales": sorted(config_locales),
        "cultural_locales": sorted(cultural_locales),
        "total_config": len(config_locales),
        "total_cultural": len(cultural_locales)
    }

# 🚀 Lancer le serveur
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)