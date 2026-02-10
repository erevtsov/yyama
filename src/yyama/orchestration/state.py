"""State management for the orchestration graph using TypedDict."""

from typing import TypedDict, Annotated, List, Tuple, Optional, Dict, Any
from langchain_core.messages import BaseMessage
import operator


class AgentState(TypedDict):
    """
    State shared across all agents in the orchestration graph.

    Uses Annotated types with reducers to control how state updates are merged.
    """

    # Agent communication (messages append to list)
    messages: Annotated[List[BaseMessage], operator.add]

    # Planning phase outputs
    project_requirements: str
    project_name: str
    project_type: Optional[str]  # Template type (web_app, cli_tool, etc.)
    architectural_plan: Dict[str, Any]
    plan_steps: List[str]

    # Execution phase outputs
    generated_files: Annotated[List[Dict[str, Any]], operator.add]
    project_path: str

    # Testing phase outputs
    test_results: Annotated[List[Dict[str, Any]], operator.add]
    validation_passed: bool

    # Control flow
    current_step: str
    retry_count: int
    max_retries: int
    past_steps: Annotated[List[Tuple[str, str]], operator.add]  # (step_name, result)
