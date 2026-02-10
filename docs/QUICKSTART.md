# Quick Start Guide

Get up and running with Yyama in 5 minutes.

## Prerequisites

- Python 3.11 or higher
- Git

## Installation (5 minutes)

### 1. Install Ollama

```bash
# macOS/Linux
curl -fsSL https://ollama.com/install.sh | sh
```

Or download from [ollama.ai](https://ollama.ai)

### 2. Pull AI Model

```bash
ollama pull qwen2.5-coder:7b
```

### 3. Start Ollama

```bash
# In a separate terminal
ollama serve
```

Keep this running.

### 4. Install Yyama

```bash
git clone https://github.com/erevtsov/yyama.git
cd yyama
uv sync
```

## Create Your First Project (1 minute)

```bash
yyama create --requirements "Build a REST API for managing todos"
```

That's it! Yyama will:
- ✅ Detect it's a web API project
- ✅ Generate a project name
- ✅ Create complete FastAPI application
- ✅ Set up testing, linting, type checking
- ✅ Generate documentation

## Run Your Project (1 minute)

```bash
cd <generated-project-name>
uv sync
uv run uvicorn <package_name>.main:app --reload
```

Visit http://localhost:8000/docs for interactive API documentation!

## What You Get

Your generated project includes:

✅ **Working Code**
- FastAPI application with CORS
- Configuration management
- Structured project layout

✅ **Development Tools**
- pytest for testing
- mypy for type checking
- ruff for linting
- Pre-configured pyproject.toml

✅ **Documentation**
- README with setup instructions
- API docs (OpenAPI/Swagger)
- Environment template

✅ **Best Practices**
- Proper project structure
- Dependency management
- Git ignore rules

## Common Commands

```bash
# List available templates
yyama list-templates

# Create with specific name
yyama create --requirements "..." --name "my-api"

# Create in specific directory
yyama create --requirements "..." --output ~/projects

# Force specific template type
yyama create --template web_app --requirements "..."
```

## Next Steps

1. **Explore the generated code** - See what was created
2. **Read the README** - Project-specific instructions
3. **Add your features** - Implement business logic
4. **Write tests** - Add comprehensive testing
5. **Deploy** - Ship your application

## Learn More

- [Full Usage Guide](./USAGE.md)
- [Template Development](./TEMPLATES.md)
- [Main README](../README.md)

## Troubleshooting

### Ollama Connection Error

```bash
# Ensure Ollama is running
ollama serve
```

### Model Not Found

```bash
# Pull the model
ollama pull qwen2.5-coder:7b

# Verify
ollama list
```

### Import Errors

```bash
# Reinstall yyama
cd yyama
uv sync
```

## Get Help

- [GitHub Issues](https://github.com/erevtsov/yyama/issues)
- [Documentation](./USAGE.md)

---

**You're ready to build!** 🚀
