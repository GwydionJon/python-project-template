"""Version information for the PLACEHOLDER package.

The single source of truth for the version is the ``version`` field in
``pyproject.toml``. When the package is installed, the version is read
from the package metadata; if the package is not installed, a
development default is used.
"""

from importlib import metadata

try:
    __version__ = metadata.version("PLACEHOLDER")
except metadata.PackageNotFoundError:
    __version__ = "0.0.1"
