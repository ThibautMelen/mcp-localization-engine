"""
MCP Server for Localization Engine.

This module implements the MCP server that exposes three tools for accessing
localization data: get_locale_config, get_cultural_data, and get_rules.
"""

import asyncio
import json
import sys
from pathlib import Path
from typing import Any

from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp import types

from .tools import get_locale_config, get_cultural_data, get_rules
from .loader import list_available_locales

# Initialize server
server = Server("mcp-localization-engine")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """List available MCP tools."""
    return [
        types.Tool(
            name="get_locale_config",
            description=(
                "Get technical configuration for a specific locale. "
                "Returns: script, timezone, currency, date format, RTL, keyboard layout, "
                "geo location, platform availability, and technical rules."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "locale": {
                        "type": "string",
                        "description": "Locale code in BCP 47 format (e.g., 'fr-FR', 'en-US', 'ja-JP')",
                        "pattern": "^[a-z]{2}-[A-Z]{2}$"
                    }
                },
                "required": ["locale"]
            }
        ),
        types.Tool(
            name="get_cultural_data",
            description=(
                "Get cultural adaptation data for a specific locale. "
                "Returns: cultural values, communication style, tone preferences, "
                "cultural references, adaptation rules (avoid/emphasize), example phrases, "
                "and color meanings."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "locale": {
                        "type": "string",
                        "description": "Locale code in BCP 47 format (e.g., 'fr-FR', 'en-US', 'ja-JP')",
                        "pattern": "^[a-z]{2}-[A-Z]{2}$"
                    }
                },
                "required": ["locale"]
            }
        ),
        types.Tool(
            name="get_rules",
            description=(
                "Get slug generation rules for URL creation. "
                "Returns: latin_simple, latin_extended, and native_script_major rules "
                "with character mappings, algorithms, and examples for each script type."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "rule_type": {
                        "type": "string",
                        "enum": ["slug"],
                        "description": "Type of rules to retrieve (only 'slug' supported)"
                    }
                },
                "required": ["rule_type"]
            }
        )
    ]

@server.call_tool()
async def handle_call_tool(
    name: str,
    arguments: dict
) -> list[types.TextContent]:
    """Handle tool calls with proper error handling."""
    try:
        if name == "get_locale_config":
            result = get_locale_config(arguments["locale"])
        elif name == "get_cultural_data":
            result = get_cultural_data(arguments["locale"])
        elif name == "get_rules":
            result = get_rules(arguments["rule_type"])
        else:
            raise ValueError(f"Unknown tool: {name}")
        
        return [types.TextContent(
            type="text",
            text=json.dumps(result, indent=2, ensure_ascii=False)
        )]
    
    except FileNotFoundError as e:
        available = list_available_locales()
        return [types.TextContent(
            type="text",
            text=json.dumps({
                "error": "Locale not found",
                "message": str(e),
                "available_locales": available[:20],  # Show first 20
                "total_available": len(available)
            }, indent=2)
        )]
    except ValueError as e:
        return [types.TextContent(
            type="text",
            text=json.dumps({
                "error": "Invalid argument",
                "message": str(e)
            }, indent=2)
        )]
    except Exception as e:
        return [types.TextContent(
            type="text",
            text=json.dumps({
                "error": "Internal server error",
                "message": str(e),
                "type": type(e).__name__
            }, indent=2)
        )]

async def main():
    """Main entry point for the MCP server."""
    # Print startup info to stderr (so it doesn't interfere with stdio)
    print("🚀 MCP-Localization-Engine v1.0.0", file=sys.stderr)
    
    # Count available locales
    locales = list_available_locales()
    print(f"📂 Loaded {len(locales)} locales", file=sys.stderr)
    print("💾 Cache initialized (TTL: 24h)", file=sys.stderr)
    print("✅ Server ready on stdio", file=sys.stderr)
    
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="mcp-localization-engine",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options={},
                    experimental_capabilities={}
                )
            )
        )

if __name__ == "__main__":
    # Handle --version flag
    if len(sys.argv) > 1 and sys.argv[1] in ["--version", "-v"]:
        print("mcp-localization-engine v1.0.0")
        sys.exit(0)
    
    asyncio.run(main())
