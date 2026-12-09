"""Tests for package initialization: version and module availability."""

import importlib
import importlib.util
import re
import sys
import tomllib
from pathlib import Path

import chromasync_3

SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


def test_package_importable() -> None:
    assert chromasync_3 is not None
    assert sys.modules["chromasync_3"] is chromasync_3


def test_package_name() -> None:
    assert chromasync_3.__name__ == "chromasync_3"


def test_package_file_exists() -> None:
    assert chromasync_3.__file__ is not None
    init_file = Path(chromasync_3.__file__)
    assert init_file.name == "__init__.py"
    assert init_file.is_file()


def test_package_is_a_package() -> None:
    # Packages (unlike plain modules) expose __path__.
    assert hasattr(chromasync_3, "__path__")
    locations = list(chromasync_3.__path__)
    assert locations
    assert Path(locations[0]).is_dir()


def test_package_docstring_present() -> None:
    assert chromasync_3.__doc__
    assert chromasync_3.__doc__.strip()


def test_module_available_via_importlib() -> None:
    spec = importlib.util.find_spec("chromasync_3")
    assert spec is not None
    assert spec.name == "chromasync_3"
    assert spec.origin is not None
    assert Path(spec.origin).name == "__init__.py"
    assert spec.submodule_search_locations is not None


def test_reimport_returns_same_module() -> None:
    again = importlib.import_module("chromasync_3")
    assert again is chromasync_3


def test_version_exists_and_is_string() -> None:
    assert hasattr(chromasync_3, "__version__")
    assert isinstance(chromasync_3.__version__, str)


def test_version_non_empty_and_stripped() -> None:
    version = chromasync_3.__version__
    assert version
    assert version == version.strip()
    assert " " not in version


def test_version_matches_semver() -> None:
    assert SEMVER_RE.match(chromasync_3.__version__), chromasync_3.__version__


def test_version_components_are_numeric() -> None:
    core = chromasync_3.__version__.split("+")[0].split("-")[0]
    parts = core.split(".")
    assert len(parts) == 3
    assert all(part.isdigit() for part in parts)


def test_version_matches_pyproject() -> None:
    pyproject = Path(__file__).resolve().parent.parent / "pyproject.toml"
    if not pyproject.is_file():
        return
    with pyproject.open("rb") as fh:
        data = tomllib.load(fh)
    assert chromasync_3.__version__ == data["project"]["version"]


def test_version_accessible_via_from_import() -> None:
    from chromasync_3 import __version__

    assert __version__ == chromasync_3.__version__
