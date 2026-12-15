
from pathlib import Path
import subprocess
import sys
from typing import TypedDict, Optional, Literal

from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver


BASE_DIR = Path.cwd() / "generated_projects"


# 1. State
class ProjectState(TypedDict):
    project_name: str
    target_path: str
    python_ok: bool
    folder_exists: bool
    user_choice: Optional[Literal["skip", "overwrite", "cancel"]]
    created_files: list
    error: Optional[str]
    verified: bool


# 2. Inspect project
def inspect_project(state: ProjectState):

    target = Path(state["target_path"]).resolve()

    if BASE_DIR.resolve() not in target.parents:
        return {"error": "Invalid project path"}

    python_ok = sys.version_info >= (3, 9)

    return {
        "python_ok": python_ok,
        "folder_exists": target.exists(),
        "error": None
    }


# 3. HITL Node
def ask_user(state: ProjectState):

    # Pause workflow and ask human
    choice = interrupt({
        "message": "Project folder already exists!",
        "options": ["skip", "overwrite", "cancel"]
    })

    # Resume after human response
    return {
        "user_choice": choice
    }


# 4. Create project
def create_project(state: ProjectState):

    if not state["python_ok"]:
        return {"error": "Python is not available"}

    if state["user_choice"] == "cancel":
        return {"created_files": []}

    target = Path(state["target_path"])
    target.mkdir(parents=True, exist_ok=True)

    files = {
        "main.py": 'print("Project is ready!")',
        "README.md": f"# {state['project_name']}",
        ".gitignore": ".venv/\n__pycache__/\n.env"
    }

    created = []
    overwrite = state["user_choice"] == "overwrite"

    try:
        for filename, content in files.items():

            file_path = target / filename

            if file_path.exists() and not overwrite:
                continue

            file_path.write_text(content, encoding="utf-8")
            created.append(filename)

        # Create venv only if it does not exist
        venv_path = target / ".venv"

        if not venv_path.exists():
            subprocess.run(
                [sys.executable, "-m", "venv", str(venv_path)],
                check=True
            )
            created.append(".venv")

        return {
            "created_files": created,
            "error": None
        }

    except Exception as exc:
        return {"error": str(exc)}


# 5. Verify project
def verify_project(state: ProjectState):

    if state.get("error") or state.get("user_choice") == "cancel":
        return {"verified": False}

    target = Path(state["target_path"])

    result = subprocess.run(
        [sys.executable, str(target / "main.py")],
        capture_output=True,
        text=True
    )

    verified = (
        result.returncode == 0
        and "Project is ready!" in result.stdout
    )

    return {"verified": verified}


# 6. Conditional routing
def check_folder(state: ProjectState):

    if state.get("error"):
        return "end"

    if state["folder_exists"]:
        return "ask_user"

    return "create_project"


# 7. Build graph
def build_graph():

    graph = StateGraph(ProjectState)

    graph.add_node("inspect_project", inspect_project)
    graph.add_node("ask_user", ask_user)
    graph.add_node("create_project", create_project)
    graph.add_node("verify_project", verify_project)

    graph.add_edge(START, "inspect_project")

    graph.add_conditional_edges(
        "inspect_project",
        check_folder,
        {
            "ask_user": "ask_user",
            "create_project": "create_project",
            "end": END
        }
    )

    graph.add_edge("ask_user", "create_project")
    graph.add_edge("create_project", "verify_project")
    graph.add_edge("verify_project", END)

    # Add memory checkpoint
    memory = InMemorySaver()

    return graph.compile(checkpointer=memory)


# 8. Run agent
if __name__ == "__main__":

    app = build_graph()

    initial_state = {
        "project_name": "api_checker",
        "target_path": str(BASE_DIR / "api_checker"),
        "python_ok": False,
        "folder_exists": False,
        "user_choice": None,
        "created_files": [],
        "error": None,
        "verified": False
    }

    # Same thread ID is required to resume
    config = {
        "configurable": {
            "thread_id": "project-1"
        }
    }

    # First execution
    result = app.invoke(initial_state, config)

    # Check whether workflow is paused
    if "__interrupt__" in result:

        question = result["__interrupt__"][0].value

        print("\nHUMAN APPROVAL REQUIRED")
        print(question["message"])
        print("Options:", question["options"])

        choice = input("Enter your choice: ").lower().strip()

        while choice not in question["options"]:
            choice = input("Enter skip, overwrite or cancel: ").lower().strip()

        # Resume workflow with human response
        result = app.invoke(
            Command(resume=choice),
            config
        )

    print("\nPROJECT RESULT")
    print("------------------")
    print("Created:", result.get("created_files"))
    print("Verified:", result.get("verified"))
    print("Error:", result.get("error"))
