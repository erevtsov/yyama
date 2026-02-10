# Template Development Guide

Learn how to create custom templates for Yyama.

## Table of Contents

- [Template Basics](#template-basics)
- [Creating a Template](#creating-a-template)
- [Template Structure](#template-structure)
- [Jinja2 Templates](#jinja2-templates)
- [Best Practices](#best-practices)
- [Example: CLI Tool Template](#example-cli-tool-template)

## Template Basics

Templates in Yyama define:
1. **Project structure** - Directories and files to create
2. **Dependencies** - Python packages needed
3. **Keywords** - Terms for AI-based detection
4. **Scaffolding logic** - How to generate the project

### Template Lifecycle

```
User provides requirements
        ↓
AI detects template type (using keywords)
        ↓
Template.get_dependencies() → determines packages
        ↓
Template.scaffold() → creates project structure
        ↓
Project ready for use
```

## Creating a Template

### Step 1: Create Template Class

```python
# src/yyama/templates/my_template/template.py

from pathlib import Path
from typing import Dict, List, Any
from ..base import BaseTemplate
import logging

logger = logging.getLogger(__name__)


class MyTemplate(BaseTemplate):
    """Template for my custom project type."""

    @property
    def name(self) -> str:
        """Unique template identifier."""
        return "my_template"

    @property
    def description(self) -> str:
        """Human-readable description."""
        return "My custom project template"

    @property
    def keywords(self) -> List[str]:
        """Keywords for AI detection."""
        return [
            "keyword1",
            "keyword2",
            "custom",
            "myframework",
        ]

    def get_dependencies(self, requirements: str) -> List[str]:
        """
        Determine dependencies based on requirements.

        Args:
            requirements: User's project requirements

        Returns:
            List of dependency strings (e.g., ['package>=1.0.0'])
        """
        deps = [
            "pydantic>=2.5.0",
            "python-dotenv>=1.0.0",
        ]

        # Add conditional dependencies
        if "database" in requirements.lower():
            deps.append("sqlalchemy>=2.0.0")

        if "redis" in requirements.lower():
            deps.append("redis>=5.0.0")

        return deps

    def scaffold(
        self,
        project_path: Path,
        context: Dict[str, Any]
    ) -> List[Path]:
        """
        Create project structure and files.

        Args:
            project_path: Where to create the project
            context: Template variables (project_name, description, etc.)

        Returns:
            List of created file paths
        """
        created_files = []

        # Extract context
        project_name = context.get("project_name", "my_project")
        context.setdefault("description", "A custom project")
        context.setdefault("author", "Your Name")
        context.setdefault("python_version", "3.11")

        # Define paths
        src_dir = project_path / "src" / project_name
        tests_dir = project_path / "tests"

        # Create pyproject.toml
        pyproject_content = self.render_template(
            "pyproject.toml.j2",
            context
        )
        pyproject_path = project_path / "pyproject.toml"
        self.create_file(pyproject_path, pyproject_content)
        created_files.append(pyproject_path)

        # Create .gitignore
        gitignore_content = self.render_template(
            ".gitignore.j2",
            context
        )
        gitignore_path = project_path / ".gitignore"
        self.create_file(gitignore_path, gitignore_content)
        created_files.append(gitignore_path)

        # Create README
        readme_content = self.render_template(
            "README.md.j2",
            context
        )
        readme_path = project_path / "README.md"
        self.create_file(readme_path, readme_content)
        created_files.append(readme_path)

        # Create source files
        main_content = self.render_template(
            "src/main.py.j2",
            context
        )
        main_path = src_dir / "main.py"
        self.create_file(main_path, main_content)
        created_files.append(main_path)

        # Create __init__.py
        init_path = src_dir / "__init__.py"
        self.create_file(
            init_path,
            f'"""{ context["description"] }"""\n\n__version__ = "0.1.0"\n'
        )
        created_files.append(init_path)

        # Create subdirectories
        for subdir in ["utils", "config"]:
            init_path = src_dir / subdir / "__init__.py"
            self.create_empty_file(init_path)
            created_files.append(init_path)

        # Create test structure
        test_init = tests_dir / "__init__.py"
        self.create_empty_file(test_init)
        created_files.append(test_init)

        conftest_content = self.render_template(
            "tests/conftest.py.j2",
            context
        )
        conftest_path = tests_dir / "conftest.py"
        self.create_file(conftest_path, conftest_content)
        created_files.append(conftest_path)

        logger.info(
            f"Created {len(created_files)} files for {self.name} template"
        )

        return created_files
```

### Step 2: Create __init__.py

```python
# src/yyama/templates/my_template/__init__.py

from .template import MyTemplate

__all__ = ["MyTemplate"]
```

### Step 3: Create Jinja2 Templates

Create template files in `templates/my_template/`:

```
templates/my_template/
├── pyproject.toml.j2
├── .gitignore.j2
├── README.md.j2
├── src/
│   └── main.py.j2
└── tests/
    └── conftest.py.j2
```

### Step 4: Register Template

```python
# src/yyama/cli/main.py

from ..templates.my_template.template import MyTemplate

def initialize_templates():
    registry = get_registry()
    register_template(WebAppTemplate())
    register_template(MyTemplate())  # Add this line
```

## Template Structure

### Base Class Methods

#### Required Properties

```python
@property
def name(self) -> str:
    """Unique identifier for template"""
    return "template_name"

@property
def description(self) -> str:
    """Human-readable description"""
    return "Short description of template"

@property
def keywords(self) -> List[str]:
    """Keywords for AI-based detection"""
    return ["keyword1", "keyword2"]
```

#### Required Methods

```python
def get_dependencies(self, requirements: str) -> List[str]:
    """Return list of Python dependencies"""
    return ["package1>=1.0.0", "package2>=2.0.0"]

def scaffold(
    self,
    project_path: Path,
    context: Dict[str, Any]
) -> List[Path]:
    """Create project structure"""
    # Create files and directories
    return [list_of_created_files]
```

#### Helper Methods (Inherited from BaseTemplate)

```python
# Render Jinja2 template
content = self.render_template("file.j2", context)

# Create file with content
self.create_file(file_path, content)

# Create empty file
self.create_empty_file(file_path)

# Copy static file
self.copy_static_file(source, dest)

# Get template directory
template_dir = self.get_template_dir()
```

### Context Variables

Available in all Jinja2 templates:

```python
context = {
    "project_name": "my_project",      # Python package name
    "description": "Project description",
    "author": "Your Name",
    "email": "your@email.com",
    "python_version": "3.11",
}
```

You can add custom variables:

```python
context["custom_var"] = "value"
content = self.render_template("file.j2", context)
```

## Jinja2 Templates

### Basic Template

```jinja2
{# pyproject.toml.j2 #}
[project]
name = "{{ project_name }}"
version = "0.1.0"
description = "{{ description }}"
requires-python = ">={{ python_version }}"

dependencies = [
    "package1>=1.0.0",
    "package2>=2.0.0",
]
```

### Conditionals

```jinja2
{# main.py.j2 #}
"""{{ description }}"""

{% if include_database %}
from sqlalchemy import create_engine
{% endif %}

def main():
    {% if debug_mode %}
    print("Debug mode enabled")
    {% endif %}
    pass
```

### Loops

```jinja2
{# README.md.j2 #}
# {{ project_name }}

## Features

{% for feature in features %}
- {{ feature }}
{% endfor %}
```

### Filters

```jinja2
{# Example filters #}
{{ project_name | upper }}
{{ description | truncate(50) }}
{{ python_version | replace('.', '') }}
```

## Best Practices

### 1. Clear Keywords

Choose keywords that clearly identify your template:

✅ **Good:**
```python
keywords = ["cli", "command", "terminal", "argparse", "click", "typer"]
```

❌ **Bad:**
```python
keywords = ["tool", "app", "program"]  # Too generic
```

### 2. Conditional Dependencies

Only include what's needed:

```python
def get_dependencies(self, requirements: str) -> List[str]:
    deps = ["core-package>=1.0.0"]

    # Add based on requirements
    if "postgres" in requirements.lower():
        deps.append("psycopg2-binary>=2.9.0")

    if "redis" in requirements.lower():
        deps.append("redis>=5.0.0")

    return deps
```

### 3. Consistent Structure

Follow Python packaging standards:

```
project/
├── src/
│   └── package_name/
│       ├── __init__.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── conftest.py
├── pyproject.toml
├── README.md
└── .gitignore
```

### 4. Include Tests

Always generate test structure:

```python
# Create test directory
tests_dir = project_path / "tests"

# conftest.py with fixtures
conftest_content = self.render_template("tests/conftest.py.j2", context)
self.create_file(tests_dir / "conftest.py", conftest_content)

# Example test file
test_content = self.render_template("tests/test_example.py.j2", context)
self.create_file(tests_dir / "test_example.py", test_content)
```

### 5. Documentation

Generate helpful README:

```jinja2
{# README.md.j2 #}
# {{ project_name }}

{{ description }}

## Installation

\`\`\`bash
uv sync
\`\`\`

## Usage

\`\`\`bash
python -m {{ project_name }}
\`\`\`

## Testing

\`\`\`bash
pytest
\`\`\`
```

### 6. Configuration Files

Include common config files:

- `.gitignore` - Version control ignores
- `.env.example` - Environment variables template
- `pyproject.toml` - Dependencies and tool configuration
- `.pre-commit-config.yaml` - Pre-commit hooks (optional)

### 7. Error Handling

Handle missing templates gracefully:

```python
try:
    content = self.render_template("file.j2", context)
except FileNotFoundError:
    logger.warning(f"Template file.j2 not found, using default")
    content = "# Default content\n"
```

## Example: CLI Tool Template

Complete example of a CLI tool template:

```python
# src/yyama/templates/cli_tool/template.py

from pathlib import Path
from typing import Dict, List, Any
from ..base import BaseTemplate
import logging

logger = logging.getLogger(__name__)


class CLITemplate(BaseTemplate):
    """Template for command-line applications."""

    @property
    def name(self) -> str:
        return "cli_tool"

    @property
    def description(self) -> str:
        return "Command-line application (Click/Typer)"

    @property
    def keywords(self) -> List[str]:
        return [
            "cli",
            "command",
            "terminal",
            "tool",
            "script",
            "click",
            "typer",
            "argparse",
        ]

    def get_dependencies(self, requirements: str) -> List[str]:
        """Return CLI dependencies."""
        deps = ["pydantic>=2.5.0"]

        req_lower = requirements.lower()

        # Choose CLI framework
        if "typer" in req_lower:
            deps.append("typer[all]>=0.9.0")
        else:
            deps.append("click>=8.1.0")

        # Add rich for nice output
        if "color" in req_lower or "rich" in req_lower:
            deps.append("rich>=13.0.0")

        return deps

    def scaffold(
        self,
        project_path: Path,
        context: Dict[str, Any]
    ) -> List[Path]:
        """Create CLI project structure."""
        created_files = []

        project_name = context.get("project_name", "cli_tool")
        context.setdefault("cli_framework", "click")
        src_dir = project_path / "src" / project_name

        # pyproject.toml with CLI entry point
        pyproject_content = self.render_template(
            "pyproject.toml.j2",
            context
        )
        pyproject_path = project_path / "pyproject.toml"
        self.create_file(pyproject_path, pyproject_content)
        created_files.append(pyproject_path)

        # Main CLI file
        cli_content = self.render_template("src/cli.py.j2", context)
        cli_path = src_dir / "cli.py"
        self.create_file(cli_path, cli_content)
        created_files.append(cli_path)

        # Commands directory
        for cmd in ["__init__.py", "example.py"]:
            if cmd == "__init__.py":
                self.create_empty_file(src_dir / "commands" / cmd)
            else:
                cmd_content = self.render_template(
                    f"src/commands/{cmd}.j2",
                    context
                )
                self.create_file(
                    src_dir / "commands" / cmd,
                    cmd_content
                )
            created_files.append(src_dir / "commands" / cmd)

        # Utils
        self.create_empty_file(src_dir / "utils" / "__init__.py")
        created_files.append(src_dir / "utils" / "__init__.py")

        # Tests
        test_content = self.render_template(
            "tests/test_cli.py.j2",
            context
        )
        test_path = project_path / "tests" / "test_cli.py"
        self.create_file(test_path, test_content)
        created_files.append(test_path)

        logger.info(f"Created {len(created_files)} files for CLI template")

        return created_files
```

### Corresponding Jinja2 Template

```jinja2
{# templates/cli_tool/src/cli.py.j2 #}
"""CLI application for {{ project_name }}."""

import click


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """{{ description }}"""
    pass


@cli.command()
@click.option("--name", default="World", help="Name to greet")
def hello(name: str):
    """Say hello."""
    click.echo(f"Hello, {name}!")


if __name__ == "__main__":
    cli()
```

## Testing Templates

Create test cases for your template:

```python
# tests/test_my_template.py

import pytest
from pathlib import Path
from yyama.templates.my_template.template import MyTemplate


def test_template_properties():
    template = MyTemplate()
    assert template.name == "my_template"
    assert len(template.keywords) > 0


def test_dependencies():
    template = MyTemplate()
    deps = template.get_dependencies("build app with database")
    assert any("sqlalchemy" in d for d in deps)


def test_scaffold(tmp_path):
    template = MyTemplate()
    context = {
        "project_name": "test_project",
        "description": "Test project",
    }

    files = template.scaffold(tmp_path, context)

    assert len(files) > 0
    assert (tmp_path / "pyproject.toml").exists()
    assert (tmp_path / "README.md").exists()
```

## Next Steps

1. Study existing templates (web_app)
2. Create your template class
3. Design Jinja2 templates
4. Register in CLI
5. Test thoroughly
6. Submit PR to add to Yyama!

## Resources

- [Jinja2 Documentation](https://jinja.palletsprojects.com/)
- [Python Packaging Guide](https://packaging.python.org/)
- [Yyama Template Base Class](../src/yyama/templates/base.py)
- [Web App Template Example](../src/yyama/templates/web_app/)
