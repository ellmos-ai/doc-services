# SPDX-License-Identifier: MIT
"""Anchor pytest basetemp to the repository root regardless of caller CWD."""

from __future__ import annotations


def pytest_configure(config) -> None:
    """Keep default basetemp inside the repository instead of the caller CWD."""
    if config.option.basetemp is None:
        config.option.basetemp = str(config.rootpath / ".pytest_temp")
