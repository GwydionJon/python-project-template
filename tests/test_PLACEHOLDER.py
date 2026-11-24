"""Tests for the PLACEHOLDER package."""

import PLACEHOLDER


def test_import() -> None:
    """Test that the package can be imported."""
    assert PLACEHOLDER.__version__ is not None


def test_add_one() -> None:
    """Test the add_one function."""
    assert PLACEHOLDER.add_one(1) == 2
    assert PLACEHOLDER.add_one(-5) == -4
    assert PLACEHOLDER.add_one(0) == 1
