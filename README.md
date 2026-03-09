# sphinxcontrib-rustdoc-postprocess

`sphinxcontrib` namespace wrapper for
[sphinx-rustdoc-postprocess](https://github.com/HaoZeke/sphinx-rustdoc-postprocess).

This package lets you load the extension as
`sphinxcontrib.rustdoc_postprocess` in your Sphinx `conf.py`, following
the standard naming convention for third-party Sphinx extensions.

## Installation

```bash
pip install sphinxcontrib-rustdoc-postprocess
```

This pulls in `sphinx-rustdoc-postprocess` as a dependency.

## Usage

In your `conf.py`:

```python
extensions = [
    "sphinxcontrib.rustdoc_postprocess",
    # or equivalently:
    # "sphinx_rustdoc_postprocess",
]
```

All configuration values and behavior are identical to the main package.
See the [sphinx-rustdoc-postprocess
docs](https://github.com/HaoZeke/sphinx-rustdoc-postprocess) for details.
