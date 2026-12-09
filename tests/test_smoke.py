"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import chromasync_3


def test_version_is_set() -> None:
    assert chromasync_3.__version__
