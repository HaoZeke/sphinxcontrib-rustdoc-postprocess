"""sphinxcontrib namespace wrapper for sphinx-rustdoc-postprocess.

This package re-exports the entire public API from
``sphinx_rustdoc_postprocess`` so that users can load the extension as either
``sphinx_rustdoc_postprocess`` or ``sphinxcontrib.rustdoc_postprocess`` in
their Sphinx ``conf.py``.
"""

from sphinx_rustdoc_postprocess import (
    inject_rust_toctree,
    postprocess_rst_files,
    setup,
)
from sphinxcontrib.rustdoc_postprocess._version import (  # noqa: F401
    __version__,
    __version_tuple__,
)

__all__ = [
    "postprocess_rst_files",
    "inject_rust_toctree",
    "setup",
]
