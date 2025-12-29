"""
Project fixer module.

This module provides utilities to fix and standardize generated project files,
ensuring they work correctly with OpenRouter API and have proper dependencies.
"""

import re

# Constants
OPENROUTER_URL = "https://openrouter.ai/api/v1"
OPENROUTER_API_KEY_ENV = "OPENROUTER_API_KEY"

# Required dependencies
REQUIRED_DEPENDENCIES = {"openai", "python-dotenv", "requests"}


def _fix_requirements(files: dict) -> None:
    """Fix requirements.txt to include all necessary dependencies."""
    reqs = set()
    if "requirements.txt" in files:
        reqs = set(
            line.strip()
            for line in files["requirements.txt"].splitlines()
            if line.strip()
        )
    
    reqs.update(REQUIRED_DEPENDENCIES)
    files["requirements.txt"] = "\n".join(sorted(reqs)) + "\n"


def _fix_openai_client(agent_content: str) -> str:
    """Fix OpenAI client initialization to use OpenRouter."""
    if "OpenAI(" not in agent_content:
        return agent_content
    
    # Add base_url if not present
    if "base_url" not in agent_content:
        agent_content = re.sub(
            r"OpenAI\(([^)]*)\)",
            rf'OpenAI(\1, base_url="{OPENROUTER_URL}")',
            agent_content,
        )
    
    # Fix API key to use environment variable
    if OPENROUTER_API_KEY_ENV not in agent_content:
        agent_content = agent_content.replace(
            "api_key=",
            f'api_key=os.getenv("{OPENROUTER_API_KEY_ENV}"), ',
        )
    
    return agent_content


def _ensure_dotenv_loading(agent_content: str) -> str:
    """Ensure dotenv is imported and loaded at the top of agent.py."""
    if "load_dotenv" not in agent_content:
        agent_content = (
            "from dotenv import load_dotenv\n"
            "load_dotenv()\n\n"
            + agent_content
        )
    return agent_content


def _fix_readme(files: dict) -> None:
    """Generate a standard README.md with setup instructions."""
    files["README.md"] = """# Generated Agent

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export OPENROUTER_API_KEY=sk-xxxx
python app.py
```
"""


def fix_project(files: dict) -> dict:
    """
    Fix and standardize generated project files.
    
    This function:
    - Ensures requirements.txt includes all necessary dependencies
    - Fixes OpenAI client usage to work with OpenRouter
    - Ensures dotenv is properly loaded
    - Generates a standard README.md
    
    Args:
        files: Dictionary mapping filename to file content
        
    Returns:
        Dictionary of fixed files (new dict, original is not modified)
    """
    files = files.copy()
    
    # Fix requirements.txt
    _fix_requirements(files)
    
    # Fix agent.py if it exists
    if "agent.py" in files:
        agent_content = files["agent.py"]
        agent_content = _fix_openai_client(agent_content)
        agent_content = _ensure_dotenv_loading(agent_content)
        files["agent.py"] = agent_content
    
    # Fix README.md
    _fix_readme(files)
    
    return files
