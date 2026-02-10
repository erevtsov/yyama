"""Base template class for project scaffolding."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, List, Any
from jinja2 import Environment, FileSystemLoader, select_autoescape
import logging

logger = logging.getLogger(__name__)


class BaseTemplate(ABC):
    """
    Abstract base class for project templates.

    Templates define the structure and initial files for different project types
    (web apps, CLIs, data pipelines, libraries, etc.).
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Template name (e.g., 'web_app', 'cli_tool')."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable description of this template."""
        pass

    @property
    @abstractmethod
    def keywords(self) -> List[str]:
        """
        Keywords for AI-based detection.

        Example: ['api', 'rest', 'web', 'fastapi', 'flask']
        """
        pass

    @abstractmethod
    def get_dependencies(self, requirements: str) -> List[str]:
        """
        Return list of Python dependencies based on requirements.

        Args:
            requirements: User's project requirements

        Returns:
            List of dependency strings (e.g., ['fastapi>=0.100.0', 'uvicorn'])
        """
        pass

    @abstractmethod
    def scaffold(self, project_path: Path, context: Dict[str, Any]) -> List[Path]:
        """
        Create project structure and initial files.

        Args:
            project_path: Where to create the project
            context: Variables for Jinja2 templates (project_name, description, etc.)

        Returns:
            List of created file paths
        """
        pass

    def get_template_dir(self) -> Path:
        """
        Get the directory containing Jinja2 templates for this template type.

        Returns:
            Path to templates directory (e.g., templates/web_app/)
        """
        # Assumes templates are in project root / templates / {template_name}/
        package_root = Path(__file__).parent.parent.parent.parent
        return package_root / "templates" / self.name

    def render_template(
        self,
        template_name: str,
        context: Dict[str, Any],
    ) -> str:
        """
        Render a Jinja2 template with given context.

        Args:
            template_name: Name of template file (e.g., 'pyproject.toml.j2')
            context: Variables to pass to template

        Returns:
            Rendered template content
        """
        template_dir = self.get_template_dir()

        if not template_dir.exists():
            raise FileNotFoundError(
                f"Template directory not found: {template_dir}"
            )

        env = Environment(
            loader=FileSystemLoader(template_dir),
            autoescape=select_autoescape(),
            trim_blocks=True,
            lstrip_blocks=True,
        )

        template = env.get_template(template_name)
        return template.render(**context)

    def create_file(
        self,
        file_path: Path,
        content: str,
    ) -> None:
        """
        Create a file with given content.

        Args:
            file_path: Path to file
            content: File content
        """
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content)
        logger.info(f"Created file: {file_path}")

    def create_empty_file(self, file_path: Path) -> None:
        """
        Create an empty file (useful for __init__.py).

        Args:
            file_path: Path to file
        """
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.touch()
        logger.info(f"Created empty file: {file_path}")

    def copy_static_file(self, source: Path, dest: Path) -> None:
        """
        Copy a static file from template directory.

        Args:
            source: Source file path (relative to template dir)
            dest: Destination file path
        """
        template_dir = self.get_template_dir()
        source_path = template_dir / source

        if not source_path.exists():
            raise FileNotFoundError(f"Static file not found: {source_path}")

        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(source_path.read_bytes())
        logger.info(f"Copied static file: {source} -> {dest}")
