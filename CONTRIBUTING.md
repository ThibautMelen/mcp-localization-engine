# Contributing to MCP-Localization-Engine

Thank you for considering contributing! We welcome contributions from everyone.

## Ways to Contribute

1. **Add new locales** - Expand our coverage
2. **Improve existing data** - Fix errors or add more detail
3. **Fix bugs** - Help us improve reliability
4. **Add features** - Propose and implement new capabilities
5. **Improve documentation** - Make it clearer

## Adding a New Locale

### Step 1: Generate Template

```bash
python scripts/generate_locale.py xx-YY
```

This creates:
- `data/locales/config/xx-YY.json`
- `data/locales/cultural/xx-YY.json`

### Step 2: Fill in Data

**config/xx-YY.json** should include:
- Technical metadata (timezone, currency, script, etc.)
- Use REAL data from official sources
- Validate timezone with [IANA database](https://www.iana.org/time-zones)
- Validate currency with [ISO 4217](https://www.iso.org/iso-4217-currency-codes.html)

**cultural/xx-YY.json** should include:
- Cultural values (research actual culture)
- Communication style (based on cultural research)
- Tone preferences (formal, casual, business)
- Avoid stereotypes - use reputable sources
- Ask native speakers for review if possible

### Step 3: Validate

```bash
python tests/validate_data.py --locale xx-YY
```

### Step 4: Test

```bash
# Run tests
pytest tests/

# Test loading the locale
python -c "from src.loader import load_locale_config; print(load_locale_config('xx-YY'))"
```

### Step 5: Submit PR

1. Fork the repository
2. Create a branch: `git checkout -b add-locale-xx-yy`
3. Commit: `git commit -m "Add support for xx-YY locale"`
4. Push: `git push origin add-locale-xx-yy`
5. Open a Pull Request

## Code Style

- **Python**: Follow PEP 8
- **Formatting**: Use `black` (run `black src/ tests/`)
- **Linting**: Use `ruff` (run `ruff check src/ tests/`)
- **Type hints**: Add type hints to all functions
- **Docstrings**: Use Google-style docstrings

## Testing

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test
pytest tests/test_tools.py::test_get_locale_config -v
```

## Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat: add support for pt-BR locale`
- `fix: correct timezone for ja-JP`
- `docs: update README with new locales`
- `test: add tests for cache manager`
- `refactor: simplify loader logic`

## Pull Request Process

1. Update README.md if adding new features
2. Update CHANGELOG.md with your changes
3. Ensure all tests pass
4. Request review from maintainers

## Questions?

Open an [issue](https://github.com/supernovae/mcp-localization-engine/issues) or contact us!

## Code of Conduct

Be respectful, inclusive, and constructive. We're all here to learn and improve.
