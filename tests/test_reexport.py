"""Verify that the sphinxcontrib namespace re-exports work."""

from __future__ import annotations


def test_setup_is_callable():
    from sphinxcontrib.rustdoc_postprocess import setup

    assert callable(setup)


def test_postprocess_rst_files_is_callable():
    from sphinxcontrib.rustdoc_postprocess import postprocess_rst_files

    assert callable(postprocess_rst_files)


def test_inject_rust_toctree_is_callable():
    from sphinxcontrib.rustdoc_postprocess import inject_rust_toctree

    assert callable(inject_rust_toctree)


def test_version_available():
    from sphinxcontrib.rustdoc_postprocess import __version__

    assert isinstance(__version__, str)
    assert len(__version__) > 0


def test_setup_returns_metadata(tmp_path):
    """setup() should return dict with version and parallel safety flags."""
    from types import SimpleNamespace

    from sphinxcontrib.rustdoc_postprocess import setup

    config_calls = []

    def fake_add_config_value(name, default, rebuild):
        config_calls.append((name, default, rebuild))

    connect_calls = []

    def fake_connect(event, callback, priority=500):
        connect_calls.append((event, callback, priority))

    app = SimpleNamespace(
        add_config_value=fake_add_config_value,
        connect=fake_connect,
    )

    result = setup(app)

    assert "version" in result
    assert result["parallel_read_safe"] is True
    assert result["parallel_write_safe"] is True
    assert len(config_calls) == 3
    assert connect_calls[0][0] == "builder-inited"
