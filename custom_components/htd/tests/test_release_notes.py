"""Release notes come from the CHANGELOG, so every release must have a usable entry."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[3]
SCRIPT = ROOT / ".github/scripts/release_notes.py"

spec = importlib.util.spec_from_file_location("release_notes", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
release_notes = module.release_notes

CHANGELOG = """## [0.0.10] - 2026-02-01
### Fixed
- A wrapped
  bullet.
- Another.

## [0.0.1] - 2026-01-01
### Added
- First.
"""


def test_returns_only_the_requested_version_with_wrapped_lines_joined():
    assert release_notes(CHANGELOG, "0.0.10") == "### Fixed\n- A wrapped bullet.\n- Another."


def test_version_is_matched_exactly():
    """0.0.1 must not pick up 0.0.10."""
    assert release_notes(CHANGELOG, "0.0.1") == "### Added\n- First."


def test_missing_entry_fails_instead_of_publishing_blank_notes():
    with pytest.raises(SystemExit):
        release_notes(CHANGELOG, "0.0.2")


def test_current_manifest_version_has_notes():
    component = ROOT / "custom_components/htd"
    version = json.loads((component / "manifest.json").read_text())["version"]
    assert release_notes((component / "CHANGELOG.md").read_text(), version)
