"""Every application module must at least import.

The unit tests exercise the agent's parts in isolation, so a syntax error in
the live-call module (agent/session.py) once shipped with a green test run.
Importing the FastAPI app pulls in every router and the call session.
"""

import importlib
import pkgutil

import app


def test_fastapi_app_imports() -> None:
    from app.main import app as fastapi_app

    assert fastapi_app is not None


# Optional integration whose dependencies (pipecat) are not in requirements.txt.
OPTIONAL = ("app.pipecat",)


def test_every_module_imports() -> None:
    for mod in pkgutil.walk_packages(app.__path__, prefix="app."):
        if mod.name.startswith(OPTIONAL):
            continue
        importlib.import_module(mod.name)
