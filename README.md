# Yyama

> AI-powered project generator that creates complete, production-ready projects from natural language requirements.

Yyama is a generic agentic orchestration framework that uses AI (via Ollama) to understand your project requirements and automatically scaffolds complete, working projects with best practices built-in.

## 🌟 Features

- **AI-Powered**: Automatically detects project type from natural language requirements
- **Complete Projects**: Generates full project structure with working code, tests, and documentation
- **Template-Based**: Plugin architecture with extensible templates
- **Production Ready**: Includes configuration, testing, type checking, and linting setup
- **Framework Agnostic**: Supports multiple frameworks (FastAPI, Flask, Click, Typer, etc.)

## 🚀 Quick Start

### Prerequisites

1. **Python 3.11+**
2. **Ollama** running locally with a code model:
   ```bash
   # Install Ollama (https://ollama.ai)
   curl -fsSL https://ollama.com/install.sh | sh

   # Pull a code generation model
   ollama pull qwen2.5-coder:7b

   # Start Ollama server
   ollama serve
   ```

3. **(Optional) Aider** for enhanced code generation:
   ```bash
   pip install aider-chat
   ```

### Installation

```bash
# Clone the repository
git clone https://github.com/erevtsov/yyama.git
cd yyama

# Install with uv (recommended)
uv sync

# Or with pip
pip install -e .
```

## 📖 Usage

### Create a Project

The simplest way to create a project is to describe what you want:

```bash
yyama create --requirements "Build a FastAPI REST API for managing todos"
```

Yyama will:
1. 🔍 Analyze your requirements
2. 🎯 Detect the best project type (web_app, cli_tool, data_pipeline, library)
3. 💡 Suggest a project name
4. 📁 Generate a complete project structure
5. ✅ Create working code with tests

### Specify Project Details

```bash
# Specify project name
yyama create \
  --requirements "Build a REST API for user management" \
  --name "user-api"

# Specify output directory
yyama create \
  --requirements "Build a CLI tool for file conversion" \
  --output ./my-projects

# Explicitly choose template type
yyama create \
  --template web_app \
  --requirements "Todo management API"
```

### List Available Templates

```bash
yyama list-templates
```

Output:
```
📋 Available Templates:

  web_app
    Web application with REST API (FastAPI/Flask)
    Keywords: api, rest, web, fastapi, flask, http, server, endpoint, route, service

Total: 1 templates
```

## 🎯 Project Types

### Web Application (`web_app`)

**Best for:** REST APIs, web services, HTTP servers

**Keywords:** api, rest, web, fastapi, flask, http, server, endpoint, route, service

**Example:**
```bash
yyama create --requirements "Build a FastAPI API for managing blog posts with SQLAlchemy"
```

**Generated structure:**
```
my-project/
├── src/
│   └── my_project/
│       ├── main.py          # FastAPI application
│       ├── config.py        # Settings management
│       ├── models/          # SQLAlchemy models
│       ├── routes/          # API endpoints
│       └── services/        # Business logic
├── tests/
│   ├── conftest.py          # Pytest fixtures
│   └── test_*.py            # Test files
├── pyproject.toml           # Dependencies
├── .env.example             # Environment template
└── README.md                # Documentation
```

**Included:**
- ✅ FastAPI with async support
- ✅ Pydantic for validation
- ✅ SQLAlchemy ORM + Alembic migrations
- ✅ Configuration management
- ✅ CORS middleware
- ✅ Testing setup with pytest
- ✅ Type checking (mypy)
- ✅ Linting (ruff)

**Running the generated project:**
```bash
cd my-project
uv sync
uv run uvicorn my_project.main:app --reload
# Visit http://localhost:8000/docs for API documentation
```

### CLI Tool (`cli_tool`) - Coming Soon

**Best for:** Command-line applications, terminal tools, scripts

**Keywords:** cli, command, terminal, tool, script

### Data Pipeline (`data_pipeline`) - Coming Soon

**Best for:** ETL pipelines, data processing, analytics

**Keywords:** etl, pipeline, data, transform, extract, load

### Library (`library`) - Coming Soon

**Best for:** Reusable packages, SDKs, utilities

**Keywords:** library, package, sdk, util

## 🏗️ Architecture

Yyama is built with a modular, extensible architecture:

```
yyama/
├── integrations/         # External tool integrations
│   └── aider.py         # Aider CLI wrapper for code generation
├── orchestration/       # LangGraph-based workflow (future)
│   └── state.py        # State management for agents
├── templates/           # Template system
│   ├── base.py         # Base template class
│   ├── registry.py     # Template discovery
│   ├── detector.py     # AI-based type detection
│   └── web_app/        # Web app template implementation
└── cli/                # Command-line interface
    └── main.py         # Click-based CLI
```

### Template System

Templates are plugins that define project structure:

```python
from yyama.templates.base import BaseTemplate

class MyTemplate(BaseTemplate):
    @property
    def name(self) -> str:
        return "my_template"

    @property
    def keywords(self) -> List[str]:
        return ["keyword1", "keyword2"]

    def scaffold(self, project_path: Path, context: Dict) -> List[Path]:
        # Create project structure
        # Render Jinja2 templates
        # Return list of created files
        pass
```

### AI Detection

Yyama uses Ollama to analyze your requirements and determine the best project type:

```python
from yyama.templates.detector import detect_template_type

template_type = detect_template_type(
    "Build a REST API for managing users"
)
# Returns: "web_app"
```

## 🔧 Configuration

### Model Selection

By default, Yyama uses `qwen2.5-coder:7b` for AI detection. You can modify this in the source:

```python
# In src/yyama/templates/detector.py
def detect_template_type(requirements: str, model: str = "qwen2.5-coder:7b"):
    ...
```

### Ollama Connection

Ensure Ollama is running on `http://127.0.0.1:11434` (default). If using a different host:

```python
# In src/yyama/integrations/aider.py
AiderExecutor(
    ollama_api_base="http://your-ollama-host:11434"
)
```

## 🧪 Examples

### Example 1: Todo API

```bash
yyama create --requirements "Build a FastAPI REST API for managing todos with PostgreSQL"
```

Creates a complete FastAPI application with:
- Todo CRUD endpoints
- PostgreSQL configuration
- SQLAlchemy models
- Alembic migrations
- API documentation

### Example 2: User Management Service

```bash
yyama create \
  --requirements "Create a web service for user authentication with JWT tokens" \
  --name "auth-service"
```

### Example 3: Batch Processing Pipeline (Future)

```bash
yyama create \
  --template data_pipeline \
  --requirements "ETL pipeline that extracts from PostgreSQL, transforms with Polars, loads to DuckDB"
```

## 🛠️ Development

### Project Structure

```
yyama/
├── src/yyama/           # Source code
├── templates/           # Jinja2 templates for project generation
├── tests/               # Tests (to be added)
└── pyproject.toml       # Dependencies and configuration
```

### Adding a New Template

1. Create template implementation:
```python
# src/yyama/templates/my_template/template.py
from ..base import BaseTemplate

class MyTemplate(BaseTemplate):
    # Implement abstract methods
    ...
```

2. Create Jinja2 templates:
```
templates/my_template/
├── pyproject.toml.j2
├── README.md.j2
└── src/
    └── main.py.j2
```

3. Register in CLI:
```python
# src/yyama/cli/main.py
from ..templates.my_template.template import MyTemplate

register_template(MyTemplate())
```

### Running Tests

```bash
# Install dev dependencies
uv sync --dev

# Run tests
uv run pytest

# Type checking
uv run mypy src/

# Linting
uv run ruff check src/
```

## 🗺️ Roadmap

### v0.1.0 (Current - MVP)
- ✅ Core template system
- ✅ Web app template (FastAPI)
- ✅ AI-based project type detection
- ✅ CLI interface

### v0.2.0 (Planned)
- ⬜ CLI tool template
- ⬜ Data pipeline template
- ⬜ Library template
- ⬜ Enhanced Aider integration

### v0.3.0 (Future)
- ⬜ Full LangGraph orchestration
- ⬜ Planning agent (architectural design)
- ⬜ Execution agent (Aider-powered code generation)
- ⬜ Testing agent (automated validation)
- ⬜ Iterative improvement loops

### v1.0.0 (Vision)
- ⬜ Custom template creation wizard
- ⬜ Template marketplace
- ⬜ Multi-framework support
- ⬜ Cloud deployment integration
- ⬜ CI/CD pipeline generation

## 📚 Technical Details

### Dependencies

**Core:**
- `langchain` - LLM framework
- `langchain-ollama` - Ollama integration
- `langgraph` - Agent orchestration (future)
- `click` - CLI framework
- `jinja2` - Template rendering
- `pydantic` - Data validation

**Templates:**
- `polars` - Data processing (for data pipeline template)
- `duckdb` - Analytics database (for data pipeline template)

**Development:**
- `pytest` - Testing framework
- `mypy` - Static type checking
- `ruff` - Fast linter and formatter

### Why These Technologies?

- **Ollama**: Local, private AI inference without API costs
- **LangGraph**: Powerful agent orchestration with cyclical workflows
- **Aider**: Best-in-class AI pair programmer for code generation
- **uv**: Fast, modern Python package management
- **Jinja2**: Flexible, battle-tested template engine

## 🤝 Contributing

Contributions are welcome! Areas we'd love help with:

1. **New Templates**: CLI tools, data pipelines, libraries
2. **Enhanced Detection**: Better AI prompts for project type detection
3. **Testing**: Comprehensive test coverage
4. **Documentation**: More examples and guides
5. **Orchestration**: Implement the full LangGraph workflow

### Development Setup

```bash
# Clone and install
git clone https://github.com/erevtsov/yyama.git
cd yyama
uv sync --dev

# Make changes

# Run tests
uv run pytest

# Submit PR
```

## 📄 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com) and [LangGraph](https://langchain-ai.github.io/langgraph/)
- AI inference powered by [Ollama](https://ollama.ai)
- Inspired by [Aider](https://aider.chat)
- Package management with [uv](https://github.com/astral-sh/uv)

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/erevtsov/yyama/issues)
- **Discussions**: [GitHub Discussions](https://github.com/erevtsov/yyama/discussions)

---

**Built with ❤️ using AI-powered development**
