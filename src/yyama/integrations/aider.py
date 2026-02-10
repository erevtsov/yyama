"""Aider CLI integration for autonomous code generation."""

import subprocess
import os
from pathlib import Path
from typing import List, Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class AiderExecutor:
    """
    Wrapper for calling Aider CLI programmatically with Ollama models.

    Aider is a pair programming tool that can autonomously edit code based on
    natural language instructions.
    """

    def __init__(
        self,
        model: str = "ollama/qwen2.5-coder:7b",
        ollama_api_base: str = "http://127.0.0.1:11434",
        work_dir: Optional[Path] = None,
    ):
        """
        Initialize Aider executor.

        Args:
            model: Model to use (format: "ollama/model-name")
            ollama_api_base: Ollama API endpoint
            work_dir: Working directory for code generation
        """
        self.model = model
        self.work_dir = work_dir or Path.cwd()
        self.env = os.environ.copy()
        self.env["OLLAMA_API_BASE"] = ollama_api_base

    def execute_task(
        self,
        message: str,
        files: Optional[List[str]] = None,
        auto_approve: bool = True,
        no_git: bool = True,
    ) -> subprocess.CompletedProcess:
        """
        Execute an Aider task with a natural language instruction.

        Args:
            message: Natural language instruction for code generation
            files: List of files to include in context
            auto_approve: Auto-approve changes (for CI/CD mode)
            no_git: Disable git integration

        Returns:
            CompletedProcess with stdout/stderr and return code
        """
        cmd = ["aider", "--model", self.model, "--message", message]

        if auto_approve:
            cmd.append("--yes")

        if no_git:
            cmd.append("--no-git")

        # Add files to context
        if files:
            cmd.extend(files)

        logger.info(f"Executing Aider: {' '.join(cmd)}")

        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                cwd=self.work_dir,
                env=self.env,
                timeout=300,  # 5 minute timeout
            )

            if result.returncode != 0:
                logger.error(f"Aider failed with code {result.returncode}")
                logger.error(f"stderr: {result.stderr}")
            else:
                logger.info("Aider completed successfully")

            return result

        except subprocess.TimeoutExpired:
            logger.error("Aider execution timed out")
            raise
        except FileNotFoundError:
            logger.error(
                "Aider not found. Install with: pip install aider-chat"
            )
            raise

    def execute_with_architect_mode(
        self,
        message: str,
        read_files: Optional[List[str]] = None,
    ) -> subprocess.CompletedProcess:
        """
        Use Aider's architect mode for planning-heavy tasks.

        Architect mode is better for high-level design decisions and
        structural changes.

        Args:
            message: Planning/architectural instruction
            read_files: Files to read for context (not edited)

        Returns:
            CompletedProcess with results
        """
        cmd = [
            "aider",
            "--model",
            self.model,
            "--architect",
            "--message",
            message,
            "--yes",
        ]

        if read_files:
            for file in read_files:
                cmd.extend(["--read", file])

        logger.info(f"Executing Aider (architect mode): {' '.join(cmd)}")

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=self.work_dir,
            env=self.env,
            timeout=300,
        )

        return result

    def parse_output(self, result: subprocess.CompletedProcess) -> Dict[str, Any]:
        """
        Parse Aider output to extract useful information.

        Args:
            result: CompletedProcess from execute_task

        Returns:
            Dictionary with parsed information
        """
        return {
            "success": result.returncode == 0,
            "return_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "files_modified": self._extract_modified_files(result.stdout),
        }

    def _extract_modified_files(self, stdout: str) -> List[str]:
        """
        Extract list of modified files from Aider output.

        Args:
            stdout: Aider stdout

        Returns:
            List of file paths that were modified
        """
        # Simple heuristic: look for lines with file paths
        # Aider typically shows "Applied edit to <file>"
        modified = []
        for line in stdout.split("\n"):
            if "Applied edit to" in line or "Created" in line:
                # Extract filename from line
                parts = line.split()
                if len(parts) >= 4:
                    modified.append(parts[-1])

        return modified
