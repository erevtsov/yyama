"""Template registry for discovering and managing project templates."""

from typing import Dict, List, Optional, Type
from .base import BaseTemplate
import logging

logger = logging.getLogger(__name__)


class TemplateRegistry:
    """
    Central registry for all project templates.

    Provides template discovery, registration, and retrieval.
    """

    def __init__(self):
        self._templates: Dict[str, BaseTemplate] = {}

    def register(self, template: BaseTemplate) -> None:
        """
        Register a template.

        Args:
            template: Template instance to register
        """
        if template.name in self._templates:
            logger.warning(f"Template '{template.name}' already registered, overwriting")

        self._templates[template.name] = template
        logger.info(f"Registered template: {template.name}")

    def get(self, name: str) -> Optional[BaseTemplate]:
        """
        Get a template by name.

        Args:
            name: Template name

        Returns:
            Template instance or None if not found
        """
        return self._templates.get(name)

    def list_templates(self) -> List[Dict[str, str]]:
        """
        List all registered templates.

        Returns:
            List of dicts with template info (name, description, keywords)
        """
        return [
            {
                "name": template.name,
                "description": template.description,
                "keywords": ", ".join(template.keywords),
            }
            for template in self._templates.values()
        ]

    def find_by_keywords(self, keywords: List[str]) -> List[BaseTemplate]:
        """
        Find templates matching given keywords.

        Args:
            keywords: List of keywords to match

        Returns:
            List of matching templates, sorted by relevance
        """
        matches = []

        for template in self._templates.values():
            # Count how many keywords match
            template_keywords = set(kw.lower() for kw in template.keywords)
            search_keywords = set(kw.lower() for kw in keywords)
            match_count = len(template_keywords & search_keywords)

            if match_count > 0:
                matches.append((template, match_count))

        # Sort by match count (descending)
        matches.sort(key=lambda x: x[1], reverse=True)

        return [template for template, _ in matches]


# Global registry instance
_registry = TemplateRegistry()


def get_registry() -> TemplateRegistry:
    """Get the global template registry."""
    return _registry


def register_template(template: BaseTemplate) -> None:
    """
    Register a template in the global registry.

    Args:
        template: Template to register
    """
    _registry.register(template)


def get_template(name: str) -> Optional[BaseTemplate]:
    """
    Get a template from the global registry.

    Args:
        name: Template name

    Returns:
        Template instance or None
    """
    return _registry.get(name)


def list_all_templates() -> List[Dict[str, str]]:
    """List all registered templates."""
    return _registry.list_templates()
