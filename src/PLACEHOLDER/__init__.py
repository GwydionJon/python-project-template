"""PLACEHOLDER - A Python package template.

This package provides a template for creating new Python projects with
modern development practices including testing, documentation, and CI/CD.

Examples
--------
>>> from PLACEHOLDER import __version__
>>> __version__  # doctest: +SKIP
'0.0.1'

"""

from PLACEHOLDER._version import __version__ as __version__


def add_one(x: int) -> int:
    """Add one to the input number.

    This is an example function that demonstrates the package structure.
    In a real project, replace this with your actual functionality.

    Parameters
    ----------
    x : int
        The input number to increment.

    Returns
    -------
    int
        The input number plus one.

    Examples
    --------
    >>> add_one(1)
    2
    >>> add_one(-5)
    -4

    """
    return x + 1
