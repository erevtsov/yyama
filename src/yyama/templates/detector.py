"""AI-based template detection from project requirements."""

from typing import Optional
import logging
from langchain_ollama import ChatOllama

logger = logging.getLogger(__name__)


def detect_template_type(requirements: str, model: str = "qwen2.5-coder:7b") -> str:
    """
    Use AI to detect the best template type from project requirements.

    Args:
        requirements: User's project requirements/description
        model: Ollama model to use for detection

    Returns:
        Template type name (web_app, cli_tool, data_pipeline, or library)
    """
    llm = ChatOllama(model=model, temperature=0)

    prompt = f"""Analyze these project requirements and determine the best project type.

Requirements: {requirements}

Available project types:
- web_app: REST APIs, web services, FastAPI/Flask applications, HTTP servers
- cli_tool: Command-line applications, terminal tools, CLI utilities
- data_pipeline: ETL pipelines, data processing, analytics workflows, data transformation
- library: Reusable Python packages, libraries, SDK development

Return ONLY the project type name (one of: web_app, cli_tool, data_pipeline, library).
Choose the most appropriate type based on the keywords and intent in the requirements."""

    try:
        response = llm.invoke(prompt)
        detected_type = response.content.strip().lower()

        # Validate response
        valid_types = ["web_app", "cli_tool", "data_pipeline", "library"]

        if detected_type in valid_types:
            logger.info(f"Detected project type: {detected_type}")
            return detected_type
        else:
            # Try to extract from response if it's verbose
            for valid_type in valid_types:
                if valid_type in detected_type:
                    logger.info(f"Extracted project type: {valid_type}")
                    return valid_type

            # Default fallback
            logger.warning(
                f"Could not determine project type from '{detected_type}', defaulting to 'library'"
            )
            return "library"

    except Exception as e:
        logger.error(f"Error detecting template type: {e}")
        logger.info("Defaulting to 'library' template")
        return "library"


def extract_project_name(requirements: str, model: str = "qwen2.5-coder:7b") -> Optional[str]:
    """
    Extract a suggested project name from requirements.

    Args:
        requirements: Project requirements
        model: Ollama model to use

    Returns:
        Suggested project name or None
    """
    llm = ChatOllama(model=model, temperature=0)

    prompt = f"""Based on these project requirements, suggest a good Python package name (lowercase, underscores, no hyphens).

Requirements: {requirements}

Return ONLY the package name, nothing else. Keep it short (1-3 words).
Examples: todo_api, csv_converter, image_processor"""

    try:
        response = llm.invoke(prompt)
        suggested_name = response.content.strip().lower()

        # Basic validation
        if suggested_name and "_" in suggested_name or suggested_name.isalnum():
            return suggested_name

        return None

    except Exception as e:
        logger.error(f"Error extracting project name: {e}")
        return None
