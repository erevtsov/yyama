# Usage Guide

Comprehensive guide for using Yyama to generate projects.

## Table of Contents

- [Installation](#installation)
- [Basic Usage](#basic-usage)
- [Advanced Usage](#advanced-usage)
- [Generated Project Structure](#generated-project-structure)
- [Customization](#customization)
- [Troubleshooting](#troubleshooting)

## Installation

### Step 1: Install Prerequisites

#### Install Ollama

Ollama provides local AI inference:

```bash
# macOS/Linux
curl -fsSL https://ollama.com/install.sh | sh

# Or download from https://ollama.ai
```

#### Pull AI Model

```bash
# Recommended: Qwen 2.5 Coder (7B parameters)
ollama pull qwen2.5-coder:7b

# Alternative: DeepSeek Coder
ollama pull deepseek-coder-v2

# Alternative: Smaller/faster model
ollama pull qwen2.5-coder:1.5b
```

#### Start Ollama Server

```bash
ollama serve
```

Keep this running in a terminal window.

### Step 2: Install Yyama

```bash
# Clone repository
git clone https://github.com/erevtsov/yyama.git
cd yyama

# Install with uv (recommended)
uv sync

# Or with pip
pip install -e .
```

### Step 3: Verify Installation

```bash
yyama list-templates
```

You should see available templates listed.

## Basic Usage

### Create Your First Project

```bash
yyama create --requirements "Build a REST API for managing books"
```

This will:
1. Detect project type (web_app)
2. Generate a project name (e.g., "books_api")
3. Create project structure
4. Generate working code

### Specify Project Name

```bash
yyama create \
  --requirements "Build a REST API for managing books" \
  --name "library-api"
```

### Choose Output Directory

```bash
yyama create \
  --requirements "Build a REST API for managing books" \
  --output ~/projects
```

### Specify Template Type

If auto-detection picks the wrong type:

```bash
yyama create \
  --template web_app \
  --requirements "Book management system"
```

## Advanced Usage

### Complex Requirements

You can provide detailed requirements:

```bash
yyama create --requirements "
Build a FastAPI REST API for managing books with the following features:
- CRUD operations for books (title, author, ISBN, year)
- PostgreSQL database with SQLAlchemy
- JWT authentication
- Pagination and filtering
- OpenAPI documentation
"
```

### Project Context Variables

The generator uses these context variables (auto-detected or specified):

- `project_name`: Python package name (auto-generated from requirements)
- `description`: Project description (from requirements)
- `author`: Your name (defaults to "Your Name")
- `email`: Your email (defaults to "your.email@example.com")
- `python_version`: Python version (defaults to "3.11")

To customize, you'll need to modify the CLI or template context.

## Generated Project Structure

### Web App Template

When you create a web app project, you get:

```
my-project/
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
├── README.md                 # Project documentation
├── pyproject.toml            # Dependencies and configuration
├── src/
│   └── my_project/
│       ├── __init__.py       # Package init with version
│       ├── main.py           # FastAPI application entry point
│       ├── config.py         # Settings with pydantic-settings
│       ├── models/           # SQLAlchemy database models
│       │   └── __init__.py
│       ├── routes/           # API route handlers
│       │   └── __init__.py
│       └── services/         # Business logic layer
│           └── __init__.py
└── tests/
    ├── __init__.py
    └── conftest.py           # Pytest fixtures and configuration
```

### Running Generated Projects

#### Web App

```bash
cd my-project

# Install dependencies
uv sync

# Copy environment template
cp .env.example .env

# Run development server
uv run uvicorn my_project.main:app --reload

# View API docs
open http://localhost:8000/docs
```

#### Run Tests

```bash
uv run pytest
```

#### Type Checking

```bash
uv run mypy src/
```

#### Linting

```bash
uv run ruff check src/
```

## Customization

### Modifying Generated Projects

After generation, you can customize:

1. **Dependencies** - Edit `pyproject.toml`
2. **Configuration** - Edit `src/*/config.py`
3. **Environment** - Edit `.env`
4. **Structure** - Add new modules, routes, models

### Creating Custom Templates

See [TEMPLATES.md](./TEMPLATES.md) for guide on creating custom templates.

## Troubleshooting

### Ollama Not Running

**Error:** Connection refused to Ollama

**Solution:**
```bash
# Start Ollama in a separate terminal
ollama serve
```

### Model Not Found

**Error:** Model not available

**Solution:**
```bash
# Pull the model
ollama pull qwen2.5-coder:7b

# Verify it's available
ollama list
```

### Template Not Found

**Error:** Template 'xyz' not found

**Solution:**
```bash
# List available templates
yyama list-templates

# Use correct template name
yyama create --template web_app --requirements "..."
```

### Permission Errors

**Error:** Permission denied creating files

**Solution:**
```bash
# Ensure output directory is writable
chmod +w ./output-dir

# Or use a different output directory
yyama create --output ~/my-projects --requirements "..."
```

### Import Errors

**Error:** Module not found

**Solution:**
```bash
# Reinstall yyama
cd yyama
uv sync

# Or reinstall with pip
pip install -e .
```

### Generated Project Won't Run

**Issue:** Import errors in generated project

**Solution:**
```bash
cd generated-project

# Install dependencies
uv sync

# Ensure you're in the project directory
uv run uvicorn package_name.main:app --reload
```

## Best Practices

### 1. Clear Requirements

✅ **Good:**
```bash
yyama create --requirements "Build a FastAPI REST API for managing todo items with PostgreSQL and user authentication"
```

❌ **Bad:**
```bash
yyama create --requirements "Make an app"
```

### 2. Use Specific Names

✅ **Good:**
```bash
yyama create --name "todo-api" --requirements "..."
```

❌ **Bad:**
```bash
# Auto-generated names might be generic
yyama create --requirements "..." # Might create "web_app_project"
```

### 3. Review Generated Code

Always review the generated code before:
- Committing to version control
- Deploying to production
- Sharing with others

### 4. Customize After Generation

Use generated projects as starting points:
- Add business logic
- Implement authentication
- Add database models
- Write comprehensive tests

### 5. Keep Ollama Updated

```bash
# Update Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Update models
ollama pull qwen2.5-coder:7b
```

## Examples

### Example 1: Simple Todo API

```bash
yyama create \
  --requirements "Build a REST API for managing todos with title, description, and completed status" \
  --name "todo-api"

cd todo-api
uv sync
uv run uvicorn todo_api.main:app --reload
```

### Example 2: User Management Service

```bash
yyama create \
  --requirements "Create a user management service with registration, login, and profile management using FastAPI and PostgreSQL" \
  --name "user-service"

cd user-service

# Configure database
echo "DATABASE_URL=postgresql://user:pass@localhost/users" > .env

uv sync
uv run uvicorn user_service.main:app --reload
```

### Example 3: Custom Output Location

```bash
yyama create \
  --requirements "Build an API for managing blog posts" \
  --name "blog-api" \
  --output ~/workspace/projects

cd ~/workspace/projects/blog-api
uv sync
uv run uvicorn blog_api.main:app --reload
```

## Next Steps

After generating a project:

1. **Read the generated README.md** - Contains project-specific instructions
2. **Review pyproject.toml** - Understand dependencies
3. **Configure environment** - Set up `.env` file
4. **Add business logic** - Implement your features
5. **Write tests** - Add comprehensive test coverage
6. **Set up CI/CD** - Automate testing and deployment

## Getting Help

- Check [GitHub Issues](https://github.com/erevtsov/yyama/issues)
- Read the [main README](../README.md)
- Review template documentation in [TEMPLATES.md](./TEMPLATES.md)
