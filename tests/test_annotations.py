"""Frameworks inspect public annotations at runtime."""

import inspect
from typing import get_type_hints

from fastapi import FastAPI

from gringotts import GringottsConfig, init_app


def test_runtime_annotations():
    """Resolve the application signature and configuration field types."""
    assert inspect.signature(init_app).parameters["app"].annotation is FastAPI
    assert get_type_hints(GringottsConfig)
