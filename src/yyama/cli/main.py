"""CLI interface for yyama project generator."""

import click
from pathlib import Path
import logging
from ..templates.registry import get_registry, register_template
from ..templates.web_app.template import WebAppTemplate
from ..templates.detector import detect_template_type, extract_project_name

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def initialize_templates():
    """Register all available templates."""
    registry = get_registry()

    # Register templates
    register_template(WebAppTemplate())

    # TODO: Register other templates when implemented
    # register_template(CLITemplate())
    # register_template(DataPipelineTemplate())
    # register_template(LibraryTemplate())

    logger.info(f"Registered {len(registry.list_templates())} templates")


@click.group()
def cli():
    """Yyama - AI-powered project generator."""
    initialize_templates()


@cli.command()
@click.option(
    "--requirements",
    "-r",
    required=True,
    help="Project requirements/description",
)
@click.option(
    "--template",
    "-t",
    default=None,
    help="Template type (web_app, cli_tool, data_pipeline, library). Auto-detected if not specified.",
)
@click.option(
    "--name",
    "-n",
    default=None,
    help="Project name. Auto-generated if not specified.",
)
@click.option(
    "--output",
    "-o",
    default=".",
    type=click.Path(),
    help="Output directory (default: current directory)",
)
def create(requirements: str, template: str, name: str, output: str):
    """Create a new project from requirements."""
    click.echo(f"\n🚀 Creating project from requirements...")
    click.echo(f"Requirements: {requirements}\n")

    # Detect template type if not specified
    if not template:
        click.echo("🔍 Detecting project type...")
        template = detect_template_type(requirements)
        click.echo(f"✅ Detected type: {template}\n")
    else:
        click.echo(f"📋 Using template: {template}\n")

    # Get template from registry
    registry = get_registry()
    template_obj = registry.get(template)

    if not template_obj:
        click.echo(f"❌ Error: Template '{template}' not found", err=True)
        click.echo("\nAvailable templates:")
        for tmpl in registry.list_templates():
            click.echo(f"  - {tmpl['name']}: {tmpl['description']}")
        return

    # Extract or generate project name
    if not name:
        click.echo("💡 Generating project name...")
        name = extract_project_name(requirements) or template.replace("_", "-") + "-project"
        click.echo(f"✅ Project name: {name}\n")

    # Prepare context for templates
    context = {
        "project_name": name.replace("-", "_"),  # Python package name
        "description": requirements[:100],  # First 100 chars
        "author": "Your Name",
        "email": "your.email@example.com",
        "python_version": "3.11",
    }

    # Create project directory
    output_path = Path(output) / name
    if output_path.exists():
        if not click.confirm(f"Directory '{output_path}' already exists. Overwrite?"):
            click.echo("Aborted.")
            return

    output_path.mkdir(parents=True, exist_ok=True)

    # Scaffold project
    click.echo(f"📁 Creating project structure in {output_path}...")
    try:
        created_files = template_obj.scaffold(output_path, context)
        click.echo(f"✅ Created {len(created_files)} files\n")

        # Display created files
        click.echo("📄 Created files:")
        for file in created_files[:10]:  # Show first 10
            rel_path = file.relative_to(output_path)
            click.echo(f"  - {rel_path}")

        if len(created_files) > 10:
            click.echo(f"  ... and {len(created_files) - 10} more")

        click.echo(f"\n✨ Success! Project created at: {output_path}")
        click.echo("\nNext steps:")
        click.echo(f"  cd {name}")
        click.echo("  uv sync")
        click.echo("  uv run uvicorn {}.main:app --reload".format(context['project_name']))

    except Exception as e:
        click.echo(f"\n❌ Error creating project: {e}", err=True)
        logger.exception("Error during scaffolding")


@cli.command()
def list_templates():
    """List all available project templates."""
    registry = get_registry()
    templates = registry.list_templates()

    click.echo("\n📋 Available Templates:\n")

    for tmpl in templates:
        click.echo(f"  {tmpl['name']}")
        click.echo(f"    {tmpl['description']}")
        click.echo(f"    Keywords: {tmpl['keywords']}\n")

    click.echo(f"Total: {len(templates)} templates\n")


if __name__ == "__main__":
    cli()
