"""Web application template (FastAPI/Flask)."""

from pathlib import Path
from typing import Dict, List, Any
from ..base import BaseTemplate
import logging

logger = logging.getLogger(__name__)


class WebAppTemplate(BaseTemplate):
    """Template for web applications (REST APIs, web services)."""

    @property
    def name(self) -> str:
        return "web_app"

    @property
    def description(self) -> str:
        return "Web application with REST API (FastAPI/Flask)"

    @property
    def keywords(self) -> List[str]:
        return [
            "api",
            "rest",
            "web",
            "fastapi",
            "flask",
            "http",
            "server",
            "endpoint",
            "route",
            "service",
        ]

    def get_dependencies(self, requirements: str) -> List[str]:
        """
        Return web app dependencies.

        Default to FastAPI unless Flask is explicitly mentioned.
        """
        deps = ["pydantic>=2.5.0", "python-dotenv>=1.0.0"]

        requirements_lower = requirements.lower()

        if "flask" in requirements_lower:
            deps.extend(["flask>=3.0.0", "flask-sqlalchemy>=3.1.1"])
        else:
            # Default to FastAPI
            deps.extend(
                [
                    "fastapi>=0.100.0",
                    "uvicorn[standard]>=0.25.0",
                    "sqlalchemy>=2.0.0",
                    "alembic>=1.13.0",
                ]
            )

        # Add database if mentioned
        if "postgres" in requirements_lower:
            deps.append("psycopg2-binary>=2.9.0")
        elif "mysql" in requirements_lower:
            deps.append("pymysql>=1.1.0")

        return deps

    def scaffold(self, project_path: Path, context: Dict[str, Any]) -> List[Path]:
        """
        Create web app project structure.

        Args:
            project_path: Where to create the project
            context: Template variables (project_name, description, etc.)

        Returns:
            List of created file paths
        """
        created_files = []

        # Ensure context has required fields
        project_name = context.get("project_name", "web_app")
        context.setdefault("description", "A web application")
        context.setdefault("author", "Your Name")
        context.setdefault("email", "your.email@example.com")
        context.setdefault("python_version", "3.11")

        # Create directory structure
        src_dir = project_path / "src" / project_name
        tests_dir = project_path / "tests"

        # Create pyproject.toml
        pyproject_content = self.render_template("pyproject.toml.j2", context)
        pyproject_path = project_path / "pyproject.toml"
        self.create_file(pyproject_path, pyproject_content)
        created_files.append(pyproject_path)

        # Create .gitignore
        gitignore_content = self.render_template(".gitignore.j2", context)
        gitignore_path = project_path / ".gitignore"
        self.create_file(gitignore_path, gitignore_content)
        created_files.append(gitignore_path)

        # Create README.md
        readme_content = self.render_template("README.md.j2", context)
        readme_path = project_path / "README.md"
        self.create_file(readme_path, readme_content)
        created_files.append(readme_path)

        # Create .env.example
        env_content = self.render_template(".env.example.j2", context)
        env_path = project_path / ".env.example"
        self.create_file(env_path, env_content)
        created_files.append(env_path)

        # Create source files
        main_content = self.render_template("src/main.py.j2", context)
        main_path = src_dir / "main.py"
        self.create_file(main_path, main_content)
        created_files.append(main_path)

        # Create __init__.py
        init_path = src_dir / "__init__.py"
        self.create_file(init_path, f'"""" {context["description"]} """\n\n__version__ = "0.1.0"\n')
        created_files.append(init_path)

        # Create config.py
        config_content = self.render_template("src/config.py.j2", context)
        config_path = src_dir / "config.py"
        self.create_file(config_path, config_content)
        created_files.append(config_path)

        # Create subdirectories
        for subdir in ["models", "routes", "services"]:
            init_path = src_dir / subdir / "__init__.py"
            self.create_empty_file(init_path)
            created_files.append(init_path)

        # Create test structure
        test_init = tests_dir / "__init__.py"
        self.create_empty_file(test_init)
        created_files.append(test_init)

        conftest_content = self.render_template("tests/conftest.py.j2", context)
        conftest_path = tests_dir / "conftest.py"
        self.create_file(conftest_path, conftest_content)
        created_files.append(conftest_path)

        logger.info(f"Created {len(created_files)} files for web_app template")

        return created_files
