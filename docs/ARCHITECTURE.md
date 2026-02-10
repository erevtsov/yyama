# Yyama Architecture

Technical architecture and design decisions for the Yyama framework.

## Overview

Yyama is designed as a modular, extensible framework for AI-powered project generation. It uses a plugin-based template system with AI-driven detection and (planned) multi-agent orchestration.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        User Interface                        │
│                                                               │
│  ┌───────────────┐          ┌──────────────────────────┐    │
│  │   CLI (Click) │          │  Python API (future)     │    │
│  │               │          │                          │    │
│  │  - create     │          │  from yyama import       │    │
│  │  - list       │          │      create_project()    │    │
│  └───────┬───────┘          └────────────┬─────────────┘    │
└──────────┼──────────────────────────────┼──────────────────┘
           │                               │
           ▼                               ▼
┌─────────────────────────────────────────────────────────────┐
│                      Core Framework                          │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │           Template System (Plugin-based)            │    │
│  │                                                       │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌───────────┐ │    │
│  │  │   Registry   │  │   Detector   │  │   Base    │ │    │
│  │  │              │  │              │  │  Template │ │    │
│  │  │ - discover   │  │ - AI detect  │  │           │ │    │
│  │  │ - register   │  │ - keywords   │  │ - props   │ │    │
│  │  │ - get        │  │              │  │ - methods │ │    │
│  │  └──────┬───────┘  └──────┬───────┘  └─────┬─────┘ │    │
│  └─────────┼──────────────────┼─────────────────┼───────┘    │
│            │                  │                 │             │
│            ▼                  ▼                 ▼             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              Concrete Templates                     │    │
│  │                                                       │    │
│  │  ┌────────────┐ ┌────────────┐ ┌─────────────────┐ │    │
│  │  │  Web App   │ │  CLI Tool  │ │  Data Pipeline  │ │    │
│  │  │            │ │  (future)  │ │    (future)     │ │    │
│  │  │ - FastAPI  │ │            │ │                 │ │    │
│  │  │ - Flask    │ │ - Click    │ │ - Polars       │ │    │
│  │  │            │ │ - Typer    │ │ - DuckDB       │ │    │
│  │  └────────────┘ └────────────┘ └─────────────────┘ │    │
│  │                                                       │    │
│  │  ┌──────────────────────────────────────────────┐   │    │
│  │  │         Library Template (future)            │   │    │
│  │  └──────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │         Integrations (External Tools)                │    │
│  │                                                       │    │
│  │  ┌──────────────┐          ┌──────────────────────┐ │    │
│  │  │    Aider     │          │   Ollama (AI)        │ │    │
│  │  │              │          │                      │ │    │
│  │  │ - CLI wrap   │          │ - Template detect    │ │    │
│  │  │ - Code gen   │          │ - Name suggest       │ │    │
│  │  │ - Architect  │          │ - Planning (future)  │ │    │
│  │  └──────────────┘          └──────────────────────┘ │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │       Orchestration (Future - LangGraph)            │    │
│  │                                                       │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐  │    │
│  │  │ Planning │→ │Execution │→ │  Testing Agent   │  │    │
│  │  │  Agent   │  │  Agent   │  │                  │  │    │
│  │  └──────────┘  └──────────┘  └──────────────────┘  │    │
│  │                      ↓                               │    │
│  │                 State Graph                          │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────┐
│                     Output Layer                             │
│                                                               │
│  ┌──────────────────────┐    ┌──────────────────────────┐   │
│  │  Jinja2 Rendering    │    │  File System             │   │
│  │                      │    │                          │   │
│  │  - Templates         │ → │  - Create directories    │   │
│  │  - Context vars      │    │  - Write files           │   │
│  │  - Filters           │    │  - Set permissions       │   │
│  └──────────────────────┘    └──────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
           │
           ▼
    Generated Project
```

## Data Flow

### Project Creation Flow

```
1. User Input
   ↓
   CLI: yyama create --requirements "..."
   ↓
2. Template Detection
   ↓
   Detector.detect_template_type(requirements)
   ↓ (calls Ollama)
   AI analyzes keywords → returns template type
   ↓
3. Template Retrieval
   ↓
   Registry.get(template_type) → Template instance
   ↓
4. Context Preparation
   ↓
   {
     project_name: auto-generated or user-provided,
     description: from requirements,
     author: default or config,
     ...
   }
   ↓
5. Dependency Resolution
   ↓
   Template.get_dependencies(requirements) → List[str]
   ↓
6. Scaffolding
   ↓
   Template.scaffold(project_path, context)
   ├─ Create directories
   ├─ Render Jinja2 templates
   ├─ Write files
   └─ Return created file paths
   ↓
7. Output
   ↓
   Display summary to user
   Complete!
```

## Component Details

### 1. Template System

#### BaseTemplate (Abstract Class)

Defines the contract for all templates:

```python
class BaseTemplate(ABC):
    # Properties
    @property name(self) -> str
    @property description(self) -> str
    @property keywords(self) -> List[str]

    # Methods
    def get_dependencies(requirements) -> List[str]
    def scaffold(project_path, context) -> List[Path]

    # Helpers
    def render_template(template_name, context) -> str
    def create_file(file_path, content) -> None
    def create_empty_file(file_path) -> None
```

**Responsibilities:**
- Define project structure
- Determine dependencies
- Generate files from templates
- Provide metadata for detection

#### Template Registry

Central registry for template discovery:

```python
class TemplateRegistry:
    def register(template: BaseTemplate)
    def get(name: str) -> Optional[BaseTemplate]
    def list_templates() -> List[Dict]
    def find_by_keywords(keywords) -> List[BaseTemplate]
```

**Features:**
- Singleton pattern (global registry)
- Auto-discovery of templates
- Keyword-based search

#### Template Detector

AI-powered template selection:

```python
def detect_template_type(requirements: str) -> str:
    # Uses Ollama to analyze requirements
    # Matches against template keywords
    # Returns best template name
```

**AI Prompt Strategy:**
- Provides available template types
- Describes each with keywords
- Asks AI to classify
- Returns single type name

### 2. Integrations

#### Aider Integration

Wrapper around Aider CLI:

```python
class AiderExecutor:
    def execute_task(message, files, auto_approve)
    def execute_with_architect_mode(message, read_files)
    def parse_output(result) -> Dict
```

**Use Cases:**
- Enhanced code generation (future)
- Architectural planning (future)
- Code refactoring (future)

**Current Status:** Implemented but not yet used in MVP

#### Ollama Integration

LangChain integration for AI:

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen2.5-coder:7b")
response = llm.invoke(prompt)
```

**Use Cases:**
- Template type detection ✅
- Project name suggestion ✅
- Planning agent (future)
- Code review agent (future)

### 3. Orchestration (Future)

#### State Management

TypedDict-based state for LangGraph:

```python
class AgentState(TypedDict):
    # Communication
    messages: List[BaseMessage]

    # Planning
    project_requirements: str
    architectural_plan: dict

    # Execution
    generated_files: List[dict]

    # Testing
    test_results: List[dict]
    validation_passed: bool

    # Control
    current_step: str
    retry_count: int
```

#### Agent Workflow (Planned)

```
Planning Agent
    ↓ (creates architectural plan)
Execution Agent
    ↓ (generates code with Aider)
Testing Agent
    ↓ (runs tests, validates)
Decision Node
    ├─ Tests pass → Done
    └─ Tests fail → Back to Execution (with fixes)
```

### 4. CLI Interface

Click-based command-line interface:

```python
@click.group()
def cli():
    """Main CLI entry point"""

@cli.command()
@click.option("--requirements")
@click.option("--template")
@click.option("--name")
@click.option("--output")
def create(...):
    """Create command implementation"""
```

**Commands:**
- `yyama create` - Generate project
- `yyama list-templates` - Show templates

**Future Commands:**
- `yyama add-feature` - Add to existing project
- `yyama refactor` - Refactor code
- `yyama test` - Generate tests

## Design Decisions

### 1. Plugin-Based Templates

**Why:** Extensibility without modifying core

**Benefits:**
- Easy to add new project types
- Users can create custom templates
- Clear separation of concerns

**Trade-offs:**
- More complex than hardcoded templates
- Requires registry pattern

### 2. AI-Based Detection

**Why:** Better UX than manual selection

**Benefits:**
- Natural language input
- Intelligent matching
- Learns from keywords

**Trade-offs:**
- Requires Ollama running
- Can misclassify edge cases
- Adds latency (~2 seconds)

### 3. Jinja2 Templating

**Why:** Industry standard, flexible

**Benefits:**
- Familiar to Python developers
- Powerful features (loops, conditionals)
- Good tooling support

**Trade-offs:**
- Another dependency
- Template syntax to learn

### 4. Subprocess for Aider

**Why:** No official Python API

**Benefits:**
- Uses stable CLI interface
- Full control over arguments
- Matches Aider's documentation

**Trade-offs:**
- Requires Aider installed
- Subprocess overhead
- Harder to test

### 5. LangGraph for Orchestration

**Why:** Built for agent workflows

**Benefits:**
- Cyclical workflows (retry loops)
- Built-in state management
- Checkpointing for debugging
- Conditional routing

**Trade-offs:**
- Learning curve
- Additional complexity
- Not yet implemented

## Technology Stack

### Core Dependencies

| Package | Purpose | Why Chosen |
|---------|---------|------------|
| click | CLI framework | Simple, powerful, widely used |
| jinja2 | Template rendering | Industry standard |
| pydantic | Data validation | Type safety, settings management |
| langchain | LLM framework | Rich ecosystem, abstractions |
| langchain-ollama | Ollama integration | Local AI, no API costs |
| langgraph | Agent orchestration | Built for multi-agent workflows |
| pyyaml | Config files | Standard for metadata |

### Development Dependencies

| Package | Purpose |
|---------|---------|
| pytest | Testing framework |
| pytest-mock | Mocking utilities |
| mypy | Static type checking |
| ruff | Fast linter/formatter |

## Performance Considerations

### Current Performance

- **Template detection:** ~2 seconds (Ollama inference)
- **Project generation:** <1 second (file creation)
- **Total time:** ~3-5 seconds for small projects

### Optimization Opportunities

1. **Cache AI responses** - Same requirements → same template
2. **Parallel file creation** - Use async I/O
3. **Smaller models** - qwen2.5-coder:1.5b for detection
4. **Pre-compiled templates** - Jinja2 compilation cache

## Security Considerations

### Current Mitigations

1. **Local AI** - No data sent to external APIs
2. **Template validation** - Schema checks on templates
3. **Path traversal prevention** - Validate output paths
4. **Dependency pinning** - Minimum versions specified

### Future Enhancements

1. **Template signing** - Verify template authenticity
2. **Sandboxing** - Isolate template execution
3. **Audit logging** - Track all operations
4. **Permission model** - Control what templates can do

## Testing Strategy

### Unit Tests

- Template class methods
- Registry operations
- Detector logic
- CLI commands

### Integration Tests

- End-to-end project generation
- Template + detector integration
- File creation verification

### Template Tests

- Jinja2 rendering
- Context validation
- File structure verification

## Extension Points

### Adding New Templates

1. Extend `BaseTemplate`
2. Create Jinja2 templates
3. Register in CLI
4. Add tests

### Custom AI Models

1. Modify `detector.py`
2. Change model parameter
3. Adjust prompts

### Alternative Backends

1. Implement new integrations
2. Add to `integrations/`
3. Wire into templates

## Future Architecture

### Planned Enhancements

1. **Full Agent Orchestration**
   - Planning → Execution → Testing loop
   - Automated code improvement
   - Multi-file refactoring

2. **Template Marketplace**
   - Community templates
   - Template versioning
   - Dependency resolution

3. **Cloud Integration**
   - Deploy generated projects
   - CI/CD pipeline generation
   - Infrastructure as code

4. **IDE Integration**
   - VS Code extension
   - PyCharm plugin
   - Language server protocol

## References

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Ollama Documentation](https://ollama.ai/docs)
- [Aider Documentation](https://aider.chat/docs)
- [Jinja2 Documentation](https://jinja.palletsprojects.com/)
- [Click Documentation](https://click.palletsprojects.com/)
